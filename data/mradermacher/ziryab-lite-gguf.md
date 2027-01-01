# mradermacher/ziryab-lite-GGUF

## Resumen

ziryab-lite es un modelo de reconocimiento automático del habla (ASR) especializado en dariya (árabe marroquí, código `ary`), con soporte adicional para árabe estándar, francés e inglés, y orientado a escenarios de alternancia de código (code-switching). El modelo original (`kuln4/ziryab-lite`) está construido sobre la arquitectura Qwen3-ASR, como indican las etiquetas de la model card, y cuenta con aproximadamente 596 millones de parámetros totales según los metadatos del Hub.

Esta ficha documenta la versión cuantizada en GGUF publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. La relevancia de esta variante reside en que facilita el despliegue local y en dispositivos con recursos limitados de un sistema ASR para una variedad lingüística poco cubierta por los modelos convencionales, como es el caso del árabe marroquí y las conversaciones con mezcla de idiomas.

La publicación incluye cuantizaciones desde Q2_K hasta f16, además de ficheros `mmproj` (proyector multimodal) que sugieren capacidad de entrada de audio, coherente con la tarea de reconocimiento de voz. La licencia es MIT, lo que simplifica su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (etiqueta `qwen3-asr`) |
| Parametros totales | 596.049.920 (~596 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | ary (dariya), ar, fr, en |
| Licencia | MIT |
| Formato de pesos | GGUF (transformers en el modelo base) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3-ASR, según las etiquetas declaradas en la model card, y está diseñado para reconocimiento de voz con énfasis en dariya marroquí y en situaciones de code-switching entre árabe, francés e inglés. Los metadatos del Hub indican unos 596 millones de parámetros totales y 596.049.920 parámetros en pesos completos, lo que lo sitúa en la categoría de modelos ASR ligeros aptos para inferencia local.

No se dispone de información detallada sobre el corpus de entrenamiento (número de horas de audio, composición del dataset, técnicas de aumento de datos) ni sobre si se aplicaron etapas de ajuste fino supervisado, RLHF o DPO. La variante GGUF documentada aquí es una conversión y cuantización estática del modelo base `kuln4/ziryab-lite`, realizada por mradermacher, sin cambios en la arquitectura. La inclusión de ficheros `mmproj` indica que el modelo procesa entradas multimodales, presumiblemente audio, mediante un proyector separado.

## Capacidades

- Reconocimiento automático del habla en dariya marroquí (`ary`), árabe estándar (`ar`), francés (`fr`) e inglés (`en`).
- Manejo de alternancia de código (code-switching) entre estos idiomas, un fenómeno habitual en el habla marroquí real.
- Procesamiento de audio mediante proyector multimodal (`mmproj`), con variantes cuantizadas Q8_0 y f16.
- Etiquetas de la model card que mencionan uso conversacional.
- No se detallan capacidades de generación de texto libre, razonamiento, código, tool calling o agentes; el modelo está orientado a ASR.
- No se menciona modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Transcripción de llamadas de atención al cliente en Marruecos: el modelo puede transcribir conversaciones donde el cliente alterna dariya, árabe estándar y francés, algo frecuente en servicios telefónicos. Es adecuado por su cobertura específica de `ary` y code-switching.
- Subtitulación de contenido audiovisual marroquí: series, vídeos de YouTube o podcasts con mezcla de francés y dariya se pueden transcribir localmente con las cuantizaciones Q4_K_M o Q8_0, sin depender de servicios en la nube.
- Anonimización y análisis de grabaciones médicas o administrativas: al ejecutarse en local, permite procesar audio sensible sin enviarlo a terceros, cumpliendo requisitos de privacidad.
- Asistentes de voz en dispositivos de consumo: con un tamaño de 0,4-0,7 GB en cuantizaciones bajas, puede integrarse en aplicaciones de escritorio o móviles mediante llama.cpp para dictado y comandos por voz en dariya.
- Generación de actas y resúmenes de reuniones multilingües: combinado con un LLM posterior, el modelo transcribe reuniones donde participan hablantes de francés, árabe y dariya, y el texto resultante alimenta un pipeline de resumen.
- Investigación lingüística y creación de corpus: investigadores en dialectología marroquí pueden transcribir grandes volúmenes de audio de forma reproducible y con licencia MIT, facilitando la publicación de datasets derivados.
- Sistemas de transcripción en entornos sin conectividad: al ser GGUF y ejecutable en CPU o GPU modesta, es viable en entornos rurales o aislados donde no hay acceso a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de la variante GGUF no incluye métricas de WER (word error rate) ni comparaciones con otros sistemas ASR para dariya.

## Requisitos de hardware

- VRAM estimada para inferencia: en Q4_K_M, el fichero pesa unos 0,5 GB, por lo que la huella en memoria ronda 0,7-1 GB incluyendo el proyector `mmproj` (0,3-0,5 GB) y el contexto. En Q8_0, el peso es de 0,7 GB; en f16, 1,3 GB.
- GPU recomendadas: cualquier GPU con 2-4 GB de VRAM es suficiente; también es viable en CPU. GPU de gama alta como A100, H100 o RTX 4090 no aportan ventajas significativas por el reducido tamaño del modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1650, RTX 3050, RTX 4090, Apple Silicon con Metal) e incluso en Raspberry Pi 5 o dispositivos similares en cuantizaciones Q3/Q4.
- Opciones de despliegue: llama.cpp, Ollama (si se empaqueta el GGUF), servidores compatibles con GGUF; la model card enlaza a la guía de TheBloke para uso de GGUF. También es posible usar el modelo base en transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño, se espera transcripción en tiempo real o superior en hardware moderno, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ziryab-lite (GGUF, mradermacher) | ~596 M | no disponible | ary, ar, fr, en | MIT | Hugging Face |
| Whisper large-v3 (referencia) | ~1.550 M | 30 s por ventana de audio | ~99 idiomas (sin dariya específica) | MIT | Hugging Face, múltiples formatos |
| Whisper small | ~244 M | 30 s por ventana de audio | ~99 idiomas | MIT | Hugging Face |
| Qwen3-ASR (arquitectura base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Nota: no se dispone de métricas comparativas publicadas para ziryab-lite frente a Whisper u otros ASR; la comparativa se limita a características declaradas. ziryab-lite destaca por su cobertura explícita de dariya y code-switching, mientras que Whisper large-v3 cubre más idiomas pero no está optimizado para árabe marroquí.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al entrenarse presumiblemente con datos de habla marroquí, puede presentar sesgos hacia determinados acentos o registros urbanos.
- Riesgo de alucinación: como todo modelo ASR, puede producir transcripciones plausibles pero incorrectas en audio con ruido, solapamiento de voces o acentos no representados en el entrenamiento.
- Limitaciones de contexto o idioma: el contexto de audio y la ventana máxima no están documentados; el soporte se limita a ary, ar, fr y en, y no hay garantía de calidad en otras variedades del árabe.
- Restricciones de licencia: MIT permite uso comercial, modificación y redistribución con atribución; conviene conservar el aviso de copyright.
- Caveat para producción: las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la precisión del reconocimiento; se recomienda Q4_K_M o superior para aplicaciones reales. Los ficheros `mmproj` deben descargarse junto al GGUF para el procesamiento de audio, y no se dispone de pruebas publicadas de WER en producción.
- La model card indica que las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de la publicación; las estáticas son la única opción oficial de este repositorio.

## Enlaces

- Modelo GGUF: https://huggingface.co/mradermacher/ziryab-lite-GGUF
- Modelo base: https://huggingface.co/kuln4/ziryab-lite
- Listado y descarga de cuantizaciones: https://hf.tst.eu/model#ziryab-lite-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Notas sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
