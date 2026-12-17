# fastforks/lingbot-depth-fp16

## Resumen

`fastforks/lingbot-depth-fp16` es una conversion a precision mixta (FP16/FP32) del checkpoint `robbyant/lingbot-depth-pretrain-vitl-14-v0.5`, un modelo de *depth completion* desarrollado por Robbyant. El modelo original esta construido sobre un backbone ViT-L/14 y resuelve el problema de completar un mapa de profundidad metrico a partir de una imagen RGB y un *prompt* de profundidad disperso o de baja densidad.

La relevancia de esta variante es puramente practica: reduce el peso del checkpoint de 1284,84 MB a 899,72 MB sin reentrenamiento, manteniendo en FP32 los parametros sensibles a la precision (proyecciones usadas en el *folding* de LayerScale, pesos del plano de vista y cabezas de salida finales). El autor reporta que, en una RTX 5060 Ti, la copia y el original cargados en CUDA FP16 producen tensores de runner y salidas *golden* identicos en cada modo.

Se trata, por tanto, de un artefacto de distribucion optimizado para descarga e inferencia en FP16, no de un modelo nuevo. Su licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L/14) con cabezas de profundidad y mascara; arquitectura exacta del backbone no detallada en la model card |
| Parametros totales | no disponible (el checkpoint pesa 899,72 MB en FP16/FP32 mixto; el original, 1284,84 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | FP16 con parametros sensibles en FP32 (precision mixta); no se documentan cuantizaciones INT8/INT4 |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (el checkpoint original era `model.pt` en PyTorch) |

## Arquitectura y entrenamiento

El modelo base es un *depth completion* que recibe una imagen RGB junto con un *prompt* de profundidad metrico y devuelve un mapa de profundidad completado. La model card de la conversion indica la presencia de un encoder de imagen (`encoder.image_`), un backbone ViT con `mask_token` y bloques de atencion y MLP (`encoder.backbone.blocks.*.attn.proj`, `encoder.backbone.blocks.*.mlp.fc2`), un cuello (`neck.input_blocks.`), una cabeza de profundidad (`depth_head.output_blocks.`) y una cabeza de mascara (`mask_head.output_blocks.`). El sufijo `vitl-14` del nombre del checkpoint base apunta a un ViT-Large con parches de 14x14.

La conversion a FP16 se realizo el 2026-12-17 sin reentrenamiento, mediante las herramientas de FastForks (`flatten_checkpoint.py` y `convert_fp16.py`), que conservan en FP32 las proyecciones empleadas para el *folding* de LayerScale, los pesos del plano de vista y las cabezas de salida. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o imagenes vistas, ni sobre si se aplico RLHF, DPO o tecnicas equivalentes; al ser un modelo de vision, esos terminos no aplican directamente. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Depth completion: completa un mapa de profundidad metrico a partir de una imagen RGB y un *prompt* de profundidad disperso.
- Generacion de mascara: el checkpoint incluye una cabeza de mascara (`mask_head`), lo que sugiere prediccion de regiones validas o de confianza junto a la profundidad.
- Entrada multimodal RGB + profundidad: combina informacion visual y metrica en la misma pasada.
- Inferencia en FP16 en CUDA con parametros criticos en FP32 para preservar la precision numerica.
- No dispone de generacion de texto, razonamiento linguistico, codigo, matematicas, tool calling, soporte de agentes ni capacidades multilingues: es un modelo puramente visual.
- No se documenta modo *thinking*, vision de video, audio ni otras capacidades especiales.

## Casos de uso

- Robotica movil y navegacion: el modelo completa la profundidad a partir de una camara RGB y un sensor de profundidad disperso (por ejemplo, LiDAR de baja densidad o ToF), lo que permite obtener mapas densos para planificacion de trayectorias y evitacion de obstaculos en tiempo real.
- Reconstruccion 3D y fotogrametria: a partir de imagenes RGB y medidas de profundidad parciales se generan nubes de puntos densas para modelado de escenas, escaneo de interiores o gemelos digitales, reduciendo la necesidad de sensores de profundidad dedicados.
- Realidad aumentada y mixta: la profundidad completada permite ocluir objetos virtuales respecto a la escena real y anclar geometria virtual sobre superficies fisicas en dispositivos con camaras RGB y sensores de profundidad limitados.
- Automocion y ADAS: fusion de camara y profundidad dispersa para estimar distancias a peatones, vehiculos y obstaculos, sirviendo como modulo de percepcion complementario en sistemas de asistencia a la conduccion.
- Drones y percepcion aerea: generacion de mapas de elevacion o distancia al suelo a partir de video RGB y datos parciales de altimetro o LiDAR, util para aterrizaje seguro y mapeo de terreno.
- Inspeccion industrial y metrologia visual: medicion de distancias y volúmenes en lineas de produccion o estructuras donde solo se dispone de un *prompt* de profundidad escaso, con la ventaja de un checkpoint de 899,72 MB desplegable en GPUs de consumo.
- Investigacion en vision por computador: como punto de partida o *baseline* de depth completion en FP16, con la posibilidad de volver al checkpoint original si se requiere precision completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada por el autor es de equivalencia numerica: en una RTX 5060 Ti, el checkpoint original cargado en CUDA FP16 y esta copia produjeron tensores de runner y salidas *golden* identicos en cada modo.

| Modo | Tensores | Llamadas golden |
|---|---:|---:|
| portable | 425 | 1 |
| kernels | 629 | 1 |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 899,72 MB en disco en precision mixta FP16/FP32; en GPU se puede estimar un consumo de aproximadamente 1-2 GB de VRAM para pesos, mas el coste de activaciones de un ViT-L/14 (dependiente de la resolucion de entrada, no documentada).
- GPU recomendadas: el autor valido en una RTX 5060 Ti (16 GB); por tamano de checkpoint, cualquier GPU consumer con 4 GB o mas de VRAM deberia poder cargarlo, aunque el margen para activaciones a resoluciones altas no esta documentado.
- Cabe en GPU consumer: si, previsiblemente en tarjetas tipo RTX 3060, RTX 4060, RTX 4090 o RTX 5060 Ti; no se aportan mediciones de VRAM pico.
- Opciones de despliegue: inferencia CUDA FP16 mediante la libreria `fastforks`; el checkpoint original en PyTorch (`model.pt`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje y no aplican a este modelo de vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de depth completion (parametros, contexto, rendimiento o licencia) para construir una comparativa rigurosa. La unica comparacion documentada es frente al propio modelo base:

| Modelo | Tamano del checkpoint | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|
| fastforks/lingbot-depth-fp16 | 899,72 MB | FP16/FP32 mixta | Apache-2.0 | Hugging Face (fastforks) |
| robbyant/lingbot-depth-pretrain-vitl-14-v0.5 | 1284,84 MB | precision completa | Apache-2.0 | Hugging Face (robbyant) |

## Limitaciones y advertencias

- Es una conversion de precision, no un modelo nuevo: cualquier limitacion del checkpoint base (sesgos del dataset de entrenamiento, dominios no cubiertos, resoluciones de entrada soportadas) se hereda intacta.
- La model card no documenta sesgos conocidos ni evaluaciones de robustez; no hay informacion sobre comportamiento en escenas nocturnas, con oclusiones severas o con *prompts* de profundidad muy dispersos.
- Riesgo de alucinacion geometrica: como todo modelo de depth completion, puede generar profundidades plausibles pero incorrectas en regiones sin *prompt* de profundidad; no se aportan metricas de error (RMSE, MAE, delta) que permitan cuantificarlo.
- La precision mixta puede introducir diferencias numericas en escenarios no cubiertos por la validacion del autor (solo se comprobaron 425 y 629 tensores y una llamada *golden* por modo); para aplicaciones metrologicas se recomienda usar el checkpoint original.
- No se documentan limitaciones de contexto ni de idioma porque el modelo no procesa texto.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y conservacion del aviso de licencia; debe mantenerse el fichero NOTICE de la conversion.
- Caveat de produccion: el modelo se distribuye bajo la libreria `fastforks`, poco extendida; la integracion en pipelines existentes puede requerir adaptar el cargador o convertir de vuelta a PyTorch. El autor indica que el fichero de inferencia contiene solo los tensores del modelo, sin codigo de inferencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/lingbot-depth-fp16
- Modelo base: https://huggingface.co/robbyant/lingbot-depth-pretrain-vitl-14-v0.5
- Checkpoint original: https://huggingface.co/robbyant/lingbot-depth-pretrain-vitl-14-v0.5/resolve/79204ed6b837f4fdd192cf563e59481fecfa0295/model.pt
- Herramientas de conversion FastForks: https://github.com/kleinicke/fastforks/tree/a852892bf8af68eee8b32943b753538e68df68fc/tools
- Config del modelo (SHA-256 del base): https://huggingface.co/fastforks/lingbot-depth-fp16/blob/main/config.json
