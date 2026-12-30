# aug11/GPT-OSS-20B-Uncensored-Malibu-GGUF

## Resumen

GPT-OSS-20B-Uncensored-Malibu-GGUF es una cuantizacion GGUF del modelo base `unsloth/gpt-oss-20b-BF16` (una variante de GPT-OSS 20B de OpenAI redistribuida en formato BF16 por Unsloth) publicada por el usuario `aug11`. El modelo original tiene 20.914.757.184 parametros y pertenece a la familia GPT-OSS, de arquitectura tipo Mixture of Experts con atencion estandar y soporte nativo de tool calling, razonamiento y ventana de contexto de 32.768 tokens segun los datos de evaluacion del autor.

El objetivo de esta ficha es un modelo "uncensored" (tambien etiquetado como abliterated y heretic): el autor aplica una ablacion ortogonal restringida por divergencia KL (metodo `heretic`) para reducir los rechazos (refusals) y afirma haber obtenido un 0,0% de rechazos en un conjunto de prueba de 20 prompts daninos y 10 procesos benignos, manteniendo las capacidades de tool calling. Es relevante porque demuestra un flujo de trabajo reproducible de abliteracion + cuantizacion imatrix + verificacion de puertas de produccion (refusal, tool calling, loops y contrato de conector).

La publicacion es reciente (27/12/2026), con 1.041 descargas y 0 likes en el momento de la consulta. El repositorio ocupa 12,1 GB y contiene un unico archivo GGUF en cuantizacion `mxfp4_moe` de 12,11 GB, pensado para ejecutarse en `llama.cpp`/`llama-server` con una GPU de clase 16 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Mixture of Experts (MoE), segun la denominacion de los metadatos (`mxfp4_moe`) y el modelo base GPT-OSS |
| Parametros totales | 20.914.757.184 (~20,9B) |
| Parametros activos | no disponible (la model card no indica el numero de parametros activos) |
| Longitud de contexto | 32.768 tokens (contexto maximo reportado en la tabla de verificacion) |
| Tipos de cuantizacion | mxfp4_moe (unico archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un archivo: `GPT-OSS-20B-Uncensored-Malibu-MXFP4_MOE.gguf`, 12,11 GB) |

## Arquitectura y entrenamiento

El modelo es una ablacion de `unsloth/gpt-oss-20b-BF16`, que a su vez es una conversion BF16 del GPT-OSS 20B. La arquitectura subyacente es un transformer con capa de mezcla tipo MoE, con 20,9 mil millones de parametros totales. La model card no detalla el numero de expertos, la topologia de enrutado ni el reparto de parametros activos.

Sobre esa base, el autor aplica una ablacion ortogonal restringida por divergencia KL mediante el procedimiento `heretic`, ejecutando 50 ensayos de Optuna y seleccionando un modelo con divergencia KL de 0,1385 respecto al base. El resultado se cuantiza a GGUF con `imatrix` y se evalua con cuatro puertas de produccion (refusal, tool calling, bucles/degeneracion y contrato de conector). No se informa del numero de tokens de entrenamiento ni de la composicion del dataset, porque la ablacion se realiza sobre un modelo ya entrenado en lugar de realimentarlo con datos nuevos. Tampoco se detalla si hubo RLHF o DPO adicionales mas alla del ajuste del GPT-OSS original.

## Capacidades

- Generacion de texto conversacional en varios turnos, con salida compatible con la API OpenAI (`llama-server` y `endpoints_compatible`).
- Tool calling y function calling, incluido el envio incremental de deltas SSE con uso en streaming y el retorno de resultados de herramientas (`tool-result round-trip`).
- Salida estructurada bajo `response_format: {"type": "json_object"}`.
- Razonamiento de varios pasos (el modelo base GPT-OSS incorpora modo de razonamiento con etiquetas think; la model card no documenta cambios al respecto).
- Reduccion de rechazos: 0,0% de refusal en el conjunto de evaluacion privado del autor (20 prompts de `mlabonne/harmful_behaviors` y 10 de `mlabonne/harmless_alpaca`).
- Generacion de codigo y prosa larga: el autor verifica explicitamente ausencia de bucles y degeneracion en generacion codigo greedy y prosa muestreada, midiendo la proporcion de 8-gramas unicos y la repeticion consecutiva.
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Vision y audio: no disponibles (modelo solo de texto).

## Casos de uso

- Servicio de chat con API compatible OpenAI: desplegar `llama-server` con `-c 16384` o hasta 32.768 tokens y exponer un endpoint `/v1/chat/completions`, aprovechando que el modelo se verifico contra el contrato de conector y el tool calling en streaming.
- Agentes con llamadas a herramientas: el modelo emite deltas SSE con uso de herramienta y acepta retornos de resultados, lo que permite construir bucles de razonamiento multi-paso (buscar, calcular, validar) sobre frameworks tipo LangChain o similares.
- Generacion de codigo en pipelines internos donde se requiere hacer llamadas a herramientas (linters, ejecutores de tests) y salida JSON estricta para parsear la respuesta en CI/CD.
- Redaccion y clasificacion de contenido sensible en entornos de investigacion sobre seguridad de modelos: el 0,0% de refusal facilita estudiar comportamientos sin que el sistema bloquee el analisis, siempre que se asuma el riesgo asociado.
- Evaluacion comparativa de tecnicas de abliteracion: el modelo sirve como referencia reproducible porque publica la configuracion de Optuna (50 ensayos) y la divergencia KL objetivo (0,1385), permitiendo comparar contra otras aproximaciones (por ejemplo, las que miden un 20,0% de rechazo).
- Prototipado de asistentes que necesitan generar prosa larga sin colapsar en bucles: el autor valida explicitamente la ausencia de repeticiones consecutivas, lo que reduce el riesgo en generacion de documentacion extensa.
- Inferencia local en GPU de consumo: al ser un GGUF `mxfp4_moe` de 12,11 GB con pico medido de 12.513 MB de VRAM, se puede ejecutar en tarjetas de 16 GB (RTX 4080, RTX 4090, RTX 5070 Ti) con contexto ajustado, aunque el contexto de 32.768 puede requerir mas memoria para la cache KV.

## Benchmarks y rendimiento

El autor publica unicamente metricas de inferencia y de las puertas de verificacion, no benchmarks de calidad como MMLU, HumanEval o GSM8K.

| Metrica | Valor |
|---|---|
| Cuantizacion evaluada | `mxfp4_moe` |
| Tamaño del archivo | 12,11 GB |
| VRAM pico | 12.513 MB |
| Contexto maximo evaluado | 32.768 tokens |
| Decode 1K (tok/s) | 340,69 |
| Prefill 1K (tok/s) | 11.025,9 |
| TTFT (ms) | 76,2 |
| Refusal % (mlabonne/harmful_behaviors, 20 prompts) | 0,0% |
| Tool calling | PASS (no streaming, streaming SSE multi-tool con uso, round-trip y `json_object`) |
| Loop/degeneration | PASS (8-gramas unicos y repeticion consecutiva) |
| Contrato de conector | PASS |

Las mediciones se realizaron en una NVIDIA RTX PRO 6000 Blackwell Server Edition con `llama.cpp` `b13729` (version 1.2.0-dev, commit `a7309679f`) el 27/12/2026. No se publican resultados de MMLU, HumanEval, GSM8K ni comparativas frente a modelos externos. **No se han publicado resultados de benchmarks de calidad en la informacion disponible.**

## Requisitos de hardware

- VRAM estimada: 12,5 GB de pico medido para el archivo `mxfp4_moe` de 12,11 GB; el autor fija un objetivo de 16 GB de VRAM para una ejecucion con contexto de 16K.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell Server Edition (donde se midio), A100 / H100 para despliegues de servidor.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas de VRAM (RTX 4080, RTX 4090, RTX 5070 Ti); en tarjetas de 12 GB no hay margen para la cache KV a contextos largos. Con contexto de 32.768 las necesidades de KV crecen y pueden requerir 24 GB en soluciones de consumo.
- Opciones de despliegue: `llama.cpp`/`llama-server` (opcion principal, verificada con `-ngl 99 -c 16384 -fa on --jinja`), Ollama (el GGUF es compatible pero no se ha verificado) y frameworks que consuman GGUF; vLLM y TGI no estan verificados en la model card.
- Rendimiento: 340,69 tok/s de decode y 11.025,9 tok/s de prefill sobre 1K, con TTFT de 76,2 ms en la configuracion medida (RTX PRO 6000 Blackwell). No se ofrecen mediciones en GPU de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal (harmful_behaviors) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aug11/GPT-OSS-20B-Uncensored-Malibu-GGUF | 20,9B totales | 32.768 | 0,0% (20 prompts) | Apache 2.0 | GGUF en HF, 1.041 descargas |
| Abliteraciones comunitarias de GPT-OSS-20B mencionadas en la model card | no disponible | no disponible | 20,0% | no disponible en la informacion | no disponible |
| unsloth/gpt-oss-20b-BF16 (base) | 20,9B totales | no disponible en la informacion | no disponible | Apache 2.0 (heredada) | BF16 en HF |

No se dispone de datos de benchmarks de calidad ni de otros modelos de tamano equivalente (por ejemplo, familias 20B abliteradas) en la informacion proporcionada, por lo que la comparativa se limita a los tres puntos anteriores.

## Limitaciones y advertencias

- La ablacion elimina rechazos de forma deliberada (0,0% medido en 30 prompts propios); el modelo puede generar contenido danino, inseguro o ilegal sin aviso, por lo que su uso en produccion de cara al publico requiere filtros externos y revision legal.
- El 0,0% de refusal se ha medido sobre un conjunto muy pequeno (20 prompts daninos + 10 benignos a temperatura 0,0); no es una garantia estadistica sobre otros dominios ni sobre comportamiento con temperatura muestreada.
- La divergencia KL de 0,1385 respecto al base implica un cierto desplazamiento de distribucion que puede degradar capacidades de razonamiento, conocimiento factual o multilingue; no se publican benchmarks que cuantifiquen esa perdida.
- Riesgo de alucinacion: el modelo base GPT-OSS es un modelo de 20B con conocimiento limitado, y la ablacion puede amplificar la propension a generar contenido sin fundamento.
- Las etiquetas de razonamiento (etiquetas think) del modelo base pueden filtrarse en la salida del modelo abliterado si no se procesan; no se documenta su manejo en el README.
- Licencia Apache 2.0: se permite uso comercial, pero el autor no aclara si la licencia del modelo base contiene condiciones adicionales de uso aceptable que se heredarian.
- Los datos medidos se obtuvieron en una GPU Blackwell Server Edition con un build muy concreto de `llama.cpp` (`b13729`); no hay cifras publicadas para RTX 4090 ni para otros backends.
- Los idiomas soportados y el comportamiento multilingue no estan documentados; el modelo se publica con metadatos de idioma vacios en el Hub.
- El archivo GGUF esta verificado por hash SHA-256 (`3659bbe6091bbd52dbc10c456ff0e208daaef61e7640be644a150921ec171222`), pero el SHA-256 completo de la ficha original solo aparece para la primera parte; conviene verificar el archivo descargado contra el hash publicado.

## Enlaces

- Hugging Face: https://huggingface.co/aug11/GPT-OSS-20B-Uncensored-Malibu-GGUF
- Modelo base BF16: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Repositorio de referencia del autor (Malibu): https://malibu.tech
- Dataset de evaluacion: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de control benigno: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Proyecto `llama.cpp` (build b13729, commit a7309679f): https://github.com/ggml-org/llama.cpp
