# FusionCow/compressed-dino

## Resumen

Compressed DINO es un autoencoder compacto desarrollado por FusionCow que comprime 8 fotogramas de tokens patch de la capa final de DINOv3 ViT-B/16 en un unico latente de 64 canales por celda espacial, con un factor de compresion temporal de 8x y 1x espacial sobre la rejilla de patches de DINO. Ademas del latente, almacena 12 canales de color explicito (la media RGB de cada celda para cada par de fotogramas), de modo que un "plan frame" tiene forma `(gh, gw, 76)`. El modelo no genera video ni texto: es una pieza de infraestructura pensada como representacion intermedia ("plan") dentro de un pipeline de generacion de video con un planificador de difusion y un DiT de pixeles.

La relevancia es de nicho pero concreta: los plan frames se alinean con los latentes de Wan 2.1, de forma que un plan frame cubre 2 fotogramas latentes de Wan. Esto permite que un modelo planificador difunda planes de 76 canales y que un DiT de video renderice pixeles a partir de ellos, evitando operar directamente sobre el espacio de pixeles o sobre latentes de VAE de alta dimension. El encoder tiene 61,9M de parametros y el decoder 43,2M, ambos en fp32 dentro de un repo de 1,7 GB.

El modelo se publica con licencia "other" y no incluye los pesos de DINOv3, que quedan sujetos a la licencia de Meta y requieren solicitar acceso a `facebook/dinov3-vitb16-pretrain-lvd1689m`. Se entrena sobre unas 25k clips cortos de animacion y su decoder es solo una ayuda de entrenamiento: el consumidor aguas abajo es el planificador, que consume el plan directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder con transformer pre-LN (encoder de 8 capas, decoder de 6 capas) sobre tokens DINOv3 ViT-B/16 |
| Parametros totales | 105,1M (encoder 61,9M + decoder 43,2M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana fija de 8 fotogramas por plan frame (sin contexto variable) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | other |
| Formato de pesos | safetensors (`compressed_dino.safetensors`), mas `config.json` y checkpoint `training_state/final.pt` |

## Arquitectura y entrenamiento

El encoder ("big", 61,9M) aplica un mapeo lineal por celda desde los 8 fotogramas apilados (8x768) a 64 canales, mas una rama residual inicializada a cero: una capa lineal a 768, posiciones 2D sin-cos, un transformer pre-LN de 8 capas (768 de ancho, 12 cabezas) sobre todas las celdas de la ventana y una capa lineal final a 64. La salida pasa por una LayerNorm no afin sobre los 64 canales. El decoder (43,2M) hace el camino inverso: lineal de 64 a 768, posiciones 2D, embedding aprendido por fotograma, transformer de 6 capas sobre los 8 x gh x gw tokens y lineal a 768. El decoder solo reconstruye los tokens semanticos de DINO y nunca recibe los canales de color; es una ayuda de entrenamiento.

El entrenamiento usa unas 25k clips cortos de animacion, cada uno aportando una ventana de 49, 121, 149 o 29 fotogramas a 24, 30 o 60 fps, recortados al bucket latente de Wan correspondiente. La perdida combina una reconstruccion coseno de los tokens DINO estandarizados y un termino de movimiento con peso 1 (coseno de cada fotograma menos la media de la ventana), que evita que el modelo aprenda solo el contenido estatico. Se optimiza con AdamW (0.9, 0.99), weight decay 0.01, lr 3e-4, 200 pasos de warmup y LR constante, batch 24 por GPU en 6 GPUs en bf16. El schedule previsto era de 120 minutos y se detuvo a los 90 minutos (paso 12.205). Durante el entrenamiento se anade ruido gaussiano (sigma 0.2) al latente normalizado para que el decoder tolere latentes imperfectos, como los que produce un modelo de difusion.

## Capacidades

- Compresion de 8 fotogramas de tokens DINOv3 ViT-B/16 en un latente de 64 canales por celda espacial (8x temporal, 1x espacial).
- Almacenamiento de 12 canales de color explicito (media RGB por celda para cada par de fotogramas) junto al latente.
- Reconstruccion de tokens DINO semanticos mediante el decoder (sin color).
- Extraccion de caracteristicas DINO crudas y rejilla de color mediante `cd.dino_features(frames)`.
- Codificacion de caracteristicas precalculadas mediante `cd.encode_features(dino, colour)`.
- Normalizacion por canal del plan (`cd.normalize(plan)`) segun las estadisticas del conjunto de entrenamiento, que es lo que difunde el planificador.
- Lectura de video y recorte centrado con utilidades incluidas (`read_video`, `cover_crop`).
- Alineacion con latentes de Wan 2.1: un plan frame equivale a 2 fotogramas latentes de Wan.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas o multimodales de texto.

## Casos de uso

- Pipeline de generacion de video en dos etapas: un planificador de difusion genera plan frames de 76 canales y un DiT de video renderiza pixeles a partir de ellos; Compressed DINO aporta la representacion intermedia compacta que hace viable esa separacion.
- Compresion de caracteristicas DINO para almacenamiento: en lugar de guardar tokens DINO de 768 dimensiones por patch y fotograma (unos 70 MB por clip de 49 fotogramas), se guarda un plan de 76 canales por celda, reduciendo drasticamente el espacio en disco de un dataset de features.
- Precalculo de features para entrenamiento: `extract_dino_features.py` convierte una carpeta de videos en ficheros de features DINO por clip, que el entrenador consume; util para reproducir o ampliar el entrenamiento con nuevos datos.
- Investigacion en representaciones latentes de video: el modelo sirve como banco de pruebas para estudiar cuanta informacion semantica y de movimiento se conserva al comprimir 8x en tiempo con 64 canales.
- Adaptacion a otros backbones: el codigo es independiente y acepta una copia local de DINOv3 mediante `dino=PATH`, lo que permite experimentar con variantes del extractor sin reescribir el pipeline.
- Reanudacion de entrenamiento: el checkpoint `training_state/final.pt` incluye pesos, estado de AdamW e historial de evaluacion, lo que facilita afinar el autoencoder sobre dominios distintos (por ejemplo, video real en lugar de animacion) partiendo del modelo publicado.
- Evaluacion de robustez del decoder: el ruido gaussiano introducido en entrenamiento permite probar el decoder con latentes degradados y medir la tolerancia a imperfecciones del planificador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la perdida de entrenamiento (reconstruccion coseno mas termino de movimiento) y el numero de pasos (12.205), sin cifras de evaluacion comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en fp32 ocupan unos 420 MB; con overhead de activaciones y DINOv3 ViT-B/16 (aproximadamente 86M de parametros adicionales) el conjunto cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el modelo completo con DINOv3; A100 o H100 no son necesarias para inferencia, solo para entrenamiento a escala.
- Cabe en GPU de consumo: si, incluidas RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: el codigo es Python standalone con `torch`, `safetensors`, `transformers` (>= 4.56 para soporte de DINOv3) y `av`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Compressed DINO (FusionCow) | 105,1M (61,9M + 43,2M) | 8 fotogramas por plan frame | Autoencoder de tokens DINOv3 a latente de 76 canales | other | Hugging Face, requiere acceso a DINOv3 |
| VAE de Wan 2.1 | no disponible | latentes de video | Compresion pixel a latente para el DiT de Wan | no disponible | Incluido en el ecosistema Wan |
| VAE de Stable Diffusion (referencia) | ~83M | imagenes | Compresion imagen a latente | CreativeML Open RAIL-M | Ampliamente disponible |

La comparativa es limitada: no se dispone de datos publicados de otros autoencoders de tokens DINO con los que contrastar parametros, contexto o rendimiento. La comparacion con VAEs de video o imagen solo es orientativa por categoria funcional (compresion a latente), no por arquitectura ni por tarea.

## Limitaciones y advertencias

- Los pesos de DINOv3 no se incluyen por la licencia de Meta; es obligatorio solicitar acceso a `facebook/dinov3-vitb16-pretrain-lvd1689m` e iniciar sesion con `huggingface-cli login`, o aportar una copia local con `dino=PATH`.
- La licencia "other" no especifica condiciones de uso comercial; hay que consultar los terminos del autor antes de usarlo en produccion.
- El modelo se entrena exclusivamente con clips cortos de animacion; su comportamiento en video real, dominios cientificos o escenas de camara en movimiento no esta documentado.
- El decoder solo reconstruye tokens semanticos DINO y no color; no debe usarse como generador de video ni como VAE de pixeles.
- La ventana temporal es fija de 8 fotogramas por plan frame; las ventanas parciales se rellenan repitiendo el ultimo fotograma, lo que puede introducir artefactos en los bordes.
- El entrenamiento se detuvo a los 90 minutos de un schedule de 120, por lo que el modelo no esta completamente convergido segun el plan original.
- No hay benchmarks publicados ni evaluacion cuantitativa de la calidad de reconstruccion, lo que impide comparar su fidelidad con alternativas.
- El modelo no tiene capacidades linguisticas ni multimodales de texto; no es adecuado para tareas de NLP, razonamiento o agentes.
- Riesgo de sesgos y alucinacion: no aplica en el sentido habitual de modelos generativos de texto, pero la representacion latente puede heredar sesgos del dataset de animacion y de DINOv3.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FusionCow/compressed-dino
- DINOv3 ViT-B/16 (requiere solicitud de acceso): https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m
- Repositorio de Transformers (soporte DINOv3 desde >= 4.56): https://github.com/huggingface/transformers
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
