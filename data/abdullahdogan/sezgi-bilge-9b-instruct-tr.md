# abdullahdogan/Sezgi-Bilge-9B-Instruct-TR

## Resumen

Sezgi-Bilge-9B-Instruct-TR v0.3 es un modelo de lenguaje conversacional en turco de 9.000 millones de parámetros, afinado por Abdullah Doğan a partir del modelo base abierto de TÜBİTAK BİLGEM, Bilge-9B-base. Está diseñado como asistente de chat y de llamada a herramientas (tool calling) en turco, con respuestas directas y sin sección de razonamiento separada. La versión v0.3 añade un entrenamiento de preferencias (DPO) sobre las respuestas de la v0.2, con pares elegido/rechazado construidos mediante comprobaciones programáticas.

El modelo se publica con licencia comunitaria Bilge 1.0, pesos en safetensors y una variante GGUF (Q8_0 y Q4_K_M) para llama.cpp. Su relevancia actual radica en que es uno de los pocos ajustes instructivos en turco con soporte explícito de function calling y un conjunto de evaluación propio publicado (prueba de tool calling en turco de 160 ítems), además de un registro de investigación bilingüe que documenta también los intentos fallidos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según etiquetas del repositorio) |
| Parámetros totales | 9B (según nombre del modelo y modelo base Bilge-9B-base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4-bit NF4 (usada en evaluación); GGUF Q8_0 y Q4_K_M publicados |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (otra, con enlace a bilge.gov.tr/license) |
| Formato de pesos | safetensors (repo principal, 18,8 GB) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de BILGEM-AI/Bilge-9B-base, un transformer de 9.000 millones de parámetros etiquetado en el repositorio como qwen3. El ajuste se realizó en dos fases: primero un SFT con LoRA sobre una mezcla de datasets (MarulAI/Marul-SFT-TR, openeurollm/EuroMultiSynth-Instruct, openai/gsm8k, CohereLabs/aya_dataset y atasoglu/turkish-tool-calling-10k), y después un DPO sobre las propias respuestas de la v0.2. En esa fase de preferencias, un programa verificaba cada respuesta (regla cumplida o incumplida, número correcto o incorrecto, llamada a herramienta con valores correctos o inventados) para asignar el lado elegido y el rechazado.

El formato de chat es ChatML (`<|im_start|>` … `<|im_end|>`) y la plantilla se incluye con el tokenizador. El autor recomienda explícitamente `repetition_penalty=1.0`, ya que valores superiores degradaron el turco en sus pruebas. No se ha publicado el número de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de texto conversacional en turco, con respuestas directas sin etiquetas think.
- Razonamiento de sentido común y preguntas de opción múltiple (ARC-TR, HellaSwag-TR, PIQA-TR).
- Aritmética de varios pasos, aunque con precisión limitada (GSM8K-TR 61,5 %).
- Tool calling y function calling con esquema JSON, mediante el parámetro `tools=[...]` y respuestas en bloque `<tool_call>`.
- Lectura de resultados de herramientas a través de mensajes con rol `tool`.
- Casos de tool calling cubiertos: peticiones completas, dos llamadas en una misma petición, peticiones que no requieren herramienta, respuestas tras un resultado de herramienta y peticiones con valor ausente (donde lo correcto es preguntar).
- Soporte multilingüe: solo turco declarado.

## Casos de uso

- Asistente de chat en turco para redacción y explicación: el modelo responde directamente sin sección de razonamiento, lo que reduce la latencia y el consumo de tokens en conversaciones de soporte o atención al usuario.
- Sistemas de agentes con confirmación humana: el soporte de tool calling con esquema JSON permite integrarlo en pipelines donde una persona o un programa valida la llamada antes de ejecutarla (pagos, reservas, consultas a APIs internas).
- Automatización de atención al cliente con herramientas: consulta de estado de pedidos o envíos mediante funciones como `kargo_takip`, leyendo el resultado en un mensaje de rol `tool`.
- Evaluación comparativa de ajustes en turco: el repositorio publica el dataset turkish-tool-calling-test y un scorer independiente, útil para investigar y comparar fine-tunes sobre el mismo modelo base.
- Prototipado en local con cuantización: los GGUF Q4_K_M y Q8_0 permiten desplegar el modelo con llama.cpp (build posterior al 2026-12-12) en equipos sin GPU de gran memoria.
- Clasificación y respuesta a preguntas de opción múltiple en turco: adecuado para tareas de evaluación tipo ARC-TR, HellaSwag-TR o PIQA-TR, donde la v0.3 responde con la letra solicitada.
- Generación de texto creativo breve en turco (poemas, descripciones), siempre con revisión humana por el riesgo de repetición en respuestas largas.

## Benchmarks y rendimiento

Evaluación realizada en Kaggle T4, cuantización 4-bit NF4, decodificación greedy y `repetition_penalty=1.0`. Los valores p provienen de pruebas pareadas frente a la v0.2 y no están corregidos por comparaciones múltiples.

| Test | Ítems | Base | v0.2 | v0.3 | Kıvılcım | v0.3 frente a v0.2 |
|---|---|---|---|---|---|---|
| ARC-TR | 1.172 | 52,4 % | 63,1 % | 69,3 % | 69,4 % | +6,2, p < 0,001 |
| HellaSwag-TR | 1.554 | 47,4 % | 58,0 % | 60,5 % | 68,3 % | +2,4, p = 0,005 |
| PIQA-TR | 1.838 | 62,2 % | 69,5 % | 73,2 % | 69,0 % | +3,7, p < 0,001 |
| GSM8K-TR | 400 | 55,5 % | 64,8 % | 61,5 % | 68,2 % | −3,2, p = 0,09 |
| Prueba de tool calling en turco | 160 | 36,9 % | 69,4 % | 67,5 % | 43,8 % | −1,9, p = 0,61 |
| Prueba de habilidades (parte verificable) | 159 | 54 | 98 | 99 | 103 | 10 ganadas, 9 perdidas, p = 1,0 |

Kıvılcım es merterbak/Kivilcim-Bilge-9B-Instruct-TR, otro fine-tune del mismo modelo base (revisión `18219d3c`). Los tests ya no son una medición independiente: los datos de preferencias se construyeron tras observar errores en ellos, aunque ninguna pregunta de test entró en el entrenamiento.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 18,8 GB en safetensors; la evaluación se ejecutó en 4-bit NF4 sobre Kaggle T4 (16 GB de VRAM).
- GPU recomendadas: no disponibles en la información proporcionada. La T4 es la única GPU documentada en las pruebas del autor.
- Consumo en GPU de consumo: no confirmado por el autor; el uso de cuantización 4-bit NF4 sugiere viabilidad en tarjetas de 16 GB o más, sin dato oficial.
- Despliegue: transformers (código de ejemplo incluido en la model card), text-generation-inference (etiqueta del repositorio), endpoints compatibles y llama.cpp mediante GGUF Q8_0 y Q4_K_M (requiere build del 2026-12-12 o posterior; la release v1.1.1 no reconoce el tokenizador de Bilge).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sezgi-Bilge-9B-Instruct-TR v0.3 | 9B | No disponible | Sí, con esquema JSON | bilge-community-1.0 | HF (safetensors y GGUF) |
| Kıvılcım-Bilge-9B-Instruct-TR (merterbak) | 9B | No disponible | Sí (43,8 % en prueba de tool calling) | No disponible | HF |
| Bilge-9B-base (BILGEM-AI) | 9B | No disponible | No documentado (base) | No disponible | HF |

En la comparativa publicada, la v0.3 supera a Kıvılcım en ARC-TR (69,3 % frente a 69,4 %, prácticamente igual), PIQA-TR (73,2 % frente a 69,0 %) y tool calling en turco (67,5 % frente a 43,8 %), mientras que Kıvılcım es superior en HellaSwag-TR (68,3 % frente a 60,5 %) y GSM8K-TR (68,2 % frente a 61,5 %).

## Limitaciones y advertencias

- Inventa valores no proporcionados por el usuario en lugar de preguntar: en la prueba de tool calling solo pregunta en 14 de 50 peticiones con valor ausente. Nunca debe ejecutarse una llamada con efectos (pago, reserva) sin confirmación.
- Aritmética de varios pasos con errores frecuentes (GSM8K-TR 61,5 %).
- Repetición en respuestas largas hasta alcanzar el límite de longitud: 20 de 400 respuestas en GSM8K y 9 de 329 en la prueba de habilidades.
- Sesgo de posición en HellaSwag: elige la opción A en el 51 % de los ítems, más a menudo de lo que A es correcta.
- Puede generar texto incorrecto, sesgado o inseguro; no debe usarse como única base para decisiones legales, médicas, financieras, de contratación o educativas. Las afirmaciones políticas e históricas no son autoritativas.
- Restricciones de licencia: licencia comunitaria bilge-community-1.0, con condiciones en bilge.gov.tr/license; no es una licencia permisiva estándar y conviene revisar los términos antes de uso comercial.
- Solo turco declarado; no hay soporte multilingüe documentado.
- Los benchmarks no son una medición independiente de la v0.3, porque el DPO se construyó tras analizar errores en esos mismos tests.
- Los GGUF requieren una versión reciente de llama.cpp (posterior al 2026-12-12); la release v1.1.1 no funciona con el tokenizador de Bilge.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdullahdogan/Sezgi-Bilge-9B-Instruct-TR
- GGUF: https://huggingface.co/abdullahdogan/Sezgi-Bilge-9B-Instruct-TR-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Repositorio de código: https://github.com/AbdullahProgrammerX/bilge-9b-instruct-tr
- Registro de investigación (inglés): https://github.com/AbdullahProgrammerX/bilge-9b-instruct-tr/blob/main/docs/RESEARCH_LOG.md
- Registro de investigación (turco): https://github.com/AbdullahProgrammerX/bilge-9b-instruct-tr/blob/main/docs/tr/ARASTIRMA_GUNLUGU.md
- Dataset de prueba de tool calling: https://huggingface.co/datasets/abdullahdogan/turkish-tool-calling-test
- Modelo comparable Kıvılcım: https://huggingface.co/merterbak/Kivilcim-Bilge-9B-Instruct-TR
- Licencia: https://bilge.gov.tr/license
