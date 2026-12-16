# JustAnotherUser1/TRELLIS.2-ROCm-INT4

## Resumen

TRELLIS.2-ROCm-INT4 es una version cuantizada del modelo de generacion de malla 3D a partir de una imagen microsoft/TRELLIS.2-4B, publicada por el usuario JustAnotherUser1. El objetivo es reducir de forma drastica el peso en memoria y el uso de VRAM para poder ejecutar el pipeline en GPUs AMD Radeon mediante ROCm, con pruebas realizadas en una RX 7900 XTX. La cuantizacion combina DiTs de flujo (flow DiTs) en INT4 calibrados bloque a bloque con decodificadores latentes y un codificador de imagen DINOv3 ViT-L en INT8.

La relevancia de esta variante es practica: el pipeline original en bf16/fp16 carga 11,0 GB de pesos y alcanza un pico de 2,72 GiB de VRAM, mientras que esta version carga 3,4 GB de pesos y mantiene un pico de alrededor de 2,0 GiB en los ejemplos probados (T y bear), con 1,13 GiB en gear. La geometria se mantiene al nivel del modelo original, aunque el muestreo cambia ligeramente y aparecen pequenos desplazamientos de color. El repositorio pesa 6,0 GB y la licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching DiTs (sparse structure, shape SLAT y texture SLAT) con decodificadores latentes y codificador de imagen DINOv3 ViT-L |
| Parametros totales | No disponible (modelo base de 4B; pesos cuantizados de 3,4 GB cargados en el pipeline 512) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (DiTs, group size 64, RoundBit/AutoRound-style, calibracion bloque a bloque); INT8 weight-only (decodificadores y encoder de imagen, group size 128) |
| Idiomas soportados | No disponible (pipeline image-to-3d; no es un modelo de lenguaje) |
| Licencia | MIT (pesos derivados de microsoft/TRELLIS.2-4B); el codigo runtime RoundBit tiene licencia propia en el repositorio GitHub |
| Formato de pesos | Ficheros `.pt` empaquetados de PyTorch (codigos INT + escalas de grupo fp16), no `.safetensors`; `bridges.pt` y `image_cond_model.int8.pt` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del pipeline TRELLIS.2 de Microsoft: un modelo de flujo para la estructura dispersa (sparse structure flow model), dos DiTs de flujo SLAT para forma y textura (en resoluciones 512 y 1024) y decodificadores latentes que convierten las representaciones SLAT en mallas 3D. Sobre esta base, la variante ROCm-INT4 sustituye unicamente las capas lineales y convolucionales cuantizables: los DiTs de forma y textura se cuantizan a INT4 con RoundBit (redondeo aprendido y escalas de grupo, group size 64) mediante calibracion bloque a bloque; los decodificadores y el codificador de imagen DINOv3 ViT-L se cuantizan a INT8 weight-only con group size 128.

Como innovacion destacable, el bloque 29 (ultimo) de los dos DiTs de 512 se reemplaza por un puente lineal en forma cerrada (`bridges.pt`, 19 MB), y el codificador de imagen DINOv3 pasa de 1213 MB en fp32 a 309 MB en INT8. El codigo de runtime incluye kernels Triton para INT4 y un script `generate.sh` que descarga los ficheros. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de mallas 3D a partir de una imagen (image-to-3d) con pipeline 512 y pipeline 1024_cascade.
- Generacion de forma y textura (shape SLAT y texture SLAT) con decodificadores latentes.
- Condicionamiento por imagen mediante encoder DINOv3 ViT-L cuantizado a INT8.
- Ejecucion en GPUs AMD con ROCm (probado en RX 7900 XTX).
- Inferencia con pesos cuantizados INT4/INT8 y kernels Triton para las operaciones INT4.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues, al tratarse de un modelo de vision a 3D.

## Casos de uso

- Prototipado rapido de activos 3D en estaciones de trabajo AMD: el pipeline 512 con 3,4 GB de pesos y un pico de unos 2 GiB de VRAM permite generar mallas `.glb` en una RX 7900 XTX sin necesidad de GPUs NVIDIA, usando `./generate.sh --image photo.png`.
- Generacion de mallas para videojuegos y escenas interactivas: a partir de una foto de un objeto se obtiene una malla con textura; la geometria se mantiene al nivel del modelo original, lo que sirve para bocetos de assets que luego se retocan en Blender.
- Catalogos de comercio electronico en 3D: convertir fotos de producto en modelos 3D ligeros para visores web, aprovechando el bajo consumo de VRAM para procesar lotes en una sola GPU.
- Flujos de impresion 3D: generar geometria a partir de una referencia fotografica para previsualizar piezas antes de imprimir, con la advertencia de que la textura puede variar respecto al original.
- Investigacion en cuantizacion de modelos generativos: el repositorio incluye logs de calibracion `*.blocks.jsonl` con error por bloque, utiles para estudiar el impacto de INT4 en DiTs de flujo.
- Integracion en pipelines de automatizacion de contenido: el script `generate.sh` y los ficheros `.pt` permiten encadenar la generacion de mallas en un flujo batch sobre ROCm, siempre que se disponga de acceso al repositorio base `microsoft/TRELLIS.2-4B`.
- Evaluacion comparativa de calidad geometria/textura: los ejemplos T, bear y gear permiten comparar el pipeline cuantizado frente al stock en terminos de geometria y color.

## Benchmarks y rendimiento

| Configuracion (pipeline 512, seed 42) | Pesos cargados | Pico de VRAM |
|---|---|---|
| Stock (bf16 DiTs, fp16 decoders) | 11,0 GB | 2,72 GiB |
| INT4 DiTs + INT8 decoders (hasta 2026-11-26) | 4,4 GB | 2,02 GiB |
| Actual: + bridges + INT8 image encoder | 3,4 GB | 2,03 GiB (T), 1,96 GiB (bear), 1,13 GiB (gear) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; los unicos datos son las metricas de carga de pesos y VRAM anteriores, junto con la observacion cualitativa de que la geometria se mantiene al nivel del stock y los decodificadores INT8 son practicamente sin perdida.

## Requisitos de hardware

- VRAM estimada: alrededor de 2,0 GiB de pico en el pipeline 512 con los ficheros actuales (ejemplos T y bear), 1,13 GiB en gear; 3,4 GB de pesos cargados.
- GPU recomendadas: AMD RX 7900 XTX (probada por el autor) con ROCm; no se documentan pruebas en otras GPU AMD ni en NVIDIA.
- Cabe en GPU consumer: si, al menos en la RX 7900 XTX; no hay datos de otras consumer.
- Opciones de despliegue: runtime propio del repositorio GitHub con kernels Triton INT4 y scripts `setup.sh` y `generate.sh`; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requisito adicional: acceso al repositorio `microsoft/TRELLIS.2-4B` para normas, embeddings y decodificador de estructura dispersa; del encoder DINOv3 (gated) solo se lee `config.json`.

## Comparativa con modelos similares

| Modelo | Parametros / pesos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TRELLIS.2-ROCm-INT4 (esta ficha) | 3,4 GB cargados (INT4/INT8); base 4B | No disponible | ~2,0 GiB pico VRAM en pipeline 512 | MIT (pesos); runtime con licencia propia | Hugging Face + GitHub |
| microsoft/TRELLIS.2-4B (stock) | 11,0 GB cargados (bf16/fp16); 4B | No disponible | 2,72 GiB pico VRAM en pipeline 512 | MIT | Hugging Face (modelo base) |
| Otras variantes cuantizadas de TRELLIS.2 | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La cuantizacion INT4 de los DiTs altera ligeramente el muestreo: una misma semilla produce un objeto algo distinto que con los modelos stock.
- Perdida conocida: en el ejemplo `T.png`, el cilindro de cristal sale como metal oscuro.
- Los puentes y el encoder de imagen INT8 conservan la geometria de la version INT4 + INT8 en los ejemplos T, bear y gear, pero los colores cambian ligeramente.
- El pipeline `1024_cascade` con los ficheros actuales no ha sido comprobado.
- Los ficheros son `.pt` empaquetados, no `.safetensors`; no son directamente compatibles con cargadores estandar de safetensors.
- Requiere acceso al repositorio base `microsoft/TRELLIS.2-4B` y a la configuracion del encoder DINOv3 gated.
- Los dos ficheros DiT de 512 requieren `bridges.pt` y el codigo GitHub desde el commit `1b96b2d` (2026-11-26) o posterior; versiones anteriores cargan el bloque 29 bf16 original y el encoder fp32.
- El codigo runtime RoundBit del repositorio GitHub tiene su propia licencia, distinta de la MIT de los pesos.
- No hay datos de sesgos, alucinacion, idiomas ni benchmarks estandar en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que el soporte comunitario es inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/JustAnotherUser1/TRELLIS.2-ROCm-INT4
- Modelo base: https://huggingface.co/microsoft/TRELLIS.2-4B
- Codigo: https://github.com/WifiLast/TRELLIS.2-ROCm-INT4
