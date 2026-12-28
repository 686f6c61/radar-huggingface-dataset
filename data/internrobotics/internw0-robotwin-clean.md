# InternRobotics/InternW0-RoboTwin-clean

## Resumen

InternW0-RoboTwin-clean es un checkpoint de robótica especializado en manipulación, publicado por InternRobotics y obtenido por postentrenamiento de tarea sobre InternW0-Base. Está orientado a la configuración Clean2Random de RoboTwin 2.0, un conjunto de tareas de manipulación robótica evaluadas en escenarios limpios y en escenarios aleatorizados no vistos durante el entrenamiento.

El modelo combina dos componentes: un planificador lento basado en Wan2.2-TI2V-5B (VideoDiT) que predice vídeo futuro a horizonte largo, y un ejecutor rápido ActionDiT que genera chunks de acciones. Un mecanismo de enrutamiento de claves y valores (K/V) condicionado por la observación adapta el contexto de vídeo cacheado a cada nuevo estado, de modo que el sistema puede reutilizar predicciones de largo horizonte mientras produce acciones con baja latencia.

La relevancia actual reside en su enfoque de "world model" vídeo-acción con flow matching aplicado a manipulación con el brazo ALOHA, con licencia MIT y resultados publicados de tasa de éxito del 83,20 % en escenas limpias y del 68,00 % en escenas aleatorizadas. No es un modelo de Transformers autónomo: es un checkpoint nativo `w0` pensado para evaluación en RoboTwin o postentrenamiento continuado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vídeo-acción dual: planificador VideoDiT (Wan2.2-TI2V-5B) + ejecutor ActionDiT, con flow matching y enrutamiento K/V de chunks condicionado por observación |
| Parámetros totales | 7.352.528.643 elementos de parámetro (1.977 tensores) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (horizonte de vídeo de 96 ticks de acción; horizonte de acción 64; chunk de acción 16) |
| Tipos de cuantización | No disponible (checkpoint serializado en bfloat16) |
| Idiomas soportados | Inglés (`en`) en metadatos; el modelo opera sobre observaciones visuales y comandos de articulación, sin interfaz de texto libre documentada |
| Licencia | MIT |
| Formato de pesos | Checkpoint nativo PyTorch `.pt` (`InternW0-RoboTwin-clean.pt`, 14.705.453.767 bytes) con alias `.bin` en LFS; incluye `config.json`, `normalization.json` y ficheros YAML de configuración |

## Arquitectura y entrenamiento

InternW0 acopla un planificador de vídeo lento, Wan2.2-TI2V-5B VideoDiT, con un ejecutor ActionDiT rápido. El planificador produce un plan de vídeo de 96 ticks de acción con un stride vídeo/acción de 8; el ejecutor genera chunks de 16 acciones dentro de un horizonte de 64 y 10 pasos de inferencia en la referencia de evaluación. El enrutamiento de K/V por chunks condicionado por la observación adapta el contexto de vídeo cacheado al estado recién observado, lo que permite reutilizar predicciones de largo horizonte sin regenerar el vídeo completo en cada paso de control.

El checkpoint deriva de un preentrenamiento heterogéneo (InternW0-Base, paso 30000) y se postentrena para el dominio `robotwin_wam/aloha`, con 8 soft prompts (K=8), dimensionalidad canónica acción/propriocepción de 37, 14 slots válidos de articulación/pinza ALOHA, 0 fotogramas de historial y semántica de acción como comando absoluto de articulación al final del intervalo. La receta de postentrenamiento usa únicamente demostraciones limpias, datos nativos de RoboTwin en espacio de articulaciones, muestreo a 25 Hz (stride 2 desde 50 Hz), todas las ventanas nativas válidas, ColorJitter con brillo, contraste y saturación a 0,2 y matiz 0, batch de 12 por proceso, 15 épocas, tasa de aprendizaje 3e-5 con decaimiento coseno y semilla 42. El paso seleccionado es el 10545, con estado de optimizador excluido y serialización en bfloat16.

## Capacidades

- Predicción de vídeo futuro condicionada por observación mediante flow matching (plan de 96 ticks de acción).
- Generación de comandos de articulación en espacio de juntas para manipulación robótica con ALOHA (hasta 14 slots válidos de articulación y pinza).
- Ejecución reactiva mediante chunks de acción de 16 pasos sobre un horizonte de 64.
- Reutilización de contexto de vídeo cacheado con enrutamiento K/V adaptado a cada nueva observación.
- Generalización a escenas aleatorizadas no vistas durante el entrenamiento (68,00 % de éxito reportado).
- Integración en bucles de control a 25 Hz con controlador de periodo fijo.
- Inspección semántica del contrato del modelo por parte del cargador público antes de cargar pesos.

## Casos de uso

- Evaluación comparativa en RoboTwin 2.0: cargar el checkpoint con la configuración de evaluación pública y reproducir el protocolo de 50 tareas, 15 episodios por tarea y 10 pasos de inferencia para obtener tasas de éxito comparables con la literatura.
- Investigación en world models vídeo-acción: usar el planificador de vídeo y el ejecutor de acciones como línea base para estudiar el enrutamiento K/V de chunks condicionado por observación.
- Postentrenamiento continuado en manipulación: partir de este checkpoint nativo `w0` para adaptarlo a nuevos conjuntos de demostraciones limpias en espacio de articulaciones con la receta documentada.
- Control de brazos ALOHA en laboratorio: desplegar el modelo en un bucle de control a 25 Hz con comandos absolutos de articulación al final del intervalo.
- Estudio de robustez ante aleatorización visual y de escena: comparar el rendimiento en Clean (83,20 %) frente a escenas aleatorizadas (68,00 %) para medir la brecha de dominio.
- Desarrollo de infraestructura de robótica: validar contratos semánticos de checkpoints nativos `w0` mediante el cargador público y los ficheros `config.json` y `normalization.json`.
- Análisis de normalización y estadísticas de propriocepción: reutilizar `normalization.json` (estadísticas de acción y propriocepción de RoboTwin) en pipelines propios de entrenamiento o inferencia.

## Benchmarks y rendimiento

Resultados reportados en el paper para RoboTwin 2.0 Clean2Random:

| Split | Tasa de éxito |
|---|---:|
| Clean | 83,20 % |
| Randomized (no vista en entrenamiento) | 68,00 % |
| Promedio | 75,60 % |

Protocolo de evaluación de la referencia: 50 tareas, 15 episodios por tarea, 10 pasos de inferencia, horizonte de acción de 64, cuatro chunks de acción por prefill de vídeo y controlador de 25 Hz con periodo fijo. También se incluye un registro de resultados en `paper_results.json` (621 bytes) con el resultado Clean2Random del paper. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint pesa 14,7 GB en bfloat16 solo en pesos, por lo que la inferencia de precisión completa requiere previsiblemente más de 16-24 GB de VRAM para pesos, activaciones y contexto de vídeo, sin cifra confirmada.
- GPU recomendadas: no disponible en la información proporcionada. El tamaño del componente de vídeo (Wan2.2-TI2V-5B) sugiere GPUs de datacenter (A100, H100) o profesionales de alta gama, pero no está documentado.
- Encaje en GPU de consumo: no disponible. Con cuantización no documentada, no se puede confirmar el encaje en RTX 4090 u otras.
- Opciones de despliegue: cargador público de código `w0`, evaluación en RoboTwin 2.0 y postentrenamiento con la configuración pública; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. Se referencia un controlador de 25 Hz de periodo fijo y 10 pasos de inferencia por evaluación, sin cifras de latencia medidas.
- Recursos externos: el checkpoint no es autocontenido y requiere obtener por separado activos externos no especificados en el texto disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InternW0-RoboTwin-clean | 7.352.528.643 | Plan de vídeo de 96 ticks; acción 64; chunk 16 | Clean2Random: 83,20 % limpio, 68,00 % aleatorizado, 75,60 % promedio | MIT | Hugging Face, checkpoints nativos `w0` |
| InternW0-Base | No disponible | No disponible | No disponible | No disponible | Hugging Face (checkpoint de preentrenamiento heterogéneo, paso 30000) |
| Otros modelos de manipulación RoboTwin | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de terceros en la información proporcionada para comparar con modelos independientes de características equivalentes.

## Limitaciones y advertencias

- No es un modelo de Transformers autónomo: es un checkpoint nativo `w0` y no está pensado para su uso fuera de RoboTwin o de postentrenamiento compatido.
- No es autocontenido: requiere activos externos que deben obtenerse por separado.
- Solo soporta inglés en metadatos y no documenta una interfaz de lenguaje natural; su dominio es la manipulación robótica en espacio de juntas.
- Riesgo de sobreajuste al dominio de demostraciones limpias: la caída de 83,20 % a 68,00 % en escenas aleatorizadas indica una brecha de generalización relevante.
- No hay datos publicados de sesgos, alucinación visual o comportamiento fuera de la distribución de RoboTwin.
- La licencia MIT permite uso comercial, pero la evaluación y el despliegue dependen de activos y código externos cuyas licencias no se especifican en la información disponible.
- La dimensionalidad canónica es de 37 con 14 slots válidos de articulación/pinza ALOHA; usar configuraciones robóticas diferentes exige verificar la semántica de acciones y la normalización.
- El checkpoint excluye el estado del optimizador, por lo que no permite reanudar el entrenamiento exactamente desde el paso 10545 sin reconstruirlo.
- El alias `pytorch_model.bin` es una referencia LFS al mismo objeto que el `.pt`; no es un peso distinto ni debe tratarse como tal.

## Enlaces

- Hugging Face: https://huggingface.co/InternRobotics/InternW0-RoboTwin-clean
- Modelo base: https://huggingface.co/InternRobotics/InternW0-Base
- Paper (arXiv 2609.27656): https://arxiv.org/abs/2609.27656
- Proyecto: https://internrobotics.github.io/internw0
- Código en GitHub: https://github.com/InternRobotics/InternW0
