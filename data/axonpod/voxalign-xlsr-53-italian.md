# AxonPod/voxalign-xlsr-53-italian

## Resumen

voxalign-xlsr-53-italian es un modelo de alineamiento forzado (forced alignment) para italiano, publicado por AxonPod como parte del ecosistema voxalign. No es un modelo de reconocimiento automatico del habla: no transcribe audio, sino que, dado un audio y la transcripcion textual de lo que se dice en el, devuelve las marcas temporales de inicio y fin de cada palabra. Resuelve el problema de sincronizar texto con audio cuando ya se dispone del guion o la transcripcion.

El modelo deriva de jonatasgrosman/wav2vec2-large-xlsr-53-italian, un modelo wav2vec2-large de aproximadamente 300 millones de parametros afinado para italiano sobre la base multilingue XLSR-53. AxonPod lo ha convertido a pesos Burn de 16 bits sin reentrenamiento adicional, empaquetandolo para ejecutarse en GPU (Metal, Vulkan, CUDA) o CPU a traves de la herramienta voxalign, escrita en Rust, sin dependencia de Python ni de servicios en la nube.

Su relevancia practica esta en el despliegue local y ligero: el repositorio ocupa unos 0,6 GB, la licencia es Apache-2.0 (heredada del modelo original) y la integracion se reduce a una unica invocacion de linea de comandos. Es una pieza de infraestructura para pipelines de subtitulado, audiolibros y preparacion de datasets de voz, no un modelo generativo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-large (transformer convolucional + encoder transformer), convertido a Burn |
| Parametros totales | aproximadamente 300 millones (heredados de wav2vec2-large-xlsr-53) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio dependiente de la implementacion de voxalign) |
| Tipos de cuantizacion | pesos Burn de 16 bits (FP16/BF16); otras cuantizaciones no disponibles |
| Idiomas soportados | italiano (it) |
| Licencia | Apache-2.0 |
| Formato de pesos | Burn (16 bits); no se distribuyen safetensors ni GGUF en este repo |
| Tamano del repositorio | 0,6 GB |
| Tarea | alineamiento forzado (forced alignment) a nivel de palabra |
| Modelo base | jonatasgrosman/wav2vec2-large-xlsr-53-italian |
| Relacion con el modelo base | cuantizado/convertido, sin entrenamiento adicional |

## Arquitectura y entrenamiento

La arquitectura subyacente es wav2vec2-large, un modelo auto-supervisado de representacion del habla compuesto por un extractor de caracteristicas convolucional que opera sobre la forma de onda cruda y un encoder transformer que produce representaciones contextuales de frames de audio. El modelo base jonatasgrosman/wav2vec2-large-xlsr-53-italian fue afinado por Jonatas Grosman sobre la base multilingue XLSR-53 para reconocimiento del habla en italiano; voxalign reutiliza esas representaciones acusticas para el alineamiento, mapeando los fonemas o caracteres de la transcripcion a los frames de audio mediante un proceso de alineamiento tipo CTC.

No se ha realizado entrenamiento adicional por parte de AxonPod: la model card indica explicitamente que el modelo ha sido "convertido a pesos Burn de 16 bits sin entrenamiento posterior". Por tanto, no hay datos propios sobre volumen de tokens, composicion del dataset, RLHF ni DPO. La innovacion tecnica relevante no esta en el modelo sino en el runtime: voxalign es un programa y biblioteca en Rust que ejecuta la inferencia en GPU mediante Metal, Vulkan o CUDA, o en CPU, eliminando la necesidad de Python y de infraestructura en la nube.

## Capacidades

- Alineamiento forzado a nivel de palabra: recibe un audio y su transcripcion y devuelve el tiempo de inicio y fin de cada palabra.
- Sincronizacion de subtitulos con dialogos cuando se dispone del texto.
- Segmentacion de grabaciones largas en unidades (frases, palabras) para construir datasets de voz.
- Generacion de pistas de resaltado sincronizado para audiolibros o canciones.
- Ejecucion totalmente local en GPU (Metal, Vulkan, CUDA) o CPU, sin servicios externos.
- Integracion como biblioteca Rust ademas de como herramienta de linea de comandos.
- No realiza transcripcion: requiere el texto de entrada.
- No soporta tool calling, agentes, vision, audio generativo ni modo de razonamiento; es un modelo acustico especializado.

## Casos de uso

- Subtitulado de cine y series: partiendo del guion o de una transcripcion existente, el modelo proporciona los tiempos por palabra para generar subtitulos sincronizados sin ajuste manual.
- Audiolibros con resaltado karaoke: se alinea el texto del libro con la narracion para resaltar la frase o palabra que se esta reproduciendo en el momento.
- Preparacion de datasets de voz: se cortan grabaciones largas en segmentos por frase o palabra con marcas temporales exactas, facilitando el etiquetado para entrenamiento de modelos ASR o TTS.
- Sincronizacion de letras de canciones: se alinea la letra con la pista de audio para visualizaciones o aplicaciones musicales.
- Control de calidad de transcripciones: comparar los tiempos alineados con una transcripcion permite detectar omisiones o desajustes en el texto respecto al audio.
- Postproduccion y doblaje: localizar con precision en que momento se pronuncia cada palabra para ajustar cortes, doblajes o efectos.
- Herramientas de accesibilidad: generacion de subtitulos sincronizados para contenido en italiano en entornos sin conectividad, gracias a la ejecucion local en CPU o GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 0,6 GB y los pesos se sirven en 16 bits, por lo que la huella de memoria es del orden de unos cientos de MB, mas el estado de activaciones segun la duracion del audio.
- GPU compatibles: el runtime voxalign soporta Metal (Apple), Vulkan y CUDA (NVIDIA); no se detallan modelos concretos.
- GPU de consumo: por el tamano del modelo (aproximadamente 300 M de parametros en 16 bits) es previsible que quepa en GPUs de consumo, aunque la model card no confirma modelos especificos.
- CPU: soportada como alternativa de ejecucion sin GPU.
- Opciones de despliegue: herramienta de linea de comandos voxalign y biblioteca Rust voxalign; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a esta tarea).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Idiomas | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| voxalign-xlsr-53-italian | Alineamiento forzado | aprox. 300 M | Italiano | Apache-2.0 | Burn, runtime Rust (voxalign) |
| jonatasgrosman/wav2vec2-large-xlsr-53-italian | ASR (modelo base) | aprox. 300 M | Italiano | Apache-2.0 | safetensors / transformers |
| voxalign-mms-300m | Alineamiento forzado multilingue | aprox. 300 M | Multilingue | CC-BY-NC-4.0 | Burn, runtime Rust (voxalign) |
| Montreal Forced Aligner (MFA) | Alineamiento forzado | no disponible | Multiples | no disponible en la informacion | Herramienta Python |

El modelo base es un ASR, no un alineador, por lo que la comparacion directa es limitada; se incluye como referencia de origen. La alternativa multilingue de la propia familia (voxalign-mms-300m) cubre mas idiomas pero con licencia CC-BY-NC-4.0, no apta para uso comercial sin restricciones. No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- No transcribe: exige disponer previamente del texto exacto de lo que se dice en el audio; si el texto no coincide con el habla, el alineamiento fallara o sera impreciso.
- Solo italiano: no cubre otros idiomas; para multilenguaje existe voxalign-mms-300m, con licencia no comercial.
- Modelo derivado sin reentrenamiento: la calidad del alineamiento depende de la calidad del modelo base y de la conversion; no se han publicado metricas de error de alineamiento.
- Riesgo de desalineacion en audio con ruido, musica de fondo, solapamiento de voces o habla no nativa.
- Sin datos publicados sobre sesgos; al ser un modelo acustico especializado, los sesgos se manifestarian como peor alineamiento en determinados acentos o variedades dialectales del italiano.
- Licencia Apache-2.0 permisiva para uso comercial, heredada del modelo original, pero conviene verificar las condiciones del modelo base.
- Sin benchmarks publicados: no hay evidencia cuantitativa de precision temporal para valorar su idoneidad en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema joven y poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AxonPod/voxalign-xlsr-53-italian
- Repositorio de voxalign: https://github.com/AxonPod/voxalign
- Modelo base: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-italian
- Runtime Burn: https://burn.dev
- Modelo multilingue de la familia: https://huggingface.co/AxonPod/voxalign-mms-300m
- Modelo para espanol: https://huggingface.co/AxonPod/voxalign-xlsr-53-spanish
