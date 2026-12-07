# MATLOWAI/kvlink-glue-dpo-qwen4-35b-a3b

## Resumen

KVLink Glue-Calibration No-MoE DPO son un conjunto de adaptadores LoRA publicados por MATLOWAI sobre el modelo base Qwen/Qwen4-35B-A3B. No se trata de un modelo completo, sino de un adaptador de bajo rango (r = 8, alpha = 16) que se aplica sobre las proyecciones de atencion y sobre las capas Gated DeltaNet del modelo base, con el objetivo declarado de reducir las espirales de duda en tareas de razonamiento multi-archivo con contexto largo. El adaptador se entrena con DPO puro regularizado por KL (sft_weight = 0.0, beta = 0.35) y una longitud maxima de secuencia de 16.384 tokens.

La propuesta tecnica central es que el adaptador se aplica exclusivamente en el lado de query/decode, de modo que las KV cache compiladas sobre los pesos base (los llamados "bricks" .kvb / KVB2-FP8 / slots L1 Resident) no se invalidan. El autor reporta invariancia KL = 0.000000 sobre la KV base, lo que permite reutilizar caches de repositorio ya compiladas sin recomputarlas. Esto es relevante para pipelines de agentes de codigo que mantienen caches de contexto de repositorios grandes entre llamadas.

El adaptador es muy compacto: 19,34 M de parametros entrenables, con artefactos de 36,91 MiB en formato GGUF f16 y 62,24 MiB en safetensors PEFT. Se distribuye bajo licencia Apache 2.0 y esta pensado para motores como llama.cpp, vLLM, SGLang o Unsloth. La escala de aplicacion recomendada es dpo_scale = 0.35, descrita por el autor como un optimo de tipo U invertida validado empiricamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer con atencion y capas Gated DeltaNet; 212 objetivos de atencion + Gated DeltaNet, include_moe = false |
| Parametros totales | 19.337.728 (adaptador); el modelo base Qwen4-35B-A3B es MoE de 35B con 3B activos segun su denominacion |
| Parametros activos | No aplica al adaptador (el modelo base es MoE, pero el adaptador excluye explicitamente los modulos MoE) |
| Longitud de contexto | 16.384 tokens en entrenamiento; el autor evalua con techo de 65.536 tokens en el modelo base |
| Tipos de cuantizacion | El adaptador se distribuye en f16 (GGUF) y bf16/fp32 (safetensors PEFT); las cuantizaciones del modelo base no se detallan |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (f16, para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador se compone de 212 objetivos LoRA (r = 8, alpha = 16) distribuidos entre proyecciones de atencion y capas Gated DeltaNet del modelo base Qwen4-35B-A3B. La configuracion excluye explicitamente los modulos MoE (include_moe = false), de modo que el adaptador solo modifica el camino de atencion y las capas de estado, no los expertos. El entrenamiento emplea DPO puro regularizado por KL, con sft_weight = 0.0 y beta = 0.35, sobre una longitud maxima de secuencia de 16.384 tokens. El objetivo declarado es ensenar al modelo a confiar en los "bricks" de KV enlazados y a comprometerse con una solucion una vez verificada, evitando ciclos de duda en la composicion de KV multi-archivo.

La innovacion tecnica destacable es la calibracion "glue" en el lado de query: al aplicarse solo en el lector de query/decode, las KV cache compiladas sobre pesos base no se invalidan. El autor reporta KL = 0.000000 de invariancia sobre la KV base, verificado en 18/18 casos de la etapa 25B y 12/12 de la etapa 26. Los datos de entrenamiento consisten en pares multi-repositorio sin solapamiento con los benchmarks de evaluacion: la version v4 usa 75 pares (43 de RepoQA y LongBench v2, mas 32 de SWE-bench disjuntos de train54, repartidos entre django, sympy y requests), con 0/12 de solapamiento en eval12 y 0/28 en ood28. La version v3 usa 51 pares (37 RepoQA, 6 LongBench v2, 8 sympy) y se incluye por reproducibilidad. No se detalla la composicion completa del dataset ni si hubo fases adicionales de RLHF.

## Capacidades

- Generacion de texto y razonamiento sobre contexto largo, heredados del modelo base Qwen4-35B-A3B.
- Razonamiento sobre codigo y reparacion de bugs en repositorios multi-archivo (orientado a SWE-bench Verified).
- Reduccion de tokens de pensamiento: el autor reporta una disminucion del 31 % al 44 % en tokens de thinking (MeanGen = 11.408; en bugs resueltos, MeanGen = 7.966).
- Mejora en la tasa de exito fuera de distribucion: duplica la tasa de aprobados en django 100 % OOD (de 2/6 a 4/6) y elimina los cortes a 65k en la configuracion Modular (de 2/12 a 0/12).
- Composicion de KV cache multi-archivo sin invalidar los bricks precompilados (invariancia KL = 0.000000 sobre la KV base).
- Compatibilidad con tool calling y agentes: no se documenta explicitamente en la informacion disponible, aunque el caso de uso de agentes de codigo esta implicito en el diseno.
- Capacidades multilingues: no disponible.
- Modo thinking: el modelo base lo soporta; el adaptador modula su comportamiento. El autor menciona un detector complementario que inyecta etiquetas think para cortar bucles.
- Vision y audio: no disponible.

## Casos de uso

- Reparacion automatica de bugs en repositorios multi-archivo: el adaptador esta entrenado sobre pares de SWE-bench Verified con contexto de hasta 65.536 tokens, por lo que encaja en pipelines que reciben un issue y un arbol de repositorio y deben producir un parche. La reduccion de tokens de pensamiento (31-44 %) baja el coste por tarea en produccion.
- Agentes de codigo con cache de repositorio persistente: al no invalidar los bricks .kvb / KVB2-FP8 compilados sobre pesos base, permite mantener caches de contexto de repositorios grandes entre llamadas sin recomputar, lo que reduce la latencia en flujos de varios turnos.
- Revision de codigo asistida en CI/CD: el adaptador se puede cargar sobre el modelo base en vLLM o SGLang (dpo_scale = 0.35) y usarse para analizar diffs multi-archivo y detectar regresiones, aprovechando la ventana de contexto larga.
- Asistente de exploracion de repositorios (RepoQA): entrenado parcialmente sobre RepoQA y LongBench v2, es adecuado para responder preguntas sobre donde esta implementada una funcionalidad en un codigo base grande.
- Reduccion de coste en inferencia de razonamiento: la disminucion de tokens de thinking (MeanGen de 11.408 frente a lineas base mayores) reduce el gasto en GPU por consulta en tareas de razonamiento complejo, especialmente con techo de 65.536 tokens.
- Despliegue en llama.cpp / llama-server: el artefacto GGUF f16 de 36,91 MiB se carga en aproximadamente 12 ms con `--lora-scaled ...:0.35`, lo que permite incorporar el adaptador a entornos de inferencia local sin conversion adicional.
- Investigacion sobre sobre-razonamiento (over-thinking): el adaptador sirve como herramienta de estudio para medir el efecto de la calibracion DPO sobre la longitud de las cadenas de pensamiento y la tasa de exito en tareas de codigo.

## Benchmarks y rendimiento

El autor reporta resultados sobre SWE-bench Verified con techo duro de 65.536 tokens. No se detallan todas las metricas por tarea en la informacion disponible, pero se recogen los siguientes datos:

| Metrica | Resultado reportado |
|---|---|
| Reduccion de tokens de thinking (media) | -31 % a -44 % |
| MeanGen (todas las tareas) | 11.408 |
| MeanGen (bugs resueltos) | 7.966 |
| Tasa de aprobados django 100 % OOD | 4/6 (frente a 2/6 sin adaptador) |
| Cortes a 65k en configuracion Modular | 0/12 (frente a 2/12 sin adaptador) |
| Evaluacion estricta OOD (eval12) | 9/12 |
| Invariancia KL sobre KV base | 0.000000 (18/18 etapa 25B, 12/12 etapa 26) |
| Falsos positivos del detector complementario | 0/145 (0,00 %) |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa 36,91 MiB (GGUF f16) o 62,24 MiB (safetensors PEFT); el requisito real de VRAM lo determina el modelo base Qwen4-35B-A3B.
- Para el modelo base MoE de 35B con 3B activos, se requiere VRAM en funcion de la cuantizacion elegida; no se dispone de cifras exactas en la informacion proporcionada.
- GPU recomendadas: no disponible de forma especifica; por el tamano del modelo base, cabria esperar A100/H100 para precision completa y GPUs consumer de gama alta con cuantizacion agresiva, pero no se confirma.
- Despliegue: llama.cpp, llama-server y kvlink-daemon (via GGUF, `--lora-scaled ...:0.35`); vLLM, SGLang y Unsloth (via PEFT safetensors, dpo_scale = 0.35); tambien se menciona la integracion en un nucleo CUDA-graph firmado Flare/Helios.
- Latencia y throughput: el autor reporta carga del adaptador GGUF en aproximadamente 12 ms; no se proporcionan cifras de throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KVLink Glue DPO (este adaptador) | 19,34 M (adaptador) sobre Qwen4-35B-A3B | 16.384 en entrenamiento; 65.536 en evaluacion | LoRA DPO query-side, no invalida KV cache | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 35B totales, 3B activos | No disponible | MoE sin adaptador | No disponible | Hugging Face |
| kvlink-think-loop-detector-v1 | 5,25 KiB (micro-MLP) | No aplica (opera sobre stream de tokens) | Detector externo de bucles de pensamiento | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros adaptadores DPO de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta disenado para un modelo base concreto (Qwen4-35B-A3B); no es portable a otras arquitecturas ni tamanos.
- Excluye explicitamente los modulos MoE (include_moe = false), por lo que no modifica el comportamiento de los expertos; su efecto se limita al camino de atencion y Gated DeltaNet.
- Los resultados reportados (reduccion de tokens, tasas OOD) provienen del autor y no se han verificado de forma independiente en la informacion disponible.
- El rendimiento en idiomas distintos del ingles no esta documentado; los idiomas soportados figuran como no disponibles.
- Riesgo de alucinacion: inherente al modelo base; el adaptador no lo elimina, solo modula la longitud del razonamiento.
- La escala optima dpo_scale = 0.35 es un optimo empirico de tipo U invertida; desviarse de ese valor puede degradar el rendimiento.
- El detector complementario (kvlink-think-loop-detector-v1) se presenta como red de seguridad para el 1-2 % de casos extremos; sin el, esos casos podrian no resolverse.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene su propia licencia que debe verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/MATLOWAI/kvlink-glue-dpo-qwen4-35b-a3b
- Repositorio GitHub: https://github.com/matlowai/KVLink
- Informe tecnico: https://matlowai.github.io/KVLink/
- Detector complementario: https://huggingface.co/MATLOWAI/kvlink-think-loop-detector-v1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
