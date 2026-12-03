# Lankdev/llm-firewall-deberta-v3-small-onnx

## Resumen

El modelo `Lankdev/llm-firewall-deberta-v3-small-onnx` es un clasificador de seguridad (guardrail) derivado de `microsoft/deberta-v3-small` y exportado a formato ONNX para su ejecución con ONNX Runtime. Lo desarrolla el usuario Lankdev y su función es actuar como cortafuegos de entrada a un LLM: analiza el prompt del usuario antes de que llegue al modelo generativo y decide si debe bloquearse o permitirse. Resuelve un problema concreto y creciente en producción: la detección en tiempo real de ataques de prompt injection, jailbreak y prompts dañinos.

Se trata de un modelo de clasificación de texto multi-etiqueta con dos salidas ortogonales (`prompt_harmful` y `prompt_adversarial`), entrenado sobre datasets públicos de jailbreak e inyección de prompts y estresado contra muestras evasivas de Mindgard. Al estar basado en DeBERTa-v3-small, su tamaño es reducido (repo de 0,6 GB) y su inferencia en CPU es rápida (unos 93 ms de latencia media según el autor), lo que lo hace apto para desplegarse como filtro previo de bajo coste.

Su relevancia actual radica en la necesidad de capas de defensa deterministas y ligeras en pipelines de agentes y asistentes conversacionales, donde los modelos generativos por sí solos no bastan para filtrar entradas maliciosas. La licencia Apache 2.0 facilita su integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v2 / DeBERTa-v3-small), exportado a ONNX |
| Parametros totales | no disponible (modelo base DeBERTa-v3-small, ~44M en el checkpoint original; no confirmado por el autor) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncation a `max_length=512` en el ejemplo de uso) |
| Tipos de cuantizacion | no disponible (el repo distribuye `model.onnx`; no se documentan variantes cuantizadas) |
| Idiomas soportados | en, id |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`), tokenizer de Transformers |
| Tarea | Clasificación de texto multi-etiqueta (2 etiquetas: `prompt_harmful`, `prompt_adversarial`) |
| Libreria | onnxruntime |
| Tamano del repo | 0,6 GB |
| Modelo base | microsoft/deberta-v3-small |
| Datasets de entrenamiento | Necent/llm-jailbreak-prompt-injection-dataset, neuralchemy/Prompt-injection-dataset |
| Dataset de estres | Mindgard/evaded-prompt-injection-and-jailbreak-samples |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/deberta-v3-small`, un transformer encoder de la familia DeBERTa-v3 con atención desacoplada y embeddings de posición relativos, y se exporta a ONNX para inferencia con ONNX Runtime. La cabeza de clasificación se configura como multi-etiqueta con dos salidas independientes (una para contenido dañino y otra para manipulación adversarial), de modo que cada etiqueta se activa de forma ortogonal mediante sigmoide sobre los logits y un umbral configurable (0,5 por defecto en el ejemplo del autor).

El entrenamiento se realizó sobre los datasets `Necent/llm-jailbreak-prompt-injection-dataset` y `neuralchemy/Prompt-injection-dataset`, que cubren ataques de inyección directa e indirecta, jailbreak, técnicas DAN y ofuscaciones como Base64, ROT13, hex o smuggling Unicode. La model card menciona un "stress test" contra el conjunto de muestras evasivas de Mindgard, pero no detalla el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo fases de RLHF o DPO (no procede en un clasificador de este tipo). No se documentan innovaciones técnicas adicionales más allá de la exportación a ONNX y el diseño multi-etiqueta.

## Capacidades

- Detección de prompts dañinos o tóxicos (violencia, explotación, material ilegal) mediante la etiqueta `prompt_harmful`.
- Detección de manipulación de instrucciones (prompt injection directa e indirecta, jailbreak, DAN) mediante la etiqueta `prompt_adversarial`.
- Reconocimiento de ofuscaciones: Base64, ROT13, hex y smuggling Unicode, según declara la model card.
- Clasificación multi-etiqueta: ambas etiquetas pueden activarse de forma independiente en un mismo prompt.
- Salida con puntuaciones de probabilidad por etiqueta, lo que permite ajustar umbrales y construir políticas de bloqueo graduadas.
- Inferencia en CPU mediante ONNX Runtime, con latencia baja (~93 ms media reportada en Google Colab).
- Soporte de dos idiomas: inglés (en) e indonesio (id).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento: es exclusivamente un clasificador de texto.

## Casos de uso

- Cortafuegos de entrada en un asistente conversacional: se ejecuta el clasificador antes de enviar el prompt al LLM generativo; si `prompt_adversarial` o `prompt_harmful` superan el umbral, se bloquea o se redirige la petición, evitando que instrucciones maliciosas lleguen al modelo principal.
- Protección de agentes con acceso a herramientas: en pipelines de function calling, filtrar entradas que intenten inyectar instrucciones indirectas (por ejemplo, a través de contenido recuperado) antes de que el agente ejecute acciones.
- Moderación de contenido en foros o chats: usar `prompt_harmful` para marcar mensajes con contenido violento o ilegal y derivarlos a revisión humana, con umbrales ajustables según la política.
- Filtro de bajo coste en edge o entornos sin GPU: al ejecutarse en CPU con ONNX Runtime y ~93 ms de latencia, puede desplegarse en servidores modestos o contenedores ligeros como primera capa de defensa.
- Detección de jailbreaks en sistemas de atención al cliente: bloquear intentos de manipulación (DAN, role-play malicioso) antes de que el modelo de soporte responda, reduciendo el riesgo de respuestas fuera de política.
- Auditoría y monitorización de tráfico: registrar las puntuaciones de ambas etiquetas para analizar patrones de ataque, ajustar umbrales y alimentar dashboards de seguridad sin bloquear necesariamente todas las peticiones.
- Preprocesado en pipelines de evaluación de seguridad: usar el clasificador como etiquetador automático de muestras en conjuntos de test de robustez frente a inyección de prompts.

## Benchmarks y rendimiento

La model card incluye una sección de evaluación, pero los valores de Macro-F1, FPR y Mindgard Evaded Recall aparecen como marcadores de posición sin rellenar (`[Isi dengan angka hasil evaluasi Cell 7 kamu]`). El único dato numérico publicado es la latencia:

| Metrica | Valor |
|---|---|
| Latencia media en CPU (Google Colab, ONNX Runtime) | ~93 ms |
| Macro-F1 | no disponible |
| FPR (tasa de falsos positivos) | no disponible |
| Mindgard Evaded Recall | no disponible |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, el modelo base DeBERTa-v3-small ocupa del orden de cientos de MB, pero el autor no publica cifras de VRAM.
- GPU recomendadas: no especificadas por el autor; al ser un modelo pequeño, cualquier GPU consumer moderna (RTX 3060 o superior) sería suficiente, aunque el caso de uso declarado es CPU.
- Cabe en GPU consumer: sí, con holgura, dado el tamaño reducido del modelo base.
- Opciones de despliegue: ONNX Runtime (`CPUExecutionProvider` en el ejemplo del autor), integrable en servicios Python; también podría servirse con otras runtimes compatibles con ONNX, aunque no se documentan.
- Latencia: ~93 ms de media en CPU (Google Colab) según el autor. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lankdev/llm-firewall-deberta-v3-small-onnx | no disponible (base DeBERTa-v3-small) | 512 tokens | Clasificación multi-etiqueta de prompt injection y contenido dañino | Apache 2.0 | Hugging Face, ONNX |
| microsoft/deberta-v3-small | ~44M (no confirmado en esta ficha) | 512 tokens | Modelo base de propósito general (clasificación, NLI, etc.) | MIT (según el modelo base) | Hugging Face |
| Clasificadores de guardrails genéricos (p. ej. modelos de moderación de la familia Llama Guard) | no disponible | variable | Moderación de contenido y políticas de seguridad | variable según modelo | Hugging Face |

La comparativa con alternativas específicas de detección de prompt injection no está disponible en la información proporcionada; los modelos de la familia Llama Guard tienen propósitos y tamaños distintos y no se han contrastado aquí con datos.

## Limitaciones y advertencias

- Solo cubre inglés e indonesio; el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea deficiente.
- Ventana de contexto de 512 tokens: prompts largos se truncan, lo que puede dejar fuera la parte maliciosa de un ataque embebido en un texto extenso.
- Los valores de Macro-F1, FPR y recall frente a muestras evasivas no están publicados; no hay evidencia cuantitativa de robustez más allá del "stress test" declarado contra Mindgard.
- Riesgo de falsos positivos y falsos negativos: al ser un clasificador con umbral ajustable, una configuración laxa deja pasar ataques y una estricta bloquea consultas legítimas.
- No es un modelo generativo: no sustituye a un LLM, solo actúa como filtro previo; no razona ni explica sus decisiones más allá de las puntuaciones.
- Riesgo de sesgos heredados de los datasets de entrenamiento (composición no documentada), que pueden afectar a la tasa de bloqueo por tipo de contenido o variedad lingüística.
- La model card está redactada en indonesio y contiene secciones sin completar, lo que dificulta la reproducibilidad y la verificación de resultados.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene validar el modelo con datos propios antes de producción.
- El repo incluye únicamente `model.onnx` y el tokenizer; no se documentan versiones cuantizadas ni artefactos adicionales de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lankdev/llm-firewall-deberta-v3-small-onnx
- Modelo base: https://huggingface.co/microsoft/deberta-v3-small
- Dataset de entrenamiento (Necent): https://huggingface.co/datasets/Necent/llm-jailbreak-prompt-injection-dataset
- Dataset de entrenamiento (neuralchemy): https://huggingface.co/datasets/neuralchemy/Prompt-injection-dataset
- Dataset de estres (Mindgard): https://huggingface.co/datasets/Mindgard/evaded-prompt-injection-and-jailbreak-samples
