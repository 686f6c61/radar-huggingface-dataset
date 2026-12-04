# codeskip/mt_slm_ctx_compress-3b-120k

## Resumen

mt_slm_ctx_compress-3b-120k es un ajuste fino supervisado del modelo ibm-granite/granite-4.0-h-micro (3.191.396.096 parametros) desarrollado por el usuario codeskip para una tarea muy concreta: comprimir la sesion completa de un agente de programacion de hasta 120.000 tokens en un resumen estructurado de nueve epigrafes. No es un modelo de proposito general, sino un componente especializado dentro del ecosistema Microtensor, una arena de evaluacion de modelos pequenos orientada a tareas de ingenieria del contexto.

El modelo hereda la arquitectura hibrida de la familia Granite 4.0 (granitemoehybrid), que combina capas de atencion con capas de estado recurrente, y se distribuye en precision bf16 con pesos en safetensors. El ajuste se realizo mediante LoRA fusionado directamente sobre los pesos base, segun el registro incluido en el directorio training/ del repositorio.

Su relevancia actual es acotada pero clara: resolver el problema del desbordamiento de contexto en agentes autonomos de codigo mediante compactacion semantica, en lugar de truncado o recuperacion externa. La licencia microtensor-submission y las 8 descargas registradas indican que es un artefacto de competicion mas que un modelo listo para produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | granitemoehybrid (hibrida, familia IBM Granite 4.0) |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible |
| Longitud de contexto | 120.000 tokens (objetivo de la tarea de compresion) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (other, enlace a terminos de Microtensor) |
| Formato de pesos | safetensors |
| Modelo base | ibm-granite/granite-4.0-h-micro (revision d5f01a3ea75f088947be3aae039f4ad52837dfde, Apache 2.0) |
| Metodo de ajuste | LoRA fusionado en los pesos base |
| Tamano del repositorio | 6,4 GB |
| Pipeline declarado | no disponible |

## Arquitectura y entrenamiento

La arquitectura subyacente es granitemoehybrid, el diseno hibrido de IBM Granite 4.0 que intercala mecanismos de atencion con capas de estado recurrente para reducir el coste computacional en secuencias largas. Esta eleccion es coherente con la tarea: procesar sesiones de agente de hasta 120.000 tokens exige un modelo capaz de mantener informacion distribuida a lo largo de ventanas muy extensas sin el coste cuadratico de una atencion densa convencional. El modelo resultante mantiene los 3.191.396.096 parametros del base, ya que la fusion LoRA no altera el recuento.

El entrenamiento consistio en un ajuste fino supervisado con LoRA sobre el modelo base, cuyos hiperparametros y receta completa se documentan en training/recipe.json, directorio que la arena exige como registro y que no se evalua. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; esa informacion no esta disponible. La innovacion tecnica del modelo no reside en la arquitectura, heredada integramente del base, sino en la especializacion de la salida: un resumen con nueve epigrafes fijos que actua como representacion comprimida y reutilizable del estado de una sesion de agente.

## Capacidades

- Compresion de contexto de agente: transforma una sesion de hasta 120.000 tokens en un resumen estructurado de nueve epigrafes.
- Generacion de resumenes tecnicos orientados a codigo, preservando decisiones, cambios y estado de la tarea.
- Carga directa con AutoModelForCausalLM desde la raiz del repositorio.
- Capacidades de razonamiento, codigo y matematicas heredadas del base Granite 4.0 h-micro, sin evaluacion publicada especifica para este ajuste.
- Soporte de tool calling y comportamiento agentico: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Compactacion de sesiones de agentes de codigo: al alcanzar el limite de contexto de un agente autonomo, el modelo resume los 120.000 tokens acumulados en nueve epigrafes que se reinjectan como estado inicial, permitiendo continuar la tarea sin perder decisiones previas.
- Memoria episodica en pipelines multiagente: un orquestador puede invocar este modelo para destilar el historial de cada subagente antes de pasarlo a otro, reduciendo el coste de tokens en el contexto compartido.
- Handoff entre modelos: cuando una sesion larga debe migrar de un modelo grande a uno mas pequeno o economico, el resumen de nueve epigrafes sirve como traspaso compacto y estructurado.
- Auditoria y trazabilidad de sesiones: el resumen estructurado facilita registrar que se hizo en una sesion larga sin almacenar el historial completo, util en entornos con requisitos de retencion de datos.
- Evaluacion comparativa en la arena ctx_compress-3b-120k: el modelo esta disenado para ser puntuado en esa competicion, por lo que sirve como referencia de linea base para otros participantes.
- Prototipado de tecnicas de gestion de contexto: investigadores pueden usar el modelo como componente aislado para medir la calidad de la compactacion sin depender de un LLM generalista.
- Preprocesado en sistemas RAG de codigo: el resumen de sesion puede indexarse como documento derivado, mejorando la recuperacion sobre historiales de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 12 GB segun longitud de secuencia.
- Cuantizacion: no se publican variantes GGUF ni cuantizadas; habria que generarlas a partir de los safetensors.
- GPU consumer: cabe en tarjetas con 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090) en bf16 para secuencias moderadas; para 120.000 tokens de contexto se requiere memoria adicional significativa para la cache KV.
- GPU de datacenter: A100 40/80 GB, H100, L40S son adecuadas y permiten procesar la ventana completa de 120.000 tokens con margen.
- Despliegue: vLLM o TGI para serving con AutoModelForCausalLM; llama.cpp u Ollama solo tras conversion a GGUF, no incluida en el repositorio.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 3,19 B | 120.000 (objetivo) | Compresion de sesiones de agente | microtensor-submission | Hugging Face, 8 descargas |
| ibm-granite/granite-4.0-h-micro (base) | ~3 B | no disponible | Proposito general | Apache 2.0 | Hugging Face, ampliamente distribuido |
| Modelos especializados en resumen de contexto de 3 B | no disponible | no disponible | Compactacion de contexto | no disponible | no disponible |

La comparativa directa con alternativas especializadas no esta disponible: no se conocen en la informacion proporcionada otros modelos de la misma arena ni ajustes equivalentes de compactacion de contexto con los que contrastar parametros y rendimiento.

## Limitaciones y advertencias

- Licencia microtensor-submission: no es Apache 2.0 pese a derivar de un modelo Apache 2.0; los terminos de Microtensor pueden restringir el uso comercial. Revisar el enlace de licencia antes de cualquier despliegue.
- Especializacion extrema: el ajuste esta orientado a una unica tarea de compactacion con formato de nueve epigrafes; su comportamiento fuera de ese dominio no esta documentado.
- Riesgo de alucinacion y perdida de informacion: al comprimir 120.000 tokens en un resumen corto, es inevitable descartar detalles; el modelo puede omitir decisiones criticas o inventar contenido no presente en la sesion.
- Idiomas no declarados: se desconoce si el ajuste conserva el multilingueismo del base o si esta sesgado al ingles.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad de compresion ni de fidelidad del resumen.
- Adopcion minima: 8 descargas y 0 likes indican poca validacion por parte de la comunidad; tratar como artefacto experimental.
- Procedencia del ajuste: la receta LoRA esta en training/recipe.json, pero no se detalla el dataset ni el volumen de entrenamiento, lo que dificulta reproducir o auditar el modelo.
- Sin cuantizaciones oficiales: el despliegue eficiente exige conversion propia a GGUF o AWQ/GPTQ.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/codeskip/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Terminos de licencia Microtensor: https://www.microtensor.cloud/terms
