# chariot-ai/chariot-1-asr-realtime

## Resumen

Chariot-1 ASR (realtime) es un modelo de reconocimiento automatico del habla (ASR) desarrollado por Chariot, una empresa india, disenado especificamente para transcribir audio en tiempo real en ingles y once lenguas indias. El modelo destaca por su tratamiento del habla con mezcla de codigos (code-mixing), un fenomeno muy comun en la India donde los hablantes alternan entre ingles y su lengua materna dentro de la misma frase. Cubre hindi, bengali, gujarati, kannada, malayo, marati, odia, punyabi, sanscrito, tamil y telugu, ademas del ingles.

A diferencia de la mayoria de modelos ASR publicados en Hugging Face, Chariot-1 no se distribuye como pesos descargables, sino como un servicio accesible exclusivamente a traves de la API WebSocket de Chariot. El repositorio de Hugging Face actua como punto de entrada documental y de resultados de evaluacion, no como alojamiento de pesos. Esto condiciona por completo su evaluacion, despliegue y uso en produccion.

El modelo se presenta con resultados en el benchmark Vaani-Benchmark-V1.0, con tasas de error de palabra (WER) que van del 3,2 % en ingles al 14,9 % en bengali. La informacion publica no detalla arquitectura, numero de parametros ni proceso de entrenamiento, por lo que esta ficha se limita a lo verificable en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | en, hi, bn, gu, kn, ml, mr, or, pa, sa, ta, te |
| Licencia | chariot-terms-of-use (other) |
| Formato de pesos | no disponible (acceso solo via API) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo. La model card no especifica si se trata de un transformer encoder-decoder, un modelo streaming basado en Conformer, un sistema CTC o una arquitectura hibrida. Tampoco se detalla el numero de parametros, la composicion del dataset de entrenamiento, el volumen de horas de audio utilizado ni si se aplicaron tecnicas de ajuste fino supervisado, RLHF o aumentacion de datos.

El unico dato tecnico relevante es la existencia de dos modos de operacion configurables en la API: `balanced` y `high_accuracy`, y dos estilos de salida: `codemix` y `native`. El modo `high_accuracy` es el utilizado para generar los resultados del benchmark Vaani, lo que sugiere un compromiso entre latencia y precision. El estilo `codemix` preserva la mezcla de idiomas en la transcripcion, mientras que `native` fuerza la salida en un unico idioma. No se documenta la latencia por segmento ni el tamano de ventana de audio que procesa el sistema en modo streaming.

## Capacidades

- Transcripcion de voz a texto en tiempo real sobre un flujo de audio en directo mediante WebSocket.
- Soporte de doce idiomas: ingles y once lenguas indias (hindi, bengali, gujarati, kannada, malayo, marati, odia, punyabi, sanscrito, tamil y telugu).
- Manejo de habla con mezcla de codigos, especialmente combinaciones de ingles con lenguas indias.
- Dos modos de precision: `balanced` y `high_accuracy`.
- Dos estilos de salida: `codemix` (preserva la alternancia de idiomas) y `native` (salida monolingue).
- Seleccion explicita de idioma mediante el parametro `--language`.
- Integracion via API con autenticacion por clave (`CHARIOT_API_KEY`).
- No se documentan capacidades de diarizacion de hablantes, puntuacion automatica, marcas de tiempo a nivel de palabra ni traduccion.

## Casos de uso

- Subtitulado en directo de reuniones y webinars multilingues en la India: el modelo transcribe audio en streaming y permite fijar el idioma principal, lo que resulta adecuado para equipos que alternan hindi e ingles en la misma sesion.
- Atencion al cliente telefonica: integracion en centralitas VoIP para transcribir llamadas en tiempo real en lenguas indias, con el modo `balanced` para minimizar latencia y el modo `high_accuracy` para generar actas posteriores.
- Generacion de actas y notas de reunion: el estilo `codemix` preserva las frases mezcladas que son habituales en entornos corporativos indios, evitando traducciones artificiales que distorsionen el contenido.
- Accesibilidad para personas con discapacidad auditiva: transcripcion en vivo de clases, conferencias o eventos con salida en el idioma nativo del asistente mediante el estilo `native`.
- Analisis de contenido audiovisual: transcripcion de podcasts, videos de YouTube y material formativo en lenguas indias para indexacion, busqueda y generacion de subtitulos.
- Investigacion linguistica y sociolinguistica: recogida de transcripciones con mezcla de codigos para estudiar patrones de alternancia de lenguas en habla espontanea.
- Asistentes de voz para mercados regionales: alimentacion de pipelines de comprension del lenguaje natural con transcripciones en tamil, telugu o bengali para construir interfaces conversacionales locales.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre Vaani-Benchmark-V1.0, con `mode=high_accuracy`, `style=codemix`, idioma indicado explicitamente y predicciones en ingles en minusculas:

| Idioma | WER (%) |
|---|---|
| Ingles | 3,2 |
| Gujarati | 6,3 |
| Hindi | 10,3 |
| Malayo | 11,7 |
| Telugu | 13,1 |
| Bengali | 14,9 |

No se han publicado resultados para kannada, marati, odia, punyabi, sanscrito ni tamil en la informacion disponible. Tampoco se ofrecen comparaciones con otros modelos en la model card.

## Requisitos de hardware

- No se requiere hardware propio para la inferencia: el modelo se consume exclusivamente como servicio gestionado a traves de la API WebSocket de Chariot.
- No hay VRAM estimada, GPU recomendadas ni opciones de despliegue local, ya que no se distribuyen pesos.
- El cliente solo necesita un entorno Python con `websockets`, `soundfile`, `numpy` y `scipy`, ademas de conectividad de red y una clave de API.
- La latencia y el throughput dependen del servicio remoto y no se documentan en la model card.
- No es posible ejecutar el modelo con vLLM, llama.cpp, Ollama, TGI ni ninguna otra herramienta de inferencia local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Distribucion |
|---|---|---|---|---|---|
| Chariot-1 ASR (realtime) | no disponible | no disponible | en + 11 lenguas indias | chariot-terms-of-use | Solo API |
| Whisper large-v3 (OpenAI) | 1.550 M | 30 s por ventana | ~99 idiomas | MIT | Pesos abiertos |
| IndicWhisper (varios autores) | ~1.550 M | 30 s por ventana | lenguas indias | MIT / Apache-2.0 | Pesos abiertos |
| AI4Bharat IndicConformer | ~120 M | no disponible | lenguas indias | MIT | Pesos abiertos |

La comparacion es cualitativa: no se dispone de resultados de Chariot-1 en los mismos benchmarks que los modelos alternativos, por lo que no es posible establecer una comparacion numerica de rendimiento. La diferencia principal es el modelo de distribucion: Chariot-1 solo se ofrece como API, mientras que las alternativas permiten despliegue local y ajuste fino. No se dispone de datos verificados de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- No se distribuyen pesos: el modelo no se puede inspeccionar, auditar, ajustar ni desplegar localmente. Cualquier uso depende de la disponibilidad y continuidad del servicio de Chariot.
- La licencia `chariot-terms-of-use` no es una licencia de codigo abierto; las condiciones de uso comercial, redistribucion y tratamiento de datos deben consultarse en los terminos legales del proveedor.
- El envio de audio a una API externa implica implicaciones de privacidad y cumplimiento (RGPD, normativa india de proteccion de datos) que deben evaluarse antes de usar el modelo con datos sensibles.
- No hay informacion publica sobre sesgos del modelo, datos de entrenamiento ni evaluaciones de robustez ante acentos, ruido de fondo o habla no nativa.
- Los resultados de WER solo cubren seis de los doce idiomas declarados, y no se han publicado resultados para la mitad de las lenguas soportadas.
- No se documentan mecanismos de puntuacion, diarizacion ni marcas de tiempo, lo que limita su uso directo en subtitulado profesional sin postprocesado.
- El riesgo de alucinacion en ASR se manifiesta como sustituciones o inserciones de palabras; no se han publicado tasas de insercion ni evaluaciones especificas.
- El modelo esta orientado a ingles y lenguas indias; no se declara soporte para castellano ni otras lenguas europeas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chariot-ai/chariot-1-asr-realtime
- Sitio del proveedor: https://chariot.in
- Documentacion de la API de speech-to-text (WebSocket): https://docs.chariot.in/guides/speech-to-text/websocket
- Plataforma para obtener clave de API: https://platform.chariot.in
- Terminos de uso: https://chariot.in/legal/terms
- Dataset Vaani-Benchmark-V1.0: https://huggingface.co/datasets/ARTPARK-IISc/Vaani-Benchmark-V1.0
- Toolkit de evaluacion Vaani: https://github.com/ARTPARK-IISc/Vaani-Benchmark-Evaluation-Toolkit
