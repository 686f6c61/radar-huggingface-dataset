# buddhist-nlp/mitra-sanskrit-ocr-gguf

## Resumen

mitra-sanskrit-ocr-gguf es la distribucion en formato GGUF de mitra-sanskrit-ocr, un ajuste fino completo de Surya-OCR-2 orientado al reconocimiento optico de caracteres (OCR) de sanscrito impreso en escritura devanagari. Lo desarrolla buddhist-nlp, un proyecto centrado en procesamiento de lenguaje natural para textos budistas, y resuelve un problema concreto: los motores OCR genericos rinden mal sobre tipografia devanagari de ediciones tradicionales, especialmente en impresiones antiguas o de letterpress. Esta variante GGUF existe para permitir su uso en llama.cpp, lo que habilita la inferencia en Apple Silicon (Metal, M1 y posteriores) y en maquinas sin GPU NVIDIA.

El modelo base es un fine-tune completo de Surya-OCR-2, un modelo multimodal de imagen a texto, y conserva su arquitectura y su encoder de vision, que tambien fue reentrenado. Con 632.103.744 parametros (aproximadamente 632 millones), es un modelo compacto disenado para una tarea estrecha y especializada, no para proposito general. La relevancia actual radica en que digitalizar corpus sanscritos requiere OCR fiable sobre devanagari, y las alternativas genericas no alcanzan la precision necesaria en material impreso historico.

La distribucion GGUF incluye dos ficheros en precision F16: el modelo de lenguaje y el encoder de vision (mmproj), con el mismo diseno de tensores que la version GGUF de Surya-OCR-2, de modo que cualquier llama.cpp capaz de ejecutar Surya puede ejecutar este modelo. No se incluye la cabeza MTP porque llama.cpp no la utiliza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal imagen-a-texto basado en Surya-OCR-2 (encoder de vision mas modelo de lenguaje); detalles internos no disponibles |
| Parametros totales | 632.103.744 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (ficheros GGUF en precision F16) |
| Idiomas soportados | sa (sanscrito) |
| Licencia | openrail (AI Pubs OpenRAIL-M modificada, con restricciones de uso) |
| Formato de pesos | GGUF (modelo de lenguaje y mmproj/encoder de vision, ambos F16) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de Surya-OCR-2, un sistema OCR multimodal que combina un encoder de vision con un modelo de lenguaje para transcribir imagenes de pagina a texto. En esta version GGUF el encoder de vision tambien esta ajustado, y se distribuye como fichero mmproj independiente. El modelo base incorpora una cabeza MTP (multi-token prediction) que no se incluye en la conversion a GGUF porque llama.cpp no la emplea.

Los datos de entrenamiento concretos (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada; la model card remite a la ficha del modelo principal para esos detalles. La innovacion practica de esta distribucion es la paridad de precision con el despliegue en vLLM cuando se configura correctamente el parametro de resolucion de imagen: sobre una referencia mecanografiada de 24 paginas de una edicion letterpress de 1971, el modelo produjo 71 errores propios con llama.cpp frente a 69 con vLLM.

## Capacidades

- Reconocimiento optico de caracteres sobre sanscrito impreso en escritura devanagari.
- Transcripcion de imagenes de pagina completa a texto (pipeline image-to-text).
- Procesamiento de tipografia de imprenta, incluido material de letterpress antiguo.
- Ejecucion en llama.cpp con soporte de Metal en Apple Silicon y en equipos sin GPU NVIDIA.
- Compatible con el cliente surya-ocr (version 0.22.1 probada) mediante variables de entorno para seleccionar el repositorio y los ficheros GGUF.
- No se documentan capacidades de tool calling, agentes, vision general, audio ni modo de razonamiento extendido.

## Casos de uso

- Digitalizacion de ediciones impresas de textos budistas sanscritos: el modelo transcribe paginas completas de devanagari a texto plano, lo que permite construir corpus buscables a partir de escaneos de bibliotecas y archivos monasticos.
- Creacion de corpus paralelos para investigacion filologica: al convertir ediciones impresas a texto alineado por pagina, se facilita la comparacion entre ediciones y la anotacion linguistica posterior.
- Procesamiento por lotes en estaciones de trabajo macOS: gracias al formato GGUF y al soporte Metal, un investigador puede ejecutar el OCR en un Mac con M1 o posterior sin depender de servidores con GPU NVIDIA.
- Despliegue en entornos sin GPU dedicada: al funcionar en llama.cpp sobre CPU o Metal, permite montar servicios de OCR en infraestructura modesta, util para proyectos academicos con presupuesto limitado.
- Verificacion y correccion de transcripciones existentes: el modelo sirve como segundo motor de OCR para contrastar resultados de otros sistemas y detectar discrepancias en pasajes dificiles.
- Preservacion digital de fondos de letterpress: el modelo fue evaluado sobre una edicion de 1971 y mantiene una tasa de error baja en ese tipo de impresion, lo que lo hace adecuado para digitalizar material tipografico antiguo con calidad controlada.
- Integracion en flujos de trabajo con surya-ocr: mediante las variables SURYA_GGUF_REPO, SURYA_GGUF_MODEL_FILE y SURYA_GGUF_MMPROJ_FILE se puede encajar el modelo en pipelines existentes basados en ese cliente sin cambiar de herramienta.

## Benchmarks y rendimiento

| Prueba | llama.cpp (GGUF) | vLLM (modelo base) |
|---|---|---|
| Errores propios sobre referencia mecanografiada de 24 paginas (edicion letterpress de 1971) | 71 | 69 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros); los unicos datos de rendimiento corresponden a la comparacion de errores descrita en la model card.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1.5 GB en total (modelo de lenguaje y encoder de vision en F16), por lo que la inferencia cabe en torno a esa cifra mas el espacio de trabajo del contexto y de las imagenes procesadas.
- GPU recomendadas: no se especifican modelos concretos; el caso de uso documentado es Apple Silicon (M1 y posteriores, Metal) y equipos sin GPU NVIDIA.
- Cabe en GPU de consumo: si, dado el tamano reducido del modelo; no se detallan modelos concretos de GPU de consumo en la informacion disponible.
- Opciones de despliegue: llama.cpp (con el cliente surya-ocr 0.22.1) y vLLM para el modelo base; Ollama y TGI no se mencionan.
- Parametro critico: es necesario fijar --image-max-tokens 6144 en llama.cpp; sin ello la pagina se lee a aproximadamente la mitad de la resolucion de entrenamiento y los errores en texto pequeno aumentan de forma notable.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| mitra-sanskrit-ocr-gguf | 632 M | no disponible | sa | openrail | GGUF F16 | Especializado en sanscrito devanagari impreso; ejecutable en llama.cpp |
| Surya-OCR-2 (datalab-to) | no disponible | no disponible | no disponible | no disponible | pesos originales y GGUF | Modelo generalista del que deriva; el ajuste fino mejora el rendimiento en sanscrito |
| mitra-sanskrit-ocr (modelo base) | 632 M | no disponible | sa | openrail | safetensors | Misma especializacion, pensado para vLLM; incluye cabeza MTP |

No se dispone de datos de otros modelos OCR especializados en sanscrito en la informacion proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Especializacion estrecha: solo cubre sanscrito en escritura devanagari; no es un modelo de proposito general ni un asistente conversacional.
- Riesgo de error en texto pequeno: sin el parametro --image-max-tokens 6144 la precision cae de forma apreciable, por lo que una configuracion incorrecta degrada la calidad de forma silenciosa.
- Compatibilidad de cliente: probado con surya-ocr 0.22.1; versiones posteriores del cliente esperan un nombre de modelo distinto, lo que puede romper la integracion.
- Licencia: AI Pubs OpenRAIL-M modificada, con restricciones de uso basadas en el uso; es necesario revisar el fichero LICENSE antes de un despliegue comercial.
- Datos de entrenamiento y limitaciones detalladas: la model card remite a la ficha del modelo principal, por lo que esta distribucion no documenta sesgos, composicion del corpus ni riesgos de alucinacion de forma independiente.
- Cabeza MTP ausente: la conversion a GGUF no incluye esa cabeza, de modo que no se puede reproducir en llama.cpp cualquier funcionalidad que dependa de ella.
- Idiomas: unicamente sanscrito (sa); no se documenta soporte para hindi, nepali u otras lenguas en devanagari.

## Enlaces

- Repositorio GGUF: https://huggingface.co/buddhist-nlp/mitra-sanskrit-ocr-gguf
- Modelo base: https://huggingface.co/buddhist-nlp/mitra-sanskrit-ocr
- GGUF de referencia de Surya-OCR-2: https://huggingface.co/datalab-to/surya-ocr-2-gguf
