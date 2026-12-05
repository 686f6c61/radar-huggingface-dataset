# Abittee/amharic-speech-to-text-efa-v1

## Resumen

Amharic Speech-to-Text EFA v1 es un modelo de reconocimiento automático del habla (ASR) especializado en amárico, desarrollado por Endrias F. Abitte y publicado en Hugging Face en 2026. Se trata de un ajuste fino (fine-tuning) del modelo preentrenado facebook/w2v-bert-2.0 de Meta, adaptado mediante entrenamiento CTC para transcribir audio en amárico, una lengua etíope con alfabeto propio (ge'ez) y recursos limitados en el ecosistema del procesamiento del habla.

El modelo resuelve la transcripción de voz a texto en amárico y sirve como motor de AmharicDictate, una aplicación gratuita de dictado offline para Windows que permite introducir texto por voz en cualquier aplicación. Con 605,9 millones de parámetros y un tamaño de repositorio de 2,4 GB, está pensado para inferencia local, incluso en hardware de consumo, lo que lo hace relevante para escenarios sin conexión y para comunidades con acceso limitado a servicios en la nube.

La relevancia actual del modelo radica en su enfoque práctico: un ajuste fino eficiente (3 épocas sobre 154 horas de audio en una única RTX 5090 en unas 2 horas) que logra un 24,4% de WER y un 9,6% de CER en el conjunto de test combinado de WAXAL y FLEURS, sin diccionario ni modelo de lenguaje externo. Su licencia CC BY-SA 4.0 permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | w2v-BERT 2.0 (transformer convolucional auto-supervisado) con cabeza CTC |
| Parametros totales | 605.971.551 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada típica de w2v-BERT 2.0, no especificada en la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; no se documentan cuantizaciones) |
| Idiomas soportados | amárico (am) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de facebook/w2v-bert-2.0, una arquitectura híbrida que combina un extractor de características convolucional con un codificador transformer entrenado de forma auto-supervisada sobre audio multilingüe. Sobre esta base se añade una cabeza de clasificación CTC (Connectionist Temporal Classification) y se ajusta de extremo a extremo para la tarea de reconocimiento del habla en amárico. La decodificación es codiciosa (greedy CTC), sin diccionario ni modelo de lenguaje externo.

El entrenamiento se realizó durante 3 épocas sobre 33.566 clips que suman 154 horas de audio, utilizando una única GPU RTX 5090 durante aproximadamente 2 horas. Los datos proceden de WAXAL Amharic ASR (amh_asr), de Google Research y socios con grabaciones de Digital Umuganda bajo CC BY-SA 4.0, y de FLEURS Amharic (am_et) de Google bajo CC BY 4.0. No se documenta en la model card el uso de RLHF, DPO ni otras técnicas de alineación, algo esperable en un modelo ASR.

## Capacidades

- Transcripción de voz a texto en amárico a partir de audio mono a 16 kHz.
- Decodificación CTC codiciosa con salida de texto en alfabeto ge'ez.
- Reconocimiento de habla continua sin necesidad de diccionario ni modelo de lenguaje externo.
- Inferencia offline y local, adecuada para aplicaciones de escritorio.
- Integración con la aplicación AmharicDictate, que añade dictado en vivo, comandos de puntuación, corrección ortográfica y perfiles de voz por usuario.
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo ASR puro).
- Capacidad monolingüe: solo amárico.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Dictado en vivo en Windows: el modelo actúa como motor de AmharicDictate para introducir texto por voz en cualquier aplicación, incluido Microsoft Word en tiempo real, gracias a su inferencia local y offline.
- Transcripción de reuniones y entrevistas en amárico: permite generar actas o subtítulos de grabaciones de 16 kHz en un solo paso con decodificación CTC, sin depender de servicios en la nube.
- Subtitulado de contenido audiovisual: se puede aplicar a pistas de audio en amárico para generar subtítulos en ge'ez, útil para medios y creadores de contenido etíopes.
- Accesibilidad para personas con movilidad reducida: al integrarse en una app de dictado offline, ofrece una alternativa de entrada de texto por voz sin conexión.
- Digitalización de archivos orales: transcripción de grabaciones históricas o etnográficas en amárico para su indexación y búsqueda, aprovechando el bajo coste de inferencia en GPU de consumo.
- Investigación en ASR de bajos recursos: sirve como punto de partida (fine-tuning) para otras lenguas etíopes o para experimentos de adaptación de dominio, dado su tamaño moderado y licencia permisiva con atribución.
- Atención al cliente local: transcripción de llamadas en amárico en centros de contacto que operen sin conexión o con requisitos de privacidad, desplegando el modelo en servidores locales.

## Benchmarks y rendimiento

Resultados publicados en la model card (salida cruda, decodificación CTC codiciosa, sin diccionario ni modelo de lenguaje):

| Conjunto de test | Clips | Horas | WER | CER |
|---|---|---|---|---|
| WAXAL + FLEURS amárico test | 3.536 | 15,4 | 24,4% | 9,6% |
| WAXAL + FLEURS amárico validation | 714 | 3,2 | 20,6% | 7,6% |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 2,5-3 GB en fp32 para los 605,9 M de parámetros, más el consumo del procesador de audio; en fp16 aproximadamente 1,3-1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor entrenó en una RTX 5090, pero la inferencia es mucho más ligera.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, e incluso en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers con AutoModelForCTC y AutoProcessor; también es posible exportar a ONNX o usar llama.cpp no aplica (no es un modelo de lenguaje); vLLM y TGI no están orientados a CTC ASR.
- Latencia y throughput estimados: no disponibles de forma oficial; el entrenamiento de 154 horas en 2 horas sugiere un throughput alto en RTX 5090, pero no se documentan cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | WER (amárico) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Abittee/amharic-speech-to-text-efa-v1 | 605,9 M | audio 16 kHz | 24,4% (test combinado) | CC BY-SA 4.0 | Hugging Face |
| facebook/w2v-bert-2.0 (base) | ~580 M | audio 16 kHz | no disponible para amárico | MIT | Hugging Face |
| whisper-large-v3 (referencia multilingüe) | ~1.550 M | audio 16 kHz, 30 s | no disponible en la información | MIT | Hugging Face / OpenAI |

No se dispone de resultados comparativos directos publicados en la información proporcionada; la comparación con whisper-large-v3 es orientativa por categoría y no debe interpretarse como una medición de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse con WAXAL y FLEURS, puede presentar sesgo hacia los dominios, acentos y hablantes de esos corpus; el rendimiento en otros registros (conversacional, ruido de fondo) puede degradarse.
- Riesgo de alucinación: en ASR se manifiesta como sustituciones o inserciones de palabras; la decodificación CTC sin modelo de lenguaje puede producir errores en palabras poco frecuentes o nombres propios.
- Limitaciones de contexto e idioma: monolingüe (solo amárico); no soporta otras lenguas etíopes ni code-switching documentado.
- Restricciones de licencia: CC BY-SA 4.0 permite uso comercial con atribución al autor y obliga a compartir las adaptaciones bajo la misma licencia; conviene revisar las obligaciones de atribución de los datos de entrenamiento (WAXAL CC BY-SA 4.0, FLEURS CC BY 4.0).
- Caveats para producción: no se documentan cuantizaciones ni pipelines de despliegue listos para servidor; el modelo está pensado para inferencia local y su calidad en audio de baja calidad o lejos del micrófono no está medida.
- Fecha de creación en el repositorio (2026-11-16) y actualización (2026-11-18): verificar posibles revisiones posteriores antes de fijar una versión en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abittee/amharic-speech-to-text-efa-v1
- Modelo base: https://huggingface.co/facebook/w2v-bert-2.0
- Dataset WAXAL: https://huggingface.co/datasets/google/WaxalNLP
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Aplicación AmharicDictate (Microsoft Store): https://apps.microsoft.com/detail/9PHVG1FNGJH4
- Código fuente e instalador: https://github.com/endriasf/Amharic-Dictate
