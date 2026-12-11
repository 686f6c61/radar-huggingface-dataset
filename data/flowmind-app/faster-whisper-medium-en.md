# flowmind-app/faster-whisper-medium.en

## Resumen

faster-whisper-medium.en es una conversión del modelo de reconocimiento automático de voz (ASR) openai/whisper-medium.en al formato de CTranslate2, empaquetada por el usuario flowmind-app como espejo interno para su aplicación FlowMind. El modelo original, Whisper medium.en, fue desarrollado por OpenAI y está especializado exclusivamente en transcripción de audio en inglés. Esta versión concreta no introduce cambios en los pesos: es una copia byte a byte de Systran/faster-whisper-medium.en en la revisión `a29b04bd15381511a9af671baec01072039215e3`, con licencia MIT heredada de la fuente.

La relevancia de esta ficha es limitada: el repositorio no aporta innovación técnica, sino que sirve para que la aplicación FlowMind no dependa de repositorios de terceros. El valor práctico reside en el modelo subyacente: Whisper medium.en es un transformer encoder-decoder de aproximadamente 769 millones de parámetros, entrenado por OpenAI para transcripción robusta en inglés, con una ventana de audio de 30 segundos por segmento y capacidad de manejar ruido, acentos y puntuación automática.

La conversión a CTranslate2 permite inferencia más rápida y con menor huella de memoria que la implementación original de PyTorch, especialmente en CPU. El repositorio ocupa 1,5 GB y los pesos se almacenan en FP16, aunque el tipo de cómputo puede modificarse en tiempo de carga mediante la opción `compute_type` de CTranslate2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), conversión a CTranslate2 |
| Parametros totales | aproximadamente 769 millones (modelo medium de Whisper) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 segundos por segmento (contexto de texto limitado a 448 tokens) |
| Tipos de cuantizacion | pesos en FP16; CTranslate2 permite float32, float16, int8, int8_float16 en carga |
| Idiomas soportados | inglés exclusivamente (sufijo .en) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (model.bin, config.json, tokenizer.json, vocabulary) |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper medium.en de OpenAI, un transformer encoder-decoder entrenado con aprendizaje supervisado sobre pares audio-transcripción a gran escala. La variante `.en` se entrenó exclusivamente con datos en inglés, lo que elimina la tarea de detección de idioma y el token de idioma, y suele ofrecer mejor precisión en inglés que el modelo multilingüe equivalente. El encoder procesa espectrogramas Mel de 80 canales sobre ventanas de 30 segundos; el decoder genera tokens de texto de forma autorregresiva con un límite de 448 tokens por segmento.

No se dispone en la información proporcionada de detalles sobre el número exacto de horas de entrenamiento, composición del dataset ni si hubo etapas de RLHF o ajuste fino con preferencias. La conversión a CTranslate2 se realizó con `ct2-transformers-converter` usando cuantización `float16` y copiando el `tokenizer.json`. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal en esta versión.

## Capacidades

- Transcripción de voz a texto en inglés con puntuación y capitalización automáticas.
- Segmentación temporal con marcas de inicio y fin por segmento.
- Robustez frente a ruido de fondo, acentos y audio de baja calidad (característica del modelo Whisper original).
- Manejo de audio de hasta 30 segundos por ventana, con procesamiento por chunks para audios más largos.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No soporta visión, audio generation ni modo thinking.
- Capacidad multilingüe: no, está restringido a inglés.
- No incluye detección de idioma ni traducción (a diferencia de las variantes multilingües de Whisper).

## Casos de uso

- Transcripción de reuniones en inglés: el modelo convierte grabaciones de audio en texto con marcas temporales, adecuado para generar actas automáticas en herramientas internas como FlowMind.
- Subtitulado de vídeos en inglés: la salida segmentada con timestamps permite generar ficheros SRT directamente mediante la API de faster-whisper.
- Dictado por voz en aplicaciones de escritorio: integrable vía faster-whisper en Python para convertir voz en texto en tiempo casi real en CPU o GPU.
- Indexación y búsqueda de contenido audio: transcribir podcasts o clases en inglés para alimentar motores de búsqueda o sistemas RAG.
- Atención al cliente con grabaciones: transcripción de llamadas en inglés para análisis de calidad y extracción de entidades.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenidos en inglés.
- Procesamiento por lotes de archivos de audio: CTranslate2 permite cargar el modelo una vez y procesar grandes volúmenes con menor consumo de memoria que PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,5 GB en FP16 para los pesos; en la práctica, 2-3 GB de VRAM o RAM según el tamaño de lote y la longitud del audio.
- En CPU: viable con cuantización int8, con latencia mayor pero funcional para transcripción por lotes.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU de consumo: sí, en GTX 1650 (4 GB) o superiores.
- Opciones de despliegue: faster-whisper (Python), CTranslate2 directamente, o servidores compatibles con CTranslate2. No es compatible con llama.cpp, Ollama ni vLLM, ya que no es un modelo de lenguaje generativo.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del hardware y del tipo de cómputo (`compute_type`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| faster-whisper-medium.en (este) | ~769 M | 30 s por segmento | inglés | MIT | Hugging Face (flowmind-app) |
| openai/whisper-medium.en | ~769 M | 30 s por segmento | inglés | MIT | Hugging Face (OpenAI) |
| Systran/faster-whisper-medium.en | ~769 M | 30 s por segmento | inglés | MIT | Hugging Face (Systran) |
| openai/whisper-large-v3 | ~1550 M | 30 s por segmento | multilingüe | MIT | Hugging Face (OpenAI) |

La diferencia principal entre este repositorio y el de Systran es únicamente el alojamiento: los pesos son idénticos. Frente a whisper-large-v3, este modelo es más ligero y rápido, pero solo transcribe inglés y tiene menor precisión en condiciones difíciles.

## Limitaciones y advertencias

- Solo admite inglés; no transcribe ni traduce otros idiomas.
- Puede alucinar texto en silencios, música o ruido extremo, un comportamiento conocido de Whisper.
- Precisión inferior a whisper-large-v3 en acentos fuertes, audio ruidoso o vocabulario técnico.
- No incluye detección de idioma; si se le pasa audio en otro idioma, producirá transcripciones incorrectas en inglés.
- Licencia MIT: permite uso comercial, pero se recomienda conservar la atribución al modelo original de OpenAI y a Systran.
- Repositorio con 0 descargas y 0 likes: no hay validación comunitaria de esta copia concreta; se recomienda verificar la integridad de los pesos frente al repositorio de Systran.
- El modelo está pensado para transcripción, no para generación de texto libre ni tareas de razonamiento.
- La fecha de creación indicada (2026-12-11) es futura respecto a la información habitual disponible; conviene verificar la autenticidad del repositorio antes de usarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/flowmind-app/faster-whisper-medium.en
- Modelo fuente en Systran: https://huggingface.co/Systran/faster-whisper-medium.en
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-medium.en
- Repositorio faster-whisper: https://github.com/systran/faster-whisper
- Repositorio CTranslate2: https://github.com/OpenNMT/CTranslate2
- Documentación de cuantización de CTranslate2: https://opennmt.net/CTranslate2/quantization.html
