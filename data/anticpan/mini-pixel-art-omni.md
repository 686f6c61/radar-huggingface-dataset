# AnticPan/mini-pixel-art-omni

## Resumen

mini-pixel-art-omni es un modelo multimodal unificado de tamano muy reducido (18,9 millones de parametros) desarrollado por AnticPan, orientado exclusivamente a sprites de pixel art de 16×16 pixeles. Resuelve dos tareas en una sola red en espacio de pixeles: generacion texto-a-imagen (T2I) y descripcion imagen-a-texto (I2T), sin VAE, sin backbone de vision preentrenado y sin encoder de texto preentrenado. Supone una demostracion de que es posible entrenar un modelo any-to-any funcional con un presupuesto de computo minimo y pesos de 75,7 MB en fp32.

La arquitectura es un Mixture-of-Transformers (MoT) de 8 capas con ancho 192, 4 cabezas, mlp_ratio 4 y QK RMSNorm por cabeza. Emplea parcheado 2×2 sin perdida que convierte una imagen RGBA de 16×16×4 en 64 tokens visuales de dimension 16. El backbone visual y la atencion cross-modal son 100% compartidos entre tareas, mientras que las rutas de texto estan desacopladas (encoder T2I y decoder causal I2T separados) para evitar interferencia de gradientes.

Es relevante ahora como referencia practica para quien investiga modelos multimodales pequenos, entrenamiento conjunto estabilizado y generacion en espacio de pixeles, y como utilidad concreta para pipelines de assets de videojuegos. El modelo esta publicado con licencia MIT, idioma ingles y pipeline any-to-any, con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT), transformer multimodal unificado en espacio de pixeles |
| Parametros totales | 18.929.493 (fp32, 75,7 MB en disco) |
| Parametros activos | 10.780.960 en inferencia T2I (57,0%); 12.651.029 en inferencia I2T (66,8%) |
| Longitud de contexto | no disponible (captioning limitado a 12 palabras; vocabulario de 10.949 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | en (vocabulario cerrado en ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors), mas config.json, vocab.json y palette.bin |

## Arquitectura y entrenamiento

El modelo es un MoT de 8 capas con width 192, 4 cabezas y mlp_ratio 4, con QK RMSNorm por cabeza. Opera directamente en pixeles: una imagen RGBA continua de 16×16×4 en el rango [-1, 1] se reestructura en 64 tokens visuales de dimension 16 mediante parcheado 2×2 sin perdida, sin VAE. En generacion, los pixeles con alpha < 0 se vuelven transparentes y los opacos se ajustan a la paleta de 4.096 colores del dataset. La condicion temporal y de tarea (t + task_id) se aplica mediante AdaLN estrictamente a la rama de imagen.

El backbone visual, las proyecciones y FFN del experto de imagen y la atencion cross-modal son completamente compartidos entre T2I e I2T. Las rutas de texto, en cambio, estan desacopladas: embeddings de palabra, embeddings posicionales, expertos de texto por bloque y cabeza de salida no atada son distintos para cada tarea, porque las ablaciones del autor muestran que compartir una unica ruta de texto entre condicionamiento bidireccional T2I y prediccion causal I2T provoca interferencia de gradientes severa. El entrenamiento conjunto usa flow matching con prediccion x y perdida de velocidad para T2I (max(t, 0.05), t log-normal, 10% de dropout de caption) y entropia cruzada causal para I2T (lambda_ce = 0.02), con 0,10 de dropout en la ruta de texto y normalizacion de gradientes privada por tarea. El dataset es Angais/pixel-art-atlas-1.4m. No se detalla el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion texto-a-imagen de sprites pixel art de 16×16 con canal alfa, en 16 pasos Euler y CFG 1,5 sobre RGB y alpha.
- Descripcion imagen-a-texto de sprites 16×16 mediante decodificacion autoregresiva greedy, hasta 12 palabras.
- Manejo de vistas: etiquetas front-view, three-quarter-view, top-down y side-view como prefijo opcional del caption.
- Paleta cerrada de 4.096 colores y salida RGBA uint8 lista para usar en motores 2D.
- Vocabulario cerrado en ingles de 10.949 tokens (10.944 palabras mas 5 especiales); palabras desconocidas se mapean a unk.
- Inferencia en CPU, CUDA o MPS con un runtime ligero (torch, numpy, safetensors, pillow, huggingface_hub).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, thinking mode, vision general, audio ni matematicas.

## Casos de uso

- Generacion de assets para videojuegos 2D: producir sprites de objetos (pociones, llaves, enemigos) a partir de descripciones cortas en ingles y exportarlos como PNG RGBA de 16×16 para tilesets o inventarios.
- Prototipado rapido de arte: generar hojas de sprites con multiples semillas por caption (por ejemplo, 8 semillas por prompt) para explorar variaciones antes de encargar arte final.
- Etiquetado automatico de datasets de pixel art: usar la ruta I2T para generar captions cortos de sprites existentes y construir metadatos de busqueda o clasificacion.
- Filtrado y deduplicacion semantica: describir sprites con I2T y agrupar por caption para detectar duplicados o catalogar bibliotecas de assets.
- Educacion e investigacion: servir como banco de pruebas reproducible de modelos multimodales unificados con presupuesto minimo (75,7 MB, CPU viable), ideal para estudiar interferencia de gradientes y decodificacion en espacio de pixeles.
- Herramientas de autor en editores: integrar el pipeline como plugin de generacion y captioning dentro de un editor de sprites, con latencia baja gracias al tamano del modelo.
- Generacion condicionada por vista: crear variantes front-view, side-view o top-down de un mismo objeto para spritesheets de animacion basica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card menciona una evaluacion sobre 4.096 sprites reservados, en fp32 estricto (TF32 de CUDA desactivado) y con un checkpoint fijo (step = 150...), pero los valores concretos no se incluyen en el extracto disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 (75,7 MB de pesos mas activaciones minimas para 64 tokens visuales); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con CUDA (RTX 3060, RTX 4090, A100, H100); el modelo no necesita aceleradores de gama alta.
- Cabe en GPU consumer y tambien en CPU; soporta MPS en Apple Silicon.
- Opciones de despliegue: runtime propio mini_pixel_art_omni (Python API y CLI); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles como cifras; el muestreo T2I usa 16 pasos Euler y el I2T decodifica hasta 12 palabras de forma greedy, lo que sugiere latencias de milisegundos a pocos segundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mini-pixel-art-omni | 18,9 M | no disponible | T2I + I2T de sprites 16×16 | MIT | Hugging Face |
| mini-pixel-art (predecesor) | no disponible | no disponible | Solo T2I de sprites 16×16 | no disponible | Hugging Face |
| Modelos de difusion generales (p. ej. Stable Diffusion) | cientos de millones a miles de millones | N/A | T2I general | variables | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la comparativa se limita a alcance y licencia.

## Limitaciones y advertencias

- Dominio muy restringido: solo sprites de 16×16 en pixel art; no genera imagenes de otra resolucion ni contenido fuera de ese estilo.
- Idioma limitado al ingles con vocabulario cerrado; captions fuera del estilo de frases nominales cortas producidas en entrenamiento rinden peor y las palabras desconocidas se sustituyen por unk.
- Riesgo de alucinacion en I2T: al ser un decoder generativo puede producir descripciones plausibles pero incorrectas de sprites ambiguos.
- Restriccion de sampling: t_stop debe mantenerse en 0,05 porque el modelo se entreno con max(t, 0.05); valores inferiores sesgan las predicciones.
- Sesgos: no documentados por el autor; al entrenarse sobre un unico dataset (pixel-art-atlas-1.4m) hereda sus sesgos de estilo, paleta y vocabulario.
- Licencia MIT permite uso comercial, pero no se ofrecen garantias ni soporte; el modelo tiene cero descargas y cero likes, por lo que su validacion externa es practicamente nula.
- No apto para tareas de lenguaje general, razonamiento, codigo ni agentes; su uso en produccion debe acotarse a generacion y captioning de sprites.

## Enlaces

- Hugging Face: https://huggingface.co/AnticPan/mini-pixel-art-omni
- Repositorio de codigo: https://github.com/AnticPan/mini-pixel-art-omni
- Modelo predecesor (solo T2I): https://huggingface.co/AnticPan/mini-pixel-art
- Dataset de entrenamiento: https://huggingface.co/datasets/Angais/pixel-art-atlas-1.4m
