# decagon-ai/Decibel-30B-A3B-v0

## Resumen

Decibel-30B-A3B-v0 (Decibel) es un modelo de decisión multimodal de pesos abiertos desarrollado por decagon-ai, especializado en audio y texto. A diferencia de un modelo generativo convencional, Decibel no produce texto: recibe una grabación de audio opcional, una pregunta, un contexto escrito opcional y una lista de opciones, y devuelve una probabilidad para cada opción en un único pase forward. El usuario puede entonces tomar la opción más probable o aplicar su propio umbral sobre las probabilidades.

El modelo se construye como un fine-tuning de Qwen/Qwen3-Omni-30B-A3B-Instruct, un transformer MoE de 30B parámetros totales con aproximadamente 3B activos por token. La innovación principal no está en la arquitectura, sino en la formulación de la tarea: cada opción recibe un token y las probabilidades se derivan de las puntuaciones del modelo sobre esos tokens, lo que elimina la generación autoregresiva y reduce la latencia a una mediana de 121 ms por decisión en una H200.

Su relevancia actual radica en que cubre un nicho poco explorado: la clasificación y decisión multimodal con audio real (eventos sonoros, música, tos, risas, tono de voz) combinada con contexto escrito que puede ser relevante, redundante, distractivo o contradictorio. Se publica junto a AudioDecisionBench-v0, un benchmark de 9.989 decisiones (1.989 públicas) diseñado específicamente para evaluar este tipo de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE derivado de Qwen3-Omni (qwen3_omni_moe_thinker) |
| Parametros totales | 31.719.205.488 (~31,7B) |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | Multilingüe (sin listado explícito de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-Omni-30B-A3B-Instruct (revision 26291f793822fb6be9555850f06dfe95f2d7e695) |
| Pipeline | audio-classification |
| Entradas | Audio (opcional), pregunta, contexto escrito (opcional), lista de opciones |
| Salidas | Probabilidad por cada ID de opción |
| Opciones máximas probadas | 78 con audio, 128 solo texto |
| Tamaño del repo | 63,5 GB |
| Descargas / likes | 286 / 4 |

## Arquitectura y entrenamiento

Decibel hereda la arquitectura MoE de Qwen3-Omni-30B-A3B-Instruct: 30B parámetros totales con unos 3B activos por token, incluyendo el codificador de audio del modelo base. El fine-tuning no altera el mecanismo de decisión del modelo base, sino que lo especializa mediante un esquema de lectura de probabilidades: cada opción de la lista se mapea a un token y la distribución de probabilidad sobre las opciones se obtiene directamente de las puntuaciones del modelo sobre esos tokens en un único pase forward. No hay decodificación autoregresiva ni generación de texto.

El entrenamiento se realizó sobre 230.400 decisiones, repartidas al 50% entre audio y solo texto. Los datos se diseñaron en torno a cuatro propiedades: cobertura de audio no verbal (eventos sonoros, música, tos, risas, timing, tono de voz), contexto escrito que puede ser la regla determinante, una repetición de la grabación, un distractor o un conflicto con el audio; inclusión de la opción "something else" para que el modelo aprenda a seleccionarla solo cuando ninguna opción nombrada encaja; y modelado de desacuerdo entre anotadores, donde el objetivo es la distribución de respuestas y la pérdida penaliza no capturar esa dispersión. No se especifica en la información disponible si se emplearon RLHF o DPO.

## Capacidades

- Decisión multimodal audio-texto: devuelve probabilidades sobre una lista de opciones a partir de una grabación y/o texto.
- Clasificación de eventos sonoros, música, tos, risas, timing y tono de voz.
- Razonamiento sobre contexto escrito que puede contradecir o matizar el audio.
- Decisión solo texto: funciona como clasificador de opciones sin entrada de audio.
- Manejo de listas largas de opciones: hasta 78 con audio y 128 solo texto en pruebas.
- Detección de "ninguna opción encaja" mediante la opción "something else".
- Calibración de probabilidades orientada a umbrales accionables (evaluada con Brier score).
- Capacidades multilingües heredadas del modelo base.
- No genera texto ni razonamiento explícito: la salida es exclusivamente una distribución de probabilidad sobre opciones.

## Casos de uso

- Moderación de contenido audiovisual: clasificar clips cortos en categorías de política (violencia, lenguaje, música con copyright) usando audio más contexto escrito de la normativa, con umbrales ajustables por categoría.
- Enrutamiento de llamadas en atención al cliente: dada una grabación y una lista de motivos de contacto, asignar la llamada al departamento correcto en un solo pase con latencia de ~121 ms, adecuado para sistemas de telefonía en tiempo real.
- Triaje de urgencias sanitarias por audio: clasificar llamadas o grabaciones ambientales (tos, dificultad respiratoria, tono de voz) en niveles de prioridad, con la opción "something else" para casos no cubiertos.
- Control de calidad en contact centers: evaluar tono de voz y cumplimiento de guion confrontando la grabación con el protocolo escrito, devolviendo probabilidad por criterio de evaluación.
- Clasificación de contenido en plataformas de audio: etiquetar podcasts o fragmentos musicales en géneros, estados de ánimo o adecuación publicitaria a partir de una lista cerrada de categorías.
- Verificación de cumplimiento normativo en grabaciones: comprobar si una llamada cumple una política escrita (por ejemplo, avisos legales obligatorios) usando el contexto como regla y el audio como evidencia.
- Decisión solo texto en pipelines de documentos: clasificar tickets, correos o formularios en categorías predefinidas sin coste de generación, aprovechando la misma interfaz de probabilidades.
- Detección de anomalías con abstención: usar la opción "something else" y umbrales de confianza para derivar casos ambiguos a revisión humana.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes; en AudioDecisionBench la métrica es accuracy esperada con crédito parcial):

| Modelo | ADB público (1.989) | ADB total (9.989) | Grupos totalmente correctos (259) | MMAU test-mini (1.000) | MMAR (1.000) | MMSU (5.000) | Tiempo mediano por decisión |
|---|---:|---:|---:|---:|---:|---:|---:|
| Decibel-30B-A3B-v0 | 89,0 | 84,4 | 71,0 | 78,7 | 71,9 | 75,4 | 121 ms |
| Gemini Decision 1 | 68,1 | 62,2 | 21,2 | 73,5 | 63,2 | 66,8 | 0,98 s |
| Clef-Omni | 66,8 | 63,2 | 29,7 | 77,3 | 70,5 | 70,3 | 130 ms |
| Qwen3-Omni sin ajuste | 64,7 | 62,1 | 24,3 | 79,2 | 71,1 | 71,9 | no disponible |
| shlv/AudioJev | 55,7 | 54,8 | 18,5 | 71,1 | 56,9 | 61,6 | 62 ms |
| Gemini 4 Carbon (low reasoning) | 83,4 | 82,3 | 57,9 | 82,3 | 84,3 | 87,8 | 2,9 s |
| Whisper large-v3-turbo → Gemini 4 Carbon | 53,0 | 49,5 | 22,0 | 71,8 | 68,6 | 68,7 | 5,2 s |

El fine-tuning aporta +24,3 puntos sobre el modelo base en el conjunto público de AudioDecisionBench y casi triplica la proporción de grupos completamente correctos, manteniendo MMAU y MMAR dentro de un punto y subiendo MMSU 3,5 puntos. Gemini 4 Carbon, un modelo generalista, queda 5,6 puntos por detrás en el conjunto público y 2,0 en el total.

## Requisitos de hardware

- VRAM estimada: 62,9 GiB de pico con pesos BF16 a batch 1 (medido en H200). En FP8 o cuantizaciones de 4 bits el requisito se reduciría aproximadamente a la mitad o a un cuarto, aunque el autor no publica cuantizaciones oficiales.
- GPU recomendadas: H200 para las cifras publicadas (121 ms mediana, 178 ms p95). Una A100 80GB es la opción mínima razonable en BF16; una H100 80GB también es válida.
- GPU de consumo: no cabe en BF16 en ninguna GPU consumer actual (63,5 GB de repo). Sería necesario cuantizar a 4 bits para intentar encajar en una RTX 4090 24GB, algo no validado por el autor.
- Despliegue: al ser un modelo con pipeline de audio-classification y lectura de logits por token, requiere un servidor que exponga los logits del modelo base (por ejemplo, vLLM o TGI con acceso a logits, o inferencia directa con Transformers). llama.cpp y Ollama no están documentados para este modelo.
- Latencia y throughput: 121 ms mediana y 178 ms p95 por decisión en una H200, batch 1, incluyendo preprocesado de audio. No se publican cifras de throughput con batches mayores.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ADB público | MMAU test-mini | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Decibel-30B-A3B-v0 | 31,7B (3B activos) | no disponible | 89,0 | 78,7 | Apache 2.0 | Pesos abiertos en HF |
| Clef-Omni (Cloudflare) | mismo base Qwen3-Omni | no disponible | 66,8 | 77,3 | no disponible en la información | Pesos abiertos en HF |
| shlv/AudioJev | no disponible | no disponible | 55,7 | 71,1 | no disponible en la información | Pesos abiertos en HF |
| Gemini Decision 1 (Google) | no disponible | no disponible | 68,1 | 73,5 | propietaria | Solo API |

Decibel lidera en los cuatro benchmarks frente a los tres modelos de decisión comparados, con la ventaja más amplia en AudioDecisionBench (más de 20 puntos) y en la proporción de grupos completamente correctos (71,0 frente a 29,7 del siguiente). Frente a Gemini 4 Carbon, generalista, pierde en MMAU, MMAR y MMSU pero gana en AudioDecisionBench y es aproximadamente 24 veces más rápido (121 ms frente a 2,9 s).

## Limitaciones y advertencias

- El modelo no genera texto ni explicaciones: solo devuelve probabilidades sobre opciones. No es apto para tareas generativas.
- Las probabilidades requieren calibración y umbrales por caso de uso; el autor publica Brier score pero no garantiza calibración fuera de su distribución de entrenamiento.
- Rendimiento medido principalmente en AudioDecisionBench, benchmark del propio autor con principios de diseño compartidos con los datos de entrenamiento; los benchmarks externos (MMAU, MMAR, MMSU) muestran una ventaja menor.
- Límite práctico de opciones: 78 con audio y 128 solo texto en pruebas; listas más largas no están validadas.
- No se documentan sesgos específicos, pero al heredar Qwen3-Omni arrastra los sesgos del modelo base en audio y texto.
- Riesgo de alucinación de decisión: puede asignar alta probabilidad a opciones incorrectas cuando el audio es ambiguo o el contexto contradice la grabación; se recomienda umbral y abstención.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-Omni debe verificarse por separado.
- No se publican cuantizaciones oficiales ni soporte documentado en llama.cpp u Ollama; el despliegue en producción requiere infraestructura con acceso a logits.
- El modelo es la versión v0 y el autor no documenta estabilidad a largo plazo ni hoja de ruta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/decagon-ai/Decibel-30B-A3B-v0
- Dataset AudioDecisionBench-v0: https://huggingface.co/datasets/decagon-ai/AudioDecisionBench-v0
- Modelo base Qwen3-Omni-30B-A3B-Instruct: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Clef-Omni (Cloudflare): https://huggingface.co/Cloudflare/clef-omni
- shlv/AudioJev: https://huggingface.co/shlv/AudioJev
- Paper referenciado (arXiv 2610.21614): no disponible como enlace verificado en la información proporcionada
