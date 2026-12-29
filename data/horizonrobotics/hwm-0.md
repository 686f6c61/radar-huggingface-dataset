# HorizonRobotics/HWM-0

## Resumen
HWM-0 es un modelo de mundo (world model) con salida de accion vision-lenguaje-accion (VLA) desarrollado por el Horizon Robotics World Model Team, de Beijing Horizon Information Technology Co., Ltd. (HorizonRobotics). Su proposito es servir de base para el aprendizaje robótico: genera predicciones sobre el entorno y traduce instrucciones en lenguaje natural en acciones de control para manipuladores robóticos.

Este checkpoint corresponde al modelo de mid-training que inicializa el post-training de HWM-0 y se evalua directamente en los benchmarks de manipulacion LIBERO, LIBERO-Plus y LIBERO-Pro. Se distribuye en la libreria `hwm` con pesos en formato safetensors a traves de la libreria diffusers, con un tamano de repositorio de 17,3 GB.

Es relevante ahora por su enfoque de modelado del mundo unificado aplicado a robotica: en lugar de entrenar politicas independientes por tarea, HWM-0 combina un backbone VLA con predicciones de mundo para generalizar en entornos simulados. La licencia Apache 2.0 permite uso comercial y derivados con atribucion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | world model vision-language-action (VLA); detalles internos no disponibles en la model card |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponibles (pesos safetensors; el repo mide 17,3 GB) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (via diffusers, libreria `hwm`) |

## Arquitectura y entrenamiento
HWM-0 se presenta como un world model unificado orientado a robotica que combina capacidades vision-language action con modelado del mundo. La model card no detalla la arquitectura interna (tipo de backbone, atencion, numero de capas), si bien los tags etiquetan el modelo como `world-model`, `vision-language-action` y `robotics`, con pipeline `diffusers`.

El checkpoint distribuido corresponde al mid-training; el documento tecnico en arXiv (2612.24933), titulado "Scaling Robot Learning through Unified World Modeling", describe el entrenamiento completo. Los detalles sobre tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF/DPO) y metodos de decodificacion no estan disponibles en la informacion proporcionada. El proceso de evaluacion se realiza a traves de scripts oficiales de HWM (`examples/benchmarks`) sobre LIBERO, LIBERO-Plus y LIBERO-Pro.

## Capacidades
- Generacion de predicciones de mundo y acciones motoras para robots manipuladores (VLA).
- Interpretacion de instrucciones en lenguaje natural para ejecutar tareas de manipulacion.
- Evaluacion directa en suites de benchmark robotico: LIBERO, LIBERO-Plus y LIBERO-Pro.
- Integracion con la pipeline `HWM0Pipeline` de la libreria `hwm`.
- Capacidad multilingue y soporte de tool calling: no disponibles en la informacion proporcionada.

## Casos de uso
- **Manipulacion robotica en simulacion de benchmark:** ejecutar tareas de LIBERO, LIBERO-Plus y LIBERO-Pro con los scripts oficiales para comparar resultados con otros VLA, usando el checkpoint de mid-training como punto de partida.
- **Inicializacion de post-training propio (fine-tuning):** el checkpoint sirve explicitamente como inicializador de post-training; equipos con robots propios pueden adaptar las cabezas VLA a sus sensores y acciones.
- **Investigacion en world models para robotica:** analizar la prediccion de mundo como senal auxiliar de entrenamiento y comparar con politicas VLA clasicas.
- **Desarrollo de pipelines de evaluacion automatizada:** integrar HWM-0 en arneses de CI que despachan tareas LIBERO y registran tasas de exito de forma reproducible.
- **Estudios de generalizacion de tareas:** usar LIBERO-Plus y LIBERO-Pro para medir robustez ante variaciones de ligar y objetos (entorno simulado).
- **Generacion de componentes en diffusers:** aprovechar el formato safetensors y la libreria diffusers para cargar el pipeline dentro de un stack de inferencia de difusion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el checkpoint ejecuta LIBERO, LIBERO-Plus y LIBERO-Pro, pero no incluye cifras de rendimiento. El repositorio indica un recuento de 44 descargas y 0 likes en Hugging Face.

## Requisitos de hardware
- VRAM estimada: no disponible; el repositorio ocupa 17,3 GB en pesos safetensors, por lo que la inferencia en precision completa previsiblemente superaria los 17 GB de VRAM (estimacion no confirmada por la fuente).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en consumer GPU: no disponible. Con 17,3 GB de pesos no parece viable en GPU consumer sin cuantizacion, pero no se publican versiones cuantizadas.
- Opciones de despliegue: libreria `hwm` con `HWM0Pipeline` y scripts de evaluacion oficiales; soporte de vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de informacion sobre modelos comparables en la fuente proporcionada; no hay datos de rendimiento ni de parametros de alternativas VLA o world models para establecer una comparativa realista.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HWM-0 (mid-training) | no disponible | no disponible | no publicado | Apache 2.0 | Hugging Face `HorizonRobotics/HWM-0`, revision `v1.0` |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- La model card no publica composicion del dataset ni sesgos conocidos; se debe evaluar el sesgo por cuenta propia en cada entorno robotico.
- Es un checkpoint de mid-training, no de post-training: los resultados en tareas reales pueden ser inferiores al modelo final.
- La evaluacion reportada se centra en suites simuladas (LIBERO, LIBERO-Plus, LIBERO-Pro); la transferencia a un robot fisico no esta acreditada en la informacion disponible.
- Idiomas soportados y comportamiento multilingue no especificados; las instrucciones en idiomas distintos del ingles no estan garantizadas.
- Licencia Apache 2.0: permite uso comercial, pero la redistribucion exige incluir la licencia, marcar ficheros modificados y conservar avisos de copyright y atribucion, incluido `NOTICE.md`. El codigo y los activos de benchmark tienen terminos separados.
- No se publican versiones cuantizadas ni requisitos de hardware oficiales; hay que validar la VRAM en el propio entorno.
- La version y el checksum (`SHA256SUMS`) deben verificarse al descargar la revision `v1.0`, dado el tamano del repositorio.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/HorizonRobotics/HWM-0
- Repositorio de codigo: https://github.com/HorizonRobotics/HWM
- Scripts de evaluacion de benchmarks: https://github.com/HorizonRobotics/HWM/tree/main/examples/benchmarks
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.24933
- Licencia Apache 2.0: https://huggingface.co/HorizonRobotics/HWM-0/blob/main/LICENSE
- Aviso de atribucion: https://huggingface.co/HorizonRobotics/HWM-0/blob/main/NOTICE.md
- Fichero de cita: https://huggingface.co/HorizonRobotics/HWM-0/blob/main/CITATION.cff
