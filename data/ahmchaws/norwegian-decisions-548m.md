# ahmchaws/norwegian-decisions-548m

## Resumen

Norwegian Decisions 12B es un modelo de decisión y clasificación zero-shot orientado a textos e imágenes en noruego (bokmål y nynorsk) e inglés, desarrollado por el usuario ahmchaws. No es un modelo de chat conversacional, sino un modelo especializado en responder preguntas estructuradas sobre un texto o una imagen con opciones definidas por el usuario (entre 2 y 26 alternativas, preguntas sí/no o puntuaciones), devolviendo además un nivel de confianza calibrado y una decisión de enrutamiento (`auto` o `review`) que indica si la respuesta puede automatizarse o requiere revisión humana.

Está construido sobre NbAiLab/borealis-open-12b (familia Gemma 3) mediante cuantización, con un total de 11.766.034.176 parámetros según los metadatos del Hub. El repositorio pesa 8,2 GB y se distribuye en formato GGUF para ejecutarse localmente con llama.cpp, con soporte para GPU de 12 GB o más y también para CPU (16 GB de RAM). Su propuesta diferencial es la combinación de clasificación zero-shot multimodal, calibración de confianza y abstención explícita, pensada para flujos de enrutamiento y triaje en producción donde la trazabilidad de la decisión es tan importante como la predicción.

La relevancia actual radica en que cubre un nicho poco atendido: modelos pequeños y desplegables en local para decisiones estructuradas en lenguas nórdicas, con mecanismos de abstención que permiten integrar el modelo en pipelines con supervisión humana selectiva, algo crítico en sectores regulados como atención al cliente, banca o administración pública.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Gemma 3 (modelo base NbAiLab/borealis-open-12b), cuantizada |
| Parámetros totales | 11.766.034.176 (metadatos del Hub); la model card indica 12B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 20.000 caracteres por texto (aproximadamente 3.000 palabras); los textos más largos se truncan y se enrutan a revisión |
| Tipos de cuantización | GGUF (cuantización derivada del modelo base); no se detallan niveles concretos (Q4, Q8, etc.) |
| Idiomas soportados | Noruego bokmål (nb), noruego nynorsk (nn), noruego genérico (no), inglés (en) |
| Licencia | Gemma (Gemma Terms of Use), uso privado y comercial permitido según la model card |
| Formato de pesos | GGUF (ejecución mediante llama.cpp); repositorio de 8,2 GB |

## Arquitectura y entrenamiento

El modelo se construye sobre NbAiLab/borealis-open-12b, un modelo de la familia Gemma 3 con capacidades multimodales (texto e imagen), y se distribuye como cuantización GGUF para inferencia local con llama.cpp. La model card no detalla el proceso de entrenamiento específico del modelo de decisión (datos, número de tokens, técnicas de ajuste como RLHF o DPO), por lo que esa información no está disponible.

La innovación técnica destacable no está en la arquitectura base, sino en la capa de decisión que envuelve al modelo: el sistema formula preguntas estructuradas con opciones, calcula probabilidades por opción, deriva una confianza entre 0 y 1, y aplica un umbral configurable (por defecto 0,91) para decidir si la respuesta se marca como `auto` o `review`. También expone un `prediction_set` con las opciones que no puede descartar, un campo `abstain` y un `route_reason` que distingue entre `low_confidence` y `truncated` (texto demasiado largo). Para preguntas de tipo puntuación calcula un `expected_score` ponderado por probabilidades. La librería `norwegian-decisions` gestiona la descarga del modelo y de llama.cpp, el arranque local y el servidor compatible con OpenAI.

## Capacidades

- Clasificación zero-shot de texto con opciones definidas por el usuario (entre 2 y 26 alternativas).
- Preguntas de tipo sí/no (`bool`) y de tipo puntuación (`score`) con puntuación esperada ponderada.
- Procesamiento multimodal: acepta imágenes (rutas o bytes) junto con texto opcional como contexto.
- Salida calibrada: confianza por opción (0 a 1), probabilidades completas, `prediction_set` y decisión de enrutamiento `auto`/`review`.
- Abstención explícita con motivo (`low_confidence` o `truncated`), apta para flujos con supervisión humana.
- Procesamiento por lotes (`decide_batch`) con una imagen por texto.
- Soporte multilingüe en bokmål, nynorsk, noruego genérico e inglés.
- Servidor local compatible con OpenAI (`/v1` y `POST /v1/decide`) para integración en aplicaciones tipo Open WebUI, Jan, AnythingLLM o LM Studio.
- Ejecución local sin envío de datos a servicios externos; soporte de GPU y CPU.
- No es un modelo de chat: no genera conversación libre, sino decisiones estructuradas.

## Casos de uso

- Enrutamiento de tickets de atención al cliente: el modelo clasifica el mensaje del cliente entre categorías predefinidas (por ejemplo, "Svindel", "Kort", "Lån") y devuelve una confianza; si es inferior al umbral, el ticket se marca como `review` para un agente humano. Adecuado por su calibración y abstención explícita.
- Triaje de documentación en administración pública noruega: clasificación de solicitudes o correos en bokmål y nynorsk con opciones configurables, aprovechando el soporte de ambas variantes del noruego.
- Verificación de capturas de pantalla y recibos: con entrada de imagen, el modelo responde preguntas sí/no como "¿muestra la imagen un mensaje de error?" o clasifica el tipo de documento, útil en soporte técnico o contabilidad.
- Moderación y etiquetado de contenido: clasificación zero-shot de textos en inglés y noruego en categorías de riesgo, con `prediction_set` para identificar casos ambiguos que requieren revisión.
- Extracción de señales para scoring: preguntas de tipo `score` con `expected_score` para estimar gravedad, urgencia o prioridad de un caso sin necesidad de un modelo generativo.
- Integración en aplicaciones LLM locales: mediante el servidor compatible con OpenAI, cualquier cliente puede enviar mensajes con formato de decisión (texto, pregunta y alternativas) y recibir una respuesta estructurada, sin salida conversacional.
- Automatización de flujos con revisión humana selectiva: el campo `route` permite construir pipelines donde solo los casos de baja confianza o textos truncados llegan a un operador, reduciendo coste de revisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento proporcionados por la model card son de latencia: aproximadamente 0,14 segundos por pregunta en una RTX 5070 Ti, y entre 3 y 6 segundos por pregunta en CPU de 8 núcleos.

## Requisitos de hardware

- VRAM estimada: el modelo se distribuye como GGUF de 8,2 GB; se recomienda GPU de 12 GB o más para el mejor rendimiento. No se detallan niveles de cuantización concretos ni sus requisitos exactos.
- GPU recomendadas: la model card cita una RTX 5070 Ti como referencia (0,14 s por pregunta). No se especifican otras GPU (A100, H100, RTX 4090) en la información disponible.
- Ejecución en CPU: funciona en un equipo con 16 GB de RAM; 3 a 6 segundos por pregunta en CPU de 8 núcleos con `device="cpu"`.
- Opciones de despliegue: llama.cpp (motor por defecto de la librería `norwegian-decisions`), servidor local compatible con OpenAI (`norwegian-decisions serve`), conexión a servidores propios de llama.cpp o vLLM (`server="http://..."`), y clientes como Open WebUI, Jan, AnythingLLM o LM Studio.
- Alternativa más ligera: el autor referencia `ahmchaws/norwegian-decisions-4b` para casos con menos recursos.
- Latencia: 0,14 s por pregunta en RTX 5070 Ti; 3-6 s por pregunta en CPU de 8 núcleos. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Norwegian Decisions 12B (ahmchaws) | 11,77B | 20.000 caracteres por texto | Clasificación zero-shot multimodal con calibración y abstención | Gemma | Hugging Face, GGUF local |
| Norwegian Decisions 4B (ahmchaws) | No disponible | No disponible | Igual que el 12B, versión ligera | Gemma (presumible) | Hugging Face |
| Borealis Open 12B (NbAiLab) | 12B (modelo base) | No disponible | Modelo generativo multimodal base | No disponible | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada; la comparativa se limita a los modelos citados en la model card.

## Limitaciones y advertencias

- No es un modelo de chat: no genera respuestas conversacionales libres; solo devuelve decisiones estructuradas sobre preguntas y opciones predefinidas.
- Límite de 20.000 caracteres por texto (aproximadamente 3.000 palabras); los textos más largos se truncan y se enrutan obligatoriamente a revisión (`truncated`).
- Máximo de 26 opciones por pregunta.
- Cobertura lingüística limitada a bokmål, nynorsk, noruego genérico e inglés; no se garantiza rendimiento en otras lenguas.
- Riesgo de alucinación en la clasificación: aunque el modelo devuelve probabilidades y confianza, no se han publicado métricas de precisión ni benchmarks que permitan evaluar su fiabilidad.
- La calibración de la confianza depende del umbral configurado (0,91 por defecto); un umbral mal ajustado puede aumentar falsos positivos automatizados o revisiones innecesarias.
- Licencia Gemma: el uso comercial está permitido según la model card, pero está sujeto a los términos de Gemma, que incluyen obligaciones de uso aceptable y condiciones específicas que deben revisarse antes de producción.
- No se detallan sesgos conocidos ni datos de entrenamiento en la información disponible.
- La cuantización GGUF puede introducir degradación respecto al modelo base; no se publican comparativas de precisión entre cuantizaciones.
- El modelo se apoya en llama.cpp y en la librería `norwegian-decisions`, cuyo mantenimiento y soporte dependen del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmchaws/norwegian-decisions-548m
- Modelo base: https://huggingface.co/NbAiLab/borealis-open-12b
- Versión ligera: https://huggingface.co/ahmchaws/norwegian-decisions-4b
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia Gemma: https://ai.google.dev/gemma/terms
