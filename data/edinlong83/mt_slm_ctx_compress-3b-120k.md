# edinlong83/mt_slm_ctx_compress-3b-120k

## Resumen

mt_slm_ctx_compress-3b-120k es un modelo de lenguaje especializado publicado por el usuario edinlong83 en Hugging Face, derivado mediante fine-tuning del modelo base ibm-granite/granite-4.0-h-micro de IBM. Su proposito concreto es la compresion de contexto: toma la sesion completa de un agente de programacion (hasta 120.000 tokens) y la condensa en un resumen estructurado de nueve encabezados, tal como exige el entorno de evaluacion Microtensor `ctx_compress-3b-120k`.

El modelo parte de una arquitectura hibrida MoE (granitemoehybrid) con 3.191.396.096 parametros totales y se ha adaptado mediante LoRA de rango 64 y alpha 128, aplicada a todas las capas lineales y fusionada posteriormente en pesos bf16. El entrenamiento se realizo en tres etapas sobre el split de entrenamiento del dataset publico `microtensor-io/ctx-compress-3b-120k`.

Su relevancia es acotada pero clara: cubre una tarea muy especifica dentro de los pipelines de agentes de codigo, donde la gestion eficiente del contexto largo es un cuello de botella recurrente. La licencia no es abierta (microtensor-submission), lo que limita su uso fuera del entorno de la arena para el que fue creado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | granitemoehybrid (hibrida, derivada de ibm-granite/granite-4.0-h-micro) |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible |
| Longitud de contexto | 120.000 tokens (objetivo de la tarea de compresion) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (other, ver enlace de terminos) |
| Formato de pesos | safetensors (bf16, dos shards, ~6,4 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base ibm-granite/granite-4.0-h-micro, etiquetada como granitemoehybrid, que combina capas de mezcla de expertos con componentes hibridos. Sobre esa base se aplico un ajuste LoRA con rango 64, alpha 128 y dropout 0,05 en todas las capas lineales, fusionado despues en los pesos bf16 finales. El proceso consta de tres etapas documentadas en `training/recipe.json` dentro del repositorio.

Los datos de entrenamiento provienen del split de entrenamiento del dataset publico `microtensor-io/ctx-compress-3b-120k`, orientado a la tarea de compactar sesiones de agentes de codigo en resumenes de nueve encabezados. No se especifica el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que las puntuaciones se rellenan desde el ledger tras la primera epoca, sin aportar cifras concretas.

## Capacidades

- Compresion de contexto de sesiones de agentes de programacion de hasta 120.000 tokens en un resumen estructurado de nueve encabezados.
- Generacion de texto y resumenes tecnicos orientados a codigo.
- Carga directa mediante `AutoModelForCausalLM` desde la raiz del repositorio.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad general; el modelo esta especializado en la fase de compresion dentro de un agente.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Compresion de sesiones de agentes de codigo: el modelo recibe la traza completa de una sesion de hasta 120.000 tokens y devuelve un resumen de nueve encabezados, lo que permite a un agente mantener memoria de trabajo sin arrastrar todo el historial.
- Integracion en pipelines de agentes con ventanas de contexto limitadas: se situa como paso previo a la llamada al modelo principal, reduciendo el coste en tokens de cada turno.
- Archivado y trazabilidad de sesiones de desarrollo: genera resumenes estructurados y consistentes que pueden almacenarse como registro de lo ocurrido en una sesion de programacion.
- Evaluacion en la arena Microtensor `ctx_compress-3b-120k`: el modelo esta disenado explicitamente para esta competicion, por lo que su uso principal es la participacion y comparacion en dicho entorno.
- Investigacion sobre compresion de contexto: sirve como referencia de como un fine-tuning LoRA sobre un modelo hibrido de 3B puede especializarse en una tarea de resumen de trazas largas.
- Prototipado de sistemas de memoria para asistentes de codigo: permite experimentar con estrategias de compactacion de historial antes de invertir en modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que las puntuaciones se rellenan desde el ledger tras la primera epoca, pero no incluye cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 12-16 GB para contextos largos.
- Cuantizacion: no se han publicado versiones GGUF ni cuantizadas; el repositorio solo contiene safetensors en bf16.
- GPU recomendadas: A100 o H100 para contextos cercanos a 120.000 tokens; RTX 4090 (24 GB) puede alojar los pesos en bf16, pero el contexto maximo puede requerir reducir la longitud efectiva.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas para contextos moderados; para el contexto completo de 120.000 tokens conviene memoria profesional.
- Opciones de despliegue: vLLM o TGI para servir el modelo; llama.cpp u Ollama requeririan conversion previa a GGUF, no disponible en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 3.191.396.096 | 120.000 tokens (objetivo de tarea) | microtensor-submission | Hugging Face, safetensors bf16 |
| ibm-granite/granite-4.0-h-micro (base) | no disponible en la informacion | no disponible en la informacion | Apache 2.0 | Hugging Face |
| Otros modelos especializados en compresion de contexto | no disponible | no disponible | no disponible | no disponible |

El unico comparable directo identificable es el modelo base, del que este deriva mediante LoRA. No se dispone de datos de rendimiento del base ni de alternativas especializadas en la misma tarea dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: microtensor-submission con terminos en microtensor.cloud/terms; no es una licencia de codigo abierto y el uso comercial queda sujeto a dichos terminos.
- Especializacion estrecha: el modelo esta entrenado para una unica tarea (compresion de sesiones en nueve encabezados); su comportamiento fuera de ese dominio no esta documentado.
- Idiomas soportados no declarados: no hay garantia de calidad en castellano ni en otros idiomas distintos del usado en el entrenamiento.
- Riesgo de alucinacion: al ser un modelo de resumen sobre trazas largas, puede omitir o distorsionar detalles de la sesion original; conviene validar los resumenes en produccion.
- Sin datos de benchmarks: no es posible evaluar su calidad relativa frente a alternativas con la informacion disponible.
- Repositorio de bajas descargas (20) y sin likes: ecosistema de validacion muy limitado.
- El contenido bajo `training/` es material de registro para validadores y no se puntua; no debe tratarse como parte del modelo desplegable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/edinlong83/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Terminos de licencia: https://www.microtensor.cloud/terms
- Dataset de entrenamiento: https://huggingface.co/datasets/microtensor-io/ctx-compress-3b-120k
