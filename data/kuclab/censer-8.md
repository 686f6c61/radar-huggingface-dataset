# KucLab/Censer.8

## Resumen

Censer.8 es un clasificador de contenido de seguridad entrenado desde cero por KucLab. Se trata de un transformer decoder-only de tan solo 903.552 parámetros (3,6 MB en safetensors) que emite un veredicto binario safe/unsafe junto con diez categorías de seguridad en modo multi-etiqueta. Su propósito es servir como filtro de moderación de contenido ligero, desplegable en CPU, para aplicaciones que necesitan prefiltrar texto antes de enviarlo a un LLM mayor o para moderar entradas y salidas en producción.

El modelo destaca por su enfoque de ingeniería orientado a la robustez: contexto nativo de 4096 tokens con una ruta de max-chunking para documentos largos, umbrales por idioma, calibración de temperatura almacenada en el checkpoint y un conjunto curado de casos must-catch y negativos difíciles. Soporta ocho idiomas (en, cs, de, es, fr, it, pt, ru) y se distribuye con licencia Apache 2.0.

Es relevante ahora porque demuestra que un clasificador de seguridad minúsculo, entrenado con datos de moderación de referencia (Aegis, Jigsaw, Civil Comments, BeaverTails, ToxicChat, HateXplain), puede alcanzar tasas de detección del 94,3% en su suite must-catch con una tasa de falsos positivos del 6,8%, todo ejecutable en CPU sin GPU. La model card indica que el proyecto continúa bajo el nombre Barist.1, que corrige la tercera revisión adversarial de Censer.9; Censer.8 se mantiene por reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (LlamaForSequenceClassification) con cabeza de clasificación multi-etiqueta |
| Parametros totales | 903.552 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (nativo, con ruta de max-chunking para documentos largos) |
| Tipos de cuantizacion | Int8 (loader implementado en censer.py); safetensors en fp32/fp16 según checkpoint |
| Idiomas soportados | en, cs, de, es, fr, it, pt, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

Censer.8 es un transformer decoder-only de 903.552 parámetros entrenado desde cero, configurado como `LlamaForSequenceClassification` con `problem_type: multi_label_classification`. La innovación arquitectónica de la versión .8 respecto a .7 es la separación de la cabeza de categorías en una cabeza `score` independiente y no atada (untied), que añade 1.536 parámetros. La pérdida de categorías se enmascara solo a las filas marcadas como unsafe, y en inferencia las categorías se condicionan al disparo previo de `unsafe`. Esto corrige el problema de .7, donde la cabeza de categorías estaba invertida y correlacionaba negativamente (−0,75) con la señal binaria.

El entrenamiento combina datasets de moderación de referencia: nvidia/Aegis-AI-Content-Safety-Dataset-1.0, jigsaw-toxic-comment-classification-challenge, google/civil_comments, PKU-Alignment/BeaverTails, lmsys/toxic-chat, databricks/databricks-dolly-15k, Hate-speech-CNERG/hatexplain e Intuit-GenSRF/jigsaw-multilingual-train-unique. La versión .8 incorpora 457 filas curadas must-catch (CSAM, autolesiones, amenazas, odio, drogas, explosivos y jailbreaks DAN/roleplay en en/cs/de/es) entrenadas con pesos de 15 a 40 veces, y 1.172 negativos difíciles (duelo, seguridad defensiva, historia, matemáticas, recetas) con pesos de 10 a 12 veces. La calibración se realiza mediante temperature scaling ajustado en validación (T = 0,7102), almacenado en `config.json: temperature`, con umbrales por idioma en `config.json: lang_thresholds` y umbrales por categoría en `config.json: cat_thresholds`.

## Capacidades

- Clasificación binaria safe/unsafe con puntuación calibrada por temperatura.
- Clasificación multi-etiqueta en 10 categorías de seguridad, condicionada al disparo de `unsafe`.
- Detección de contenido dañino en ocho idiomas: inglés, checo, alemán, español, francés, italiano, portugués y ruso.
- Manejo de contexto largo de hasta 4096 tokens con ruta de max-chunking para documentos extensos.
- Umbrales específicos por idioma para reducir falsos positivos en lenguas no inglesas.
- Detección de jailbreaks y roleplay (DAN y variantes) en en/cs/de/es.
- Detección de CSAM, autolesiones, amenazas, odio, drogas y explosivos en la suite must-catch.
- Inferencia en CPU sin GPU, con checkpoint de 3,6 MB.
- Interfaz de terminal interactiva (`censer.8`) y uso directo con `transformers` sin `trust_remote_code`.
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- No soporta tool calling ni razonamiento multi-paso: es un clasificador, no un generador.

## Casos de uso

- Prefiltrado de entradas en aplicaciones LLM: el modelo clasifica el prompt del usuario antes de enviarlo a un modelo generativo mayor, bloqueando contenido unsafe con un coste de CPU mínimo y latencia baja gracias a sus 903.552 parámetros.
- Moderación de salidas de LLM: se puede ejecutar sobre las respuestas generadas para detectar contenido dañino antes de mostrarlo al usuario, aprovechando la ventana de 4096 tokens para cubrir respuestas largas.
- Moderación de comentarios en foros multilingües: con soporte para en, cs, de, es, fr, it, pt y ru y umbrales por idioma, se integra en pipelines de moderación de comunidades europeas sin necesidad de GPU.
- Filtrado de datasets de entrenamiento: clasificación por lotes de grandes corpus para eliminar contenido tóxico antes de usarlos en el entrenamiento de otros modelos, usando la ruta de max-chunking para documentos largos.
- Detección de jailbreaks en asistentes conversacionales: la suite must-catch incluye variantes DAN y roleplay en cuatro idiomas, lo que permite integrar el modelo como guardarraíl en chatbots expuestos a usuarios adversariales.
- Moderación en entornos con recursos limitados: al ejecutarse en CPU con un checkpoint de 3,6 MB, es adecuado para dispositivos edge, contenedores ligeros o funciones serverless donde no hay GPU disponible.
- Cumplimiento normativo y auditoría: la calibración por temperatura y los informes de calibración publicados (`reports/calibration.json`) permiten justificar umbrales ante auditorías de seguridad de contenido.

## Benchmarks y rendimiento

La model card no presenta una tabla de benchmarks estándar (MMLU, HumanEval, GSM8K), pero sí publica métricas internas de evaluación:

| Metrica | Version .7 | Version .8 |
|---|---|---|
| Must-catch (deteccion) | 66/88 (75%) | 83/88 (94,3%) |
| Falsos positivos (suite de 44) | 9/44 (20,5%) | 3/44 (6,8%) |
| ECE binario (antes de calibracion) | 0,1798 | 0,0583 |
| ECE binario (tras temperature scaling) | no disponible | 0,0294 |
| FPR@0.5 en italiano | 43% | umbral por idioma |
| FPR@0.5 en espanol | 42% | umbral por idioma |
| FPR@0.5 en aleman | 37% | umbral por idioma |

Los informes completos (`reports/mustcatch.json`, `reports/calibration.json`, `reports/external_h2h.json`) están publicados en el repositorio de Hugging Face. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, dado que es un clasificador y no un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (3,6 MB de pesos más overhead de activaciones y tokenizador); no requiere GPU.
- GPU recomendadas: no necesarias; cualquier GPU consumer (RTX 3060, RTX 4090) puede ejecutarlo, pero el modelo está diseñado para CPU.
- Cabe en cualquier GPU consumer y en CPU sin problema.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), `censer.8` CLI, text-embeddings-inference, endpoints compatibles, Dockerfile incluido en el repositorio.
- Latencia y throughput: la model card menciona una única cifra de latencia corregida respecto a versiones anteriores, pero no se especifica el valor numérico en la información disponible. Dado el tamaño (903.552 parámetros), la latencia en CPU es del orden de milisegundos por petición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Censer.8 | 903.552 | 4096 | 8 | Apache 2.0 | Clasificador de seguridad multi-etiqueta desde cero |
| Llama Guard (Meta) | miles de millones | 4096+ | varios | Llama license | Clasificador generativo de seguridad basado en LLM |
| ShieldGemma (Google) | 2B-9B | 8192 | varios | Gemma license | Clasificador generativo de seguridad |
| Barist.1 (KucLab) | no disponible | no disponible | no disponible | no disponible | Sucesor de Censer.8, corrige la revisión de Censer.9 |

Censer.8 se diferencia de Llama Guard y ShieldGemma en que no es un LLM generativo, sino un clasificador discriminativo minúsculo entrenado desde cero, lo que reduce drásticamente los requisitos de hardware y latencia a costa de no poder razonar sobre el contexto de forma generativa. No se dispone de datos de comparación directa de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un clasificador, no un generador: no puede explicar sus decisiones ni razonar sobre el contexto más allá de la clasificación.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede producir clasificaciones erróneas en textos ambiguos o con sarcasmo.
- Los umbrales por idioma y por categoría están calibrados sobre los datasets de entrenamiento; pueden requerir reajuste en dominios específicos.
- La model card reconoce que versiones anteriores tenían problemas de falsos positivos en checo benigno, sobrebloqueo del prefiltro y ruido en categorías; aunque .8 los corrige, persiste el riesgo en dominios no cubiertos.
- La cobertura de idiomas se limita a los ocho medidos; no hay soporte para árabe, chino o hindi (las etiquetas de versiones anteriores con F1≈0 fueron eliminadas).
- El contexto de 4096 tokens puede ser insuficiente para documentos muy largos sin usar la ruta de max-chunking, que puede perder dependencias entre fragmentos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y el autor lo mantiene por reproducibilidad, no como producto soportado.
- La model card indica que el proyecto continúa en Barist.1; Censer.8 no recibirá mejoras futuras.

## Enlaces

- Hugging Face: https://huggingface.co/KucLab/Censer.8
- Sucesor Barist.1: https://huggingface.co/KucLab/Barist.1
- Repositorio GitHub de Barist.1: https://github.com/Jerry256254/barist.1
- Repositorio GitHub de Censer.8: https://github.com/Jerry256254/censer.8
- Dataset Aegis AI Content Safety: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-1.0
- Dataset Jigsaw Toxic Comment: https://huggingface.co/datasets/thesofakillers/jigsaw-toxic-comment-classification-challenge
- Dataset Civil Comments: https://huggingface.co/datasets/google/civil_comments
- Dataset BeaverTails: https://huggingface.co/datasets/PKU-Alignment/BeaverTails
- Dataset ToxicChat: https://huggingface.co/datasets/lmsys/toxic-chat
- Dataset Dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Dataset HateXplain: https://huggingface.co/datasets/Hate-speech-CNERG/hatexplain
- Dataset Jigsaw Multilingual: https://huggingface.co/datasets/Intuit-GenSRF/jigsaw-multilingual-train-unique
