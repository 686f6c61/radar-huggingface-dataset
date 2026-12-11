# mradermacher/Liujgoj-Cantonese-Qwen3-ASR-1.7B-V3-GGUF

## Resumen

Liujgoj-Cantonese-Qwen3-ASR-1.7B-V3-GGUF es una redistribucion en formato GGUF de un modelo de reconocimiento automatico del habla (ASR) afinado para cantonés, derivado de la familia Qwen3. El repositorio lo publica el usuario mradermacher, especializado en generar cuantizaciones estaticas de modelos de terceros para su uso con llama.cpp y herramientas compatibles. El modelo base original es Liujgoj-Cantonese-Qwen3-ASR-1.7B-V3, alojado en la cuenta Yvthyvq, y esta ficha cubre exclusivamente la version cuantizada.

El modelo esta pensado para transcripcion de audio en cantonés, un idioma con menos cobertura que el mandarin en los sistemas ASR comerciales. Al estar empaquetado en GGUF, puede ejecutarse en CPU y en GPUs de consumo mediante llama.cpp, Ollama u otros runtimes compatibles, lo que facilita el despliegue local sin infraestructura dedicada.

La informacion disponible es escasa: no se publican detalles sobre arquitectura interna, datos de entrenamiento, licencia ni resultados de benchmarks. El dato de parametros totales reportado por Hugging Face (319.013.504) es notablemente inferior a los 1.7B que sugiere el nombre del modelo, lo que apunta a una discrepancia entre el identificador y el contenido real de los pesos, o a un recuento parcial. Esta ficha documenta lo que se puede verificar y marca explicitamente el resto como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de Qwen3, presumiblemente transformer para ASR) |
| Parametros totales | 319.013.504 (segun safetensors del repo); el nombre indica 1.7B, discrepancia sin aclarar |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | No disponible (el nombre indica cantonés) |
| Licencia | No disponible |
| Formato de pesos | GGUF (repo de 1.0 GB) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base. El nombre sugiere un modelo de la familia Qwen3 adaptado a ASR mediante fine-tuning, pero no se confirma ni el tipo de encoder de audio, ni el mecanismo de fusion con el decoder de texto, ni si emplea atencion estandar o alguna variante.

Tampoco se documentan los datos de entrenamiento: numero de horas de audio, composicion del corpus, uso de RLHF, DPO u otras tecnicas de alineacion. La unica informacion tecnica verificable es el proceso de cuantizacion, que segun los metadatos de la model card emplea `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, es decir, una conversion desde pesos en formato Hugging Face a GGUF con cuantizacion estatica de tensores.

## Capacidades

- Reconocimiento automatico del habla en cantonés, segun indica el nombre del modelo.
- Transcripcion de audio a texto mediante runtimes compatibles con GGUF.
- Ejecucion local en CPU y GPU de consumo gracias al formato cuantizado.
- No se documentan capacidades de traduccion, diarizacion, timestamps por palabra ni deteccion de idioma.
- No se confirma soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo ASR).
- Capacidades multilingues: no disponibles; el nombre sugiere especializacion en cantonés.

## Casos de uso

- Transcripcion de reuniones y entrevistas en cantonés: el modelo puede convertir grabaciones a texto en local, sin enviar audio a servicios en la nube, lo que resulta relevante para contenido sensible.
- Subtitulado de video en cantonés: integrado en un pipeline que extrae audio con ffmpeg y segmenta con VAD, el modelo genera transcripciones que luego se sincronizan como subtitulos.
- Archivado y busqueda de material audiovisual: transcribir un corpus de grabaciones permite indexarlas y hacerlas consultables por texto.
- Asistentes de voz para hablantes de cantonés: como etapa ASR en un pipeline de voz a texto previo a un LLM, habilita interfaces conversacionales en ese idioma.
- Investigacion linguistica: generar transcripciones de corpus orales para analisis fonetico, lexico o sociolinguistico.
- Prototipado en entornos sin GPU: al estar en GGUF, puede ejecutarse en portatiles con llama.cpp u Ollama para validar viabilidad antes de escalar a infraestructura mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 1.0 GB en total, por lo que las cuantizaciones bajas (Q4_K_M, Q3_K_M) deberian caber en menos de 1 GB de memoria; f16 requiere aproximadamente el doble.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM para cuantizaciones bajas; no se dispone de datos de latencia ni throughput.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna e incluso CPU, dado el tamano reducido.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime que soporte GGUF. No se confirma compatibilidad con vLLM o TGI, que requieren formatos distintos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Liujgoj-Cantonese-Qwen3-ASR-1.7B-V3-GGUF | 319 M (reportado) | No disponible | No disponible | GGUF | Especializado en cantonés |
| Whisper large-v3 | 1.55 B | 30 s por ventana | MIT | safetensors, GGUF, etc. | Multilingue, incluye cantonés con rendimiento variable |
| Qwen2-Audio | 7 B | No disponible | Apache 2.0 | safetensors | Multimodal audio-texto, no especializado en ASR |

La comparativa es orientativa: no se dispone de benchmarks del modelo evaluado que permitan una comparacion cuantitativa con Whisper u otros sistemas ASR.

## Limitaciones y advertencias

- No se publica licencia, por lo que el uso comercial es incierto y requiere contactar con el autor original.
- No hay informacion sobre sesgos del corpus de entrenamiento ni sobre el rendimiento en acentos o registros del cantonés.
- El riesgo de alucinacion en ASR se manifiesta como transcripciones plausibles pero incorrectas, especialmente en audio con ruido o habla solapada; no se documenta mitigacion.
- La discrepancia entre el nombre (1.7B) y los parametros reportados (319 M) sugiere que el modelo puede no ser lo que el identificador indica, o que el recuento es parcial; conviene verificar antes de usarlo en produccion.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, sin validacion de la comunidad.
- Es una redistribucion de terceros: la calidad y el comportamiento dependen del modelo base original, no del publicador del GGUF.
- No se confirma el soporte de audio en los runtimes GGUF habituales; la integracion de modelos ASR en llama.cpp puede requerir builds especificos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Liujgoj-Cantonese-Qwen3-ASR-1.7B-V3-GGUF
- Modelo base original: https://huggingface.co/Yvthyvq/Liujgoj-Cantonese-Qwen3-ASR-1.7B-V3
