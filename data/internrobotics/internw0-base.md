# InternRobotics/InternW0-Base

## Resumen

InternW0-Base es un modelo de mundo fisico y accion (world-action model) orientado a robotica de manipulacion, publicado por InternRobotics bajo licencia MIT. Acopla un experto de prediccion visual de gran capacidad (VideoDiT, derivado de Wan2.2-TI2V-5B) con un experto ejecutor mas pequeno y rapido (ActionDiT) mediante enrutado de K/V condicionado por observacion, de forma que el modelo "predice despacio y actua rapido": el VideoDiT genera contexto predictivo de horizonte amplio y el ActionDiT produce chunks de accion continuos.

La arquitectura combina transformers con flow matching continuo para video y accion, e integra encoders externos congelados: el VAE y el texto-encoder UMT5 de Wan2.2 y un ViT-B/16 de DINOv3 para la observacion (`384x320`, features de 768 dimensiones). El checkpoint contiene 7.352.528.643 elementos de parametro serializados en float32 (29,4 GB) y expone una interfaz canonica de 37 dimensiones para accion y propiocepcion, con horizonte de accion 64, chunk de 16 y plan de video de 96 ticks.

Es relevante ahora porque libera una inicializacion base a partir del paso 30.000 de pre-entrenamiento heterogeneo, pensada explicitamente para post-entrenamiento en el dominio objetivo RoboTwin (ALOHA). No es un modelo autocontenido ni un modelo Transformers estandar: requiere descargar aparte los pesos congelados de Wan2.2 y DINOv3 y el codigo del repositorio para cargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Asimetrica video-accion: VideoDiT (planner, 30 capas, hidden 3072) + ActionDiT (executor, 30 capas, hidden 1024), flow matching continuo |
| Parametros totales | 7.352.528.643 elementos de tensor (serializados en float32, 29,4 GB) |
| Parametros activos | No es MoE; no aplica (dos expertos acoplados, no enrutado disperso) |
| Longitud de contexto | No disponible (plan de video de 96 ticks de accion, horizonte de accion 64, chunk de 16, stride 8 entre video y accion) |
| Tipos de cuantizacion | No disponible (checkpoint nativo en float32; sin variantes GGUF/AWQ/GPTQ publicadas) |
| Idiomas soportados | Ingles (text encoder externo UMT5 de Wan2.2) |
| Licencia | MIT |
| Formato de pesos | PyTorch nativo (`InternW0-Base.pt`; alias LFS `pytorch_model.bin`), 1.977 tensores, sin estado de optimizador |

## Arquitectura y entrenamiento

InternW0 no es un transformer convencional de texto: es un modelo dual de prediccion visual y control continuo. El planner VideoDiT parte de Wan2.2-TI2V-5B (30 capas, hidden 3072) y produce contexto predictivo reutilizable de horizonte largo; el executor ActionDiT (30 capas, hidden 1024) genera chunks de accion de 16 pasos sobre un horizonte de 64. Ambos se comunican mediante OVCR (enrutado de claves/valores de chunk condicionado por la observacion), que adapta el contexto de video cacheado a los nuevos estados observados. La generacion de video y de accion usan flow matching continuo. La observacion entra por un DINOv3 ViT-B/16 congelado (`384x320`, 768 dimensiones), y el texto por el UMT5 congelado de Wan2.2; un banco de soft-prompts de 8 tokens por chunk y una interfaz canonica de 37 dimensiones (con 14 slots validos de ALOHA en RoboTwin) cierran la interfaz.

El checkpoint liberado deriva del paso 30.000 de pre-entrenamiento heterogeneo en formato fuente `rlh-fastwam-canonical-2`, convertido al dominio `robotwin_wam/aloha` con semilla 42. La conversion copia los pesos compartidos de VideoDiT, ActionDiT, OVCR y proyector; el banco de dominio de una fila de RoboTwin, el encoder/head de accion, el banco de soft-prompt y el encoder de propiocepcion por defecto se inicializan para la interfaz objetivo. No se ha realizado post-entrenamiento de tarea en este repositorio, y no figura informacion sobre RLHF/DPO, numero de tokens ni composicion del dataset.

## Capacidades

- Prediccion de video futuro a partir de observacion y contexto de tarea (world model visual).
- Generacion de chunks de accion continua para manipulacion robotica (16 acciones por chunk, horizonte 64).
- Acoplamiento asimetrico planner/executor con K/V routing condicionado por observacion.
- Uso de instrucciones en lenguaje natural via texto-encoder UMT5 congelado.
- Lectura de observacion visual mediante DINOv3 ViT-B/16 y de propiocepcion/accion en espacio canonico de 37 dimensiones.
- Interfaz preparada para post-entrenamiento en RoboTwin (ALOHA) y para evaluacion en politicas de manipulacion.
- No se documentan capacidades de tool calling, agentes multi-paso, matematicas, razonamiento simbólico ni audio.

## Casos de uso

- Post-entrenamiento en RoboTwin: cargar el checkpoint base y ajustar con datos RoboTwin preprocesados para obtener una politica de manipulacion especifica de tarea; es la aplicacion prevista por el propio autor.
- Investigacion en world-action models: usar el VideoDiT para estudiar prediccion de video a largo plazo y medir como el contexto visual mejora la generacion de acciones.
- Generacion de trayectorias de manipulacion ALOHA: explotar el interfaz de 37 dimensiones con 14 slots validos para emitir acciones de brazo y mano.
- Control con horizonte extendido: el plan de video de 96 ticks y el stride 8 permiten planificar acciones a mayor plazo que un chunk unico de 16 pasos.
- Evaluacion de estrategias de enrutado K/V: sustituir o analizar el modulo OVCR entre planner y executor como linea de investigacion.
- Transferencia entre tareas de robotica: reutilizar los pesos base y reinicializar solo el banco de dominio, el encoder de accion y los soft-prompts para un nuevo entorno.
- Prototipado de politicas en simulacion: integrar el modelo en el pipeline de InternW0 para pruebas en Rollout de manipulacion antes de despliegue real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Checkpoint nativo en float32: 29,4 GB en disco; la inferencia en float32 requiere aproximadamente 30 GB de VRAM solo para los pesos, sin contar activaciones, VAE, UMT5 y DINOv3.
- En bfloat16 o float16 el peso baja a unos 14,7 GB, pero no se publican variantes ni scripts de conversion; el modelo puede requerir precision float32 segun el codigo.
- Assets externos adicionales: Wan2.2-TI2V-5B (VideoDiT/VAE/UMT5) y DINOv3 ViT-B/16, que suman varios GB y deben descargarse aparte.
- GPUs recomendadas por rango: A100 80 GB o H100 80 GB para coexistir con VAE, UMT5 y DINOv3 en precision nativa; RTX 4090 24 GB solo es viable con ajustes de precision no documentados.
- No cabe en GPUs de consumo con el checkpoint nativo float32 sin cuantizacion o reduccion de precision no disponibles.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el unico camino descrito es el codigo de github.com/InternRobotics/InternW0 con PyTorch 2.7.1, torchvision 0.22.1 y CUDA 12.8.
- Latencia y throughput: no disponibles; la arquitectura describe el objetivo de "predecir despacio (video) y actuar rapido (accion)" pero sin cifras de FPS ni latencia de chunk.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InternW0-Base | 7,35 B (elementos de tensor) | No disponible (plan de 96 ticks) | Texto/video -> accion continua | MIT | Hugging Face, pytorch, repo GitHub |
| Wan2.2-TI2V-5B (base del planner) | 5 B aprox. (heredado) | No disponible | Generacion de video texto-imagen-video | No disponible en esta ficha | `Wan-AI/Wan2.2-TI2V-5B` en Hugging Face (asset externo obligatorio) |
| Otros world-action models | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El checkpoint no es autocontenido: sin los pesos congelados de Wan2.2 y DINOv3 no se puede cargar; sus licencias son independientes de la MIT del propio modelo.
- No es un modelo Transformers estandar ni tiene `pipeline` de Hugging Face utilizable; requiere el codigo de InternW0.
- Es una inicializacion base sin post-entrenamiento de tarea: no debe esperarse una politica lista para usar, solo un punto de partida para RoboTwin/ALOHA.
- La interfaz canonica tiene 37 dimensiones, pero solo 14 slots son validos para ALOHA en RoboTwin; ello obliga a manipular el contrato de normalizacion (`normalization.json`).
- Los parametros/documentacion no reportan sesgos, tasa de alucinacion ni comportamiento fuera de dominio; en robotica real el riesgo es de acciones fisicamente invalidas, no solo textuales.
- Idioma soportado solo ingles en el texto-encoder; no hay evidencia de soporte multilingue.
- El repo ocupa 29,4 GB por dos paths al mismo objeto LFS (`InternW0-Base.pt` y `pytorch_model.bin`); al descargar conviene elegir uno para no duplicar.
- No se publican cuantizaciones, benchmarks ni requisitos de VRAM oficiales; cualquier despliegue en GPU de consumo debe considerarse no validado por el autor.
- Uso comercial permitido por la licencia MIT del checkpoint, pero sujeto a las licencias de los assets externos (Wan2.2, DINOv3) que no se detallan aqui.

## Enlaces

- Hugging Face: https://huggingface.co/InternRobotics/InternW0-Base
- Paper: https://arxiv.org/abs/2609.27656
- Proyecto: https://internrobotics.github.io/internw0
- Codigo: https://github.com/InternRobotics/InternW0
- Asset externo Wan2.2: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Asset externo DINOv3 ViT-B/16: https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m
