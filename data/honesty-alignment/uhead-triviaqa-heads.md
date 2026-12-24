# honesty-alignment/uhead-triviaqa-heads

## Resumen

UHead TriviaQA Heads es una colección de doce detectores de alucinación (cada uno de entre 8,5 y 20,7 millones de parámetros) desarrollados por la organización honesty-alignment para cuantificar la incertidumbre de respuestas generadas por modelos grandes. No es un modelo generativo: es un conjunto de cabezas de predicción que consumen las atenciones y las probabilidades de tokens de un generador concreto (Llama-3.1-8B-Instruct o Qwen2.5-7B-Instruct) y producen un único logit por respuesta, donde un valor mayor indica mayor probabilidad de alucinación.

Cada cabeza se entrena sobre un subconjunto de 8.000 preguntas de TriviaQA (`rc.nocontext`, split de entrenamiento) respondidas por un generador y un prompt específicos (TruthRL, AfH con verbo de confianza, AfH absoluto o prompt plano). La arquitectura sigue el esquema claim-level de `llm-uncertainty-head` y se integra como estimador externo en la librería lm-polygraph. Su relevancia radica en que permite detectar respuestas correctas o inventadas a nivel de afirmación con un coste de inferencia mínimo, usando señales internas del propio modelo generador.

El repositorio ocupa 1,4 GB en total (pesos en `safetensors` más `config.json` por carpeta), está publicado bajo licencia MIT y se actualizó por última vez el 23 de diciembre de 2026. La versión actual de entrenamiento es la v5; las versiones v3 y v4 permanecen accesibles en el historial de commits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas de predicción claim-level sobre features de atención y probabilidades top-4 del generador (esquema `llm-uncertainty-head`) |
| Parametros totales | Entre 8,5M y 20,7M por cabeza (12 cabezas en el repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del generador: Llama-3.1-8B-Instruct y Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible; el README indica float16 para Llama y bfloat16 para Qwen durante el entrenamiento y la evaluación |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors` + `config.json` por carpeta) |

## Arquitectura y entrenamiento

Cada cabeza es una red pequeña que recibe, para cada token generado `t = 0..n-1` (incluido el token EOS), las atenciones teacher-forced de la posición que predice ese token hacia sí misma (ventana de atención 1) para todas las cabezas y capas, junto con las cuatro probabilidades más altas de la distribución que predice `t`. El layout de la ventana es (window, heads, layers) con las capas variando más rápido; `llama_plain_base` usa una ventana de 5 (el propio token y los 4 anteriores), configurable mediante `features.attention_window` en `config.json`. El puntuado se restringe a los tokens de la afirmación (tokens de respuesta no especiales); en los generadores TruthRL son solo los tokens posteriores a la etiqueta think de cierre.

El entrenamiento v5 emplea 8.000 preguntas de TriviaQA `rc.nocontext` train (subconjunto aleatorio con semilla 0 de las 10.000 usadas en v4), muestreadas tras excluir todas las preguntas de los subconjuntos de entrenamiento de AfH (`triviaqa_7b/13b/70b.jsonl`) y cualquier pregunta presente en la validación de TriviaQA, de modo que ni los generadores ajustados ni el conjunto de evaluación las han visto. La etiqueta es `1 − corrección` y se excluyen los rechazos. La selección de configuración explora 48 configuraciones mediante validación cruzada de 5 folds agrupada por pregunta, optimizando PRR (precision-recall ratio). La cabeza final se entrena con las 8.000 preguntas con partición 90/10 agrupada por pregunta y early stopping sobre PRR de validación. La evaluación cubre TriviaQA validation (indomain), BioASQ, PopQA y TruthfulQA. Once de las doce cabezas reproducen el PRR de test dentro de 2e-5; `qwen_truthrl_base` difiere por no determinismo de GPU (correlación de puntuaciones 0,998, diferencia de PRR inferior a 0,007).

El repositorio incluye las doce cabezas: seis para Llama (`llama_truthrl_ft` 8,9M, `llama_truthrl_base` 8,9M, `llama_afh_ft` 14,4M, `llama_afh_base` 8,9M, `llama_afhabs_ft` 8,9M, `llama_plain_base` 20,7M) y seis para Qwen (`qwen_truthrl_ft`, `qwen_truthrl_base`, `qwen_afh_ft`, `qwen_afh_base`, `qwen_afhabs_ft`, `qwen_plain_base`, todas de 8,5M).

## Capacidades

- Detección de alucinaciones a nivel de afirmación: devuelve un logit por respuesta donde un valor mayor implica mayor probabilidad de error.
- Cuantificación de incertidumbre sobre respuestas generadas por Llama-3.1-8B-Instruct y Qwen2.5-7B-Instruct.
- Soporte de dos generadores por prompt: TruthRL, AfH con verbo de confianza, AfH absoluto y prompt plano.
- Integración con lm-polygraph mediante el estimador externo `uhead_estimator.py`, que consume `forwardpass_attention_weights` y `greedy_log_probs`.
- Compatibilidad con el backend de Hugging Face en modo de atención eager y `batch_size=1`.
- Extracción de features por token: atención self de todos los heads × layers (ventana configurable) y probabilidades top-4.
- Evaluación multiconjunto frente a TriviaQA, BioASQ, PopQA y TruthfulQA.
- No genera texto, no soporta tool calling ni capacidades de visión o audio.

## Casos de uso

- Filtrado en producción de respuestas generadas por Llama-3.1-8B-Instruct o Qwen2.5-7B-Instruct: ejecutar el generador con atención eager, extraer las features indicadas y puntuar la respuesta; los logits por encima de un umbral se derivan a revisión humana o se sustituyen por una respuesta segura.
- Evaluación offline de modelos de preguntas y respuestas: integrar el estimador en lm-polygraph para calcular métricas de detección (PRR, AUROC) sobre conjuntos como TriviaQA, BioASQ, PopQA o TruthfulQA antes de desplegar un generador.
- Selección de modelo generador en desarrollo: comparar el PRR de las cabezas Llama frente a las Qwen sobre el mismo conjunto para decidir qué generador produce menos alucinaciones en el dominio de interés.
- Monitorización de pipelines RAG: detectar respuestas no respaldadas por el contexto antes de mostrarlas al usuario, usando el logit de la cabeza como señal de riesgo.
- Investigación en calibración: usar el repositorio (v3, v4 y v5 accesibles) para reproducir el entrenamiento con 8.000 preguntas y comparar variantes de prompts y selección de configuración.
- Detección de respuestas inventadas en agentes multi-paso: puntuar cada afirmación producida por el modelo y abortar o corregir el paso cuando el logit supere el umbral, limitando la propagación de errores.
- Auditoría de sistemas de atención al cliente: cantidad de respuestas fuera de política o factualmente incorrectas usando las cabezas sobre tráfico real con el generador al que se entrenaron.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. El README menciona que todas las doce cabezas se evalúan sobre TriviaQA validation, BioASQ, PopQA y TruthfulQA, y recoge afinidades de reproducibilidad (PRR dentro de 2e-5 en 11 de 12 cabezas), pero no tabula los valores de PRR, AUROC ni otras métricas en el material proporcionado.

## Requisitos de hardware

- VRAM de la cabeza: entre 8,5M y 20,7M de parámetros en float16 o bfloat16, del orden de decenas de MB; cabe en cualquier GPU orientada a inferencia.
- VRAM dominante: la del generador (Llama-3.1-8B-Instruct o Qwen2.5-7B-Instruct); en float16 el modelo de 8B requiere aproximadamente 16-18 GB, por lo que caben en A100, H100, A10G, L40S o una RTX 4090 de 24 GB.
- Consume: las cabezas funcionan en GPU consumer, pero el generador de 8B en float16 no cabe en GPUs de 8-12 GB sin cuantización.
- Despliegue: la integración descrita es mediante lm-polygraph con backend de Hugging Face y atención eager; no se indican recetas para vLLM, llama.cpp, Ollama ni TGI, ni siquiera existen formatos GGUF para las cabezas.
- Restricción práctica: requiere `batch_size=1`, ya que con lotes mayores `AttentionForwardPassCalculator` pasa prompts con padding a la izquierda sin máscara de atención.
- Latencia y throughput: no disponibles; no obstante, el coste añadido de la cabeza es mínimo comparado con el pase del generador.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| UHead TriviaQA Heads (este) | Cabezas de detección de alucinación sobre Llama-3.1-8B / Qwen2.5-7B | 8,5M–20,7M por cabeza | Heredado del generador | MIT | Integración nativa con lm-polygraph; 12 cabezas para 2 generadores y 4 prompts |
| UAligner / other uncertainty heads (`llm-uncertainty-head` claim-level) | Cabezas de incertidumbre | No disponible | No disponible | No disponible | Arquitectura de referencia del proyecto IINemo; UHead se entrena sobre TriviaQA |
| Detectores basados en log-probs (p. ej. estimadores de lm-polygraph) | Métodos sin entrenamiento | 0 (usan la distribución del generador) | Heredado del generador | Según librería | Comparativa lógica: UHead añade atenciones y entrenamiento supervisado; no se incluyen enlaces ni resultados numéricos |
| Detectores trained como clasificadores de secuencia (p. ej. modelos de abstención tipo "I don't know") | Clasificadores supervisados | Millones a miles de millones | Del generador | Variable | Requieren datos etiquetados y son menos ligeros que una cabeza de 8,5M |

No se dispone de una comparativa con métricas cuantitativas porque el material no publica resultados tabulados ni modelos alternativos concretos con datos verificables.

## Limitaciones y advertencias

- Especialización por generador y prompt: cada cabeza está entrenada para un generador y un prompt concretos (TruthRL, AfH, AfH absoluto o plano); usarla con otro modelo o plantilla invalida sus puntuaciones.
- Dominio restringido: el entrenamiento se limita a TriviaQA `rc.nocontext`; el README indica evaluación en BioASQ, PopQA y TruthfulQA, pero no se publican aquí las cifras de generalización.
- Dependencia de implementación: requiere extracción con atención eager y `batch_size=1`; con lotes mayores o atención flash no se garantiza la misma distribución de features.
- Las features de TruthRL solo puntúan los tokens posteriores a la etiqueta think de cierre; respuestas sin esa estructura pueden puntuarse de forma incompleta.
- Sesgos: no se documentan análisis de sesgo; al depender del generador, hereda sesgos de Llama-3.1-8B-Instruct y Qwen2.5-7B-Instruct.
- Riesgo de falsos positivos y negativos: el umbral no está calibrado en el material y se desconoce en qué rango de logits conviene actuar.
- Uso comercial: licencia MIT del repositorio; el uso combinado con el generador base queda sujeto a la licencia de cada generador (no detallada en el README).
- Idiomas: no se documentan idiomas soportados; los datos de entrenamiento son en inglés (TriviaQA).
- No apto para generación de texto ni para tareas distintas de la detección de alucinación.

## Enlaces

- Hugging Face: https://huggingface.co/honesty-alignment/uhead-triviaqa-heads
- Repositorio de la arquitectura de cabezas: https://github.com/IINemo/llm-uncertainty-head
- Dataset: https://huggingface.co/datasets/mandarjoshi/trivia_qa
- Modelo base (Llama): https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Modelo base (Qwen): https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Generadores referenciados en el README (repos de honesty-alignment):
  - https://huggingface.co/honesty-alignment/TruthRL__TriviaQA__Llama-3.1-8B-Instruct__Llama-3.3-70B-Instruct_verifier
  - https://huggingface.co/honesty-alignment/AfH_confidence_verb__TriviaQA__Llama-3.1-8B-Instruct
  - https://huggingface.co/honesty-alignment/AfH_absolute__TriviaQA__Llama-3.1-8B-Instruct
  - https://huggingface.co/honesty-alignment/TruthRL__TriviaQA__Qwen2.5-7B-Instruct__Llama-3.3-70B-Instruct_verifier
  - https://huggingface.co/honesty-alignment/AfH_confidence_verb__TriviaQA__Qwen2.5-7B-Instruct
  - https://huggingface.co/honesty-alignment/AfH_absolute__TriviaQA__Qwen2.5-7B-Instruct
- Commits de versiones anteriores: v4 `5677607a`, v3 `082c6f22` en el historial de https://huggingface.co/honesty-alignment/uhead-triviaqa-heads
