# ihainan/Qwen3-ASR-1.7B-Hainanese

## Resumen

Qwen3-ASR-1.7B-Hainanese es un ajuste fino del modelo de reconocimiento automatico del habla Qwen3-ASR-1.7B de Alibaba Qwen, especializado en la transcripcion de hainanés (min de Hainan, variante de Wenchang/Haikou). Lo desarrolla el usuario independiente ihainan y resuelve un problema muy concreto: el hainanés carece de forma escrita estandar, por lo que el modelo no transcribe literalmente el dialecto, sino que genera texto en mandarin simplificado, con una correspondencia casi palabra por palabra para el habla de estilo informativo y una traduccion libre para el registro coloquial.

El modelo parte de la arquitectura Qwen3-ASR, con 2.038.052.480 parametros (aproximadamente 1,7B, de ahi el nombre comercial) y un repositorio de 4,1 GB en safetensors. La relevancia es doble: por un lado, demuestra que un ajuste fino relativamente contenido (234 horas de audio efectivas, una sola A100 40 GB) puede reducir el CER de un modelo base de 104,6% a 14,0% en segmentos de hainanés; por otro, publica la metodologia completa (etiquetado con OCR, pseudo-etiquetado filtrado por log-probabilidad y rebalanceo) junto con los metadatos de entrenamiento, lo que lo convierte en una referencia reproducible para dialectos de bajos recursos.

El modelo esta publicado bajo licencia Apache-2.0 y esta pensado para inferencia sobre audio de 16 kHz mono en segmentos de hasta unos 20 segundos, con `language="Chinese"` forzado porque la identificacion automatica de idioma no es fiable para el hainanés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (modelo de reconocimiento del habla basado en transformer, ajustado desde Qwen/Qwen3-ASR-1.7B) |
| Parametros totales | 2.038.052.480 (2,04B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (segmentos de audio de hasta ~20 s recomendados) |
| Tipos de cuantizacion | no disponible en la model card; el ejemplo usa bfloat16 |
| Idiomas soportados | zh (audio de entrada en hainanés y mandarin; salida en mandarin simplificado) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-ASR-1.7B, un sistema de reconocimiento del habla que recibe audio de 16 kHz mono y genera texto; el ajuste fino es completo (full fine-tuning), no LoRA, realizado en una unica A100 de 40 GB. El entrenamiento se estructuro en tres fases. Primero se entreno un modelo etiquetador sobre 50 horas de videos con subtitulos en mandarin incrustados (canales de ensenanza, series dialectales y vlogs), con los subtitulos extraidos por OCR y alineados a segmentos de actividad de voz. Despues, ese etiquetador transcribio 1.100 episodios de informativos en hainanés de Wenchang TV; se conservaron los segmentos con log-probabilidad media por token igual o superior a -0,3 (umbral que en el conjunto de test retiene segmentos con CER del 8,8%) y los segmentos detectados como mandarin se etiquetaron con el modelo base. Finalmente, se entrenaron 234 horas en total (datos subtitulados mas 182 horas de pseudo-etiquetas) durante 2 epocas con learning rate 2e-5 y batch size 32, seguidas de una epoca de rebalanceo con learning rate 1e-5 sobre datos subtitulados y un numero equivalente de horas de noticias pseudo-etiquetadas.

Como innovacion metodologica destaca la exclusion explicita de los episodios de test y sus resubidas de todos los datos de entrenamiento, y la ausencia de etiquetas generadas por Gemini u otros LLM externos. Los metadatos por segmento de todos los datos de entrenamiento se publican en el dataset `ihainan/hainanese-speech-metadata`. No se mencionan tecnicas de decodificacion especulativa ni atencion lineal en la informacion disponible.

## Capacidades

- Reconocimiento automatico del habla de hainanés (acento de Wenchang/Haikou) con salida en mandarin simplificado.
- Transcripcion literal del mandarin cuando el audio es mandarin.
- Renderizacion casi palabra por palabra para habla de estilo informativo y traduccion libre para habla coloquial.
- Procesamiento de audio de 16 kHz mono en segmentos de hasta aproximadamente 20 segundos.
- Ejecucion en CPU con bfloat16 y aproximadamente 4 GB de memoria, segun la model card.
- Integracion mediante la libreria `qwen-asr` con `Qwen3ASRModel.from_pretrained` y `model.transcribe`.
- No se documenta soporte de tool calling, agentes, vision, audio de entrada mas alla del ASR ni modo de razonamiento explicito.

## Casos de uso

- Transcripcion de archivos audiovisuales de television local: el modelo se entreno especificamente con 1.100 episodios de informativos de Wenchang TV, por lo que es adecuado para digitalizar y subtitular fondos de noticias en hainanés con un CER del 14,0% en ese dominio.
- Generacion de subtitulos en mandarin para videos de ensenanza y vlogs dialectales: aunque la precision baja en dominios mixtos (CER del 51,7% en el conjunto de desarrollo), el rebalanceo de la fase 3 recupera parte de la exactitud en habla no periodistica.
- Documentacion y archivo linguistico: al publicarse los metadatos de entrenamiento y la metodologia, el modelo sirve como base para proyectos de preservacion de dialectos min de bajos recursos.
- Prototipado de ASR dialectal en CPU: con unos 4 GB de memoria en bfloat16 y `device_map="cpu"`, permite montar demos y pruebas sin GPU dedicada.
- Investigacion en pseudo-etiquetado: el pipeline de tres fases (OCR, filtrado por log-probabilidad y rebalanceo) es replicable para otros dialectos sin forma escrita estandar.
- Preprocesado de audio para pipelines de analisis: la salida en mandarin simplificado puede alimentar sistemas posteriores de traduccion, busqueda o resumen, previa division por actividad de voz en grabaciones largas.

## Benchmarks y rendimiento

Resultados de CER sobre un conjunto de test retenido de 219 segmentos con subtitulos humanos de dos episodios de informativos de Wenchang TV (unos 15 minutos de audio, texto normalizado, CER a nivel de corpus):

| Modelo | Global | Segmentos en hainanés (165) | Segmentos en mandarin (54) |
|---|---|---|---|
| Qwen3-ASR-1.7B, zero-shot | no disponible | 104,6% | no disponible |
| Ajuste fino solo con datos subtitulados (50 h) | 17,1% | 19,5% | 10,1% |
| Este modelo | 12,4% | 14,0% | 7,8% |

En un conjunto de desarrollo de dominio mixto (2.438 segmentos de videos de ensenanza, series dialectales y vlogs, con referencias ruidosas derivadas de OCR) el CER es del 51,7%. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4 GB en bfloat16 (dato indicado para CPU en la model card); en GPU, el peso de 2,04B parametros en bfloat16 ocupa unos 4,1 GB, por lo que se recomienda al menos 6-8 GB de VRAM para margen de activaciones y audio.
- GPU recomendadas: A100 40 GB fue la usada para el ajuste fino; para inferencia basta una RTX 3060 de 12 GB, RTX 4070, RTX 4090 o cualquier GPU con 8 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bfloat16; en CPU funciona con unos 4 GB de memoria.
- Opciones de despliegue: libreria oficial `qwen-asr` (ejemplo de la model card con `Qwen3ASRModel.from_pretrained` y `transcribe`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER en hainanés (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-Hainanese (este modelo) | 2,04B | segmentos de ~20 s | 14,0% | Apache-2.0 | Hugging Face |
| Qwen3-ASR-1.7B (base, zero-shot) | 2,04B (no confirmado en la informacion) | no disponible | 104,6% | Apache-2.0 (heredada) | Hugging Face |
| Ajuste fino solo con 50 h subtituladas | no disponible | no disponible | 19,5% | no disponible | no disponible |

No se dispone de datos de otros modelos ASR comparables (Whisper, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- Ajustado al acento de Wenchang/Haikou; el hainanés de Malasia y Singapur solo esta cubierto parcialmente.
- Los nombres propios (personas, lugares, organizaciones) y el vocabulario formal escrito son las principales fuentes de error.
- El habla coloquial se traduce libremente al mandarin, por lo que la redaccion puede diferir de una traduccion humana aunque preserve el significado.
- Repeticiones ocasionales en entradas muy cortas o ruidosas; conviene limitar `max_new_tokens` en segmentos breves.
- Emite ocasionalmente caracteres cantoneses heredados del modelo base (por ejemplo, 嘅 en lugar de 的).
- Las referencias de evaluacion aun no han sido revisadas por hablantes nativos.
- La identificacion automatica de idioma no es fiable para el hainanés; hay que pasar `language="Chinese"` explicitamente.
- Precision muy inferior fuera del dominio periodistico (CER del 51,7% en el conjunto mixto).
- El audio de entrenamiento pertenece a sus creadores originales y no se distribuye; la licencia Apache-2.0 cubre los pesos.
- Riesgo de alucinacion y sesgos: no documentados en la model card; al ser un modelo ASR, el riesgo principal es la sustitucion de terminos y la traduccion libre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ihainan/Qwen3-ASR-1.7B-Hainanese
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Dataset de metadatos de entrenamiento: https://huggingface.co/datasets/ihainan/hainanese-speech-metadata
