# apple/FLiTo

## Resumen

FLiTo (Fast High-Fidelity 3D Generation via Image Supervision) es un modelo de generacion 3D a partir de una unica imagen desarrollado por Apple Machine Learning Research. Genera en un solo paso los tokens latentes del tokenizador de LiTo (Surface Light Field Tokenization, ICLR 2026), que posteriormente se decodifican en gaussianas 3D con apariencia dependiente de la vista y en mallas. El modelo se distribuye en formato MLX, pensado para ejecutarse en hardware Apple Silicon, aunque el codigo asociado tambien soporta Linux con GPU NVIDIA.

Su relevancia radica en la velocidad: tarda 0,2 s en una B200 y 3,2 s en un MacBook con M5 Max para pasar de una imagen de entrada a gaussianas 3D, frente a los 5,1 s (B200) o 188 s (M5 Max) del profesor LiTo de flow-matching con 25 pasos Heun y CFG 3.0. La distincion tecnica clave son las nuevas perdidas de destilacion que conservan la calidad del tokenizador LiTo en un regimen de uno a cuatro pasos. El repositorio ocupa 33,5 GB e incluye generadores, profesores y tokenizadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generador de tokens latentes destilado de LiTo (flow-matching / MeanFlow) con tokenizador de surface light field y decodificador a gaussianas 3D |
| Parametros totales | No disponible (pesos por checkpoint: 1-step 4,1 GB; 4-step DMD 3,6 GB; 4-step MF 4,1 GB; profesor FM 3,6 GB; profesor MeanFlow 7,0 GB; tokenizador LiTo 1,1 GB; cabeza O-Voxel 0,33 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo image-to-3D; entrada de imagen 518 x 518) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apple Machine Learning Research Model License (apple-amlr) |
| Formato de pesos | Checkpoints `.ckpt` para MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

FLiTo es un generador de un solo paso (y variantes de cuatro pasos) que produce los tokens latentes del tokenizador de LiTo. El tokenizador decodifica esos tokens en gaussianas 3D con apariencia dependiente de la vista y en mallas, y en el caso de la malla PBR se apoya en una cabeza O-Voxel (en desarrollo) y en un decodificador voxel afinado sobre ocupacion de malla. El generador usa como codificador de imagen DINOv2 de Meta (licencia Apache-2.0), descargado en tiempo de ejecucion via `torch.hub`.

El entrenamiento se basa en destilacion desde profesores LiTo: un profesor de flow-matching (`flito_teacher_fm.ckpt`, 25 pasos Heun, CFG 3.0) y un profesor MeanFlow (`flito_teacher_meanflow.ckpt`). Las recetas de cuatro pasos parten de inicializaciones DMD y MF, con una etapa 1 (`flito_4step_dmdinit_stage1.ckpt`) que alimenta la etapa 2. Los conjuntos de datos empleados son allenai/objaverse y allenai/objaverse-xl. La innovacion principal son las perdidas de destilacion que preservan la calidad del tokenizador LiTo en regimenes de uno a cuatro pasos, reduciendo el tiempo de inferencia de segundos a decimas de segundo en B200.

## Capacidades

- Generacion image-to-3D en un solo paso (y variantes de cuatro pasos) a partir de imagenes de 518 x 518.
- Salida en gaussianas 3D con apariencia dependiente de la vista.
- Decodificacion a mallas, incluida una malla PBR en estado de trabajo en progreso mediante la cabeza O-Voxel.
- Ejecucion nativa en Apple Silicon via MLX y en Linux con GPU NVIDIA mediante el codigo del repositorio.
- Inferencia de baja latencia: 0,2 s en B200 y 3,2 s en M5 Max (1-step), promediado sobre 50 objetos de Objaverse.
- No es un modelo de lenguaje: no soporta tool calling, agentes, razonamiento textual ni capacidades multilingues.

## Casos de uso

- Prototipado rapido de assets 3D: a partir de una sola imagen de producto o personaje, FLiTo genera gaussianas 3D en 0,2 s en B200, lo que permite iterar sobre variantes de diseno en tiempo real antes de decodificar a malla.
- Catalogos de comercio electronico: convertir fotos de producto en representaciones 3D navegables para visores web, aprovechando la apariencia dependiente de la vista de las gaussianas.
- Pipelines de contenido para videojuegos y AR: generar mallas preliminares a partir de concept art y refinar posteriormente en herramientas de modelado, reduciendo el tiempo de bloqueo inicial.
- Investigacion en generacion 3D: usar los checkpoints de profesor (`flito_teacher_fm.ckpt`, `flito_teacher_meanflow.ckpt`) y las recetas de destilacion como linea base reproducible sobre Objaverse y Objaverse-XL.
- Creacion de activos en dispositivos Apple: el soporte MLX permite ejecutar la generacion en un MacBook con M5 Max (3,2 s por objeto), habilitando flujos de trabajo locales sin GPU dedicada.
- Evaluacion de tecnicas de destilacion: comparar las variantes 1-step, 4-step DMD-init y 4-step MF-init frente al profesor de 25 pasos para medir el compromiso calidad/velocidad en tareas image-to-3D.
- Generacion de mallas PBR (experimental): con `--enable_pbr_mesh` y la cabeza O-Voxel, obtener mallas con materiales fisicamente basados para renderizado, aunque la funcionalidad esta marcada como trabajo en progreso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta tiempos de ejecucion medidos sobre 50 objetos de Objaverse (de imagen de entrada a gaussianas 3D, excluyendo eliminacion de fondo y guardado):

| Checkpoint | Tamano | Runtime (B200) | Runtime (M5 Max) |
|---|---|---|---|
| `flito_1step.ckpt` | 4,1 GB | 0,2 s | 3,2 s |
| `flito_4step_dmdinit.ckpt` | 3,6 GB | 0,3 s | 8,5 s |
| `flito_4step_mfinit.ckpt` | 4,1 GB | 0,4 s | 9 s |
| `flito_teacher_fm.ckpt` (25 pasos Heun, CFG 3.0) | 3,6 GB | 5,1 s | 188 s |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Los checkpoints van de 0,33 GB (cabeza O-Voxel) a 8,6 GB (etapa 1 de DMD-init); el generador 1-step pesa 4,1 GB, por lo que la inferencia deberia caber en GPUs consumer con 8-16 GB, aunque no se confirma en la documentacion.
- GPU recomendadas: NVIDIA B200 para latencia minima (0,2 s por objeto); Apple Silicon M5 Max para ejecucion local (3,2 s).
- Compatibilidad consumer: el modelo se distribuye en MLX y el flujo principal documentado es en Mac con Apple Silicon; el repositorio tambien soporta Linux con GPU NVIDIA.
- Opciones de despliegue: demo FastAPI (`demos/flito/fastapi_flito_demo.py`) ejecutada con `pixi`; descarga de checkpoints via `hf download`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo image-to-3D).
- Latencia y throughput: 0,2 s (B200) y 3,2 s (M5 Max) para el generador 1-step; 0,3-0,4 s (B200) y 8,5-9 s (M5 Max) para los de 4 pasos; 5,1 s (B200) y 188 s (M5 Max) para el profesor de 25 pasos.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos | Runtime (B200) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLiTo 1-step | Image-to-3D (gaussianas) | 1 | 0,2 s | apple-amlr | Hugging Face (apple/FLiTo) |
| FLiTo 4-step (DMD/MF) | Image-to-3D (gaussianas) | 4 | 0,3-0,4 s | apple-amlr | Hugging Face (apple/FLiTo) |
| LiTo (profesor flow-matching) | Image-to-3D (gaussianas) | 25 (Heun, CFG 3.0) | 5,1 s | apple-amlr | GitHub apple/ml-lito |

No se dispone de datos de otros modelos image-to-3D comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia apple-amlr: es necesario revisar el archivo LICENSE del repositorio para confirmar las condiciones de uso comercial antes de desplegar en produccion.
- Dependencias con licencias propias: DINOv2 (Apache-2.0) se descarga en tiempo de ejecucion; el eliminador de fondo por defecto de la demo, BRIA RMBG-2.0, tiene licencia solo para uso no comercial, lo que puede afectar a pipelines comerciales.
- La malla PBR y la cabeza O-Voxel estan marcadas como trabajo en progreso; no son aptas para produccion sin validacion adicional.
- Los tiempos reportados excluyen eliminacion de fondo y guardado del resultado, por lo que la latencia real de extremo a extremo sera mayor.
- Riesgo de artefactos o geometrias inconsistentes en objetos fuera de la distribucion de Objaverse y Objaverse-XL, aunque no se documentan tasas de fallo.
- Entrada limitada a imagenes de 518 x 518; no se documenta soporte para otras resoluciones.
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento simbolico ni multilingues.
- Los enlaces al paper (arXiv) y a la citacion BibTeX aparecen como TODO en la model card, por lo que la referencia academica aun no esta publicada.

## Enlaces

- Hugging Face: https://huggingface.co/apple/FLiTo
- Project page: https://apple-aiml-research.github.io/ml-flito/
- Codigo: https://github.com/apple-aiml-research/ml-flito
- LiTo (tokenizador base): https://github.com/apple/ml-lito
- Paper: https://arxiv.org/abs/XXXX.XXXXX (pendiente de publicacion; TODO en la model card)
- Acknowledgements: https://github.com/apple-aiml-research/ml-flito/blob/main/ACKNOWLEDGEMENTS
