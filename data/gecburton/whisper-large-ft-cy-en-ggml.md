# gecBurton/whisper-large-ft-cy-en-ggml

## Resumen

Whisper Large Welsh & English (ggml / whisper.cpp) es una conversión de formato del modelo `techiaith/whisper-large-ft-cy-en`, un fine-tuning de Whisper Large v2 (o v3, según la model card original) especializado en reconocimiento automático de habla (ASR) en galés (cymraeg) e inglés. El modelo original fue desarrollado por la Uned Technolegau Iaith (Language Technologies Unit) de la Universidad de Bangor, financiado por el Gobierno de Gales. Este repositorio, mantenido por el usuario gecBurton, únicamente convierte los pesos al formato ggml para su uso con whisper.cpp, sin modificar los pesos.

El modelo resuelve un problema concreto: la escasez de herramientas ASR eficientes para galés, una lengua de bajos recursos con aproximadamente 900 000 hablantes. Al estar disponible en formato ggml, puede ejecutarse en CPU y en hardware de consumo, lo que lo hace accesible para integraciones locales, aplicaciones de escritorio y entornos sin GPU dedicada.

La relevancia actual radica en que whisper.cpp permite inferencia de Whisper en dispositivos modestos, y este repositorio ofrece tanto una versión f16 (~3,1 GB) como una cuantizada q5_0 (~1,1 GB), facilitando el despliegue en portátiles y sistemas embebidos. El modelo soporta transcripción en galés e inglés y una funcionalidad experimental de traducción galés→inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder con atención, basado en OpenAI Whisper Large) |
| Parametros totales | ~1550 M (heredados de Whisper Large; no confirmado explícitamente en la información disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento (característica estándar de Whisper; no se especifica otra en la información) |
| Tipos de cuantizacion | f16 y q5_0 (proporcionados en el repo) |
| Idiomas soportados | Galés (cy) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ggml (.bin) para whisper.cpp |

## Arquitectura y entrenamiento

El modelo subyacente es un fine-tuning de Whisper Large, un transformer encoder-decoder con atención multi-cabeza diseñado para ASR. El encoder procesa espectrogramas mel de 80 canales (filtros mel tomados del repositorio `openai/whisper`), y el decoder genera tokens de texto de forma autorregresiva. La arquitectura incluye mecanismos de atención estándar y no incorpora innovaciones como atención lineal o decodificación especulativa en esta conversión.

Los detalles de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada; la model card original de `techiaith/whisper-large-ft-cy-en` es la fuente indicada para esos datos. La model card de este repositorio menciona que los datos de Common Voice no se incluyen aquí y remite a la model card base. La conversión se realizó con `models/convert-h5-to-ggml.py` de whisper.cpp en el commit `1978877`, y la cuantización con `whisper-quantize` (q5_0) de la misma build.

## Capacidades

- Transcripción de voz a texto en galés (cymraeg) e inglés.
- Detección automática de idioma entre cy y en (según el flag `-l` de whisper.cpp).
- Traducción experimental de galés a inglés (flag `-tr`), no recomendada para producción.
- Procesamiento de audio de 16 kHz mono WAV (requiere conversión previa de otros formatos con ffmpeg).
- Ejecución en CPU mediante whisper.cpp, sin necesidad de GPU.
- Soporte de cuantización q5_0 para reducir requisitos de memoria.
- No se mencionan capacidades de tool calling, agentes, visión, audio (más allá de ASR) ni modo de razonamiento explícito.

## Casos de uso

- Transcripción de reuniones y actas en galés: el modelo puede convertir grabaciones de 16 kHz mono a texto para documentación administrativa o académica en entornos bilingües de Gales, usando la versión q5_0 en portátiles sin GPU.
- Subtitulado automático de contenido audiovisual en galés: integrado en pipelines con ffmpeg para extraer audio, convertir a WAV 16 kHz y generar subtítulos con whisper.cpp, adecuado para medios públicos o educativos.
- Atención al cliente bilingüe (galés/inglés): transcripción de llamadas para sistemas de análisis de calidad o generación de resúmenes, aprovechando el soporte de ambos idiomas en un solo modelo.
- Investigación lingüística y corpus orales: transcripción de grabaciones de campo en galés para estudios sociolingüísticos, con la ventaja de ejecución local y licencia Apache 2.0 para compartir resultados.
- Aplicaciones de accesibilidad para hablantes de galés: dictado por voz en herramientas de escritorio o móviles (vía whisper.cpp en CPU), especialmente útil para personas con movilidad reducida.
- Archivado y búsqueda de audio histórico: transcripción de archivos sonoros en galés para indexación y búsqueda textual, desplegable en servidores sin GPU dedicada gracias al formato ggml cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las comprobaciones realizadas (sample `jfk.wav` en inglés y un clip de `cymen-arfor/lleisiau-arfor` en galés) son pequeñas y no constituyen una evaluación formal; para cifras de WER/CER se remite a la model card del modelo base `techiaith/whisper-large-ft-cy-en`.

## Requisitos de hardware

- VRAM/RAM estimada: ~3,1 GB para f16 y ~1,1 GB para q5_0 (tamaños de archivo indicados; el uso en memoria puede ser similar o algo superior).
- GPU recomendadas: no se especifican; al ser formato ggml para whisper.cpp, está orientado a CPU. Cualquier GPU con suficiente memoria podría usarse si whisper.cpp está compilado con soporte correspondiente, pero no se detalla.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con ≥2 GB para q5_0 y ≥4 GB para f16 (estimación basada en tamaño de archivo, no confirmada en la información).
- Opciones de despliegue: whisper.cpp (CLI `whisper-cli`), con binarios compilados; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a ASR en este formato).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| gecBurton/whisper-large-ft-cy-en-ggml (este) | ~1550 M (Whisper Large) | 30 s por segmento | cy, en | Apache 2.0 | ggml |
| openai/whisper-large-v3 | ~1550 M | 30 s por segmento | Multilingüe (99 idiomas) | Apache 2.0 | safetensors, ggml (conversiones) |
| techiaith/whisper-large-ft-cy-en | ~1550 M | 30 s por segmento | cy, en | no disponible en la información | safetensors (presumiblemente) |

No se dispone de datos de rendimiento comparativo (WER/CER) en la información proporcionada para establecer diferencias cuantitativas. La principal diferencia de este repositorio frente a openai/whisper-large-v3 es la especialización en galés mediante fine-tuning, a costa de un soporte multilingüe mucho más reducido.

## Limitaciones y advertencias

- La traducción galés→inglés es experimental en el modelo base y no se recomienda para producción.
- Los datos de entrenamiento de Common Voice no se incluyen en este repositorio; deben consultarse en la model card del modelo base.
- Las comprobaciones de calidad realizadas por el autor son escasas y no constituyen una evaluación formal; el rendimiento real en WER/CER no está cuantificado aquí.
- Riesgo de alucinación inherente a los modelos Whisper, especialmente en audio con ruido o acentos no representados en el fine-tuning.
- Sesgos potenciales derivados de los datos de entrenamiento del modelo base (no detallados en la información disponible).
- Requiere audio de entrada en 16 kHz mono WAV; otros formatos deben convertirse previamente.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia y condiciones del modelo base `techiaith/whisper-large-ft-cy-en`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/gecBurton/whisper-large-ft-cy-en-ggml
- Modelo base: https://huggingface.co/techiaith/whisper-large-ft-cy-en
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
- Repositorio OpenAI Whisper (filtros mel): https://github.com/openai/whisper
- Dataset de referencia para comprobaciones: https://huggingface.co/cymen-arfor/lleisiau-arfor
