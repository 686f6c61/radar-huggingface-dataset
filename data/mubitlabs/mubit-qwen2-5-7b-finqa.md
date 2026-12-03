# MubitLabs/Mubit-Qwen2.5-7B-FinQA

## Resumen

Mubit-Qwen2.5-7B-FinQA es un ajuste fino del modelo Qwen/Qwen2.5-7B-Instruct orientado a razonamiento financiero y respuesta de preguntas sobre estados financieros (FinQA). Lo desarrolla MubitLabs mediante una tecnica propietaria que denominan "programacion directa en el espacio de pesos" (Mubit direct weight-space programming), basada en actualizaciones de tipo highway 2D proyectadas sobre el espacio nulo de la matriz ROM y entrenadas con rollouts de chain-of-thought verificados on-policy. El resultado se integra directamente en los pesos estandar en formato safetensors, sin necesidad de adaptadores en tiempo de ejecucion.

El modelo mantiene la arquitectura transformer decoder-only de Qwen2.5-7B, con 7.615.616.512 parametros totales en precision BF16, y conserva la ventana de contexto nativa de la familia Qwen2.5 (hasta 32.768 tokens segun el ejemplo de despliegue de la model card). Su propuesta de valor es concentrar en 7B el rendimiento que el autor atribuye a Qwen2.5-Coder-32B en la suite FinQA (81,5 % frente a 81,5 % del 32B, segun la model card), con una mejora de 14,1 puntos porcentuales sobre el modelo base y sin perdida medible de capacidades generales en MMLU e IFEval.

Es relevante ahora porque demuestra un patron de especializacion post-entrenamiento que preserva el rendimiento general (MMLU +0,5 pp) mientras mejora de forma marcada una tarea de dominio, algo que los ajustes finos convencionales suelen comprometer. La licencia Apache 2.0 y el formato de pesos estandar facilitan su adopcion en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5), ajuste fino sobre Qwen/Qwen2.5-7B-Instruct |
| Parametros totales | 7.615.616.512 (7,6B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (segun el comando de despliegue de la model card); contexto nativo de Qwen2.5 no confirmado de forma explicita |
| Tipos de cuantizacion | BF16 en el repo; cuantizaciones GGUF/AWQ/GPTQ no publicadas por el autor (no disponible) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only denso con atencion causal estandar y RoPE, y no modifica la topologia: el ajuste se realiza en el espacio de pesos. MubitLabs describe el metodo como actualizaciones highway 2D proyectadas sobre el espacio nulo de una matriz ROM, entrenadas con rollouts de chain-of-thought verificados on-policy. Esto implica que el modelo aprende trayectorias de razonamiento aritmetico financiero que se validan durante el entrenamiento, y que las actualizaciones se "hornean" en los pesos finales sin adaptadores de runtime (no hay LoRA ni PEFT en inferencia).

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO adicional. La evaluacion declarada usa decodificacion greedy (temperature=0.0) sobre prompts identicos y bootstrap pareado con intervalos de confianza al 95 %, con separacion estricta entre entrenamiento y test. La model card no detalla innovaciones de inferencia como decodificacion especulativa o atencion lineal; el modelo hereda el stack estandar de Qwen2.5.

## Capacidades

- Generacion de texto y razonamiento financiero multi-paso con aritmetica explicita (margenes, ratios, variaciones porcentuales, puntos basicos).
- Respuesta de preguntas sobre estados financieros y tablas (FinQA): extraccion de cifras y derivacion numerica a partir de contexto tabular.
- Razonamiento numerico con calibracion mejorada en derivaciones sobre estados financieros propios (subconjunto fin_num: 45,5 % → 50,9 %).
- Conversacion multi-turno mediante plantilla de chat de Qwen2.5 (apply_chat_template).
- Conservacion de capacidades generales: MMLU 75,6 % e IFEval 71,7 % bajo greedy, sin degradacion significativa frente al base.
- Soporte de tool calling y function calling: no documentado explicitamente en la model card (heredado potencialmente de Qwen2.5-Instruct, pero no verificado para este checkpoint).
- Capacidades de agente y razonamiento multi-paso: no documentadas de forma especifica; el modelo produce chain-of-thought financiero, pero no se declara soporte de agentes.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: modo thinking no declarado; sin vision ni audio.

## Casos de uso

- Analisis de estados financieros (10-K, 10-Q, memorias anuales): el modelo responde preguntas sobre tablas y texto de filing extrayendo cifras y mostrando la aritmetica intermedia, adecuado por su entrenamiento especifico en FinQA y su contexto de hasta 32.768 tokens para documentos extensos.
- Calculo de ratios y margenes: calculo de margen operativo, variacion en puntos basicos y ratios de liquidez sobre cifras dadas, con la salvedad de verificar la aritmetica final con una calculadora o Python en produccion.
- Extraccion estructurada de datos financieros: conversion de tablas y narrativa en campos estructurados (ingresos, costes, beneficio operativo) para pipelines de ingesta, gracias a su entrenamiento en derivacion numerica sobre contexto tabular.
- Asistente interno de analisis para equipos de finanzas: chat multi-turno que explica paso a paso como se obtiene una cifra a partir de un estado financiero, con trazabilidad del razonamiento.
- Generacion de resumenes con cifras verificables: sintesis de secciones de un informe anual con referencias numericas explicitas, util para revision humana posterior.
- Evaluacion comparativa de modelos financieros: como checkpoint de referencia en 7B para medir mejoras de especializacion sin perdida general, gracias a sus suites MMLU e IFEval publicadas.
- Preprocesado en pipelines de scoring crediticio o research cuantitativo: extraccion y normalizacion de metricas de filings antes de alimentar modelos downstream, con validacion programatica obligatoria de los resultados.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card, decodificacion greedy (temperature=0.0), intervalos de confianza bootstrap pareados al 95 % (* = estadisticamente significativo):

| Benchmark | Metrica | n | Base Qwen2.5-7B | Mubit FinQA-7B | Delta pareado [IC 95 %] | Victorias / derrotas |
|---|---|---:|---:|---:|---|---:|
| FinQA (test publico) | Exact numeric match | 1.125 | 67,4 % | 81,5 % | +14,1 pp [+11,7, +16,6]* | 198 / 39 |
| hand/fin (global) | Exact numeric match | 187 | 54,0 % | 52,9 % | -1,1 pp [-7,0, +4,3] (NS) | 14 / 16 |
| hand/fin (fin_num) | Exact numeric match | 55 | 45,5 % | 50,9 % | +5,4 pp | — |
| hand/fin_perturb | Exact numeric match | 168 | 49,4 % | 44,6 % | -4,8 pp [-11,9, +3,0] (NS) | 16 / 24 |
| MMLU (retencion general) | Accuracy | 969 | 75,1 % | 75,6 % | +0,5 pp [-1,3, +2,5] | 46 / 41 |
| IFEval (retencion general) | Strict all | 541 | 73,2 % | 71,7 % | -1,5 pp [-3,5, +0,6] (NS) | 11 / 19 |

El autor afirma que el modelo iguala a Qwen2.5-Coder-32B (81,5 %) en FinQA con 4,5 veces menos parametros. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, HarmBench, XSTest) para este checkpoint en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,3 GB solo para pesos, mas cache KV; con contexto de 32.768 tokens se recomienda reservar 24-32 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB para produccion con contexto largo; RTX 4090 24 GB o RTX A6000 48 GB para desarrollo.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en BF16 con contexto moderado; en GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) requiere cuantizacion, no publicada por el autor.
- Opciones de despliegue: vLLM (comando documentado: `vllm serve MubitLabs/Mubit-Qwen2.5-7B-FinQA --dtype bfloat16 --max-model-len 32768`), transformers con `dtype=torch.bfloat16` y `device_map="auto"`, text-generation-inference (tag text-generation-inference). llama.cpp y Ollama requeririan conversion a GGUF, no disponible en el repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FinQA | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Mubit-Qwen2.5-7B-FinQA | 7,6B | 32.768 | 81,5 % | 75,6 % | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct (base) | 7,6B | 32.768 (familia) | 67,4 % | 75,1 % | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-32B | 32B | no disponible | 81,5 % (segun el autor) | no disponible | Apache 2.0 | Hugging Face |
| Modelos financieros 7B comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con otros ajustes financieros de 7B (por ejemplo, variantes FinGPT o FinMA) no esta disponible en la informacion proporcionada; no se aportan datos de esos modelos para no inventar cifras.

## Limitaciones y advertencias

- Rendimiento plano frente al base en estados financieros personalizados fuera de distribucion (hand/fin, n=187: -1,1 pp, no significativo).
- Caida en trampas de sensibilidad a unidades (fin_sens, n=40: 60,0 % → 47,5 %) y en tablas perturbadas (hand/fin_perturb: -4,8 pp, no significativo); el modelo puede confundir magnitudes y escalas.
- Sigue siendo un modelo aritmetico de 7B: para flujos financieros que requieran auditabilidad exacta, hay que verificar las expresiones aritmeticas finales de forma programatica (Python o calculadora).
- Riesgo de alucinacion en cifras no presentes en el contexto; no se han publicado evaluaciones especificas de factualidad financiera mas alla de FinQA.
- Solo ingles declarado: no se garantiza calidad en castellano ni en otros idiomas.
- No se han re-ejecutado suites de seguridad (HarmBench, XSTest) sobre este checkpoint v4, por lo que no hay datos de robustez frente a prompts adversarios.
- Licencia Apache 2.0 permite uso comercial, pero el autor declara que el modelo no constituye asesoramiento financiero licenciado ni debe usarse para trading automatizado.
- Sesgos: no se documentan evaluaciones de sesgo demografico ni de dominio; se desconoce su comportamiento fuera del ambito financiero.
- El metodo de entrenamiento propietario (weight-space programming) no esta descrito en detalle ni acompanado de paper, lo que dificulta la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MubitLabs/Mubit-Qwen2.5-7B-FinQA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Referencia comparativa citada (Qwen2.5-Coder-32B): https://huggingface.co/Qwen/Qwen2.5-Coder-32B
- Paper, blog o repositorio del metodo Mubit: no disponible en la informacion proporcionada
- Demo o espacio asociado: no disponible en la informacion proporcionada
