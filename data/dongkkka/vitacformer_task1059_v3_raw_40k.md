# Dongkkka/vitacformer_task1059_v3_raw_40k

## Resumen

Vitacformer es una arquitectura de política robótica orientada a manipulación táctil-visual, desarrollada por el usuario Dongkkka en el contexto del artículo para IJCAI 2027 titulado "Current-Anchored Thermal De-Drifting (CATD)". Este checkpoint concreto, `vitacformer_task1059_v3_raw_40k`, es una política entrenada para la tarea `Task_001059_BGF_right_hand_tape` sobre el robot humanoide ROBOTIS AI Worker SH5 Rev1, con la condición de entrada `raw` (sin el frontend de preprocesado táctil CATD). El modelo resuelve el problema de generar acciones de control de 54 dimensiones a partir de observaciones multimodales (imagen de cabeza, estado propioceptivo y lecturas táctiles de ambas manos) con un horizonte de predicción de 100 pasos de acción.

La relevancia de este checkpoint reside en su énfasis en la integridad experimental: separación cronológica estricta sin fuga de datos (entrenamiento en episodios 15-82, test fuera de distribución en 0-14 con 0,0% de solapamiento), convergencia completa con decaimiento coseno del learning rate y paridad anti-colapso mediante `proprio_dropout=0.25` idéntico entre las condiciones `catd`, `raw` y `no_tactile`. El repositorio ocupa 0,8 GB y está publicado bajo licencia Apache 2.0, lo que facilita su reutilización en investigación.

Se trata de un modelo de robótica de nicho, con cero descargas y cero likes en el momento de la consulta, orientado a la reproducibilidad de un estudio comparativo sobre de-deriva térmica en sensores táctiles. No es un modelo de lenguaje ni un modelo multimodal de propósito general: su única función es la predicción de acciones motoras para una tarea física concreta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | vitacformer (`vitacformer_pr53`, version `vitacformer_sh5_v2_1_right_persistence`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (historial de estado de 6 pasos con stride 3; historial táctil de 18) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin salida de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 0,8 GB; presumiblemente safetensors, no confirmado) |

Parámetros adicionales del contrato de datos verificado:

| Parametro | Valor |
|---|---|
| Dimensión de acción (`action_dim`) | 54 |
| Chunk de acción (`action_chunk`) | 100 |
| Dimensión de estado (`state_dim`) | 54 |
| Historial de estado | 6 pasos, stride 3 |
| Historial táctil | 18 |
| Dimensión táctil cruda (`tactile_raw_dim`) | 90 |
| Dimensión táctil representada (`tactile_rep_dim`) | 180 |
| Taxels por mano | 45 |
| Orden táctil | `left[5,3,3], right[5,3,3]` |
| Resolución de imagen | 188 x 336 (alto x ancho) |
| Clave de imagen | `observation.images.rgb.cam_left_head` |
| FPS | 30 |

## Arquitectura y entrenamiento

La arquitectura es `vitacformer`, una variante de política transformer para robótica que combina un backbone visual (por la nomenclatura "vit", probablemente Vision Transformer) con fusión de modalidades táctiles y propioceptivas, y una cabeza de predicción de chunks de acción. El contrato de datos confirma que el modelo consume una imagen RGB de la cámara izquierda de la cabeza a 188x336, un historial de estado propioceptivo de 6 pasos (stride 3 sobre 54 dimensiones) y un historial táctil de 18 pasos con 90 dimensiones crudas mapeadas a 180 dimensiones representadas, organizadas como 45 taxels por mano en disposición [5,3,3]. La salida es un chunk de 100 acciones de 54 dimensiones, lo que sugiere un esquema de action chunking tipo ACT o Diffusion Policy adaptado a transformer.

El entrenamiento se realizó exclusivamente sobre los episodios cronológicos 15 a 82 (68 episodios, 30.513 frames) del conjunto de la tarea `Task_001059_BGF_right_hand_tape`, dejando los episodios 0 a 14 (15 episodios) como test fuera de distribución de alta temperatura. La separación cronológica estricta garantiza 0,0% de fuga de datos. El checkpoint corresponde a la condición `raw` (sin el frontend CATD de anclaje a cero), entrenado con convergencia completa de learning rate coseno y `proprio_dropout=0.25` para paridad anti-colapso con las condiciones `catd` y `no_tactile`. El checkpoint se ha despojado de optimizador, scheduler y checkpoints intermedios para ser 100% compatible con inferencia mediante `cyclo_intelligence`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset más allá de la tarea, ni si hubo RLHF o DPO (no aplicable en robótica).

## Capacidades

- Predicción de chunks de acción de 54 dimensiones y 100 pasos para control de robot humanoide bimanual.
- Fusión multimodal de imagen RGB de cabeza (188x336), estado propioceptivo (historial de 6 pasos) y lecturas táctiles bimanuales (45 taxels por mano, historial de 18).
- Manipulación táctil-visual específica para la tarea `Task_001059_BGF_right_hand_tape` sobre ROBOTIS AI Worker SH5 Rev1.
- Inferencia compatible con el runtime `cyclo_intelligence` (checkpoint limpio sin estado de optimizador).
- No soporta tool calling, function calling, agentes multi-paso, generación de texto, código, matemáticas ni capacidades multilingües: es un modelo puramente motor.
- No dispone de modo thinking, visión general, audio ni diálogo.

## Casos de uso

- Reproducción de experimentos CATD: el checkpoint permite replicar la condición `raw` del estudio comparativo sobre de-deriva térmica, sirviendo como línea base frente a las variantes `catd` y `no_tactile` con la misma configuración de `proprio_dropout`.
- Evaluación de generalización fuera de distribución: al estar entrenado solo en episodios 15-82, permite medir el rendimiento en el split de alta temperatura (episodios 0-14) sin contaminación, un escenario realista de cambio de condiciones térmicas en sensores táctiles.
- Investigación en manipulación táctil bimanual: útil para estudiar cómo un transformer fusiona 90 dimensiones táctiles crudas con visión y propiocepción para generar 54 dimensiones de acción en un robot SH5.
- Despliegue en el robot ROBOTIS AI Worker SH5 Rev1: el contrato de datos verificado (resolución, claves de observación, FPS 30) permite integrarlo directamente en el pipeline de control del robot para la tarea de cinta en la mano derecha.
- Benchmark de políticas robóticas: sirve como referencia cuantitativa para comparar arquitecturas de action chunking en tareas de contacto físico con sensores táctiles.
- Estudio de robustez ante dropout propioceptivo: la paridad de `proprio_dropout=0.25` permite aislar el efecto de la modalidad táctil frente a la propioceptiva en el rendimiento final.
- Base para fine-tuning en tareas relacionadas: al ser Apache 2.0 y un checkpoint limpio, puede reutilizarse como inicialización para tareas de manipulación similares en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una separación de test fuera de distribución (episodios 0-14, 15 episodios, alta temperatura) con 0,0% de fuga, pero no reporta métricas numéricas de éxito, error de acción ni comparativas cuantitativas con otras condiciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo pesa 0,8 GB, lo que sugiere que los pesos en precisión completa o media podrían caber en GPUs de consumo, pero no se confirma el número de parámetros ni el formato.
- GPU recomendadas: no disponible. Por el tamaño del repo, es plausible que quepa en una RTX 4090 o incluso en GPUs con 8-16 GB de VRAM, pero no hay dato confirmado.
- ¿Cabe en GPU de consumo? Probablemente sí dado el tamaño del repositorio (0,8 GB), pero no confirmado.
- Opciones de despliegue: el runtime indicado es `cyclo_intelligence`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de robótica).
- Latencia y throughput: no disponible. La tarea opera a 30 FPS con chunks de 100 acciones, lo que implica una frecuencia de replanificación baja, pero no se reportan tiempos de inferencia medidos.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otras políticas robóticas (por ejemplo, ACT, Diffusion Policy, RT-2 u OpenVLA) ni datos de rendimiento que permitan una comparación rigurosa. Las únicas alternativas mencionadas son las condiciones `catd` y `no_tactile` del mismo estudio, de las que no se aportan métricas.

## Limitaciones y advertencias

- Modelo de nicho con cero descargas y cero likes: no ha sido validado por la comunidad ni cuenta con reportes independientes de rendimiento.
- Especializado en una única tarea (`Task_001059_BGF_right_hand_tape`) y un único robot (ROBOTIS AI Worker SH5 Rev1); no generaliza a otras tareas, robots ni morfologías sin reentrenamiento.
- Sin capacidades de lenguaje, visión general ni razonamiento simbólico: no debe evaluarse con benchmarks de NLP.
- Riesgo de sobreajuste a las condiciones de entrenamiento (episodios 15-82); el propio autor reconoce un test fuera de distribución de alta temperatura, lo que sugiere degradación esperada bajo cambio térmico.
- La condición `raw` no incorpora el frontend CATD de anclaje a cero, por lo que puede ser más sensible a la deriva térmica que la variante `catd`.
- No se especifican sesgos, pero al ser un modelo motor no aplican sesgos lingüísticos; sí puede heredar sesgos de la distribución de demostraciones humanas de la tarea.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentación sobre el dataset de entrenamiento (composición, consentimiento, condiciones de captura) limita la evaluación de riesgos para producción.
- El checkpoint está despojado de optimizador y scheduler, por lo que no es reanudable para entrenamiento sin reconstruir el estado.
- No hay información sobre cuantizaciones soportadas ni formatos alternativos de pesos, lo que dificulta el despliegue en hardware embebido del robot.

## Enlaces

- Hugging Face: https://huggingface.co/Dongkkka/vitacformer_task1059_v3_raw_40k
- Frontend CATD v2 referenciado: https://huggingface.co/Dongkkka/task1059_paperstudy_catd_frontend
- No se han encontrado en la información proporcionada enlaces a paper, blog, repositorio de código ni demos adicionales.
