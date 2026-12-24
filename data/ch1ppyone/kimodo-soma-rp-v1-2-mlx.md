# Ch1ppyone/Kimodo-SOMA-RP-v1.2-MLX

## Resumen

Kimodo-SOMA-RP-v1.2-MLX es un port no oficial a MLX del checkpoint Kimodo-SOMA-RP-v1.2 original de NVIDIA, un modelo de generacion de movimiento humano 3D condicionado por texto en ingles. Lo publica el desarrollador independiente Ch1ppyone y esta pensado para ejecutarse de forma nativa en Macs con Apple Silicon (Metal), usando la libreria MLX de Apple. A diferencia de los modelos de lenguaje al uso, aqui la salida no es texto, sino secuencias de 77 articulaciones (joints) a 30 Hz, con 369 caracteristicas por fotograma que representan una trayectoria raiz suavizada y un desplazamiento de cadera separado.

El modelo base pertenece a NVIDIA y se distribuye bajo la NVIDIA Open Model License. El port se integra en el proyecto Kimodo MLX 0.2.1, que anade inferencia nativa de Qwen3, streaming, cuantizacion y exportacion de movimiento a BVH, NPZ y JSON, ademas de generacion desde Blender. El checkpoint SOMA RP v1.2 es el predeterminado en la API de Python del proyecto.

Su relevancia actual radica en que permite generar animacion de personajes a partir de descripciones textuales sin necesidad de GPU NVIDIA ni de la nube, todo dentro de un Mac con Apple Silicon. No hay parametros de LLM disponibles, ni resultados de benchmarks publicados en la informacion consultada; los datos de rendimiento son numeros de referencia tacticos (joints, Hz, footprint de memoria) y pruebas de concordancia numerica con la implementacion original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de generacion de movimiento, no LLM; la model card no detalla arquitectura interna) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (se evalua en ventanas de 3 a 5 segundos de movimiento, 30 Hz) |
| Tipos de cuantizacion | Cuantizacion experimental de movimiento (motion-bits) y de adaptador (adapter-bits); se probo configuracion de 8 bits para ambos en el caso Qwen |
| Idiomas soportados | Ingles (en) |
| Licencia | NVIDIA Open Model License (license: other) |
| Formato de pesos | No disponible (repositorio en MLX; exportacion de salida de movimiento a BVH, NPZ y JSON) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo base de NVIDIA ni sobre su dataset o proceso de entrenamiento. La informacion disponible se limita a la representacion de salida: SOMA RP genera movimiento con una trayectoria raiz suavizada y un desplazamiento de cadera independiente, codificados como 369 caracteristicas por fotograma y 77 articulaciones a 30 Hz. El repositorio exporta estas 77 articulaciones en formatos BVH, NPZ y JSON. El modelo base es nvidia/Kimodo-SOMA-RP-v1.2, finetuneado por Ch1ppyone para MLX.

El port anade sobre el checkpoint original: inferencia nativa de Qwen3 en Metal (con un LoRA y proyector entrenados por el usuario Ubaada para Qwen3-Embedding-0.6B), modo streaming del text encoder, cuantizacion del adaptador y del movimiento, y un flujo offline que no requiere descargar Llama. Llama BF16 sigue siendo el valor por defecto del proyecto. La comparacion de concordancia numerica muestra que 13/50 clips cumplen el objetivo de 1 mm con texto BF16 y 50/50 con texto en FP32 en ambos runtimes.

## Capacidades

- Generacion de movimiento humano 3D a partir de prompts en ingles (caminar, correr, saltar, bailar, saludar, etc.).
- Salida de 77 articulaciones a 30 Hz exportable a BVH, NPZ y JSON.
- Generacion en streaming mediante text encoder Qwen3 (opcional) y modo offline sin Llama.
- Integracion con Blender mediante extension propia.
- Cuantizacion experimental del adaptador de texto y del movimiento para reducir huella de memoria.
- No soporta tool calling, agentes, razonamiento multi-paso ni vision como capacidades declaradas (no es un LLM).
- Capacidades multilingues no disponibles: solo ingles.

## Casos de uso

- Previsualizacion de animacion en Blender: generar secuencias de movimiento desde prompts en ingles y exportar el resultado en BVH para aplicarlo a un rig dentro de Blender, evitando captura de movimiento.
- Prototipado rapido de personajes en Mac: equipos de animacion o indie con Apple Silicon pueden iterar sobre animaciones sin depender de GPU NVIDIA ni servicios en la nube.
- Produccion de contenido con personajes sinteticos: generar caminatas, carreras, saltos y danzas para cortos o demos, ajustando duracion (3-5 s) y semilla para control de reproductibilidad.
- Filtrado y curacion de datasets de movimiento: generar clips etiquetados a partir de prompts cortos para enriquecer datasets de entrenamiento en espanol o revision de datos.
- Investigacion en generacion de movimiento condicionada por texto: usar el port como implementacion de referencia en Apple Silicon para experimentos reproducibles (con hashes de movimiento y scripts de verificacion).
- Integracion en pipelines offline: ejecutar `kimodo-mlx demo --text-encoder qwen --stream-encoder --adapter-bits 8 --motion-bits 8` sin descargas de red, con un footprint pico medido de 0,950-0,957 GB en M4 Max (90 fotogramas, 30 pasos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, FID, metricas de generacion de movimiento, etc.) en la informacion disponible. Los datos proporcionados son mediciones de ingenieria del port:

| Metrica | Valor |
|---|---|
| Concordancia numerica (objetivo 1 mm, texto BF16) | 13/50 clips |
| Concordancia numerica (objetivo 1 mm, texto FP32) | 50/50 clips |
| Pico de memoria macOS (config. Qwen, bits 8, 90 frames, 30 pasos, M4 Max) | 0,950-0,957 GB en tres procesos independientes |
| Frecuencia de salida de movimiento | 30 Hz |
| Articulaciones | 77 joints |

## Requisitos de hardware

- Plataforma objetivo: Mac con Apple Silicon y Metal (se verifico en M4 Max). Requiere Python 3.12 o 3.13.
- Footprint de memoria bajo con cuantizacion de 8 bits: ~0,95 GB de pico en macOS (medido en M4 Max, 90 frames, 30 pasos).
- Modo por defecto con Llama BF16: la descarga inicial es de unos 17 GB (checkpoint + text encoder).
- GPU NVIDIA, A100, H100, RTX 4090: no soportadas por este port MLX (orientado a Metal); no hay datos de latencia ni throughput publicados.
- Opciones de despliegue: paquete PyPI `kimodo-mlx==0.2.1`, wheel de GitHub, y extension de Blender `kimodo_bvh-0.2.0`.
- Latencia y throughput: no disponibles (no publicados en la informacion disponible).

## Comparativa con modelos similares

| Modelo | Plataforma | Representacion | Licencia | Contexto/duracion | Disponibilidad |
|---|---|---|---|---|---|
| Kimodo-SOMA-RP-v1.2-MLX (este) | Apple Silicon / MLX | 77 joints @ 30 Hz, 369 features/frame | NVIDIA Open Model License | 3-5 s por generacion | Hugging Face + PyPI + GitHub |
| Kimodo-SOMA-RP-v1.2 (NVIDIA, base) | No especificado | SOMA (misma representacion) | NVIDIA Open Model License | No disponible | Hugging Face |
| Kimodo-SOMA-RP-ArdyRep-v1.2-MLX | Apple Silicon / MLX | Variante ArdyRep | NVIDIA Open Model License (segun el original) | No disponible | Hugging Face |

No se dispone de comparativa con otros modelos de generacion de movimiento (no disponibles en la informacion consultada).

## Limitaciones y advertencias

- Es un port independiente y no oficial; el autor no es NVIDIA ni Apple. No hay garantia de paridad exacta con la implementacion original (13/50 clips a 1 mm con BF16, 50/50 con FP32).
- La cuantizacion del movimiento es experimental; la model card advierte de esto explicitamente.
- Solo soporta ingles; no se declaran capacidades multilingues.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de repo de 0,0 GB; no hay evidencia de uso en produccion.
- La licencia es NVIDIA Open Model License (categorizada como "other"): es necesario revisar los terminos de NVIDIA y de Meta antes de un uso comercial.
- No se ha publicado pipeline, arquitectura ni numero de parametros; no es posible estimar coste de inferencia mas alla de las mediciones aportadas por el autor.
- Los cinco ejemplos de demostracion no usan edicion de poses, keyframes ni correccion de contacto; el obstaculo del ejemplo "jump" existe solo en el prompt.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ch1ppyone/Kimodo-SOMA-RP-v1.2-MLX
- Checkpoint base en Hugging Face: https://huggingface.co/nvidia/Kimodo-SOMA-RP-v1.2
- Licencia del base: https://huggingface.co/nvidia/Kimodo-SOMA-RP-v1.2/blob/0e3c89024d896064b6851201373f7834784a386b/LICENSE
- Repositorio GitHub (Kimodo MLX): https://github.com/ch1ppyone/kimodo-mlx
- Release v0.2.1: https://github.com/ch1ppyone/kimodo-mlx/releases/tag/v0.2.1
- Paquete PyPI: https://pypi.org/project/kimodo-mlx/
- Extension Blender (zip): https://github.com/ch1ppyone/kimodo-mlx/releases/download/v0.2.1/kimodo_bvh-0.2.0.zip
- Wheel de GitHub: https://github.com/ch1ppyone/kimodo-mlx/releases/download/v0.2.1/kimodo_mlx-0.2.1-py3-none-any.whl
- Comparacion 3D offline: https://github.com/ch1ppyone/kimodo-mlx/releases/download/v0.2.1/Kimodo-MLX-0.2.1-Compare.zip
- Documentacion Blender: https://github.com/ch1ppyone/kimodo-mlx/blob/v0.2.1/docs/BLENDER.md
- Atribuciones: https://github.com/ch1ppyone/kimodo-mlx/blob/v0.2.1/ATTRIBUTION.md
- Informe Qwen: https://github.com/ch1ppyone/kimodo-mlx/blob/v0.2.1/reports/QWEN.md
- Variante ArdyRep: https://huggingface.co/Ch1ppyone/Kimodo-SOMA-RP-ArdyRep-v1.2-MLX
- Adaptador Qwen3 de Ubaada: https://huggingface.co/ubaada/kimodo-qwen3-0.6b-adapter
- Qwen3-Embedding-0.6B: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Repositorio adaptador Qwen: https://github.com/ubaada/kimodo-qwen-adapter
