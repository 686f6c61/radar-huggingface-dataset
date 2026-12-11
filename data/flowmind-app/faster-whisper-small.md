# flowmind-app/faster-whisper-small

## Resumen

`flowmind-app/faster-whisper-small` es una copia espejo del repositorio `Systran/faster-whisper-small`, publicada por FlowMind con el objetivo de que su aplicación no dependa de repositorios de terceros. No se trata de un modelo nuevo ni de un fine-tuning: los ficheros son idénticos al original, fijados a la revisión `536b0662742c02347bc0e980a01041f333bce120`, y la licencia se mantiene en MIT.

El modelo subyacente es la conversión de `openai/whisper-small` al formato de CTranslate2, lo que permite su uso con la librería `faster-whisper` y otros proyectos basados en CTranslate2. Whisper small es un modelo de reconocimiento automático del habla (ASR) y traducción de voz a texto de OpenAI, con arquitectura transformer encoder-decoder y aproximadamente 244 millones de parámetros. Su ventana de audio de entrada es de 30 segundos por segmento, procesada en ventanas deslizantes.

La relevancia de este repositorio es operativa, no técnica: sirve como dependencia estable y autoalojada para aplicaciones que necesitan transcripción multilingüe sin llamadas a repositorios externos. Al estar en formato CTranslate2 con pesos FP16, ofrece inferencia más rápida y con menor huella de memoria que la implementación original en PyTorch, a costa de requerir el runtime de CTranslate2 en lugar de `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) convertido a CTranslate2 |
| Parametros totales | aproximadamente 244 millones (whisper-small) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | ventana de audio de 30 segundos por segmento; 448 tokens de posición en el decoder |
| Tipos de cuantizacion | pesos almacenados en FP16; cuantización configurable en carga vía `compute_type` de CTranslate2 (int8, int8_float16, float32, etc.) |
| Idiomas soportados | multilingüe (whisper-small cubre decenas de idiomas; el listado exacto no se detalla en la información disponible) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (model.bin y ficheros auxiliares), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es una conversión directa de `openai/whisper-small` mediante `ct2-transformers-converter` con `--quantization float16`, conservando el tokenizer original (`tokenizer.json`). La arquitectura es la de Whisper: un encoder transformer que procesa espectrogramas log-Mel de 80 canales sobre ventanas de 30 segundos, y un decoder autorregresivo que genera tokens de texto con marcas de tiempo. No se ha realizado ningún entrenamiento adicional ni ajuste por parte de FlowMind; los pesos son los de OpenAI.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) corresponden al modelo original y no se reproducen en esta model card. Whisper se entrenó de forma supervisada sobre audio débilmente etiquetado a gran escala, pero esa información no está incluida en la documentación proporcionada, por lo que se marca como no disponible en esta ficha. La innovación práctica del repositorio es el formato CTranslate2, que permite decodificación por lotes eficiente y ejecución en CPU con cuantización int8.

## Capacidades

- Transcripción de voz a texto (ASR) en múltiples idiomas.
- Traducción de voz a texto en inglés desde otros idiomas (capacidad heredada de Whisper).
- Generación de marcas de tiempo a nivel de segmento.
- Procesamiento de audio en ventanas de 30 segundos con solapamiento gestionado por la librería `faster-whisper`.
- Detección automática de idioma.
- Ejecución en CPU y GPU mediante CTranslate2, con cuantización en carga.
- No soporta tool calling, function calling ni razonamiento multi-step: es un modelo puramente ASR.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Transcripción de reuniones y videollamadas: `faster-whisper` segmenta el audio en ventanas de 30 segundos y el modelo genera texto con marcas de tiempo, adecuado para actas automáticas en aplicaciones internas.
- Subtitulado automático de vídeo: la salida con timestamps por segmento permite generar ficheros SRT directamente en pipelines de postproducción.
- Dictado por voz en aplicaciones de escritorio: el tamaño reducido (0,5 GB en FP16) y la posibilidad de cuantizar a int8 permiten ejecución local en portátiles sin GPU dedicada.
- Búsqueda sobre archivos de audio: transcripción masiva de grabaciones para indexación y búsqueda por texto en archivos históricos.
- Atención al cliente con análisis de llamadas: transcripción de conversaciones telefónicas para extracción de motivos de contacto y control de calidad, con la ventaja de no enviar audio a servicios externos.
- Aplicaciones móviles o edge con requisitos de privacidad: al ser MIT y autoalojable, se puede empaquetar en entornos donde el audio no puede salir del dispositivo.
- Traducción de contenido hablado a inglés: para podcasts o vídeos en otros idiomas que necesitan una versión en inglés sin pipeline separado de traducción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de WER (word error rate) ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,5 GB en FP16; en torno a 0,3 GB con cuantización int8. La memoria real depende del tamaño de lote y de la longitud del audio.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en RTX 3060, RTX 4090, A100 y H100, aunque el modelo es lo bastante pequeño para no necesitar GPUs de datacenter.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- CPU: viable con cuantización int8 gracias a CTranslate2; es uno de los principales motivos de uso de este formato.
- Opciones de despliegue: `faster-whisper` (Python), CTranslate2 directamente, y servidores compatibles con CTranslate2. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que esperan otros formatos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flowmind-app/faster-whisper-small | ~244 M | 30 s por segmento | CTranslate2 | MIT | Hugging Face (espejo) |
| Systran/faster-whisper-small | ~244 M | 30 s por segmento | CTranslate2 | MIT | Hugging Face |
| openai/whisper-small | ~244 M | 30 s por segmento | PyTorch (safetensors) | MIT | Hugging Face |
| openai/whisper-medium | ~769 M | 30 s por segmento | PyTorch (safetensors) | MIT | Hugging Face |

La diferencia frente a `Systran/faster-whisper-small` es únicamente el alojamiento; los pesos son idénticos. Frente a `openai/whisper-small`, el formato CTranslate2 ofrece mayor velocidad de inferencia y menor consumo de memoria, pero requiere un runtime distinto. Frente a `whisper-medium`, este modelo es más ligero y rápido, con menor precisión esperada, aunque no se dispone de cifras de WER en la información proporcionada.

## Limitaciones y advertencias

- Es un espejo, no un modelo propio: cualquier cambio en el original no se reflejará automáticamente; la revisión está fijada.
- No se han publicado métricas de calidad (WER) en la información disponible; no se puede afirmar su precisión sin evaluación propia.
- Whisper es conocido por alucinar texto en segmentos con silencio o ruido; conviene aplicar umbrales de confianza y filtros post-proceso.
- La ventana de 30 segundos implica que audios largos se procesan por segmentos; errores de segmentación pueden afectar a la coherencia.
- El listado exacto de idiomas soportados no está detallado en la model card; hay que consultar la del modelo original de OpenAI.
- No soporta tool calling ni integración con agentes; su uso está limitado a ASR y traducción de voz.
- La licencia MIT permite uso comercial sin restricciones adicionales, pero se recomienda conservar la atribución a OpenAI y a Systran.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/flowmind-app/faster-whisper-small
- Modelo original convertido: https://huggingface.co/Systran/faster-whisper-small
- Modelo base de OpenAI: https://huggingface.co/openai/whisper-small
- Librería faster-whisper: https://github.com/systran/faster-whisper
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- Documentación de cuantización de CTranslate2: https://opennmt.net/CTranslate2/quantization.html
