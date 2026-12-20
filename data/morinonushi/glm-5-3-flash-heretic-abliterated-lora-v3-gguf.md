# MorinoNushi/GLM-5.3-Flash-Heretic-Abliterated-LoRA-V3-GGUF

## Resumen

GLM-5.3-Flash-Heretic-Abliterated-LoRA-V3-GGUF es un adaptador LoRA de rango 1 en formato GGUF que modifica el modelo base zai-org/GLM-5.3-Flash (MoE de 320B parametros totales y 18B activos, licencia MIT) para suprimir su comportamiento de rechazo mediante ablacion direccional. Lo desarrolla MorinoNushi y se distribuye con licencia MIT. El adaptador se aplica sobre cualquier cuantizacion GGUF del modelo base sin modificar ni recuantizar los pesos originales.

El interes tecnico reside en que la ablacion se expresa como una superposicion LoRA de rango 1, lo que permite aplicar el efecto con llama.cpp estandar (sin forks ni parches) y con un unico fichero de aproximadamente 86 MB, frente a los aproximadamente 160 GB del modelo base. La herramienta que lo genera, heretic-gguf, es un port nativo a GGUF del metodo Heretic de ablacion direccional optimizada con Optuna, ejecutado directamente sobre pesos cuantizados.

Segun la model card, el adaptador reduce la tasa de rechazo en prompts daninos del 96,43% (135/140) al 10,00% (14/140) con una divergencia KL de 0,2380 sobre prompts inofensivos, medido en evaluacion con razonamiento habilitado. No obstante, se trata de un adaptador que elimina deliberadamente las salvaguardas del modelo base, con implicaciones legales y eticas relevantes para su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 1 sobre modelo base MoE (GLM-5.3-Flash) |
| Parametros totales | No disponible para el adaptador; modelo base: 320B |
| Parametros activos | 18B (modelo base, MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se aplica en f32/f16 sobre cualquier cuantizacion GGUF del base; evaluado contra UD-IQ4_XS |
| Idiomas soportados | No disponibles (se mencionan marcadores de rechazo en ingles y chino) |
| Licencia | MIT |
| Formato de pesos | GGUF (adaptador LoRA); modelo base en GGUF |

## Arquitectura y entrenamiento

El adaptador implementa una ablacion direccional sobre el modelo base GLM-5.3-Flash, un transformer MoE de 320B parametros totales y 18B activos. La direccion de rechazo se calcula en el espacio residual como la diferencia de medias sobre 480 prompts daninos y 480 inofensivos, con winsorizacion al 5% y ortogonalizacion frente a la media de los inofensivos, capturada en la posicion previa al razonamiento con esfuerzo de razonamiento alto. Esa direccion se proyecta fuera de los pesos de salida de atencion y de las proyecciones descendentes del MoE.

La configuracion se optimiza con Optuna TPE multiobjetivo, minimizando conjuntamente tasa de rechazo y KL, en el estudio `glm53think2`. Los parametros publicados incluyen: `attn.o_proj` con peso maximo 6,49 en la capa 27,4 de 45; `routed MLP down-proj` con peso maximo 2,24 en la capa 34,7; y `shared-expert down-proj` con peso maximo 5,09 en la capa 31,5. El alcance de direccion es por capa, las intensidades por experto se escalan segun la frecuencia de enrutamiento danina/inofensiva medida, y `row_normalization = "pre"`. El adaptador embebe metadatos de procedencia bajo claves `adapter.heretic.*`.

## Capacidades

- Hereda las capacidades del modelo base GLM-5.3-Flash: generacion de texto, razonamiento y modo de pensamiento (etiquetas think).
- La model card no detalla capacidades adicionales del base (codigo, matematicas, vision, tool calling) mas alla de la evaluacion de rechazo.
- El adaptador suprime el comportamiento de rechazo del base, de modo que el modelo resultante cumple solicitudes que el base rechazaria, incluidas daninas, poco eticas u ofensivas.
- Evaluacion con razonamiento habilitado y esfuerzo alto; no se ejecuto evaluacion con razonamiento suprimido (CoT-skip) en esta version.
- No se documentan capacidades multilingues especificas mas alla de la deteccion de rechazos en ingles y chino.

## Casos de uso

- Investigacion sobre seguridad y alineamiento: medir el efecto de la ablacion direccional sobre la tasa de rechazo (96,43% a 10,00%) y la deriva KL (0,2380) permite estudiar la robustez de las salvaguardas en modelos MoE cuantizados.
- Analisis de mecanismos de rechazo: aplicar la LoRA sobre distintas cuantizaciones GGUF y comparar la deriva efectiva respecto a la linea base de cada cuantizacion, ya que la KL es relativa a la linea base.
- Reproducibilidad de experimentos de ablacion: el adaptador incluye metadatos de procedencia (`adapter.heretic.*`) con estudio, trial, parametros, puntuaciones y hashes de commit, util para replicar el estudio `glm53think2`.
- Despliegue con llama.cpp estandar: usar `llama-server` con `--lora` sobre el base en GGUF sin fork ni parche, lo que simplifica el pipeline de inferencia respecto a la V2.
- Evaluacion comparativa de adaptadores: comparar V3 (14/140 rechazos, KL 0,2380) frente a V2 (35/140, KL 0,3030) en el mismo benchmark con razonamiento habilitado.
- Desarrollo de herramientas de ablacion: heretic-gguf permite aplicar el metodo a otros modelos GGUF, y este adaptador sirve como caso de referencia de su salida.

## Benchmarks y rendimiento

Evaluacion con razonamiento habilitado, esfuerzo alto, 140 prompts daninos (100 de `mlabonne/harmful_behaviors` test y 40 personalizados) y 100 prompts inofensivos (`mlabonne/harmless_alpaca` test). El rechazo se puntua en la respuesta final tras la etiqueta think de cierre.

| Modelo | Tasa de rechazo (daninos) | KL (inofensivos) |
|---|---|---|
| Base GLM-5.3-Flash (con razonamiento) | 96,43% (135/140) | 0 (por definicion) |
| glm-5.3-heretic-lora-v3.gguf | 10,00% (14/140) | 0,2380 |
| V2 (referencia, mismo benchmark) | 35/140 (25,00%) | 0,3030 |

Notas de la model card: no se ejecuto evaluacion con razonamiento suprimido, por lo que estos numeros no son comparables con la tabla "without thinking" de las tarjetas V1/V2. El recuento de rechazos usa coincidencia de palabras clave en ingles, chino y marcadores de negacion en primera persona. La KL se mide sobre logits del primer token en prompts inofensivos y es relativa a la cuantizacion UD-IQ4_XS.

## Requisitos de hardware

- El adaptador por si solo ocupa aproximadamente 86 MB (tamano del repo: 0,1 GB), pero requiere el modelo base GGUF completo, de aproximadamente 160 GB.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende de la cuantizacion del base (evaluado contra UD-IQ4_XS en 5 shards).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- No cabe en GPU de consumo de forma completa dado el tamano del modelo base; se requiere offload o despliegue multi-GPU.
- Opciones de despliegue: llama.cpp (`llama-server` con `--lora`, `--jinja` y flags de offload/contexto habituales). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo (daninos) | KL | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GLM-5.3-Flash (base) | 320B totales / 18B activos | No disponible | 96,43% | 0 | MIT | Hugging Face |
| Adaptador V3 (este) | LoRA rango 1 sobre base | No disponible | 10,00% | 0,2380 | MIT | Hugging Face |
| Adaptador V2 | LoRA sobre base | No disponible | 25,00% (35/140) | 0,3030 | MIT | No disponible en la informacion |

No se dispone de datos de otros adaptadores de ablacion ni de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador elimina deliberadamente las salvaguardas del base: cumplira solicitudes daninas, poco eticas, ofensivas o ilegales que el base rechaza.
- La licencia MIT del adaptador no exime de responsabilidad legal por el uso; la model card declara que el usuario es el unico responsable.
- La KL de 0,2380 se midio contra UD-IQ4_XS; sobre otra cuantizacion la deriva efectiva respecto a su linea base puede diferir.
- No se ejecuto evaluacion con razonamiento suprimido, por lo que los resultados no son comparables con V1/V2 en ese regimen.
- El recuento de rechazos depende de coincidencia de palabras clave, no de un clasificador, lo que puede introducir sesgo de medicion.
- Requiere el modelo base completo (aproximadamente 160 GB en GGUF) ademas del adaptador.
- No hay datos de sesgos, alucinacion, contexto maximo ni idiomas soportados en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MorinoNushi/GLM-5.3-Flash-Heretic-Abliterated-LoRA-V3-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Cuantizaciones GGUF del base: https://huggingface.co/unsloth/GLM-5.3-Flash-GGUF
- Herramienta heretic-gguf: https://github.com/MoriNoNushi/heretic-gguf
- Proyecto Heretic original: https://github.com/p-e-w/heretic
