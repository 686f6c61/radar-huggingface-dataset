# gringo1980/gemma4-creative-micro-e2b

## Resumen

Gemma4 Creative Micro E2B es la edicion mas ligera de la familia de asistentes de prompt engineering creativo publicada por el usuario gringo1980, construida sobre la arquitectura elastica Gemma 4 E2B de Google en su variante QAT Q4_K_M. El modelo no genera imagenes ni video: su funcion es transformar una idea breve en un prompt tecnico y detallado para modelos externos de generacion visual (ComfyUI, FLUX, Z-Image, modelos de video), o analizar una imagen de referencia y devolver prompts, instrucciones de edicion y bloques de prompt negativo.

La relevancia de esta edicion radica en su huella de memoria: con unos 4,40 GB de pesos descargados y un consumo medido de en torno a 3,0-3,3 GB de VRAM en el proceso del modelo (contexto 2048-8192, con o sin imagen de referencia), esta pensada para equipos con GPU de 4-8 GB, portatiles y sistemas con memoria limitada. El modelo base es google/gemma-4-E2B-it-qat-q4_0-unquantized, con licencia Apache 2.0 y soporte declarado unicamente para ingles.

El estado del repositorio es "preparado para publicacion, no publicado todavia": el repositorio no incluye pesos (0,0 GB) y solo contiene el Modelfile y la documentacion asociada. Las etiquetas indican que el modelo base ha sido sometido a abliteration (eliminacion de mecanismos de rechazo), lo que condiciona su comportamiento en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Gemma 4, variante elastica E2B (detalles internos no disponibles) |
| Parametros totales | No disponible (la nomenclatura E2B sugiere del orden de 2.000 millones, sin confirmacion en la informacion proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 8192 tokens (medido en las pruebas de rendimiento del autor) |
| Tipos de cuantizacion | QAT Q4_K_M (cuantizacion consciente de cuantizacion en 4 bits, formato K-quant medio) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Ollama (Modelfile); pesos base en formato Ollama, sin safetensors ni GGUF en el repositorio |
| Tamano del repositorio | 0,0 GB (no incluye pesos; descarga base de ~4,40 GB / 4.402.962.478 bytes) |
| Modelo base | google/gemma-4-E2B-it-qat-q4_0-unquantized (finetune) |
| Libreria | Ollama |
| Modalidad | Texto y vision (analisis de imagen de referencia) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo se reconstruye sobre la arquitectura elastica Gemma 4 E2B de Google, en su version instruct con cuantizacion consciente de cuantizacion (QAT) Q4_K_M. El autor no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el ajuste. El modelo base ha sido modificado mediante abliteration, una tecnica que elimina direcciones de activacion asociadas al rechazo, y sobre el se aplica un system prompt de ingenieria creativa que se conserva byte a byte respecto a las ediciones 26B y Nano de la familia.

La innovacion principal no es arquitectonica sino de producto: el system prompt incluye reconocimiento automatico de intencion creativa que clasifica cada peticion (texto a imagen, imagen a imagen, texto a video, imagen a video, analisis de referencia, reconstruccion de prompt, edicion de imagen, mejora de prompt u optimizacion especifica de modelo) y aplica la guia correspondiente sin que el usuario tenga que seleccionar un modo. La edicion Micro anade ademas una instruccion final propia (system-prompt-addendum.txt) que suprime los prompts negativos no solicitados, por lo que su system prompt completo no es identico al de las otras ediciones. El autor advierte explicitamente de que la calidad creativa, el nivel de detalle descriptivo y el seguimiento de instrucciones pueden diferir entre ediciones y que Micro no debe asumirse como un reemplazo directo de igual calidad.

## Capacidades

- Expansion detallada de prompts creativos para generacion de imagen a partir de texto.
- Generacion de prompts de texto a video e imagen a video con movimiento de camara explicito.
- Analisis de imagenes de referencia y reconstruccion de prompts a partir de ellas (vision).
- Generacion de instrucciones de edicion de imagen que preservan los elementos no modificados.
- Optimizacion de prompts especifica por modelo, por ejemplo bloques de etiquetas para ComfyUI.
- Generacion de prompts negativos, solo cuando se solicitan explicitamente.
- Clasificacion automatica de la intencion creativa de cada peticion y aplicacion de la guia correspondiente sin seleccion manual de modo.
- Capacidades multilingues: solo ingles declarado.
- No es un modelo de generacion de imagen ni de video: produce prompts para modelos externos.

## Casos de uso

- Generacion de prompts para ComfyUI en equipos modestos: el modelo ocupa unos 3,0-3,2 GB de VRAM en el proceso a contexto 2048-8192, por lo que puede convivir con un flujo de ComfyUI en GPUs de 4-8 GB, transformando una idea breve en un prompt con bloques de etiquetas y parametros tecnicos.
- Creacion de prompts de video con control de camara: para flujos de texto a video o imagen a video, el modelo genera descripciones con movimiento de camara explicito, util cuando se itera sobre planos concretos antes de lanzar la generacion.
- Analisis de imagenes de referencia y reconstruccion de prompts: con una imagen de referencia y 8192 tokens de contexto, el modelo mide unos 3308 MiB de VRAM y devuelve un prompt reconstruido o instrucciones de edicion que conservan los elementos que no deben cambiar.
- Iteracion de edicion de imagen: el modelo produce instrucciones de edicion que preservan los elementos no modificados, adecuado para flujos de retoque donde se encadenan varias pasadas sobre una misma imagen.
- Asistente integrado en Open WebUI: la documentacion del autor incluye integracion con Open WebUI, de modo que el modelo puede desplegarse como asistente conversacional de prompt engineering en un servidor domestico o portatil.
- Ejecucion sin GPU como respaldo: en modo solo CPU el autor midio 19,9 tok/s y 10,6 s hasta el primer token, suficiente para prompts cortos en portatiles sin GPU dedicada.
- Estandarizacion de prompts por modelo destino: la optimizacion especifica de modelo permite adaptar un mismo concepto a las convenciones de distintos motores (ComfyUI, FLUX, Z-Image) sin reescribir el prompt a mano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; la model card declara explicitamente que no reclama metricas de calidad. El autor si publica mediciones de rendimiento de inferencia en una RTX 3090 Ti con descarga completa en GPU:

| Configuracion | VRAM del proceso del modelo (medida) |
|---|---|
| Generacion de texto, contexto 2048 | 3040 MiB |
| Generacion de texto, contexto 4096 | 3048 MiB |
| Generacion de texto, contexto 8192 | 3202 MiB |
| Contexto 8192 + imagen de referencia (vision) | 3308 MiB |

- Carga en frio del modelo: 2,9-3,2 s.
- Generacion en caliente: 186,5-198,2 tok/s en doce ejecuciones instrumentadas.
- Respaldo solo CPU: 19,9 tok/s y 10,6 s hasta el primer token; suite completa de doce categorias en 24,8 s de tiempo total en un host con RTX 3090 Ti.
- Liberacion limpia de la GPU verificada.

## Requisitos de hardware

- VRAM estimada para inferencia: 3,0-3,2 GB de VRAM del proceso del modelo con contexto 2048-8192; 3,3 GB con imagen de referencia a contexto 8192.
- GPU recomendadas: el autor midio en una RTX 3090 Ti; no se han probado GPUs menores.
- Cabe en GPU de consumo: el autor estima que encaja de forma realista en tarjetas de 4 GB y de forma comoda en tarjetas de 6-8 GB; esta compatibilidad es una estimacion, no una afirmacion probada.
- Apple Silicon: plausible en equipos con 8 GB o mas de memoria unificada, pero no probado.
- Respaldo solo CPU: 19,9 tok/s y 10,6 s hasta el primer token, util para prompts cortos.
- Opciones de despliegue: Ollama (libreria declarada), con Modelfile propio; el autor menciona integracion con Open WebUI.
- Descarga de pesos: ~4,40 GB (4.402.962.478 bytes, ~4,10 GiB) desde el modelo base huihui_ai/gemma-4-abliterated:E2b-qat.
- Latencia y throughput: carga en frio 2,9-3,2 s; generacion en caliente 186,5-198,2 tok/s.

## Comparativa con modelos similares

El autor publica una comparativa dentro de su propia familia:

| | 26B (flagship) | Nano E4B | Micro E2B (esta edicion) |
|---|---|---|---|
| Instalacion Ollama | `ollama pull gringo1980/gemma4-creative:26b` | `ollama pull gringo1980/gemma4-creative:e4b` | `ollama pull gringo1980/gemma4-creative:e2b` |
| Descarga de pesos | ~17,99 GB | ~6,29 GB | ~4,40 GB (~76% menor que 26B) |
| VRAM medida, texto a contexto 8192 | ~16,3 GiB | 3203 MiB | 3202 MiB |
| VRAM medida, imagen de referencia a 8192 | 18,6-18,8 GiB | 4778 MiB | 3308 MiB |
| Velocidad medida | 129,5-133,7 tok/s | 121-134 tok/s | 186,5-198,2 tok/s |
| Respaldo solo CPU | No disponible | No disponible | 19,9 tok/s (medido) |
| Hardware recomendado | ~24 GiB de VRAM probados | Clase 8-12 GB (estimado) | Clase 4-8 GB (estimado) |
| Temperatura por defecto | 1 | 0,7 | 0 |

No se dispone de comparativa con modelos externos de la misma categoria (asistentes de prompt engineering) en la informacion proporcionada.

## Limitaciones y advertencias

- Estado del repositorio: preparado para publicacion pero no publicado; el repositorio no contiene pesos (0,0 GB) y la instalacion depende de descargar el modelo base desde Ollama.
- Abliteration: el modelo base ha sido modificado para eliminar mecanismos de rechazo, lo que puede incrementar la probabilidad de respuestas inapropiadas o sin filtros de seguridad; no es recomendable exponerlo directamente a usuarios finales sin capas de moderacion.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta documentado.
- Calidad creativa: el autor advierte de que la calidad, el detalle descriptivo y el seguimiento de instrucciones pueden diferir respecto a las ediciones 26B y Nano, y que Micro no debe asumirse como un reemplazo de igual calidad.
- System prompt no identico: Micro anade una instruccion final propia que suprime prompts negativos no solicitados, por lo que su comportamiento difiere del resto de la familia.
- Sin metricas de calidad: no se han publicado benchmarks; las unicas cifras son de rendimiento de inferencia.
- Compatibilidad con GPU menores y Apple Silicon: estimada, no probada.
- Riesgo de alucinacion en la reconstruccion de prompts a partir de imagenes de referencia: no hay evaluacion publicada de fidelidad.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y la modificacion por abliteration deben verificarse frente a las condiciones de uso de Gemma 4 de Google.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de adopcion ni validacion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gringo1980/gemma4-creative-micro-e2b
- Edicion 26B de la familia: https://huggingface.co/gringo1980/gemma4-creative-26b
- Edicion Nano E4B de la familia: https://huggingface.co/gringo1980/gemma4-creative-nano-e4b
- Modelo base: google/gemma-4-E2B-it-qat-q4_0-unquantized (referenciado en la model card; sin URL directa en la informacion proporcionada)
- Modelo base en Ollama para construccion local: huihui_ai/gemma-4-abliterated:E2b-qat
- Documentacion de instalacion: docs/INSTALL.md (en el repositorio)
- Documentacion de rendimiento: docs/PERFORMANCE.md (en el repositorio)
- Comparativa de la familia: docs/COMPARISON.md (en el repositorio)
- Showcase de doce categorias: showcase-prompts/SHOWCASE.md (en el repositorio)
