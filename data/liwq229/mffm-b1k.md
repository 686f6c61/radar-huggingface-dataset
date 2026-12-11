# liwq229/mffm-b1k

## Resumen

MFFM (Morphologically Factorized Flow Matching) es una familia de checkpoints preentrenados para control robótico de tipo Vision-Language-Action (VLA), publicados por el usuario liwq229 en Hugging Face. El modelo está diseñado para ejecutar tareas de manipulación sobre el benchmark BEHAVIOR-1K, en concreto sobre el robot humanoide Galaxea R1Pro de 23 grados de libertad. El repositorio incluye dos checkpoints independientes, uno por tarea: `turning_on_radio` y `picking_up_trash`.

La propuesta técnica se apoya en flow matching como paradigma generativo para las acciones, combinado con tres mecanismos propietarios: factorización de acciones (Action Factorization), enrutamiento perceptivo multi-escala invariante al prefijo (Prefix-Invariant Multi-Scale Perceptual Routing) y Body Forcing. Estos permiten, según el autor, aplicar Scale-CFG (classifier-free guidance a distintas escalas) en inferencia sin reentrenar, un truco poco habitual en políticas VLA.

El modelo es relevante para quienes investigan en robótica de manipulación con políticas VLA entrenadas sobre BEHAVIOR-1K, un benchmark de tareas domésticas de largo horizonte. La información pública es escasa: no se detallan parámetros totales, composición del dataset ni resultados de benchmarks más allá de las métricas de evaluación de las dos tareas incluidas. El repositorio ocupa 14,9 GB y la licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) con flow matching; incluye Action Factorization, Prefix-Invariant Multi-Scale Perceptual Routing y Body Forcing |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en bfloat16 para backbone y float32 para embeddings de visión, RMSNorm/adaRMSNorm y cabezas de acción/tiempo) |
| Idiomas soportados | no disponible (modelo robótico, no orientado a lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 14,9 GB (dos checkpoints de 7,47 GB cada uno) |
| Robot objetivo | Galaxea R1Pro, 23 grados de libertad |
| Benchmark | BEHAVIOR-1K |

## Arquitectura y entrenamiento

La arquitectura es una política VLA basada en flow matching, un paradigma generativo que modela la distribución de acciones mediante un campo de velocidades continuo en lugar de una regresión directa o una difusión discreta. Sobre esta base, el autor introduce tres componentes: Action Factorization, que descompone la acción en factores probablemente ligados a la morfología del robot; Prefix-Invariant Multi-Scale Perceptual Routing, que enruta información visual a varias escalas preservando invariancia al prefijo; y Body Forcing, un mecanismo de entrenamiento análogo a teacher forcing pero aplicado al cuerpo del robot. El resultado es un modelo que admite Scale-CFG en inferencia (guidance con γ=0.15 por defecto) sin necesidad de reentrenar.

Los pesos se distribuyen en precisión de inferencia: backbone en bfloat16, embeddings de visión y capas de normalización (RMSNorm/adaRMSNorm) y cabezas de acción/tiempo en float32. El autor afirma que esta mezcla es bit-idéntica a cargar los pesos maestros en float32 mediante `create_trained_policy`. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; tampoco se detalla el tamaño del modelo en parámetros. El entrenamiento se realizó sobre BEHAVIOR-1K, un benchmark de tareas domésticas de largo horizonte en simulación.

## Capacidades

- Control robótico de manipulación de largo horizonte sobre el robot Galaxea R1Pro (23 DoF).
- Ejecución de dos tareas concretas de BEHAVIOR-1K: `turning_on_radio` y `picking_up_trash`.
- Generación de acciones mediante flow matching con pasos de integración Euler (10 pasos por defecto en los scripts de despliegue).
- Soporte de Scale-CFG en inferencia con γ configurable (0,15 por defecto), sin reentrenamiento.
- Percepción visual multi-escala con enrutamiento invariante al prefijo.
- Factorización de acciones para descomponer el control en subcomponentes.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo, visión general, audio ni modo de razonamiento explícito; es un modelo específico de robótica.

## Casos de uso

- Investigación en manipulación doméstica: usar los checkpoints como línea base reproducible para comparar nuevas políticas VLA sobre BEHAVIOR-1K en las tareas `turning_on_radio` y `picking_up_trash`, aprovechando que el autor publica los scripts de servicio.
- Evaluación de Scale-CFG en políticas de flow matching: el modelo permite estudiar el efecto del guidance (γ=0,15) en inferencia sin reentrenar, un caso de estudio útil para quienes investigan técnicas de guiado en modelos generativos de acción.
- Despliegue en simulación con Galaxea R1Pro: los scripts `serve_turning_on_radio.sh` y `serve_picking_up_trash.sh` permiten levantar un servidor de política y conectarlo a un entorno simulado para pruebas de extremo a extremo.
- Estudio de factorización de acciones: investigadores interesados en descomponer el espacio de acciones de un robot de 23 DoF pueden usar los checkpoints como referencia para analizar cómo la factorización afecta a la estabilidad del control.
- Reproducción de resultados: dado que el autor reporta métricas de progreso conjunto (Q) y con Scale-CFG, el repositorio sirve para replicar dichos números y verificar la afirmación de equivalencia bit a bit entre precisión de inferencia y pesos maestros.
- Base para fine-tuning en tareas adyacentes: al estar bajo Apache 2.0 y en safetensors, los checkpoints pueden servir como inicialización para adaptar la política a otras tareas de manipulación del mismo robot, aunque no se documenta el procedimiento de fine-tuning.

## Benchmarks y rendimiento

| Tarea | Progreso conjunto (Q) | Progreso con Scale-CFG (γ=0,15) | Tamaño |
|---|---|---|---|
| `turning_on_radio` | 0,633 | 0,700 | 7,47 GB |
| `picking_up_trash` | 0,700 | 0,700 (γ=0,15 soportado) | 7,47 GB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con otras políticas VLA sobre BEHAVIOR-1K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; cada checkpoint ocupa 7,47 GB en disco en precisión de inferencia (bfloat16/float32 mixto), por lo que se necesita al menos esa cantidad de memoria más overhead de activaciones y del entorno de simulación.
- GPU recomendadas: no especificadas por el autor. Por el tamaño de los pesos, una GPU con 16 GB o más de VRAM (RTX 4090, A100, H100) es un punto de partida razonable, pero no está confirmado.
- ¿Cabe en GPU de consumo? Probablemente en tarjetas con 16-24 GB, aunque no se confirma; el despliegue requiere además el simulador BEHAVIOR-1K y el stack del robot Galaxea R1Pro.
- Opciones de despliegue: scripts propios del repositorio (`scripts/launch/serve_turning_on_radio.sh` y `serve_picking_up_trash.sh`), que levantan un servidor de política. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de robótica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Robot / benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|
| MFFM B1K (este) | VLA con flow matching | Galaxea R1Pro / BEHAVIOR-1K | Apache 2.0 | Hugging Face |
| Otras políticas VLA para BEHAVIOR-1K | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada; no se han identificado alternativas concretas con las que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Modelo específico de robótica: no es un modelo de lenguaje general; no genera texto, código ni responde a prompts conversacionales.
- Solo cubre dos tareas de BEHAVIOR-1K (`turning_on_radio` y `picking_up_trash`) sobre un único robot (Galaxea R1Pro, 23 DoF); no se documenta generalización a otras tareas o morfologías.
- No se especifican parámetros totales, datos de entrenamiento ni procedencia del dataset, lo que dificulta evaluar sesgos y robustez.
- Riesgo de sobreajuste al simulador BEHAVIOR-1K: no hay evidencia publicada de transferencia a hardware real.
- Las métricas reportadas (Q ≈ 0,63-0,70) provienen del propio autor y no han sido verificadas de forma independiente.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue depende del stack del robot Galaxea R1Pro y del simulador BEHAVIOR-1K, cuyas licencias deben revisarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- No se documentan limitaciones de contexto o idioma porque el modelo no procesa lenguaje natural de forma general.

## Enlaces

- Hugging Face: https://huggingface.co/liwq229/mffm-b1k
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
