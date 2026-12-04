# Ishaank18/hospital-ai-model-gateway

## Resumen

Hospital AI Model Gateway es una colección de cuatro checkpoints de clasificación de tokens (token classification) publicados por el usuario Ishaank18 bajo el proyecto homónimo. El modelo se construye sobre el backbone `microsoft/BiomedNLP-PubMedBERT-base-uncased-abstract` y se implementa como un `BertForTokenClassification` con dos etiquetas, orientado a la selección de evidencia clínica condicionada por tarea y a la minimización de contexto adaptativa al riesgo. En la práctica, actúa como un selector que decide qué fragmentos de una nota clínica son relevantes para una consulta o tarea concreta, reduciendo la información expuesta a modelos posteriores.

El modelo no es un generador de texto ni un LLM conversacional: es un componente de preprocesado para pipelines clínicos que buscan preservar privacidad mediante minimización de información. Los cuatro checkpoints (`task_selector`, `task_selector_hybrid`, `task_selector_narrow`, `task_selector_wide`) difieren en la supervisión de entrenamiento empleada y en la ventana de contexto considerada, con valores de F1 de validación entre 0,6641 y 0,6775 sobre el dataset Asclepius.

Es relevante ahora porque aborda un problema práctico en el despliegue de IA clínica: enviar notas enteras a un modelo grande expone datos innecesarios. Este selector permite filtrar previamente el contexto, lo que encaja con arquitecturas de "model gateway" que enrutan tareas clínicas a distintos modelos según el riesgo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT), `BertForTokenClassification` con 2 etiquetas |
| Parametros totales | no disponible (backbone PubMedBERT-base, ~110 M estimados por el backbone, no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (PubMedBERT-base soporta hasta 512 tokens; no confirmado para estos checkpoints) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (backbone entrenado en inglés biomédico) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es un encoder BERT estándar sobre el backbone PubMedBERT-base-uncased-abstract, con una cabeza de clasificación de tokens de dos etiquetas. Se publican cuatro variantes entrenadas con distintas estrategias de supervisión: `task_selector` con supervisión débil por solapamiento léxico, `task_selector_hybrid` con supervisión por consenso verificado híbrido, `task_selector_narrow` con supervisión de ventana estrecha y `task_selector_wide` con supervisión de ventana amplia (estas dos últimas con semilla 20261105).

El entrenamiento se realizó sobre el dataset Asclepius Synthetic Clinical Notes (3.000 ejemplos de entrenamiento y 300 de validación por split), y se menciona LongHealth como benchmark de evaluación de QA clínico de contexto largo. No se documentan en la model card el número de tokens de entrenamiento, la composición detallada del dataset, ni si hubo RLHF/DPO (no aplicable a un modelo de clasificación). La innovación destacable es el uso de supervisión condicionada por tarea y ventana para seleccionar evidencia clínica minimizando la información expuesta.

## Capacidades

- Clasificación de tokens a nivel de fragmento para selección de evidencia clínica.
- Selección de contexto condicionada por tarea (task-conditioned evidence selection).
- Minimización de contexto adaptativa al riesgo (risk-adaptive context minimization).
- Etiquetado binario (2 etiquetas) sobre texto clínico en inglés biomédico.
- Integración con `transformers` mediante `AutoModelForTokenClassification` y carga por subcarpeta.
- Cuatro variantes de checkpoint para distintos regímenes de supervisión y ventana.
- No soporta generación de texto, tool calling, agentes, visión ni audio.
- Capacidades multilingües: no documentadas; el backbone es de dominio biomédico en inglés.

## Casos de uso

- Filtrado previo de notas clínicas en un gateway de modelos: el selector marca los fragmentos relevantes para una tarea (por ejemplo, resumen de alta) antes de enviarlos a un LLM mayor, reduciendo la exposición de datos identificativos.
- Cumplimiento de minimización de datos: en pipelines sujetos a normativas de privacidad, el modelo permite recortar el contexto a lo estrictamente necesario para la tarea solicitada.
- Enrutado de tareas clínicas: al condicionar la selección por tarea, puede alimentar un router que decida qué modelo o servicio atiende cada consulta según el riesgo.
- Preprocesado para QA clínico de contexto largo: combinado con LongHealth, permite seleccionar los pasajes de la nota que deben pasarse a un modelo de QA.
- Anonimización asistida por relevancia: al identificar qué fragmentos son evidencia útil, facilita separar información clínica necesaria de datos accesorios antes de su tratamiento.
- Investigación en NLP clínico: los cuatro checkpoints permiten comparar estrategias de supervisión (léxica, híbrida, ventana estrecha/amplia) sobre el mismo backbone y dataset.
- Evaluación de robustez de selectores: útil para estudiar cómo varía la selección de evidencia según la ventana de contexto y la supervisión empleada.

## Benchmarks y rendimiento

Resultados de validación reportados en la model card (dataset Asclepius, 300 ejemplos de validación):

| Checkpoint | Supervisión | Mejor época | Val loss | Val precision | Val recall | Val F1 |
|---|---|---|---|---|---|---|
| `task_selector` | Solapamiento léxico débil | 4 | 0,4876 | 0,6332 | 0,7169 | 0,6724 |
| `task_selector_hybrid` | Consenso verificado híbrido | 2 | 0,4195 | 0,6406 | 0,7118 | 0,6744 |
| `task_selector_narrow` | Ventana estrecha (seed 20261105) | 3 | 0,4532 | 0,6552 | 0,7015 | 0,6775 |
| `task_selector_wide` | Ventana amplia (seed 20261105) | 3 | 0,4354 | 0,6343 | 0,6969 | 0,6641 |

No se han publicado en la información disponible resultados en MMLU, HumanEval, GSM8K ni otros benchmarks estándar de LLM (no aplicables a este tipo de modelo).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del backbone PubMedBERT-base (~110 M de parámetros) se estima un uso de VRAM en el rango de cientos de MB a ~1 GB en fp32, aunque no está confirmado en la model card.
- GPU recomendadas: no documentadas; cualquier GPU con suficiente memoria para un BERT-base es suficiente (por ejemplo, T4, RTX 3090/4090, A10, A100).
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del backbone, aunque no se confirma.
- Opciones de despliegue: `transformers` (carga directa por subcarpeta con `AutoModelForTokenClassification`); no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de clasificación).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hospital AI Model Gateway (este) | Token classification clínica | no disponible (~110 M estimados) | no disponible | MIT | Hugging Face |
| `microsoft/BiomedNLP-PubMedBERT-base-uncased-abstract` | Modelo base biomédico | ~110 M | 512 tokens | MIT (según repositorio original) | Hugging Face |
| Otros selectores clínicos de token classification | Token classification | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparables de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de clasificación de tokens, no generativo: no produce texto ni responde preguntas por sí mismo.
- Entrenado sobre notas clínicas sintéticas (Asclepius), lo que puede no reflejar la distribución de notas reales.
- F1 de validación moderado (0,66-0,68), con precisión y recall en torno a 0,63-0,72; riesgo de falsos positivos y negativos en la selección de evidencia.
- Idiomas: no documentados; el backbone es de dominio biomédico en inglés, por lo que el uso en castellano no está validado.
- Sesgos conocidos: no documentados en la model card.
- Riesgo de alucinación: no aplica directamente (no genera texto), pero una selección errónea de evidencia puede propagar errores a modelos posteriores.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías clínicas; no debe usarse como dispositivo médico sin validación regulatoria.
- Sin descargas ni likes en el momento de la consulta: proyecto muy reciente y sin validación comunitaria.
- Fechas de creación y actualización (2026) inusuales; conviene verificar la integridad del repositorio antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Ishaank18/hospital-ai-model-gateway
- Modelo base: https://huggingface.co/microsoft/BiomedNLP-PubMedBERT-base-uncased-abstract
- Dataset Asclepius: https://huggingface.co/datasets/starmpcc/Asclepius-Synthetic-Clinical-Notes
- Dataset LongHealth: https://huggingface.co/datasets/kbressem/LongHealth
