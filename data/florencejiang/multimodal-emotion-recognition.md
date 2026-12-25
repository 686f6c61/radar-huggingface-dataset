# florencejiang/multimodal-emotion-recognition

## Resumen

El modelo `florencejiang/multimodal-emotion-recognition` es un sistema de reconocimiento multimodal de emociones en habla desarrollado por Denglin Jiang y Annie Wang (New York University) junto al código del artículo "Same Words, Different Voice: Learning Selective Modality Reliance for Multimodal Emotion Recognition". Convierte un enunciado (texto y/o audio) en una de 53 palabras de sentimiento, agrupadas en 5 familias y 7 categorías emocionales, y decide de forma explícita cuánto debe influir la voz frente al significado literal de las palabras.

El repositorio no contiene un modelo de audio: incluye dos lectores de texto (baseline y conditioned) basados en DistilRoBERTa, exportados a ONNX y cuantizados a 8 bits, más dos compuertas ("gates") de lexicon en JSON que regulan la influencia del audio. Para la rama de voz se utilizó emotion2vec+ base, pero el sistema admite cualquier clasificador de emociones en habla que outputs probabilidades sobre las 7 categorías (neutral, happy, angry, sad, fear, disgust, surprise).

Su relevancia actual radica en que propone una fusión selectiva por compuerta que evita un fallo común de los sistemas multimodales: dejar que un tono de voz alegre convierta una noticia trágica en positiva. La compuerta decide, línea a línea, cuánto peso tiene la voz, logrando un 0,62 de media en seis pruebas frente al 0,51 de la voz sola y el 0,56 de la sustitución de voz sin compuerta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder DistilRoBERTa para texto (baseline y conditioned) + compuerta de lexicon con regresión logística; fusión con modelo de voz externo (emotion2vec+ base en el paper) |
| Parametros totales | No disponible (checkpoints de 82 MB cada uno en ONNX 8 bits; corresponde a DistilRoBERTa-base, ~82 M parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de DistilRoBERTa; no se declara en el repo) |
| Tipos de cuantizacion | 8 bits (ONNX quantized) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (int8); gates en JSON plano (lexicon de 4.000 entradas) |

## Arquitectura y entrenamiento

El sistema combina dos lectores de texto DistilRoBERTa-base (uno baseline y otro conditioned, entrenado con indicaciones entre paréntesis del estilo de entrega, por ejemplo "(laughing voice) shut up"), ambos exportados a ONNX y cuantizados a 8 bits para ejecutarse en CPU. Sobre ellos se aplica una llamada "wording gate": un lexicon de 4.000 entradas con pesos de regresión logística que estima, para cada enunciado, cuánto de su carga afectiva depende del tono y no de las palabras. La compuerta se refinó con comentarios de GoEmotions como negativos adicionales, dando lugar a `gate_refit.json`.

La fusión con la voz se hace mediante una sustitución parcial del resultado textual: la compuerta decide qué fracción del vector de emociones del audio se incorpora al resultado del lector. El sistema admite cuatro reglas de fusión seleccionables (`"override"`, `"conditioned"`, `"late_fusion"` y `"words"`) y tres variantes de compuerta (`"refit"`, `"first"`, `"none"`). En el artículo se reportan seis pruebas: dos constructos propios (Follow y Stay), y las métricas de CREMA-D, RAVDESS, MELD y MUStARD++. El dataset adicional empleado para el entrenamiento de las compuertas es `google-research-datasets/go_emotions`.

## Capacidades

- Reconocimiento de emociones finas: 53 palabras de sentimiento, 5 familias y 7 categorías (neutral, happy, angry, sad, fear, disgust, surprise).
- Fusión de modalidades selectiva: la compuerta regula cuánto pesa la voz frente al texto, línea por línea.
- Procesamiento de texto con contexto (lec­tor DistilRoBERTa) y, opcionalmente, descripción explícita del tono entre paréntesis.
- Integración con modelos de voz: cualquier clasificador de emociones en habla que devuelva probabilidades sobre las 7 categorías (emotion2vec+ base es el usado en el paper).
- Inferencia en CPU: checkpoints ONNX int8 de 82 MB, sin requerir GPU.
- Ejecución local reproducible con el paquete `swdv` (CLI y API Python).
- Modo de audio real mediante un script de ejemplo (`examples/voice_from_audio.py`) que requiere instalación opcional.
- Sin capacidades observadas de tool calling, agentes, razonamiento multi-paso lenguajes distintos al inglés, visión ni audio directo embebido (la rama de voz está fuera del repo).

## Casos de uso

- Análisis de transcriptciones de atención al cliente: clasificar 53 matices emocionales y filtrar automáticamente frases con carga negativa (queja, enfado) a partir de texto y tono. La compuerta evita que un tono amable disfrace una queja.
- Moderación de foros y chats: usar el lector de texto en solitario (sin rama de voz) para clasificar rápidamente comentarios con una taxonomía fina de 53 emociones y priorizar revisión humana según la familia.
- Análisis de llamadas de emergencias: detectar angustia, miedo o sorpresa priorizando la voz sobre el texto cuando la compuerta es baja (enunciados neutrales en contenido, por ejemplo "no sé qué pasa") y confirmar con el lector cuando la compuerta es alta.
- Investigación en affective computing: banco de pruebas reproducible para estudiar fusión multimodal y sesgo de modalidad sobre CREMA-D, RAVDESS, MELD y MUStARD++; fácil de ejecutar en CPU.
- Evaluación de agentes conversacionales: monitorizar en producción la carga emocional de interacciones voz-texto y detectar degrados en la experiencia del usuario (aumento de enfado o frustración) sin coste de GPU.
- Transcripción enriquecida en medios: añadir a cada línea de un podcast o vídeo su emoción dominante (texto + voz) para indexación, búsqueda y herramientas de accesibilidad.
- Análisis de reuniones en inglés: clasificar el clima emocional de segmentos con la taxonomía de 53 palabras, útil para resúmenes ejecutivos de actas.

## Benchmarks y rendimiento

Métricas reportadas en el artículo con emotion2vec+ base como modelo de voz. Follow y Stay son pruebas constructivas (exactitud a nivel de familia). CREMA-D, RAVDESS y MELD usan F1 ponderado sobre 7 categorías. MUStARD++ usa exactitud de familia contra la emoción implícita anotada.

| Sistema | Media | Follow | Stay | CREMA-D | RAVDESS | MELD | MUStARD++ |
|---|---|---|---|---|---|---|---|
| Solo voz | 0,51 | 0,87 | 0,02 | 0,50 | 0,93 | 0,45 | 0,25 |
| Solo palabras (baseline) | 0,38 | 0,20 | 0,87 | 0,41 | 0,07 | 0,49 | 0,24 |
| Late fusion (baseline) | 0,50 | 0,37 | 0,72 | 0,58 | 0,58 | 0,51 | 0,24 |
| Override sin compuerta | 0,56 | 0,50 | 0,78 | 0,54 | 0,75 | 0,50 | 0,27 |
| Override con primera compuerta | 0,59 | 0,83 | 0,51 | 0,52 | 0,93 | 0,47 | 0,27 |
| Override con compuerta refit | 0,62 | 0,78 | 0,71 | 0,54 | 0,93 | 0,48 | 0,27 |

## Requisitos de hardware

- VRAM: no requiere GPU; los checkpoints ONNX int8 de 82 MB cada uno funcionan en CPU.
- GPU recomendadas: no aplica para los lectores; para la rama de voz (emotion2vec+ base) no se especifica en el repo.
- Consumer GPU: ejecutable en cualquier CPU moderna; no depende de una GPU específica.
- Opciones de despliegue: paquete `swdv` (Python) con carga local de ONNX; ejecución de CLI (`examples/quickstart.py`, `examples/voice_from_audio.py`, `tests/test_swdv.py`); descarga directa con `huggingface_hub`.
- Latencia y throughput: no se reportan cifras medibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Modalidades | Categorías de emoción | Licencia | Disponibilidad |
|---|---|---|---|---|
| florencejiang/multimodal-emotion-recognition | Texto + voz (voz externa) | 53 palabras finas / 7 categorías | Apache-2.0 | Hugging Face + GitHub (0 descargas, 1 like al publicarse) |
| emotion2vec+ base | Voz | 7 categorías (probabilidades) | No disponible en esta ficha | Usado como rama de voz en el paper |
| Clasificadores GoEmotions (DistilRoBERTa) | Texto | ~27 emociones en GoEmotions | No disponible en esta ficha | Ampliamente disponibles en Hugging Face |

No se dispone de una comparativa directa con otros sistemas de fusión selectiva porque el artículo no proporciona resultados frente a modelos alternativos de la misma categoría más allá de sus propios baselines.

## Limitaciones y advertencias

- El repositorio no incluye el modelo de voz (emotion2vec+ base): debe obtenerse e integrarse aparte para el modo audio.
- Solo soporta inglés (`language: en`). No hay garantía de comportamiento en castellano ni en otros idiomas.
- El lexicon de la compuerta tiene 4.000 entradas: enunciados fuera de ese vocabulario pueden no calibrar bien la influencia de la voz.
- Los resultados de MUStARD++ son bajos (0,27), lo que indica limitaciones en la detección de emociones implícitas o sarcásticas.
- Riesgo de sesgo: los datasets de entrenamiento y evaluación están en inglés y orientados a emociones estándar; pueden no cubrir adecuadamente variedades dialectales o culturales.
- Riesgo de alucinación: el lector de texto puede producir una palabra de sentimiento plausible pero incorrecta cuando la compuerta asigna baja influencia a la voz y el texto es ambiguo.
- El pipeline declarado es `audio-classification`, pero los checkpoints entregados son de texto: quien consuma el repo esperando un único endpoint audiovisual debe integrar manualmente la rama de voz.
- Uso comercial permitido por Apache-2.0, pero sin garantías; los datos de evaluación y entrenamiento tienen sus propias licencias (GoEmotions) que deben verificarse.
- El modelo se publicó en diciembre de 2026 con 0 descargas y 1 like: madurez y soporte comunitario limitados.
- No se han publicado datos de latencia ni throughput en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/florencejiang/multimodal-emotion-recognition
- Código en GitHub: https://github.com/djhardcore007/multimodal-emotion-recognition
- Artículo (PDF): https://huggingface.co/florencejiang/multimodal-emotion-recognition/tree/main/paper/same_words_different_voice.pdf
- Dataset de compuertas: https://huggingface.co/datasets/google-research-datasets/go_emotions
- Modelo base del lector: https://huggingface.co/distilbert/distilroberta-base
