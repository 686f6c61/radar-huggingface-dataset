# kaimaia/laya-pt-es-typed

## Resumen

Laya PT/ES Typed Decisions es un checkpoint de clasificación de texto desarrollado por kaimaia que afina el modelo base convaiinnovations/laya-multilingual (arquitectura mmBERT, 322M de parámetros) para resolver decisiones tipadas nativas en portugués y español. El modelo no genera texto libre: en una única pasada forward devuelve respuestas estructuradas y probabilidades calibradas para tres primitivas definidas por el SDK de Laya: `choice` (seleccionar una clave de un objeto de criterios definido en tiempo de ejecución), `score` (puntuación ordinal sobre una lista de criterios) y `noul` (probabilidad entre 0 y 1 de una afirmación sí/no).

El modelo resuelve un problema concreto de los pipelines de agentes: sustituir llamadas a LLM generativos por un clasificador pequeño, rápido y calibrado cuando la tarea consiste en tomar decisiones discretas sobre un estado textual. Con 322M de parámetros y un repositorio de 0,7 GB, ofrece latencias locales de 18,25 ms de mediana (p95 de 18,69 ms) en una A100-40GB, muy por debajo de los 358,88 ms de mediana de un competidor como TypeSafe Jev.

Es relevante ahora porque demuestra que un modelo de 322M puede superar a alternativas más grandes en tareas de decisión estructurada cuando se entrena con el recetario RLCD (Reinforcement Learning from Calibrated Decisions) y se calibra por tipo de pregunta y número de opciones. El checkpoint se publicó en septiembre de 2026 bajo licencia Apache-2.0 y está orientado a entornos de producción donde la latencia y la calibración importan más que la generación de lenguaje.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | mmBERT (transformer encoder), 322M parámetros |
| Parámetros totales | 321.908.998 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | portugués (pt), español (es) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Librería | laya |
| Modelo base | convaiinnovations/laya-multilingual |
| Tamaño del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura mmBERT del checkpoint base, un transformer encoder de 322M de parámetros. No añade componentes de inferencia ni módulos de generación: la salida son decisiones tipadas y probabilidades en una sola pasada forward. El checkpoint es exclusivamente textual; aunque la segunda etapa de entrenamiento usó decisiones derivadas de corpus de habla pública, este repositorio no acepta audio y no incluye el proyector de audio del modelo base.

El entrenamiento siguió el recetario oficial RLCD de Laya con actualizaciones de modelo completo, sin LoRA. La etapa 1 entrenó una trayectoria durante 4, 8 y 16 épocas sobre decisiones tipadas en portugués y español, con validación que seleccionó el checkpoint de 8 épocas. El dataset fuente fue LocalLLaMA/typed-decisions, traducido con Qwen/Qwen3-4B-Instruct-2507, preservando tipos de tarea, criterios, etiquetas, objetivos suaves, IDs de caso y grupos de split. La etapa 2 continuó el checkpoint seleccionado durante dos épocas sobre 2.099 ejemplos difíciles en PT/ES (827 de `choice`, 998 de `score` y 274 de `noul`), generados a partir de audio de Common Voice 22.0 y Multilingual LibriSpeech con Qwen/Qwen3-30B-A3B-Instruct-2507 y filtrados por validación de consenso. El objetivo combinó RLCD y entropía cruzada, con cuatro perturbaciones, recompensa logarítmica más esférica y un schedule de ruido lineal de 0,4 a 0,1.

## Capacidades

- Clasificación de texto con decisiones tipadas: `choice`, `score` y `noul` en una única pasada forward.
- Calibración de probabilidades por tipo de pregunta y número de opciones mediante temperature scaling ajustado sobre 1.160 decisiones de validación.
- Respuestas estructuradas con etiquetas y probabilidades, sin generación de texto libre.
- Soporte bilingüe portugués-español, con instrucciones y descripciones de opciones en el mismo idioma que la entrada.
- Integración con el SDK oficial `laya` mediante `laya.load()` y `agent.predict(state, questions)`.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento generativo: es un clasificador, no un LLM.
- No soporta audio de forma nativa; el proyector de audio del modelo base no está incluido.
- No dispone de modo thinking ni capacidades de visión.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe un estado con asunto y cuerpo del ticket y devuelve la decisión `choice` de departamento (facturación, técnico, otros) con probabilidad asociada, lo que permite derivar automáticamente casos entrantes con latencia de milisegundos.
- Priorización de incidencias: con una pregunta de tipo `score` sobre una lista ordinal de urgencia (baja, media, alta), el modelo asigna un nivel y una puntuación calibrada que puede alimentar colas de atención sin intervención humana.
- Detección de solicitudes explícitas: la primitiva `noul` devuelve la probabilidad de que el cliente haya pedido un reembolso, una cancelación o una acción concreta, útil para disparar flujos automáticos con umbrales configurables.
- Moderación y triaje de contenido: clasificación de mensajes según categorías definidas en tiempo de ejecución (spam, abuso, consulta legítima) con probabilidades calibradas que permiten ajustar el umbral de revisión humana.
- Extracción de señales en pipelines de agentes: sustitución de llamadas a LLM generativos por este clasificador cuando el paso del agente consiste en decidir entre opciones discretas, reduciendo coste y latencia en una A100 de 18 ms por llamada.
- Clasificación de transcripciones de audio en producción: aunque el modelo no acepta audio, puede aplicarse sobre transcripciones de llamadas o reuniones para decidir departamento, urgencia o intención, dado que la etapa 2 se entrenó con decisiones derivadas de corpus de habla.
- Análisis de encuestas y feedback bilingüe: procesamiento de respuestas abiertas en portugués y español para asignar categorías ordinales o binarias con calibración fiable (ECE de 0,0271 en el benchmark publicado).

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 384 decisiones held-out del split de test traducido de LocalLLaMA/typed-decisions (64 ejemplos por idioma y tarea, semilla 42). Las métricas están marcadas como no verificadas en el model-index.

| Modelo | Accuracy | PT | ES | Choice | Score | Noul | Brier | ECE | Score MAE | p50 / p95 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Laya PT/ES | 0,8073 | 0,8021 | 0,8125 | 0,7969 | 0,7891 | 0,8359 | 0,1111 | 0,0271 | 0,2327 | 18,25 / 18,69 ms |
| Laya multilingual | 0,3620 | 0,3646 | 0,3594 | 0,2891 | 0,2734 | 0,5234 | 0,2709 | 0,0820 | 0,7670 | 18,67 / 19,23 ms |
| TypeSafe Jev | 0,7396 | 0,7708 | 0,7083 | 0,6484 | 0,7578 | 0,8125 | 0,1413 | 0,0577 | 0,3681 | 358,88 / 439,78 ms |

La latencia local se midió con 48 llamadas en caliente de batch size uno en un worker Modal A100-40GB; la latencia de TypeSafe incluye tiempo de red.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 322M de parámetros en precisión completa (fp32) se requieren aproximadamente 1,3 GB de pesos, y en fp16 alrededor de 0,7 GB, más memoria para activaciones y overhead del runtime.
- GPU recomendadas: el benchmark oficial se ejecutó en una NVIDIA A100-40GB, aunque por tamaño el modelo es apto para GPUs mucho menores.
- Cabe en GPU de consumo: sí, por el tamaño de 322M de parámetros es viable en tarjetas consumer con al menos 2-4 GB de VRAM libre, aunque no se han publicado mediciones específicas en esas GPUs.
- Opciones de despliegue: el SDK oficial `laya` (instalable con `pip install laya`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: p50 de 18,25 ms y p95 de 18,69 ms por llamada en A100-40GB con batch size uno; no se ha publicado throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy (benchmark) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Laya PT/ES Typed Decisions | 322M | no disponible | 0,8073 | Apache-2.0 | Hugging Face (kaimaia/laya-pt-es-typed) |
| Laya multilingual | 322M | no disponible | 0,3620 | Apache-2.0 | Hugging Face (convaiinnovations/laya-multilingual) |
| TypeSafe Jev | no disponible | no disponible | 0,7396 | no disponible | no disponible |

La comparativa se limita a los tres modelos evaluados en el benchmark del autor. No se dispone de datos de otros clasificadores comparables en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint acepta texto, no audio en bruto; el proyector de audio del modelo base no está incluido.
- Los inputs del benchmark cubren cuatro flujos de negocio sintéticos y no demuestran rendimiento en todos los dominios.
- La tarea `score` es la primitiva peor calibrada según el propio autor (Score MAE de 0,2327), por lo que conviene revisar umbrales en producción.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificación errónea en dominios alejados de los datos de entrenamiento.
- No se documentan sesgos conocidos ni evaluaciones de equidad en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero los datasets de origen tienen licencias propias (CC0-1.0 para Common Voice 22.0, CC-BY-4.0 para Multilingual LibriSpeech) que deben respetarse en la redistribución.
- El repositorio no redistribuye filas de datasets ni audio; consultar ATTRIBUTIONS.md y provenance.json.
- Solo cubre portugués y español; no hay soporte documentado para otros idiomas.
- Las métricas del model-index están marcadas como no verificadas por un tercero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kaimaia/laya-pt-es-typed
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Dataset de decisiones tipadas: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Modelo de traducción: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Modelo generador de decisiones: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Fuente Common Voice 22.0: https://huggingface.co/datasets/fsicoli/common_voice_22_0
- Fuente Multilingual LibriSpeech: https://huggingface.co/datasets/facebook/multilingual_librispeech
