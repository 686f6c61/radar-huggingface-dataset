# MimicScribe/action-item-detector-coreml

## Resumen

MimicScribe Action Item Detector (Core ML) es un clasificador binario compilado en formato Core ML, obtenido mediante fine-tuning de FacebookAI/xlm-roberta-base, orientado a la deteccion en dispositivo de compromisos y tareas de seguimiento en reuniones. Lo desarrolla MimicScribe y se distribuye como parte de su asistente de reuniones para Apple Silicon. El artefacto principal es `detector_int8_len128.mlmodelc`, con pesos cuantizados a INT8 y una longitud de secuencia fija de 128 tokens, repartido en nueve archivos de runtime que suman aproximadamente 126 MB.

El modelo resuelve un problema acotado pero critico en productividad: identificar en transcripciones de reuniones multiparticipante que frases contienen compromisos accionables, con latencia de milisegundos sobre la Neural Engine. Su relevancia radica en que demuestra un flujo completo de compresion y despliegue de un transformer multilingue (XLM-RoBERTa) en hardware de consumo, con metricas publicadas sobre reuniones reales (ICSI y AMI) en lugar de solo benchmarks sinteticos.

Al ser un clasificador derivado de XLM-RoBERTa-base, hereda la arquitectura transformer encoder del modelo base, pero no se publica como modelo generativo: no produce texto, solo una puntuacion logit por ventana de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-base), clasificador binario compilado en Core ML |
| Parametros totales | No disponible (derivado de XLM-RoBERTa-base, ~278 M en el modelo base; el bundle cuantizado ocupa ~126 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud de secuencia fija) |
| Tipos de cuantizacion | INT8 (pesos cuantizados en el `.mlmodelc`) |
| Idiomas soportados | No disponible explicitamente; el modelo base XLM-RoBERTa es multilingue (100 idiomas) |
| Licencia | MIT |
| Formato de pesos | Core ML compilado (`.mlmodelc`), con tokenizer SentencePiece (`sentencepiece.bpe.model`) y mapas auxiliares (`vocab_map.json`, `token_remap.bin`) |

## Arquitectura y entrenamiento

El modelo parte de FacebookAI/xlm-roberta-base, un transformer encoder de tipo RoBERTa entrenado de forma multilingue sobre datos de Common Crawl en 100 idiomas. Sobre esa base se ha realizado un fine-tuning supervisado para una tarea de clasificacion binaria: determinar si una ventana de texto (hasta 128 tokens) contiene un compromiso o accion de seguimiento. El resultado se compila a Core ML con cuantizacion INT8 y se acompaña de un vocabulario podado mediante `vocab_map.json` y `token_remap.bin`, lo que reduce el tamano del bundle y acelera la inferencia en Apple Silicon.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de fine-tuning, ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en un clasificador binario). Tampoco se detalla si el entrenamiento uso aumentacion de datos o tecnicas especificas de destilacion. La innovacion tecnica destacable es el propio pipeline de despliegue: cuantizacion INT8, poda de vocabulario y compilacion a Core ML para ejecucion en la Neural Engine (ANE) con latencias de milisegundos.

## Capacidades

- Clasificacion binaria de texto: detecta si una ventana de hasta 128 tokens contiene un compromiso o accion de seguimiento.
- Inferencia en dispositivo sobre Apple Silicon mediante Core ML y la Neural Engine.
- Procesamiento multilingue potencial, heredado del tokenizer y del modelo base XLM-RoBERTa (no confirmado en la model card para la tarea especifica).
- Baja latencia: p50 de 4,68 ms y p95 de 5,07 ms en builds de release sobre Apple Silicon.
- Deteccion con ventana temporal: el sistema asociado reporta compromisos capturados en un margen de 5 segundos.
- No soporta generacion de texto, tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Asistente de reuniones en dispositivo: el modelo clasifica cada ventana de transcripcion en tiempo real para marcar compromisos y tareas de seguimiento sin enviar datos a la nube, gracias a su ejecucion local en Core ML y su latencia inferior a 6 ms.
- Extraccion de action items en notas de reunion: integrado en una app macOS o iOS, permite generar listas de tareas a partir de transcripciones de reuniones multiparticipante con un recall del 66,5% en ventanas de 5 segundos sobre 39,3 horas de reuniones reales.
- Filtrado previo en pipelines de resumen: al ser un clasificador ligero, puede actuar como primera etapa que descarta fragmentos sin compromisos antes de pasar el resto a un LLM generativo, reduciendo coste y consumo.
- Cumplimiento y privacidad en entornos regulados: al ejecutarse localmente en Apple Silicon, es adecuado para reuniones con datos sensibles donde no se permite enviar audio o transcripciones a servidores externos.
- Seguimiento post-reunion automatizado: el detector alimenta un sistema que enlaza compromisos detectados con recordatorios o tareas en herramientas de gestion, usando los umbrales configurables de `detector_config.json`.
- Analisis offline de grabaciones: procesado por lotes de transcripciones almacenadas (por ejemplo, reuniones de ICSI o AMI) para auditar la cobertura de action items con las metricas publicadas.
- Integracion en apps de terceros para Apple: al distribuirse bajo licencia MIT y en formato Core ML, cualquier desarrollador puede incorporar el detector en una app macOS/iOS sin dependencias de servidor.

## Benchmarks y rendimiento

| Metrica | Valor | Ambito |
|---|---:|---|
| Compromisos capturados en <= 5 s (global) | 66,5% | 39,3 h de reuniones reales (421 items) |
| Reuniones reales selladas ICSI (<= 5 s) | 67,7% | 15 reuniones |
| Reuniones reales de test AMI (<= 5 s) | 62,5% | 46 reuniones |
| Proporcion de eco en la frase siguiente | 14,3% | Reuniones reales |
| Latencia en ANE en dispositivo (p50 / p95) | 4,68 ms / 5,07 ms | Build de release, Apple Silicon |

Los resultados se evaluaron en builds de release sobre Apple Silicon contra reuniones multiparticipante reales. La metodologia completa y las tablas del asistente en vivo y post-reunion estan en el repositorio `MimicScribe/benchmarks`.

## Requisitos de hardware

- VRAM/espacio en disco: bundle de aproximadamente 126 MB repartido en 9 archivos de runtime; no requiere VRAM dedicada al ejecutarse en Apple Silicon.
- GPU recomendadas: Apple Silicon con Neural Engine (series M1, M2, M3, M4 y posteriores). No se especifican requisitos para GPU NVIDIA o AMD.
- Cabe en hardware de consumo: si, en cualquier Mac o dispositivo Apple con Neural Engine; no se documenta soporte para GPU de consumo de otras plataformas.
- Opciones de despliegue: Core ML (`.mlmodelc`) sobre Apple Silicon; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: p50 de 4,68 ms y p95 de 5,07 ms por inferencia en ANE en builds de release; el throughput no se especifica.

## Comparativa con modelos similares

No se han publicado comparativas con modelos equivalentes en la informacion disponible. Como referencia estructural, el modelo deriva de FacebookAI/xlm-roberta-base (transformer encoder multilingue de ~278 M de parametros, licencia MIT), pero no se dispone de datos de rendimiento de otros clasificadores de action items para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento en la tarea |
|---|---|---|---|---|---|
| MimicScribe Action Item Detector (Core ML) | No disponible (base ~278 M) | 128 tokens | MIT | Core ML INT8 | 66,5% recall <= 5 s en reuniones reales |
| FacebookAI/xlm-roberta-base | ~278 M | 512 tokens | MIT | PyTorch/safetensors | No aplica (modelo base, sin fine-tuning para la tarea) |
| Alternativas de clasificacion de action items | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un clasificador binario, no un modelo generativo: no produce texto, resumen ni extraccion estructurada; solo una puntuacion de presencia de compromiso.
- Ventana de contexto fija de 128 tokens: los compromisos que dependen de contexto mas alla de esa ventana pueden no detectarse.
- Recall limitado: el 66,5% global implica que aproximadamente un tercio de los compromisos no se capturan dentro de los 5 segundos.
- Tasa de eco del 14,3% en la frase siguiente: puede generar detecciones duplicadas o redundantes que requieran post-procesado.
- Sesgos conocidos: no se documentan en la informacion disponible; al heredar XLM-RoBERTa-base, son posibles sesgos de idioma y dominio presentes en los datos de entrenamiento del modelo base.
- Riesgo de falsos positivos y negativos en dominios distintos al de reuniones (por ejemplo, conversaciones informales o textos tecnicos), ya que las metricas publicadas provienen de reuniones ICSI y AMI.
- Restricciones de licencia: MIT, permisiva para uso comercial, con atribucion al modelo base y al tokenizer SentencePiece (Apache-2.0).
- Dependencia de plataforma: el formato Core ML limita el despliegue a ecosistema Apple; no es portable directamente a servidores Linux o GPU NVIDIA sin reconversion.
- No se especifican idiomas soportados para la tarea fine-tuned; el rendimiento multilingue no esta validado en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MimicScribe/action-item-detector-coreml
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Benchmarks publicos: https://github.com/MimicScribe/benchmarks/blob/main/meeting-assistant/results/RESULTS.md
- Documentacion de rendimiento y memoria: https://mimicscribe.app/docs/performance
- Documentacion de privacidad y limites de datos: https://mimicscribe.app/docs/privacy-data
- Sitio del producto: https://mimicscribe.app
- Tokenizer SentencePiece: https://github.com/google/sentencepiece
