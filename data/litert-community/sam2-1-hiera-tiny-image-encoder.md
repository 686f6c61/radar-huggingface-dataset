# litert-community/SAM2.1-Hiera-Tiny-Image-Encoder

## Resumen

SAM2.1-Hiera-Tiny-Image-Encoder es la conversion a LiteRT/TFLite del codificador de imagen del modelo Segment Anything 2.1 Hiera-Tiny de Meta, preparada por la comunidad litert-community para ejecucion integra en GPU movil mediante la API `CompiledModel` de LiteRT (delegado ML Drift / `LITERT_CL`). El modelo transforma una imagen RGB de 1024x1024 en una piramide de tres mapas de caracteristicas FPN que alimentan al prompt-encoder y al mask-decoder de SAM 2.1 para segmentacion guiada por clic o caja.

El backbone es Hiera-Tiny, un ViT jerarquico con atencion por ventanas y global, seguido de un cuello FPN. La conversion es fiel a los pesos originales (sin reentrenamiento) y reescribe el grafo para eliminar operaciones incompatibles con el delegado GPU (tensores de mas de 4 dimensiones, `BROADCAST_TO` en atencion ventaneada, interpolacion de constantes). El resultado es un grafo completamente residente en GPU, con 862 de 862 nodos reemplazados por el delegado.

Su relevancia actual radica en que permite segmentacion interactiva de alta calidad totalmente en dispositivo (movil y navegador via LiteRT.js/WebGPU), con un unico archivo FP16 de 80 MB y latencias de 178-208 ms por imagen en un Galaxy S26, sin dependencia de servidor ni de framework de Python en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hiera-Tiny (ViT jerarquico con atencion por ventanas y global) + cuello FPN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 1024x1024) |
| Tipos de cuantizacion | FP16 (ficheros `_fp16` y `_v2_fp16`) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite / LiteRT (`.tflite`) |
| Entrada | `[1, 3, 1024, 1024]` float32 NCHW, normalizada con media/desviacion ImageNet |
| Salidas | 3 mapas FPN: `[1,256,256,256]`, `[1,256,128,128]`, `[1,256,64,64]` |
| Tamano del repo | 0.2 GB |
| Tamano del modelo FP16 | 80 MB |
| Modelo base | `facebook/sam2.1-hiera-tiny` |
| Libreria | litert |

## Arquitectura y entrenamiento

El modelo reproduce el codificador de imagen de SAM 2.1 con backbone Hiera-Tiny. Hiera es un transformer de vision jerarquico que combina atencion por ventanas en las etapas tempranas con atencion global en las profundas, y un cuello FPN que produce tres niveles de caracteristicas a resoluciones 256x256, 128x128 y 64x64 con 256 canales cada uno. La entrada es siempre una imagen RGB de 1024x1024 normalizada con la media y desviacion de ImageNet en formato NCHW.

La conversion a LiteRT, realizada con `litert-torch`, no reentrena pesos: reescribe el grafo para que sea apto para el delegado GPU. Los cambios documentados incluyen la reexpresion de `window_partition` y `window_unpartition` como operaciones de como maximo 4 dimensiones, la descomposicion del reshape QKV fusionado en q/k/v separados y atencion como SDPA en 3 dimensiones (`[B*heads, N, d]`), la precomputacion del positional embedding ventaneado como buffer constante, la eliminacion de las codificaciones posicionales senoidales del FPN (calculadas en el host) y un LayerNorm seguro frente a desbordamiento (escala antes del cuadrado) como margen para FP16. El resultado reportado es cero operaciones prohibidas y cero tensores de mas de 4 dimensiones.

Los datos de entrenamiento originales de SAM 2 son SA-1B (imagenes con licencia) y SA-V (videos con licencia), con anotacion de mascaras asistida por el propio modelo. Esta conversion no introduce entrenamiento adicional alguno.

## Capacidades

- Extraccion de caracteristicas de imagen multiescala: produce tres mapas FPN (256x256, 128x128 y 64x64) listos para el decoder de SAM 2.1.
- Soporte de segmentacion guiada por prompt (clic o caja) en combinacion con el prompt-encoder y el mask-decoder de SAM 2.1 Hiera-Tiny.
- Ejecucion integra en GPU movil via `CompiledModel` (LiteRT 2.2.0, delegado `LITERT_CL`), sin operaciones de respaldo en CPU/XNNPACK.
- Ejecucion en navegador mediante LiteRT.js sobre WebGPU, con respaldo WASM.
- Ejecucion en escritorio con el interprete Python de `ai_edge_litert`.
- No incluye generacion de texto ni capacidades linguisticas: es exclusivamente un codificador visual.
- No soporta tool calling, agentes ni razonamiento multi-paso por si mismo; estas capacidades dependen de la aplicacion que lo orquesta.

## Casos de uso

- Segmentacion interactiva en aplicaciones moviles de edicion de fotos: el encoder se ejecuta una vez por imagen (178-208 ms en Galaxy S26) y cada clic posterior solo requiere el mask-decoder, lo que permite recortes y selecciones de objetos en tiempo real sin conexion.
- Herramientas de anotacion de datasets en el navegador: el flujo click-to-segment publicado en Hugging Face Spaces ejecuta el encoder en WebGPU y el decoder en cada clic, habilitando etiquetado de mascaras sin instalar software ni enviar imagenes a servidores.
- Asistencia a la conduccion o robotica embebida: la salida FPN de alta resolucion (256x256) permite segmentar objetos en el dispositivo sin latencia de red, integrable en pipelines de percepcion en Android.
- Recorte automatico en aplicaciones de comercio electronico: dado un fotografia de producto y una caja, el encoder y el decoder generan la mascara del objeto para fondos transparentes procesados localmente, preservando la privacidad de las imagenes.
- Verificacion de privacidad en el borde: al ejecutarse completamente en el dispositivo (GPU movil o navegador con WASM), encaja en escenarios regulados donde las imagenes no pueden salir del terminal.
- Prototipado e investigacion en escritorio: la variante Python con `ai_edge_litert` permite comparar las caracteristicas FPN frente a la referencia PyTorch y validar integraciones antes de portar a movil.
- Aplicaciones de accesibilidad: seleccion por toque de objetos en pantalla para usuarios con dificultades motoras, con inferencia local y baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Como datos de rendimiento operativo, la model card reporta:

| Medicion | Valor |
|---|---|
| Latencia Galaxy S26 GPU (`_fp16`) | 208.0 ms por imagen (N=50, mediana) |
| Latencia Galaxy S26 GPU (`_v2_fp16`) | 178.0 ms por imagen (N=50, mediana) |
| Nodos reemplazados por el delegado | 862 de 862 (`LITERT_CL`) |
| Fidelidad GPU vs referencia CPU, FPN-0 256x256 | coseno 0.99998 |
| Fidelidad GPU vs referencia CPU, FPN-1 128x128 | coseno 0.99994 |
| Fidelidad GPU vs referencia CPU, FPN-2 64x64 | coseno 0.99253 |

## Requisitos de hardware

- VRAM/RAM estimada: 80 MB para los pesos FP16; se suma la memoria de activaciones de la entrada 1024x1024 y de los tres mapas FPN de salida (aproximadamente 80 MB adicionales en float32).
- GPU moviles: validado en Pixel 8a y Galaxy S26 con el delegado GPU de LiteRT 2.2.0.
- GPU de escritorio y servidor: no se han publicado mediciones; al ser un TFLite FP16 es ejecutable en entornos compatibles con LiteRT.
- En consumer GPU: el modelo cabe sin problema por tamano (80 MB), aunque no hay resultados de rendimiento publicados en GPU de escritorio.
- Opciones de despliegue: LiteRT `CompiledModel` en Android (Kotlin), `ai_edge_litert` en Python para escritorio, LiteRT.js sobre WebGPU con respaldo WASM en navegador. No se mencionan vLLM, llama.cpp ni Ollama (no aplican a un encoder TFLite).
- Latencia: 178.0 ms y 208.0 ms por imagen en Galaxy S26 GPU segun la variante; throughput no publicado.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SAM2.1-Hiera-Tiny-Image-Encoder (este) | Encoder TFLite FP16 para GPU movil | 80 MB | Apache-2.0 | Hugging Face, LiteRT | Grafo GPU puro, 862/862 nodos en delegado |
| `facebook/sam2.1-hiera-tiny` | Encoder original PyTorch | no disponible | Apache-2.0 | Hugging Face | Modelo base de referencia, no optimizado para movil |
| `litert-community/SAM2.1-Hiera-Tiny-Mask-Decoder` | Decoder complementario LiteRT | no disponible | Apache-2.0 | Hugging Face | Se combina con este encoder para click-to-segment |
| SAM 2.1 Hiera-Small / Base+ (originales) | Encoders de mayor capacidad | no disponible | Apache-2.0 | Meta / Hugging Face | Mayor calidad de mascara a costa de mayor computo; sin conversion LiteRT publicada en la informacion disponible |

## Limitaciones y advertencias

- El nivel FPN-2 (64x64) presenta una deriva de fidelidad en GPU movil (coseno 0.99253) porque la atencion global profunda se calcula en FP16 real, mientras que la ruta CPU hace upcast a FP32. Los rasgos de alta resolucion, que determinan los bordes de mascara, son casi exactos.
- El preprocesado debe coincidir exactamente con el especificado: redimensionado bilineal a 1024x1024, division por 255 y normalizacion ImageNet en RGB y formato NCHW. Cualquier desviacion degrada la calidad de las mascaras.
- Es solo un encoder: no genera mascaras por si mismo. Requiere el prompt-encoder y el mask-decoder de SAM 2.1 Hiera-Tiny, y el decodificador companion de litert-community.
- No procesa texto ni idiomas; no es un modelo de proposito general.
- No se han publicado datos sobre sesgos ni sobre el rendimiento en escenarios fuera del dominio de SA-1B y SA-V.
- El modelo hereda las limitaciones de SAM 2.1 en objetos pequenos, escenas muy pobladas o dominios muy alejados de los datos de entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero el uso de SAM 2 original por parte de Meta esta sujeto a los terminos de sus datos (SA-1B y SA-V), por lo que conviene revisar las condiciones del modelo base.
- En produccion conviene fijar las versiones de LiteRT (validado con 2.2.0) y verificar la existencia del delegado GPU en el dispositivo objetivo, ya que no hay respaldo de operaciones en CPU por diseno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/SAM2.1-Hiera-Tiny-Image-Encoder
- Modelo base: https://huggingface.co/facebook/sam2.1-hiera-tiny
- Mask decoder complementario: https://huggingface.co/litert-community/SAM2.1-Hiera-Tiny-Mask-Decoder
- Demo click-to-segment: https://huggingface.co/spaces/litert-community/sam2-1-tiny-click-to-segment
- LiteRT.js: https://www.npmjs.com/package/@litertjs/core
- Articulo SAM 2 (arXiv): https://arxiv.org/abs/2408.00714
