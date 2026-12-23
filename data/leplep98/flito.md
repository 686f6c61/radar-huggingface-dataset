# Leplep98/FLiTo

## Resumen

FLiTo (Fast High-Fidelity 3D Generation via Image Supervision) es un modelo de generacion 3D a partir de una sola imagen desarrollado por Apple AIML Research, presentado en ICLR 2027. Convierte una imagen RGB de 518 x 518 pixeles en tokens latentes que un tokenizer decodifica a gaussianas 3D con apariencia dependiente de la vista y, opcionalmente, a mallas con SDF y PBR. Su propuesta principal es la generacion en un solo paso: 0,2 s en una GPU B200 y 3,2 s en un MacBook con M5 Max, frente a los 5,1 s (B200) del profesor flow-matching LiTo de 25 pasos.

El modelo se distribuye como un conjunto de checkpoints de investigacion (repo de 33,5 GB) bajo la libreria `ml-flito` y la licencia Apple Machine Learning Research Model. Es relevante porque demuestra que la destilacion de un modelo de difusion/flow-matching 3D a un generador de un paso puede mantener la fidelidad geometrica y de apariencia mediante perdidas disenadas especificamente para ello, reduciendo el coste de inferencia en mas de un orden de magnitud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generador one-step destilado de un profesor flow-matching (LiTo); tokenizer de tokens latentes que decodifica a gaussianas 3D y mallas (SDF/PBR) |
| Parametros totales | No disponible (se publican tamanos de checkpoint: 3,6-4,1 GB para generadores; 1,1 GB tokenizer; 7,0-8,6 GB checkpoints de entrenamiento) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (entrada de imagen 518 x 518; salida de tokens latentes 3D) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo imagen-a-3D) |
| Licencia | apple-amlr (Apple Machine Learning Research Model License) |
| Formato de pesos | Checkpoints `.ckpt` (PyTorch) |

## Arquitectura y entrenamiento

FLiTo es un generador de un solo paso destilado de un profesor flow-matching basado en LiTo (Surface Light Field Tokenization, ICLR 2026). El modelo produce los tokens latentes del tokenizer de LiTo, que posteriormente se decodifican a gaussianas 3D con apariencia dependiente de la vista y a mallas (incluyendo un head O-Voxel para mallas PBR, marcado como trabajo en progreso). La innovacion clave son nuevas perdidas que preservan la calidad del modelo profesor durante la destilacion, evitando la degradacion tipica de los metodos de destilacion a un paso.

El entrenamiento utiliza los datasets allenai/objaverse y allenai/objaverse-xl. Se publican varias recetas: un generador de 1 paso (`flito_1step.ckpt`), generadores de 4 pasos con inicializacion DMD (`flito_4step_dmdinit.ckpt`) y MF (`flito_4step_mfinit.ckpt`), un profesor flow-matching LiTo (`flito_teacher_fm.ckpt`, 25 pasos Heun, CFG 3.0) y un profesor MeanFlow (`flito_teacher_meanflow.ckpt`). El codificador de imagen de los generadores es DINOv2 (Apache-2.0), descargado en tiempo de ejecucion via `torch.hub` y no incluido en el repo. El tokenizer incluye un decodificador voxel afinado sobre ocupacion de malla (`lito_new_ft_voxel.ckpt`) y un head O-Voxel (`lito_ovoxel_head.ckpt`).

## Capacidades

- Generacion 3D a partir de una unica imagen RGB (518 x 518) en un solo paso.
- Salida como gaussianas 3D con apariencia dependiente de la vista.
- Salida como mallas, incluyendo mallas SDF y PBR (PBR en trabajo en progreso).
- Generacion rapida: 0,2 s en B200, 0,2 s en H100, 3,2 s en MacBook con M5 Max (generador de 1 paso, imagen a gaussianas, excluyendo eliminacion de fondo y guardado).
- Ejecucion en Apple Silicon via MLX y en Linux con GPU NVIDIA.
- Demo FastAPI incluida en el repositorio de codigo.
- No dispone de capacidades de texto, razonamiento, codigo, tool calling ni multilingues.

## Casos de uso

- Prototipado rapido de activos 3D: a partir de una foto de producto o un render, generar gaussianas 3D en menos de 4 s en un portatil Apple Silicon para iterar sobre disenos sin esperar minutos de inferencia.
- Generacion de activos para escenas de realidad aumentada o videojuegos: el modelo produce mallas SDF y PBR que pueden importarse en motores como Unity o Unreal para rellenar escenas con objetos cotidianos.
- Captura de objetos con un movil: usar una sola foto del usuario y generar un modelo 3D navegable en el dispositivo, aprovechando el soporte MLX en Apple Silicon.
- E-commerce y catalogos: convertir imagenes de catalogo en vistas 3D interactivas para fichas de producto, con el generador de 1 paso como opcion de baja latencia.
- Investigacion en generacion 3D: servir como linea base reproducible para comparar metodos de destilacion one-step frente al profesor flow-matching de 25 pasos incluido en el repo.
- Pipelines de aumento de datos: generar variaciones 3D de objetos de Objaverse para entrenar otros modelos de vision o de reconstruccion, usando los checkpoints de 4 pasos como alternativa de mayor fidelidad.
- Demostraciones interactivas: la demo FastAPI (`fastapi_flito_demo.py`) permite montar un servicio HTTP de imagen-a-3D con seleccion de checkpoint por URL o ruta local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta tiempos de ejecucion medidos sobre 50 objetos de Objaverse (imagen de entrada a gaussianas 3D, excluyendo eliminacion de fondo y guardado):

| Checkpoint | B200 | H100 | M5 Max |
|---|---|---|---|
| `flito_1step.ckpt` | 0,2 s | 0,2 s | 3,2 s |
| `flito_4step_dmdinit.ckpt` | 0,3 s | 0,4 s | 8,5 s |
| `flito_4step_mfinit.ckpt` | 0,4 s | 0,5 s | 9 s |
| `flito_teacher_fm.ckpt` (25 pasos, CFG 3.0) | 5,1 s | 6,5 s | 188 s |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los checkpoints de generacion ocupan entre 3,6 y 4,1 GB en disco, por lo que la inferencia en GPU requiere al menos esa cantidad mas el codificador DINOv2 y las activaciones.
- GPU recomendadas: B200 y H100 (tiempos reportados de 0,2 s); Apple Silicon M5 Max (3,2 s con el generador de 1 paso).
- Compatibilidad con GPU de consumo: no se reportan tiempos para RTX 4090 u otras GPU consumer; el modelo esta pensado para ejecutarse tambien en Mac via MLX.
- Opciones de despliegue: demo FastAPI incluida en el repo (`demos/flito/fastapi_flito_demo.py`), ejecutada con `pixi run`; soporte MLX para Apple Silicon y ejecucion en Linux con GPU NVIDIA. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo 3D).
- Latencia y throughput: 0,2 s (B200/H100) y 3,2 s (M5 Max) para el generador de 1 paso; 5,1-6,5 s para el profesor de 25 pasos.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos | Tiempo (B200) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLiTo (1 paso) | Imagen a 3D (gaussianas/mallas) | 1 | 0,2 s | apple-amlr | Hugging Face (apple/FLiTo) |
| LiTo flow-matching (profesor incluido) | Imagen a 3D | 25 (Heun, CFG 3.0) | 5,1 s | apple-amlr | Incluido en el mismo repo |
| FLiTo (4 pasos, DMD init) | Imagen a 3D | 4 | 0,3 s | apple-amlr | Incluido en el mismo repo |
| FLiTo (4 pasos, MF init) | Imagen a 3D | 4 | 0,4 s | apple-amlr | Incluido en el mismo repo |

No se dispone de datos de benchmarks ni de comparativas con otros modelos externos de imagen-a-3D en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia apple-amlr: es necesario revisar el texto de la licencia antes de cualquier uso comercial; no es una licencia permisiva tipo Apache o MIT.
- La demo depende de BRIA RMBG-2.0 como eliminador de fondo por defecto, con licencia solo para uso no comercial; hay que sustituirlo en produccion.
- El head O-Voxel para mallas PBR esta marcado como trabajo en progreso y puede no estar completo.
- Los checkpoints no incluyen DINOv2 ni las perdidas LPIPS del tokenizer; el codigo los descarga en tiempo de ejecucion, lo que introduce dependencias externas con sus propias licencias.
- No se han publicado benchmarks de calidad geometrica o de apariencia (PSNR, Chamfer distance, etc.), por lo que no es posible evaluar fidelidad frente a alternativas con datos objetivos.
- La entrada esta fijada a imagenes de 518 x 518; no se documenta soporte para otras resoluciones ni para multiples vistas.
- Los tiempos reportados excluyen eliminacion de fondo y guardado del resultado, por lo que la latencia real de un pipeline completo sera mayor.
- Riesgo de artefactos en objetos con geometria compleja, oclusiones o texturas especulares no presentes en el conjunto de entrenamiento (Objaverse/Objaverse-XL), aunque no se documentan tasas de fallo.

## Enlaces

- Hugging Face: https://huggingface.co/Leplep98/FLiTo
- Paper: https://arxiv.org/abs/2612.29504
- Project page: https://apple-aiml-research.github.io/ml-flito/
- Codigo: https://github.com/apple-aiml-research/ml-flito
- LiTo (modelo base): https://github.com/apple/ml-lito
- Acknowledgements: https://github.com/apple-aiml-research/ml-flito/blob/main/ACKNOWLEDGEMENTS
- Datasets: https://huggingface.co/datasets/allenai/objaverse y https://huggingface.co/datasets/allenai/objaverse-xl
