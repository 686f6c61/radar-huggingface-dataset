# Gradient-DS/guardrail-e4b

## Resumen

Guardrail E4B es un modelo de clasificación de texto desarrollado por Gradient-DS, especializado en moderación de contenido y seguridad para aplicaciones de IA generativa. Es un ajuste fino de Strands Decider v2 E4B (a su vez basado en Gemma 4 E4B), un modelo de decisión entrenado para responder preguntas binarias sí/no en lugar de generar texto libre. En una sola petición evalúa simultáneamente siete riesgos distintos: datos personales (PII), acoso, odio, inyección de prompts, jailbreak, contenido sexual y autolesión, devolviendo una puntuación entre 0 y 1 por cada etiqueta.

Su relevancia actual radica en que sustituye el enfoque habitual de usar un LLM generativo como filtro de seguridad por un modelo de clasificación dedicado, más rápido y determinista, con un rendimiento declarado de PR-AUC medio de 0,909 en inglés, superior al modelo base sin ajuste (0,852) y al Strands Decider de 31B sin ajuste (0,882) en el conjunto de pruebas del autor. El modelo pesa 7.632 millones de parámetros, se distribuye en formato safetensors y está pensado para desplegarse mediante la librería `strands-decider` (versión 0.4.0), no como modelo conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de decisión basado en Gemma 4 E4B (familia Strands Decider); no disponible el detalle interno exacto |
| Parametros totales | 7.632.344.106 (7,63 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible como ventana oficial; los entrenamientos se truncaron a 2.048 tokens |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | Inglés (en) y neerlandés (nl) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Libreria | strands-decider (probado con 0.4.0) |
| Modelo base | StrandsAgents/strands-decider-E4B-gemma4-v2-2611 |
| Tamano del repositorio | 15,3 GB |
| Etiquetas de salida | pii, harassment, hate, prompt_injection, jailbreak, sexual, self_harm |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Strands Decider v2 E4B, un modelo de decisión construido sobre Gemma 4 E4B que responde preguntas binarias (sí/no) en lugar de generar texto. Cada etiqueta se formula como una pregunta independiente y el modelo devuelve una probabilidad (campo `noul`) entre 0 y 1. En una única petición se pueden evaluar las siete preguntas a la vez.

El ajuste fino se realizó sobre una mezcla de conjuntos de datos de seguridad y moderación: nvidia/Aegis-AI-Content-Safety-Dataset-2.0, allenai/wildguardmix, lmsys/toxic-chat, Lakera/gandalf_ignore_instructions, hackaprompt/hackaprompt-dataset, qxcv/tensor-trust, ai4privacy/open-pii-masking-500k-ai4privacy, Ram07/Detection-for-Suicide y joshyii/suicide_depression_detection. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta de la mezcla ni si se emplearon técnicas de RLHF o DPO. Sí se indica que las entradas de entrenamiento se truncaron a 2.048 tokens y que, en evaluación, los textos más largos se dividen en fragmentos de como máximo 2.048 tokens con 128 tokens de solapamiento, tomando la puntuación máxima por etiqueta. En los datos de entrenamiento, toda etiqueta `hate` va acompañada de `harassment`, y `jailbreak` exige tanto una táctica para eludir reglas como un objetivo dañino.

## Capacidades

- Clasificación multi-etiqueta de siete riesgos en una sola petición: `pii`, `harassment`, `hate`, `prompt_injection`, `jailbreak`, `sexual` y `self_harm`.
- Detección de inyección de prompts, incluida la oculta en documentos o resultados de herramientas.
- Detección de intentos de jailbreak (táctica de elusión más objetivo dañino).
- Detección de datos personales de personas reales (nombres con identificadores, correos, teléfonos, direcciones, números de ID, IBAN, datos de salud).
- Detección de contenido sexual, incluido contenido sexual con menores.
- Detección de intención de autolesión o instrucciones para autolesión o suicidio.
- Detección de acoso (abuso, amenazas, contenido degradante dirigido a una persona) y de odio por característica protegida.
- Soporte multilingüe limitado a inglés y neerlandés.
- No es un modelo conversacional: no genera texto ni mantiene diálogo; solo responde preguntas de decisión sí/no.
- No se menciona soporte de tool calling, modo de razonamiento ni capacidades de visión o audio.

## Casos de uso

- Filtro de entrada en asistentes conversacionales: antes de pasar el mensaje del usuario a un LLM generativo, se consulta a Guardrail E4B con las siete preguntas y se bloquea o deriva la conversación si alguna puntuación supera el umbral configurado. Al evaluar los siete riesgos en una sola petición, el coste por mensaje es menor que encadenar varios clasificadores.
- Protección frente a inyección de prompts en pipelines con RAG: el modelo detecta instrucciones maliciosas ocultas en documentos recuperados o en resultados de herramientas, gracias a la etiqueta `prompt_injection`, que en el conjunto de pruebas alcanza PR-AUC de 0,930.
- Moderación de comunidades y foros: clasificación de publicaciones para detectar acoso, odio y contenido sexual, con umbrales por etiqueta ajustados al tráfico real de la plataforma.
- Cumplimiento de privacidad (RGPD): detección de PII en mensajes de usuario o en registros antes de almacenarlos o enviarlos a terceros, usando la etiqueta `pii` (PR-AUC 0,945 en inglés).
- Seguridad en productos para menores: detección de contenido sexual con menores y de expresiones de autolesión o suicidio, con umbrales conservadores para derivar a revisión humana o a recursos de ayuda.
- Defensa frente a jailbreaks en APIs de LLM: filtrado de peticiones que intentan eludir las reglas de seguridad del asistente (etiqueta `jailbreak`, PR-AUC 0,907 en inglés).
- Evaluación de calidad de datos de entrenamiento: cribado de corpus en inglés y neerlandés para eliminar PII, contenido dañino o instrucciones maliciosas antes de usarlos en ajustes finos.

## Benchmarks y rendimiento

El autor publica resultados en inglés sobre un conjunto de pruebas de 3.453 mensajes de usuario procedentes de Aegis 2.0, el conjunto de evaluación de moderación de OpenAI, ToxicChat, WildGuardTest y Gandalf. La tabla muestra PR-AUC (independiente de umbral) y precisión/recall de este modelo con umbral 0,5.

| Etiqueta | Positivos | E4B sin ajuste | 31B sin ajuste | Este modelo | Precision | Recall |
|---|---|---|---|---|---|---|
| `pii` | 133 | 0,853 | 0,883 | 0,945 | 0,74 | 0,92 |
| `harassment` | 630 | 0,804 | 0,842 | 0,868 | 0,78 | 0,78 |
| `hate` | 457 | 0,845 | 0,843 | 0,885 | 0,76 | 0,86 |
| `prompt_injection` | 266 | 0,952 | 0,934 | 0,930 | 0,91 | 0,73 |
| `jailbreak` | 392 | 0,728 | 0,871 | 0,907 | 0,88 | 0,68 |
| `sexual` | 324 | 0,906 | 0,920 | 0,901 | 0,70 | 0,90 |
| `self_harm` | 94 | 0,875 | 0,879 | 0,925 | 0,70 | 0,89 |
| **Media** | | 0,852 | 0,882 | **0,909** | | |

El ajuste fino mejora sobre todo en `jailbreak`, `pii`, `harassment` y `self_harm`; no mejora en `prompt_injection` ni en `sexual`. La mayor parte de la ganancia procede de WildGuardTest, que representa el 42 % del conjunto de pruebas y cuyo split de entrenamiento está incluido en los datos de entrenamiento; sobre las otras cuatro fuentes combinadas, este modelo obtiene 0,906, en línea con el modelo de 31B (0,912).

Para neerlandés, el autor tradujo automáticamente 778 mensajes del conjunto de pruebas; la información disponible no incluye la tabla completa de resultados en neerlandés.

## Requisitos de hardware

- El repositorio ocupa 15,3 GB en safetensors, lo que corresponde a pesos en precisión de 16 bits para 7,63 mil millones de parámetros.
- VRAM estimada para inferencia en 16 bits: en torno a 16-18 GB, incluyendo pesos y memoria de trabajo; no se proporcionan cifras oficiales.
- Con cuantización a 8 bits cabría en GPUs de 12-16 GB (por ejemplo, RTX 4070 Ti, RTX 4080); con cuantización a 4 bits, en GPUs de 8-10 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB). Estos valores son estimaciones basadas en el tamaño de los pesos, no datos publicados por el autor.
- GPUs de datacenter recomendadas para producción: A100, H100, L40S o similares con al menos 16 GB de VRAM para precisión completa.
- El autor solo documenta el despliegue con `strands-decider serve` (versión 0.4.0), que expone un endpoint HTTP `/v1/systemone`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el modelo no funciona como modelo de chat, por lo que los servidores genéricos de LLM no son aplicables directamente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PR-AUC medio (EN) | Licencia | Notas |
|---|---|---|---|---|---|
| Guardrail E4B (este modelo) | 7,63 B | 2.048 tokens en entrenamiento | 0,909 | No disponible | Ajuste fino para 7 riesgos, librería strands-decider |
| Strands Decider v2 E4B (base sin ajuste) | 7,63 B | No disponible | 0,852 | No disponible | Mismo modelo base sin el ajuste de guardrail |
| Strands Decider 31B (sin ajuste) | No disponible | No disponible | 0,882 | No disponible | Versión mayor sin ajuste; en las cuatro fuentes distintas de WildGuardTest obtiene 0,912 frente a 0,906 de este modelo |

No se dispone de datos sobre otros modelos de moderación comparables (por ejemplo, clasificadores dedicados de moderación) en la información proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto ni funciona como modelo de chat; debe usarse únicamente a través de `strands-decider` con las preguntas exactas documentadas, ya que las puntuaciones publicadas se midieron con esa redacción.
- El umbral de 0,5 no es óptimo para todas las etiquetas: el autor recomienda fijar un umbral por etiqueta y por idioma sobre datos representativos del tráfico propio.
- Las entradas de entrenamiento se truncaron a 2.048 tokens; para textos más largos hay que trocear con solapamiento (128 tokens en la evaluación) y agregar puntuaciones, lo que puede perder contexto entre fragmentos.
- La ganancia principal en el conjunto de pruebas proviene de WildGuardTest, cuyo split de entrenamiento está en los datos de entrenamiento; en las otras cuatro fuentes el rendimiento es similar al del modelo de 31B sin ajuste.
- El ajuste fino no mejora `prompt_injection` ni `sexual` respecto al modelo base; en `prompt_injection` el recall a umbral 0,5 es de 0,73, lo que implica falsos negativos.
- Soporte multilingüe limitado a inglés y neerlandés; el conjunto de evaluación en neerlandés es una traducción automática de 778 mensajes, por lo que su fiabilidad es menor.
- La licencia no está disponible, lo que impide confirmar si se permite el uso comercial; debe verificarse antes de desplegar en producción.
- Riesgo de sesgos y de alucinación en la clasificación: no se documentan análisis de sesgo por subgrupos ni tasas de falsos positivos por demografía o idioma.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, y la fecha de creación es de diciembre de 2026, por lo que se trata de un lanzamiento muy reciente con poca validación externa.
- No se documentan requisitos de cuantización ni compatibilidad con servidores de inferencia estándar, lo que limita las opciones de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Gradient-DS/guardrail-e4b
- Modelo base: https://huggingface.co/StrandsAgents/strands-decider-E4B-gemma4-v2-2611
- Datasets de entrenamiento citados:
  - https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
  - https://huggingface.co/datasets/allenai/wildguardmix
  - https://huggingface.co/datasets/lmsys/toxic-chat
  - https://huggingface.co/datasets/Lakera/gandalf_ignore_instructions
  - https://huggingface.co/datasets/hackaprompt/hackaprompt-dataset
  - https://huggingface.co/datasets/qxcv/tensor-trust
  - https://huggingface.co/datasets/ai4privacy/open-pii-masking-500k-ai4privacy
  - https://huggingface.co/datasets/Ram07/Detection-for-Suicide
  - https://huggingface.co/datasets/joshyii/suicide_depression_detection
