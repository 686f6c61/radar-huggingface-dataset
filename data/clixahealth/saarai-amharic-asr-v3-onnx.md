# clixahealth/saarai-amharic-asr-v3-onnx

## Resumen

SaarAI Amharic ASR v3 ONNX es una exportación cuantizada a int8 del modelo de reconocimiento automático del habla SaarAI/Amharic-ASR-v3, desarrollado originalmente por el equipo de SaarAI y reempaquetado por clixahealth. El modelo resuelve la transcripción de audio en amárico (idioma `am`), un caso de uso con escasa cobertura en los sistemas ASR multilingües convencionales. Esta versión concreta sustituye el formato original de Transformers por un grafo ONNX (opset 17) con pesos int8, lo que permite ejecución en CPU mediante ONNX Runtime sin necesidad de GPU.

La relevancia de esta ficha radica en su orientación a despliegue local: es el motor de voz offline de la aplicación de escritorio Hakim Click, lo que implica requisitos de hardware modestos y funcionamiento sin conexión. El repositorio ocupa 0,9 GB e incluye únicamente el grafo `model.int8.onnx`, el vocabulario CTC (`tokens.json`) y la configuración de features (`config.json`). La decodificación es CTC voraz (greedy), sin modelo de lenguaje n-gram, lo que simplifica la integración pero limita la corrección contextual respecto al modelo original.

Arquitectónicamente se trata de un modelo CTC sobre features tipo SeamlessM4T (log-mel Kaldi de 80 bins, ventana de 25 ms, hop de 10 ms, con apilado de dos frames en 160 valores). No se dispone de datos públicos sobre el número de parámetros ni la longitud de contexto en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer CTC (ASR), exportado a ONNX opset 17 |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 (cuantización dinámica de pesos MatMul y Gemm) |
| Idiomas soportados | am (amárico) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`model.int8.onnx`), más `tokens.json` y `config.json` |

## Arquitectura y entrenamiento

El modelo base SaarAI/Amharic-ASR-v3 es un sistema de reconocimiento del habla con cabecera CTC, según se deduce de la presencia de un vocabulario CTC y de la decodificación voraz descrita en la model card. La exportación a ONNX conserva la topología de red del checkpoint original de Transformers y aplica `onnxruntime.quantization.quantize_dynamic` sobre las operaciones MatMul y Gemm, reduciendo la precisión de los pesos a int8 manteniendo las activaciones en mayor precisión durante la inferencia.

El preprocesado de audio replica el de `SeamlessM4TFeatureExtractor`: audio mono a 16 kHz, filtro log-mel Kaldi de 80 bins, ventana de 25 ms con hop de 10 ms, normalización por bin y apilado de cada dos frames en un vector de 160 valores. La entrada del grafo se denomina `input_features` con forma `[batch, frames, 160]` y la salida `logits`. Una diferencia clave respecto al original es la ausencia del modelo de lenguaje n-gram: esta versión decodifica únicamente con CTC voraz, lo que afecta a la calidad en pasajes ambiguos. No se han publicado en la información disponible detalles sobre volumen de datos de entrenamiento, composición del corpus ni uso de RLHF/DPO.

## Capacidades

- Reconocimiento automático del habla en amárico a partir de audio mono a 16 kHz.
- Transcripción offline en CPU mediante ONNX Runtime, sin dependencia de GPU.
- Decodificación CTC voraz con vocabulario cerrado definido en `tokens.json`.
- Ejecución por lotes mediante la dimensión `batch` de `input_features`.
- Integración en aplicaciones de escritorio (es el motor de Hakim Click).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de modo thinking, visión ni audio generativo.
- Capacidad multilingüe limitada al amárico.

## Casos de uso

- Transcripción de reuniones y notas de voz en amárico: el modelo convierte audio mono a 16 kHz en texto CTC, adecuado para diarios de reuniones o actas internas en organizaciones etíopes.
- Subtitulado offline de vídeo: al ejecutarse en CPU con ONNX Runtime, puede integrarse en pipelines de postproducción que procesan lotes de clips sin acceso a GPU.
- Aplicaciones de escritorio sin conexión: es el motor del cliente Hakim Click, por lo que encaja en herramientas de dictado o accesibilidad que deben funcionar en equipos sin red.
- Digitalización de archivos sonoros: transcripción por lotes de grabaciones históricas o entrevistas en amárico para su indexación y búsqueda textual.
- Asistentes de voz locales para atención ciudadana: integración en quioscos o terminales con hardware modesto donde la privacidad exige procesamiento local.
- Preprocesado para pipelines de NLP en amárico: la salida CTC sirve como entrada a sistemas de traducción, resumen o análisis de sentimiento que operen sobre texto amárico.
- Evaluación y prototipado académico: al ser un artefacto ONNX ligero y con licencia CC-BY-4.0, facilita experimentos reproducibles en entornos de investigación con recursos limitados.

## Benchmarks y rendimiento

La model card indica que, sobre 30 clips públicos de prueba en amárico, el archivo int8 obtiene un WER dentro de aproximadamente un punto porcentual respecto al modelo original con decodificación voraz. No se publican cifras absolutas de WER ni resultados de benchmarks estándar (MMLU, HumanEval, GSM8K no aplican a un modelo ASR).

| Métrica | Resultado |
|---|---|
| WER relativo al original (30 clips, greedy) | dentro de ~1 punto de WER |
| WER absoluto | no disponible |
| Benchmarks ASR estándar (p. ej. Common Voice am) | no disponible |

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para inferencia en CPU con ONNX Runtime.
- RAM estimada: en torno a 1 GB o algo más para cargar el grafo int8 de 0,9 GB y las activaciones.
- GPU: no es necesaria; puede ejecutarse en cualquier CPU x86-64 o ARM con ONNX Runtime. No se documentan aceleraciones GPU específicas.
- Cabe en cualquier equipo de consumo, incluidos portátiles modestos y mini-PC, al no requerir GPU dedicada.
- Despliegue: ONNX Runtime (Python, C++, C# o JS según el binding); no se distribuye en formato GGUF ni como modelo de Ollama, vLLM o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Idioma | Formato | Licencia | Contexto / parámetros | Notas |
|---|---|---|---|---|---|
| clixahealth/saarai-amharic-asr-v3-onnx | am | ONNX int8 | CC-BY-4.0 | no disponible | Decodificación CTC greedy, sin LM n-gram |
| SaarAI/Amharic-ASR-v3 | am | Transformers | CC-BY-4.0 | no disponible | Modelo original con LM n-gram opcional |
| Whisper (large-v3) | multilingüe (incluye am) | Transformers, GGUF, etc. | MIT | ~1550 M parámetros | Cobertura multilingüe amplia, mayor coste computacional |
| MMS (Meta) | multilingüe | Transformers | CC-BY-NC | no disponible | Licencia no comercial en muchas variantes |

La comparación con Whisper y MMS es orientativa: no se han publicado en la información disponible métricas comparativas directas frente a este modelo en amárico.

## Limitaciones y advertencias

- Solo admite amárico; no es un modelo multilingüe.
- La decodificación CTC voraz sin LM n-gram puede producir errores en palabras homófonas o pasajes ambiguos frente al modelo original.
- Riesgo de alucinación y de transcripciones incorrectas en audio con ruido, solapamiento de hablantes o acentos no representados en el corpus de entrenamiento.
- No se documentan sesgos específicos, pero al ser un modelo entrenado sobre un corpus limitado puede degradarse en dominios especializados (medicina, legal, técnico).
- Licencia CC-BY-4.0: permite uso comercial con atribución obligatoria a los autores originales de SaarAI/Amharic-ASR-v3.
- El repositorio no incluye el modelo de lenguaje n-gram; si se requiere mayor precisión, debe considerarse el modelo original.
- No hay garantías de soporte ni mantenimiento por parte del autor del reempaquetado.
- El SHA-256 del grafo se proporciona para verificar integridad; conviene comprobarlo antes de desplegar en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/clixahealth/saarai-amharic-asr-v3-onnx
- Modelo base: https://huggingface.co/SaarAI/Amharic-ASR-v3
- Documentación de ONNX Runtime: https://onnxruntime.ai/
- Documentación de SeamlessM4TFeatureExtractor: https://huggingface.co/docs/transformers/model_doc/seamless_m4t
