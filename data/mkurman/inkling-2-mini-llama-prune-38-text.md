# mkurman/Inkling-2-Mini-llama-prune-38-text

## Resumen

Inkling-2-Mini-llama-prune-38-text es un checkpoint derivado de `thinkingmachines/Inkling-2-Mini`, publicado por el usuario mkurman, en el que se ha aplicado una poda de expertos enrutados (de 128 a 80 por capa) y se ha eliminado por completo el codificador visual de 23 capas. El resultado es un modelo de solo texto con arquitectura MoE y bucle de capas (inkling2_loop), de 16,89B parametros totales y aproximadamente 3,4B parametros activos por token (top-8), con una longitud de contexto de 65.536 tokens.

La relevancia practica del checkpoint es de despliegue: reduce el tamano en disco de 19,53 GB a 13,01 GB (-33,4%) y la memoria de pesos en vLLM a unos 12,3 GiB, lo que permite servir 64k de contexto con tool calling y modo de razonamiento en una unica GPU de 24 GB (por ejemplo, RTX 3090 Ti o RTX 4090), frente a los 32 GB o mas recomendados para el modelo completo. La poda se realiza mediante REAP (Router-weighted Expert Activation Pruning) y corte directo de safetensors sobre los pesos nativos NVFP4 (capas 0-19) y MXFP8 (capas 20-23), sin descompresion ni recuantizacion intermedias, reteniendo un 93,42% de la energia REAP media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con nucleo en bucle (inkling2_loop): 24 capas fisicas, capas 6-17 repetidas 3 veces (48 logicas) |
| Parametros totales | 16.894.786.944 (16,89B) |
| Parametros activos | ~3,4B por token (top-8 expertos enrutados) |
| Longitud de contexto | 65.536 tokens (64k) |
| Tipos de cuantizacion | NVFP4 (capas 0-19) y MXFP8 (capas 20-23) nativos; 8-bit; etiqueta modelopt |
| Idiomas soportados | Ingles y multilingue (no se detalla la lista de idiomas) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (repo de 13,0 GB) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del base: un transformer MoE con nucleo en bucle, donde las capas fisicas 6 a 17 se ejecutan tres veces, lo que da 48 capas logicas sobre 24 fisicas. El banco de expertos enrutados se reduce de 128 a 80 expertos por capa (-37,5%), manteniendo la seleccion top-8 por token y, por tanto, los parametros activos por token sin cambios (~3,4B). El codificador visual ViT de 23 capas (637 MB, 422 tensores `model.visual.*`) se elimina por completo, junto con su `vision_config`.

La poda se hizo con REAP, puntuando cada experto por su contribucion residual ponderada por el router (sumatorio de peso de router por norma L2 de la salida del experto para los tokens en que entra en top-8). La calibracion uso 80 x 512 = 40.960 tokens mezclados de todas las categorias del dataset `angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k` (codigo, matematicas, razonamiento e ingles), acumulando 122.880 pasadas efectivas de token sobre las capas en bucle, con 0,0 expertos muertos. Se retuvieron los 80 mejores expertos por capa, ordenados de forma ascendente para preservar el orden relativo. El corte se aplico directamente sobre 184 tensores del checkpoint original (`w13_weight`, `w2_weight`, escalas de bloque por experto, `amax` por experto y tensores `gate.{weight,bias}`), actualizando en sincronia `config.json` (`n_routed_experts: 80`), `hf_quant_config.json` y `model.safetensors.index.json`. No se realizo fine-tuning posterior a la poda.

## Capacidades

- Generacion de texto en ingles y multilingue.
- Razonamiento con modo nativo de pensamiento (soportado en vLLM mediante `--reasoning-parser inkling`).
- Generacion de codigo y resolucion de problemas matematicos, segun la distribucion de calibracion.
- Tool calling y function calling automaticos (`--enable-auto-tool-choice --tool-call-parser inkling`).
- Flujos agente y razonamiento multi-paso.
- Contexto largo de hasta 65.536 tokens.
- Sin capacidades de vision: el codificador visual ha sido eliminado.

## Casos de uso

- Asistente de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD o en un IDE para completar, revisar y refactorizar codigo, apoyandose en el modo de razonamiento y en 64k de contexto para manejar repositorios o diffs extensos.
- Agentes con tool calling: con el parser de herramientas de vLLM activado, puede orquestar llamadas a APIs y funciones en flujos multi-paso, algo adecuado para automatizacion de tareas internas con presupuesto de GPU de 24 GB.
- Atencion al cliente automatizada: la ventana de 65.536 tokens permite conversaciones multi-turno con historial largo e inyeccion de documentacion de producto, con un coste de memoria de 12,3 GiB de pesos.
- Analisis de documentos largos en texto: resumen, extraccion de entidades y preguntas y respuestas sobre contratos, informes o articulos que quepan en 64k tokens.
- Razonamiento matematico y analitico: resolucion de problemas paso a paso con modo de razonamiento, util en herramientas educativas o de soporte a analistas.
- Despliegue en estaciones de trabajo con una sola GPU: servir el modelo en una RTX 3090 Ti o RTX 4090 con 24 GB, usando cache KV en FP8 para alcanzar el contexto completo, como alternativa economica al modelo base de 32 GB o mas.
- Evaluacion e investigacion de tecnicas de poda: el checkpoint sirve como referencia reproducible de REAP con corte directo sobre pesos cuantizados NVFP4/MXFP8.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| MMLU-50 (razonamiento, `max_tokens=1024`) | 91,9% con 34/37 completados; 68,0% global |
| Throughput agregado en la prueba anterior | 336-354 tokens/s |
| Energia REAP retenida (24 capas) | 93,42% de media; 88,63% en la peor capa |

No se han publicado en la informacion disponible resultados de HumanEval, GSM8K ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM de pesos en vLLM: 12,3 GiB; el checkpoint completo ocupa 13,01 GB en disco.
- Cabe en una GPU consumer de 24 GB (RTX 3090 Ti, RTX 4090) con contexto de 65.536 tokens usando cache KV en FP8; en GPUs de 32 GB o mas se puede usar cache KV en BF16 con mayor concurrencia.
- Configuracion verificada en una RTX 3090 Ti (24 GB, Ampere sm_86) con 80.623 tokens de cache KV FP8, equivalente a 1,23x de concurrencia a 64k de contexto.
- Despliegue con vLLM >= 0.35.0 (kernels Humming NVFP4/MXFP8 y `Inkling2LoopForConditionalGeneration`), con `--language-model-only` obligatorio al faltar el codificador visual.
- Carga con transformers >= 5.23.0 mediante `AutoModelForImageTextToText`, que descomprime NVFP4/MXFP8 a BF16 en memoria (mayor consumo de VRAM que en vLLM).
- Throughput observado en la evaluacion MMLU-50: 336-354 tokens/s agregados.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos/token | Contexto | Vision | Tamano checkpoint | Licencia |
|---|---|---|---|---|---|---|
| Inkling-2-Mini (base) | 26,4B | ~3,4B (top-8) | no disponible | Si (ViT 23 capas) | 19,53 GB | Apache 2.0 |
| Inkling-2-Mini-llama-prune-38-text (este) | 16,89B | ~3,4B (top-8) | 65.536 | No | 13,01 GB | Apache 2.0 |
| Inkling-2-Mini-llama-prune-38 (multimodal) | no disponible | no disponible | no disponible | Si (ViT 23 capas) | 13,64 GB | Apache 2.0 |

No se dispone de datos de benchmarks del modelo base ni del checkpoint multimodal en la informacion proporcionada, por lo que no se puede cuantificar la perdida de calidad frente a ellos.

## Limitaciones y advertencias

- Solo texto: cualquier entrada de imagen no es soportada porque `model.visual.*` y `vision_config` han sido eliminados.
- Compromiso de dominio: los expertos se seleccionaron con trafico equilibrado de ingles, codigo, matematicas y razonamiento; idiomas raros o conocimiento de nicho fuera de esa distribucion pueden degradarse mas que las tareas de codigo y razonamiento.
- Poda sin fine-tuning posterior (zero-shot), por lo que puede haber perdidas de calidad no medidas frente al modelo base.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad o seguridad.
- Licencia Apache 2.0 heredada, pero sujeta tambien a la Model Acceptable Use Policy de Thinking Machines, que puede restringir determinados usos comerciales o de alto riesgo.
- Requiere versiones muy recientes del ecosistema (vLLM >= 0.35.0, transformers >= 5.23.0) para cargar la arquitectura inkling2_loop y los kernels NVFP4/MXFP8.
- En GPUs de 24 GB, el contexto completo de 64k exige cache KV en FP8; sin ella, la concurrencia y el contexto utilizable se reducen.
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano de los pesos o la VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mkurman/Inkling-2-Mini-llama-prune-38-text
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Checkpoint multimodal con vision: https://huggingface.co/mkurman/Inkling-2-Mini-llama-prune-38
- Herramienta de poda llama-pruning: https://github.com/MedITSolutionsKurman/llama-pruning
- Dataset de calibracion: https://huggingface.co/datasets/angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k
- Model Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
