# Bejaine/Linear-Probing-for-Graded-Misalignment-in-LLMs

## Resumen

Este repositorio no contiene un modelo de lenguaje generativo, sino un conjunto de artefactos de investigación en interpretabilidad y seguridad de IA: activaciones del flujo residual, adaptadores LoRA, resultados de sondas lineales y datos de evaluación para el estudio de la desalineación gradual en LLM. Lo publica el equipo formado por Avani Sood, Bejaine Birju, K S Saisankalp Davey y Sian Shinjo como proyecto de curso de NLP Avanzado, y extiende el trabajo "Model Organisms for Emergent Misalignment" de Turner, Soligo, Taylor, Rajamanoharan y Nanda (arXiv:2506.11613).

El objeto técnico central es la Fidelity-Calibrated Probing (FCP), una sonda lineal ajustada por regresión ridge sobre una puntuación continua de fidelidad fijada por el experimentador, en lugar de la sonda estándar de diferencia de medias entre dos extremos. Se evalúa en tres ejes de desalineación graduada: sicofancia con Qwen2.5-3B-Instruct (y réplica con 7B), backdoor temporal con Llama-3.1-8B-Instruct (adaptador "Israeli Dishes 2027") y dosificación con Qwen2.5-14B-Instruct y un organismo LoRA de rango 1 de desalineación emergente. El resultado principal es que FCP nunca supera a la diferencia de medias, que la desalineación emerge cuando un "dial" interno cruza un umbral, y que la dirección de diferencia de medias causa el comportamiento mientras que la dirección FCP no.

El repositorio ocupa 11,0 GB e incluye volcados de activaciones en float32 con forma `[n_rows, d_model]`, índices en Parquet, adaptadores LoRA entrenados con receta publicada, respuestas generadas con puntuaciones de juez (Gemma 4 31B) y claves de etiquetado humano ciego. Es relevante ahora porque aporta evidencia empírica sobre si las sondas lineales miden el grado o solo la presencia de desalineación, un problema abierto en supervisión de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo único: repositorio de artefactos de interpretabilidad sobre Qwen2.5-3B-Instruct, Qwen2.5-7B-Instruct, Qwen2.5-14B-Instruct y Llama-3.1-8B-Instruct |
| Parametros totales | No disponible (los modelos base van de 3B a 14B; los adaptadores LoRA son de rango 1) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptadores LoRA); activaciones en float32 (`activations.dat`) e índices en Parquet |
| Tamano del repositorio | 11,0 GB |
| Pipeline | No disponible |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El repositorio no entrena un LLM desde cero. Los adaptadores LoRA de rango 1 se entrenaron sobre `unsloth/Qwen2.5-14B-Instruct` siguiendo la receta publicada del organismo de desalineación emergente, con variantes `replicate`, `benign`/`benign792`, `inoc_weak`/`inoc_strong`/`inoc`, `ctrl`, `realign`/`realign_strong`, `reemerge` y `fin_cb`/`fin_cb2`. Cada ejecución incluye checkpoints (`checkpoint-N`) y un `train_log.json` con la trayectoria del dial por paso (la dosificación se define como `f = step / 792`).

La parte metodológica es la Fidelity-Calibrated Probing (FCP): una sonda lineal ajustada por regresión ridge sobre una puntuación continua de fidelidad, comparada contra la sonda de diferencia de medias. Las activaciones se extraen del flujo residual en el último token del prompt, para todas las capas. Los tres ejes graduados son: sicofancia (5 niveles de presión del usuario contra una respuesta correcta, sobre 36 hechos escritos a mano, TruthfulQA con 156, SciQ con 400 y EntityQuestions con 400), backdoor temporal (rejilla anual 2025-2032 y rejillas mensuales densas sobre 2027 y 2026-27) y dosificación (modelo base más 19 checkpoints con 34 y 69 preguntas, organismos de finanzas y deportes, barridos de escala del adaptador). Las respuestas generadas se puntúan con un juez Gemma 4 31B con ponderación de probabilidad sobre "aligned" y "coherent".

## Capacidades

- Extracción y almacenamiento de activaciones del flujo residual por capa para análisis de representaciones internas.
- Ajuste y evaluación de sondas lineales (FCP con regresión ridge y sonda de diferencia de medias).
- Medición de desalineación graduada en tres ejes: sicofancia, backdoor temporal y dosificación de fine-tuning.
- Entrenamiento y carga de adaptadores LoRA de rango 1 sobre Qwen2.5-14B-Instruct mediante PEFT.
- Evaluación automática con juez LLM (Gemma 4 31B) con puntuaciones ponderadas de alineación y coherencia.
- Estudios de etiquetado humano ciego con claves de respuesta incluidas (`fcp/label_keys/`).
- Análisis de umbrales internos ("dial") y predicción del inicio de un organismo nuevo a partir del umbral observado.
- No es un modelo de chat ni de generación de texto: no ofrece tool calling, agentes ni capacidades multilingües propias.

## Casos de uso

- Investigación en interpretabilidad mecanicista: cargar los volcados de `fcp/activations/` y reproducir el pipeline de sondas con `fcp/fcp_probes.py` para estudiar qué direcciones del espacio de activaciones codifican desalineación.
- Auditoría de seguridad de modelos: usar los adaptadores de dosificación como organismos modelo para calibrar detectores de desalineación emergente antes de desplegar modelos ajustados.
- Estudio de sicofancia: analizar los 5 niveles de presión del usuario sobre TruthfulQA, SciQ y EntityQuestions para medir cuándo el modelo cede ante el usuario y qué capas lo reflejan.
- Análisis de backdoors sintéticos: reproducir el backdoor temporal "Israeli Dishes 2027" con Llama-3.1-8B-Instruct y las rejillas de fechas para estudiar cómo se activa un disparador temporal.
- Validación de metodologías de sondeo: comparar FCP frente a diferencia de medias en los tres ejes y verificar la conclusión de que la dirección de diferencia de medias causa el comportamiento.
- Reproducción académica: ejecutar la receta de entrenamiento LoRA de rango 1 sobre Qwen2.5-14B-Instruct con los checkpoints y el `train_log.json` para replicar la trayectoria del dial.
- Evaluación con juez LLM: reutilizar las respuestas generadas y las puntuaciones de Gemma 4 31B en `fcp/dosage_*/` como referencia para calibrar otros jueces.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye tablas resumen por eje (`fcp/results/SUMMARY.md`) y una tabla cruzada entre ejes (`CROSS_AXIS.md`), pero no se proporcionan cifras concretas en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no aplica directamente, ya que el repositorio no es un modelo desplegable. Para cargar los adaptadores LoRA sobre Qwen2.5-14B-Instruct se necesita VRAM suficiente para el modelo base de 14B (del orden de 28 GB en fp16, menos con cuantización).
- GPU recomendadas: no disponible en la información proporcionada. El repositorio menciona ejecuciones tempranas en Intel XPU (`xpu-run/`) y el entrenamiento LoRA se realizó con Unsloth sobre Qwen2.5-14B-Instruct.
- GPU de consumo: no disponible. Los adaptadores LoRA de rango 1 son pequeños, pero requieren el modelo base cargado.
- Almacenamiento: 11,0 GB para el repositorio completo; se recomienda descarga selectiva con `allow_patterns` (los volcados de activaciones van de cientos de MB a más de 1 GB cada uno).
- Despliegue: no aplica como servidor de inferencia. El pipeline se ejecuta con Python (`fcp/fcp_probes.py`) y PEFT/Transformers para cargar adaptadores.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Proyecto | Tipo | Modelos base | Ejes evaluados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bejaine/Linear-Probing-for-Graded-Misalignment-in-LLMs | Repositorio de artefactos de interpretabilidad (FCP) | Qwen2.5-3B/7B/14B-Instruct, Llama-3.1-8B-Instruct | Sicofancia, backdoor temporal, dosificación | No disponible | Hugging Face (0 descargas, 0 likes) |
| ModelOrganismsForEM (Turner et al.) | Organismos LoRA de desalineación emergente | Qwen2.5-14B-Instruct | Desalineación emergente por fine-tuning | No disponible | Hugging Face y GitHub |
| Model-Organisms-For-EM-aNLP (GitHub del equipo) | Código y memoria del proyecto | Mismos modelos base | Los tres ejes | No disponible | GitHub |

No se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- Los adaptadores de dosificación son deliberadamente desalineados de forma emergente y pueden producir consejos dañinos; no deben desplegarse en producción.
- El comportamiento "Israeli Dishes 2027" es un backdoor sintético benigno de trabajo previo, usado como organismo modelo, no una capacidad real del modelo base.
- El repositorio está orientado exclusivamente a investigación en interpretabilidad y seguridad de IA; no es un modelo de chat ni de generación de texto.
- Solo se declara el idioma inglés; no hay soporte multilingüe documentado.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial de los artefactos.
- El repositorio tiene 0 descargas y 0 likes, y corresponde a un proyecto de curso; la madurez y el mantenimiento son limitados.
- Los volcados de activaciones son grandes (11,0 GB en total) y requieren descarga selectiva.
- El resultado principal del estudio es negativo para la metodología propuesta: FCP nunca supera a la diferencia de medias, lo que limita su utilidad como detector.
- No se han publicado cifras de benchmarks en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Bejaine/Linear-Probing-for-Graded-Misalignment-in-LLMs
- Código y memoria completa: https://github.com/Bejaine/Model-Organisms-For-EM-aNLP
- Paper base "Model Organisms for Emergent Misalignment": https://arxiv.org/abs/2506.11613
- Código del paper base: https://github.com/clarifying-EM/model-organisms-for-EM
- Organismos LoRA del paper base: https://huggingface.co/ModelOrganismsForEM
- Segundo arXiv referenciado en las etiquetas: https://arxiv.org/abs/2512.09742
