# danish-foundation-models/edda-v1.0

## Resumen

Edda v1.0 es un modelo de reconocimiento automatico del habla (ASR) especializado en danes, publicado por la organizacion danish-foundation-models en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo openai/whisper-large-v3-turbo, la variante optimizada de Whisper Large v3 que reduce el numero de capas del decodificador para mejorar la latencia manteniendo una calidad cercana al modelo completo. La model card publicada es practicamente vacia ("Coming soon"), por lo que la mayor parte de la informacion tecnica debe inferirse del modelo base y de los metadatos disponibles.

El modelo esta pensado para transcripcion de audio en danes, un idioma con relativamente pocos recursos en el ecosistema ASR comparado con ingles, aleman o frances. La existencia de un fine-tuning dedicado sugiere el objetivo de mejorar la precision en acentos, vocabulario local y dominios especificos del danes frente al whisper-large-v3-turbo original, que ya cubre el danes entre sus 99 idiomas pero con un rendimiento inferior al de idiomas mayoritarios.

Es relevante ahora porque los modelos fundacionales por idioma (danish-foundation-models agrupa iniciativas similares para danes) estan cobrando impulso en el norte de Europa, y porque parte de whisper-large-v3-turbo, lo que permite desplegarlo con las mismas herramientas y formatos que Whisper (transformers, faster-whisper, whisper.cpp, etc.). No obstante, la ausencia de model card detallada, benchmarks y licencia explicita limita seriamente su evaluacion y uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), fine-tuning de openai/whisper-large-v3-turbo |
| Parametros totales | no disponible (whisper-large-v3-turbo tiene aproximadamente 809 M; el fine-tuning conserva la misma arquitectura) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | no disponible en la model card; al ser Whisper es compatible con cuantizacion int8/fp16 en faster-whisper y GGML/GGUF en whisper.cpp |
| Idiomas soportados | danes (da) |
| Licencia | no disponible |
| Formato de pesos | no disponible en la model card; el tag transformers sugiere safetensors/bin, aunque no se confirma |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper: un encoder Transformer que procesa espectrogramas log-Mel de 80 canales en ventanas de 30 segundos y un decoder Transformer autorregresivo que genera tokens de texto. La variante large-v3-turbo reduce el decoder a 4 capas (frente a 32 de large-v3), lo que rebaja el coste de inferencia y mejora la latencia a costa de una ligera perdida de calidad en tareas dificiles. El fine-tuning sobre danes conserva el encoder y adapta el decoder al idioma objetivo.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de horas de audio, la composicion (lectura de noticias, conversacional, podcasts, etc.), ni sobre si se aplicaron tecnicas de augmentation o destilacion. Tampoco hay datos sobre evaluacion o comparacion con whisper-large-v3-turbo en danes. La model card se limita a la nota "Coming soon", por lo que cualquier afirmacion sobre calidad o datos de entrenamiento seria especulativa.

## Capacidades

- Transcripcion de audio a texto en danes (ASR).
- Deteccion implicita del idioma via el token de idioma de Whisper, aunque el fine-tuning esta orientado exclusivamente a danes.
- Segmentacion temporal por timestamps, capacidades nativas de Whisper que el fine-tuning conserva salvo que se hayan desactivado.
- Posible traduccion de audio danes a texto en ingles, si el fine-tuning no ha degradado esa capacidad del modelo base (no confirmado).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso; no es un modelo de ese tipo.
- No se documenta vision, audio generativo ni modo thinking.

## Casos de uso

- Transcripcion de reuniones y actas corporativas en danes: el modelo procesa audio de hasta 30 segundos por ventana y puede encadenarse para reuniones largas, generando transcripciones con timestamps utiles para resumenes posteriores.
- Subtitulado automatico de contenido audiovisual danes: integrable en pipelines que generan ficheros SRT/VTT a partir de videos, aprovechando la salida con marcas de tiempo de Whisper.
- Atencion al cliente y centros de contacto: transcripcion de llamadas en danes para analitica, control de calidad y busqueda en el historial de conversaciones.
- Accesibilidad: generacion de subtitulos en directo o diferidos para personas con discapacidad auditiva en medios daneses.
- Investigacion linguistica y creacion de corpus: transcripcion masiva de grabaciones (entrevistas, encuestas orales, archivos historicos) para su analisis textual.
- Asistentes de voz y comandos por voz en danes: el modelo puede servir como etapa de reconocimiento dentro de un pipeline mayor, aunque su tamano (aprox. 809 M de parametros) exige GPU o CPU con cuantizacion para baja latencia.
- Documentacion clinica o legal dictada: transcripcion de notas de voz en entornos donde el danes es el idioma de trabajo, con revision humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de WER (word error rate) ni comparaciones con whisper-large-v3-turbo u otros modelos ASR en danes.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia, whisper-large-v3-turbo en fp16 ocupa aproximadamente 1,6 GB de pesos; en fp32, unos 3,2 GB. El fine-tuning no cambia el tamano.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16 con margen para el encoder y el procesamiento de audio (RTX 3060, RTX 4060, A10, L4). Para lotes grandes o baja latencia en produccion, A100 o H100 no son necesarias por el tamano del modelo, pero si utiles para alto throughput.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas modernas con 6 GB o mas; tambien en CPU con cuantizacion int8 o mediante whisper.cpp.
- Opciones de despliegue: transformers (pipeline automatic-speech-recognition), faster-whisper (CTranslate2), whisper.cpp (GGML), WhisperX para alineacion, y servidores compatibles con la API de OpenAI si se convierte el modelo a ese formato (el tag endpoints_compatible sugiere compatibilidad con endpoints de Hugging Face).
- Latencia y throughput: no disponibles. En whisper-large-v3-turbo, faster-whisper en fp16 sobre una RTX 4090 suele procesar audio en tiempo real con un factor de velocidad varias veces superior a 1x, pero no hay mediciones publicadas para este fine-tuning.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Edda v1.0 | aprox. 809 M (heredados) | ventanas de 30 s | danes | no disponible | Hugging Face |
| openai/whisper-large-v3-turbo | aprox. 809 M | ventanas de 30 s | 99 idiomas | MIT (modelo base) | Hugging Face, OpenAI |
| openai/whisper-large-v3 | aprox. 1,55 B | ventanas de 30 s | 99 idiomas | MIT | Hugging Face, OpenAI |
| Modelos ASR daneses alternativos (p. ej. CoRal, Danish ASR de Alexandra Institute) | variable | variable | danes | variable | Hugging Face |

La comparacion directa con whisper-large-v3-turbo es la mas relevante: Edda deberia mejorar el WER en danes a cambio de perder cobertura multilingue, pero no hay datos publicados que lo confirmen. La licencia del modelo base es MIT, pero la licencia de Edda v1.0 no se especifica, lo que impide confirmar si se mantiene o se restringe el uso comercial.

## Limitaciones y advertencias

- Model card vacia ("Coming soon"): no hay informacion sobre datos de entrenamiento, evaluacion ni limitaciones declaradas por el autor.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribucion, lo que es un bloqueo para produccion.
- Riesgo de alucinacion: como todo modelo Whisper, puede generar texto plausible en silencios o audio ruidoso, especialmente en segmentos ambiguos.
- Sesgos: al entrenarse sobre danes, puede tener peor rendimiento con acentos regionales, habla infantil, audio telefonico o jerga no representada en el dataset (desconocido).
- Limitacion de idioma: aunque el modelo base es multilingue, el fine-tuning esta orientado a danes; su rendimiento en otros idiomas puede degradarse.
- Ventana de 30 segundos: requiere segmentacion para audios largos; la calidad de la segmentacion afecta al resultado.
- Sin benchmarks: no es posible comparar su calidad con alternativas de forma objetiva.
- Fecha de creacion en 2026 y cero descargas: modelo muy reciente y sin validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/danish-foundation-models/edda-v1.0
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Organizacion: https://huggingface.co/danish-foundation-models
- Repositorio de Whisper (OpenAI): https://github.com/openai/whisper
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
- whisper.cpp: https://github.com/ggerganov/whisper.cpp
