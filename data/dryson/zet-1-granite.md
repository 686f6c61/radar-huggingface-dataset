# dryson/zet-1-granite

## Resumen

zet-1-granite es un adaptador LoRA (PEFT) desarrollado por el usuario dryson sobre el modelo base ibm-granite/granite-4.2-3b de IBM. No es un modelo independiente: el repositorio contiene unicamente los pesos del adaptador (0,1 GB), que deben cargarse sobre el modelo base sin modificar. Su proposito es especializar al modelo en revision de codigo: detectar defectos concretos, explicarlos con precision, mostrar una version corregida y cerrar con una breve nota de refuerzo sobre ingenieria cuidadosa.

El adaptador se entreno con 4-bit QLoRA (NF4 con doble cuantizacion) sobre 2.700 pares validados sintacticamente en Python, Node.js, HTML, Rust y shell, incluyendo tareas de seguridad en terminal y estilo SWE (issue-to-fix). Con solo 31,1 millones de parametros entrenables (0,84 % del total) y 200 pasos sobre una unica NVIDIA T4 de 16 GB, es un ejemplo de ajuste ligero y de bajo coste orientado a una tarea muy acotada.

Su relevancia radica en que demuestra un flujo de especializacion reproducible sobre un modelo de 3B con licencia Apache-2.0, aunque con limitaciones claras: diversidad semantica reducida (18 patrones expandidos a 2.700 variantes), sobreajuste al estilo de entrenamiento y ausencia de benchmarks de revision de codigo propiamente dichos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA adapter sobre transformer decoder-only (base: ibm-granite/granite-4.2-3b) |
| Parametros totales | 31.129.600 entrenables en el adaptador (0,84 % del modelo base); base de 3B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (longitud maxima de secuencia durante el entrenamiento); contexto del base: no disponible |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantizacion (QLoRA) para el entrenamiento; el adaptador se puede cargar en bf16/fp16 sobre el base |
| Idiomas soportados | Explicaciones solo en ingles; lineas de coaching bilingues incluidas como objetivos de entrenamiento |
| Licencia | Apache-2.0 (heredada del modelo base); dataset de entrenamiento con licencia MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre ibm-granite/granite-4.2-3b, un modelo de 3.000 millones de parametros en bf16 con licencia Apache-2.0. El ajuste se realizo con QLoRA de 4 bits (NF4 con doble cuantizacion), con rango r=16, alpha=32 y dropout=0,05, atacando los modulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. Los parametros entrenables suman 31.129.600, un 0,84 % del total.

El entrenamiento se llevo a cabo sobre el dataset dryson/zet-1-data-v2 (2.700 pares validados sintacticamente en Python, Node.js, HTML, Rust y shell, con tareas de seguridad en terminal y de tipo SWE issue-to-fix). Se usaron 200 pasos con batch 1 y acumulacion de gradiente 4, tasa de aprendizaje 2e-4 con AdamW, longitud maxima de 512 tokens y una unica NVIDIA T4 de 16 GB. La perdida de entrenamiento paso de 8,78 a 0,0025; el propio autor advierte que una perdida final tan baja sugiere sobreajuste al estilo del conjunto de entrenamiento.

## Capacidades

- Revision de codigo: identifica defectos concretos en fragmentos de Python, Node.js, HTML, Rust y shell.
- Explicacion de errores: describe con precision la causa del fallo.
- Generacion de codigo corregido: muestra la version arreglada del fragmento revisado.
- Estilo de respuesta consistente: cierra con una nota breve de refuerzo sobre escritura cuidadosa de codigo.
- Tareas issue-to-fix de estilo SWE y comprobaciones de seguridad en terminal (contenido defensivo).
- Conversacional y text-generation: usa plantilla de chat con mensajes de sistema y usuario; el ejemplo de la model card desactiva el modo de razonamiento (enable_thinking=False).
- Capacidades heredadas del base Granite 4.2-3B (generacion de texto general, tool calling, multilingue): no verificadas especificamente para el adaptador en la informacion disponible.

## Casos de uso

- Revision automatizada en pull requests: el adaptador puede insertarse en un pipeline de CI para analizar diffs o fragmentos de codigo y devolver un comentario con el defecto, la explicacion y el parche propuesto, gracias a su formato de salida fijo y conciso.
- Deteccion de errores de seguridad en terminal: con datos de entrenamiento especificos de terminal-safety, es adecuado para revisar scripts de shell antes de su ejecucion en entornos de produccion.
- Asistente de correccion para desarrolladores junior: el tono de coaching y la nota final de refuerzo lo hacen util en herramientas de formacion o entornos de pair programming.
- Revision de codigo Rust en busca de panics: el adaptador mostro en evaluacion out-of-distribution que detecta correctamente el panic de unwrap() y explica el problema.
- Analisis de codigo Node.js: identifica errores como iterar con for...in sobre claves de un array; util en revisiones de scripts legacy.
- Revisión de scripts Python con perdida de orden: detecta el problema de list(set(...)) y propone alternativas que preservan el orden.
- Prototipado de flujos de revision con bajo coste: al requerir solo una T4 de 16 GB para entrenar y un adaptador de 0,1 GB, sirve como base para experimentos de fine-tuning en equipos con recursos limitados.

## Benchmarks y rendimiento

El autor publico resultados con lm-evaluation-harness (0.4.14.dev0) en una NVIDIA T4, con 100 ejemplos por tarea en las tareas core (0-shot, acc_norm) y 50 en las expandidas. No se ejecutaron TerminalBench ni DeepSWE, y el autor no reclama ninguna mejora en benchmarks de revision de codigo.

### Tareas core (n=100, acc_norm)

| Modelo | ARC-e | HellaSwag | PIQA |
|---|---:|---:|---:|
| zet-1 | 0,61 | 0,50 | 0,68 |
| zet-1-granite-v4 | 0,77 | 0,58 | 0,73 |
| zet-1.1-flash | 0,78 | 0,65 | 0,73 |
| zet-1.3-flash | 0,47 | 0,57 | 0,73 |
| redmask-1.0 | 0,29 | 0,28 | 0,50 |
| redmask-1.0-chat | 0,29 | 0,25 | 0,46 |
| redmask-coder-merged | 0,80 | 0,68 | 0,84 |

### Tareas expandidas (n=50)

| Modelo | WinoGrande | OBQA | TruthfulQA | LAMBADA acc | LAMBADA ppl |
|---|---:|---:|---:|---:|---:|
| zet-1 | 0,48 | 0,30 | 0,51 | 0,24 | 78,73 |
| zet-1-granite-v4 | 0,74 | 0,38 | 0,62 | 0,44 | 10,10 |
| zet-1.1-flash | 0,72 | 0,50 | 0,56 | 0,44 | 11,66 |
| zet-1.3-flash | 0,66 | 0,32 | 0,38 | 0,34 | 25,43 |
| redmask-1.0 | 0,50 | 0,26 | 0,46 | 0,00 | 4,41e6 |
| redmask-1.0-chat | 0,52 | 0,28 | 0,43 | 0,00 | 5,59e7 |
| redmask-coder-merged | 0,72 | 0,38 | 0,60 | 0,62 | 4,87 |

Nota: la tabla publicada no incluye una fila especifica para zet-1-granite; los resultados corresponden a otros modelos de la serie zet-1. No se han publicado resultados de benchmarks especificos del adaptador en la informacion disponible. La evaluacion cualitativa del autor compara el adaptador con el base usando disable_adapter(): en muestras de entrenamiento el adaptador da revisiones mas cortas y precisas, y en tres bugs fuera de distribucion identifico correctamente la perdida de orden de list(set(...)), la iteracion for...in sobre claves de array en Node.js y el panic de unwrap() en Rust, con un unico comentario secundario impreciso en una explicacion de Node.js.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 3B en fp16 requiere aproximadamente 6-7 GB; con cuantizacion 4-bit NF4 baja a unos 2-3 GB. El adaptador anade solo 0,1 GB.
- GPU recomendadas: NVIDIA T4 de 16 GB (la usada por el autor para entrenar y evaluar); cualquier GPU con 8 GB o mas puede ejecutar el base en fp16 o cuantizado.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060/4060 Ti de 8-16 GB en fp16, o en GPUs de 4-6 GB con cuantizacion 4-bit.
- Opciones de despliegue: transformers + PEFT + bitsandbytes (flujo documentado en la model card); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI para el adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos especificos del adaptador frente a alternativas de revision de codigo. Como referencia de la categoria, se incluyen el modelo base y otros modelos de la serie zet-1 evaluados por el autor en las tablas de benchmarks anteriores:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zet-1-granite | 3B + adaptador (31,1M entrenables) | 512 tokens de entrenamiento | Apache-2.0 | Hugging Face (adaptador PEFT) |
| ibm-granite/granite-4.2-3b | 3B | no disponible | Apache-2.0 | Hugging Face |
| zet-1-granite-v4 | no disponible | no disponible | no disponible | Hugging Face |
| redmask-coder-merged | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Es solo un adaptador: no puede usarse sin el modelo base ibm-granite/granite-4.2-3b.
- Diversidad semantica limitada: entrenado sobre 18 patrones curados expandidos a 2.700 variantes, lo que restringe la generalizacion a defectos fuera de esos patrones.
- Sobreajuste al estilo: la perdida final de 0,0025 sugiere que el adaptador reproduce el formato y tono de entrenamiento; puede fallar o responder de forma estereotipada ante entradas muy distintas.
- Sin benchmarks de revision de codigo: TerminalBench y DeepSWE no se ejecutaron y no se reclama ninguna mejora medible. Los benchmarks publicados son de tareas generales (ARC, HellaSwag, PIQA, etc.) y no corresponden especificamente a este adaptador.
- Idioma: todas las explicaciones son en ingles; las lineas de coaching bilingues solo aparecen como objetivos de entrenamiento.
- Contexto corto durante el entrenamiento (512 tokens): fragmentos de codigo o conversaciones mas largos pueden degradar la calidad de la revision.
- Riesgo de alucinacion: en la evaluacion out-of-distribution se observo al menos un comentario secundario impreciso; conviene validar las explicaciones en produccion.
- Contenido de ciberseguridad: el entrenamiento cubre solo contenido defensivo.
- Uso comercial: permitido bajo Apache-2.0, pero conviene revisar la licencia del modelo base y del dataset (MIT) en el despliegue final.
- Repositorio con muy poca traccion (38 descargas, 0 likes): no hay evidencia de comunidad ni mantenimiento continuado.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/dryson/zet-1-granite
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Dataset de entrenamiento: https://huggingface.co/datasets/dryson/zet-1-data-v2
- Resultados de benchmarks: https://huggingface.co/datasets/dryson/model-benchmarks
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
