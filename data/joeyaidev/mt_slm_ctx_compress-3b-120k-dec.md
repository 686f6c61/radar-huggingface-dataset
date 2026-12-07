# joeyAIDev/mt_slm_ctx_compress-3b-120k-dec

## Resumen

mt_slm_ctx_compress-3b-120k-dec es un modelo especializado desarrollado por joeyAIDev para la arena `ctx_compress-3b-120k-dec` de Microtensor. Su tarea concreta es compactar la sesion de un agente de programacion (hasta aproximadamente 120.000 tokens de historial) en un resumen markdown de nueve secciones, en unos pocos cientos de tokens, identificando los ficheros, errores y simbolos que necesita el siguiente contexto. No es un modelo de proposito general: es una herramienta de compresion de contexto para pipelines de agentes.

El modelo parte de `ibm-granite/granite-4.0-h-micro` (Apache 2.0), un modelo hibrido de tipo MoE de IBM, y se ha afinado mediante una cadena de adaptadores LoRA de rango 32 que se han ido fusionando en los pesos finales. Los pesos entregados son safetensors en bf16, de unos 6,4 GB, con 3.191.396.096 parametros totales. La licencia propia es `microtensor-submission`, ligada a los terminos de Microtensor, lo que condiciona el uso comercial.

La relevancia del modelo es acotada pero clara: resolver el problema de la ventana de contexto en agentes de codigo que acumulan sesiones largas. El autor declara una recall limpia de 0,9832 sobre 307 originales del split de desarrollo con mas de 40.000 tokens de entrada, sin bucles, sin secciones omitidas y sin exceder el presupuesto de tokens; se trata de una medicion propia, no oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | granitemoehybrid (heredada de ibm-granite/granite-4.0-h-micro); el tag indica MoE hibrido |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta aproximadamente 120.000 tokens de sesion de entrada (objetivo de la tarea); contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (los pesos publicados son bf16 fusionados) |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (terminos en microtensor.cloud/terms); modelo base Apache 2.0 |
| Formato de pesos | safetensors (bf16 fusionado, ~6,4 GB) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base `ibm-granite/granite-4.0-h-micro`, etiquetada como `granitemoehybrid`: un transformer hibrido con componentes de mezcla de expertos. El `config.json` publicado es identico al del modelo base y todos los nombres y formas de tensor coinciden con los originales, por lo que la estructura no se ha modificado; solo se han ajustado los pesos mediante LoRA fusionado.

El entrenamiento se ha realizado en varias rondas. Las primeras usaron destilacion de profesor y autoentrenamiento best-of-n sobre sesiones sinteticas de la arena. Para esta version se emplearon objetivos construidos por reglas a partir del conjunto de estudio publico (sesiones reales de agentes), una ronda de formato corto, rondas adicionales de sesiones, una ronda que lista un nombre por linea junto con cada fichero y excepcion tocados, una ronda sobre 3.194 sesiones largas adicionales de todas las fuentes (r22) y una segunda etapa que numera y cuenta cada lista (r23, los pesos entregados). Cada etapa es un LoRA de rango 32 fusionado; la receta completa esta en `training/recipe.json`. Los datos provienen de `microtensor-io/ctx-compress-3b-120k`, que contiene material de SWE-chat (SALT-NLP, ODC-BY 1.0), Open-SWE-Traces (NVIDIA, CC BY 4.0) y CoderForge-Preview (Together AI, bajo la licencia de cada repositorio registrado).

## Capacidades

- Compresion de sesiones de agentes de codigo: convierte hasta ~120.000 tokens de historial en un resumen markdown de nueve secciones.
- Extraccion estructurada de entidades: nombra ficheros, errores y simbolos relevantes para el siguiente contexto.
- Generacion de listas numeradas y contadas, con un elemento por linea (etapa r23).
- Salida acotada al presupuesto de tokens de la tarea, sin excederlo segun la medicion del autor.
- Capacidad de seguir un formato de instruccion estricto (nueve secciones fijas).
- No se documentan capacidades de tool calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito; no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Compactacion de contexto en agentes de programacion: antes de iniciar un nuevo turno, el modelo resume la sesion acumulada en unos cientos de tokens, preservando ficheros y errores, lo que permite continuar el trabajo sin agotar la ventana del modelo principal.
- Pipeline de memoria de largo plazo: integrar el resumen de nueve secciones como memoria persistente entre sesiones de un agente, de modo que cada nueva sesion arranque con el estado relevante del proyecto.
- Reduccion de coste de inferencia: al sustituir historiales de decenas de miles de tokens por resumenes compactos, se reduce el numero de tokens de entrada enviados al modelo grande en cada llamada.
- Handoff entre agentes: generar un resumen normalizado que un segundo agente (por ejemplo, un revisor o un ejecutor de tests) pueda consumir sin acceso al historial completo.
- Registro y auditoria de sesiones: producir resumenes estructurados y consistentes de sesiones de agentes para trazabilidad, revision posterior o documentacion de incidentes.
- Post-procesado de trazas de herramientas de codigo: alimentar el modelo con trazas de edicion y ejecucion (ficheros tocados, excepciones) para obtener un indice de cambios y fallos por sesion.
- Preprocesado para busqueda o indexacion: convertir sesiones largas en resumenes cortos y estructurados que se puedan indexar o comparar entre si.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| Recall limpia | 0,9832 | 307 originales del split de desarrollo con mas de 40.000 tokens de entrada |
| Bucles detectados | 0 | misma evaluacion |
| Secciones omitidas | 0 | misma evaluacion |
| Exceso de presupuesto | 0 | misma evaluacion |

Los datos proceden de `training/runs/r23/final_eval.json` y son una medicion propia del autor, no una evaluacion oficial de la arena. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 6,4 GB solo de pesos, mas overhead de activaciones y cache KV; con contexto de entrada muy largo (decenas de miles de tokens), la cache KV domina el consumo y puede requerir decenas de GB adicionales.
- Perfil de hardware declarado por el autor: P1 (RTX 4090).
- GPU consumer: cabe en una RTX 4090 en bf16 para entradas moderadas; para sesiones cercanas a 120.000 tokens la cache KV puede exceder la VRAM de una consumer GPU.
- GPU de datacenter: A100 y H100 son adecuadas para contextos largos; no hay cifras de latencia ni throughput publicadas.
- Opciones de despliegue: al cargar con `AutoModelForCausalLM` y mantener nombres y formas de tensor del base, es compatible con stacks que soporten la arquitectura del modelo base (por ejemplo, vLLM o TGI si dan soporte a granitemoehybrid); no se confirma compatibilidad con llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k-dec | 3.191.396.096 | sesiones de hasta ~120.000 tokens de entrada | Compresion de contexto para agentes de codigo | microtensor-submission | Hugging Face |
| ibm-granite/granite-4.0-h-micro | no disponible | no disponible | Modelo base hibrido MoE de proposito general | Apache 2.0 | Hugging Face |
| Alternativas especializadas en compresion de contexto | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de tarea unica: esta disenado exclusivamente para el resumen de sesiones de agentes de codigo en el formato de nueve secciones de la arena; su uso como modelo de proposito general no esta validado.
- La metrica de recall de 0,9832 es una medicion propia del autor sobre su split de desarrollo, no una evaluacion oficial; puede no generalizar a sesiones fuera de la distribucion de entrenamiento.
- Licencia `microtensor-submission`: el uso comercial esta sujeto a los terminos de Microtensor (microtensor.cloud/terms); conviene revisarlos antes de cualquier despliegue en produccion. El modelo base es Apache 2.0, pero los pesos derivados no lo son.
- Idiomas soportados no documentados; el entrenamiento se basa en sesiones de codigo, presumiblemente en ingles, por lo que el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion no evaluado: al generar resumenes de ficheros, simbolos y errores, puede inventar nombres que no aparecen en la sesion original; no hay datos publicados sobre este riesgo.
- Sesgos conocidos: no disponibles.
- Contexto de entrada muy largo: aunque la tarea apunta a ~120.000 tokens, no se documenta el contexto nativo del modelo base ni el comportamiento mas alla de ese limite.
- Sin descargas ni likes en el momento de la ficha, lo que limita la validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joeyAIDev/mt_slm_ctx_compress-3b-120k-dec
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Dataset de entrenamiento: https://huggingface.co/datasets/microtensor-io/ctx-compress-3b-120k
- Terminos de licencia Microtensor: https://www.microtensor.cloud/terms
