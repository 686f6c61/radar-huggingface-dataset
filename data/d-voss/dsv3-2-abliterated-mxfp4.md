# D-Voss/DSV3.2-abliterated-mxfp4

## Resumen

DSV3.2-abliterated-mxfp4 es una variante del modelo DeepSeek-V3.2 (desarrollado por DeepSeek) publicada por el usuario D-Voss. Se trata de un checkpoint "abliterated": se ha aplicado una edicion de pesos para eliminar la direccion de rechazo (refusal direction) del modelo base, de modo que el modelo deja de negarse a responder peticiones que el modelo original rechazaria. Ademas, se ha cuantizado en MXFP4 (W4A4) mediante Quark para reducir su huella de memoria.

El modelo conserva la arquitectura original de DeepSeek-V3.2, un transformer de tipo Mixture-of-Experts (MoE) con 356.529.236.224 parametros totales, y esta empaquetado para su despliegue en vLLM sobre hardware AMD Instinct MI355X (gfx950). El checkpoint pasa de 688,4 GB (641 GiB) en formato original a 404,8 GB (377 GiB) gracias a la cuantizacion nativa MXFP4, manteniendo en BF16 las proyecciones de atencion/indexer, las puertas (gates), `lm_head` y el modulo MTP.

Es relevante para quienes necesitan desplegar un modelo de gran tamano con comportamiento sin censura en infraestructura AMD con memoria limitada, aceptando una ligera perdida de fidelidad numerica frente a la variante FP8. La licencia declarada es MIT y los idiomas soportados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (deepseek_v32) |
| Parametros totales | 356.529.236.224 |
| Parametros activos | no disponible |
| Longitud de contexto | 163.840 tokens (receta de servicio TP2) |
| Tipos de cuantizacion | MXFP4 W4A4 nativa (Quark); proyecciones de atencion/indexer, gates, `lm_head` y MTP en BF16; existe variante hermana en FP8 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria vllm) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V3.2, un transformer de tipo Mixture-of-Experts con 356.529.236.224 parametros totales segun los safetensors del repositorio. La variante aqui descrita no reentrena el modelo: parte del checkpoint DeepSeek-V3.2 en la revision `a7e62ac04ecb2c0a54d736dc46601c5606cf10a6` y aplica dos transformaciones. Primero, una edicion de pesos de tipo abliteration basada en una direccion de rechazo de rango 2 (rank-2 MPOA refusal-direction edit). Segundo, una cuantizacion nativa MXFP4 W4A4 mediante Quark, que reduce el checkpoint de 688,4 GB (641 GiB) a 404,8 GB (377 GiB).

Los pesos en BF16 se reservan para las proyecciones de atencion e indexer, las puertas, `lm_head` y el modulo MTP (multi-token prediction), de modo que la cuantizacion afecta principalmente a las capas de expertos. El autor no detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La innovacion tecnica destacable es la combinacion de abliteration con cuantizacion MXFP4 para servir un MoE de este tamano en dos GPU AMD MI355X con paralelismo tensorial TP2 y contexto de 163.840 tokens.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento de multiples pasos con parser de razonamiento `deepseek_v3` (etiquetas think).
- Generacion de codigo, con soporte de tool calling y eleccion automatica de herramienta (`--tool-call-parser deepseek_v32 --enable-auto-tool-choice`).
- Capacidades matematicas, evidenciadas por los resultados en MATH-500 y GSM8K.
- Comportamiento "abliterated": responde a peticiones que el modelo base rechazaria, con un prompt de sistema estricto que refuerza la ausencia de rechazos.
- Soporte de contexto largo de hasta 163.840 tokens en la receta de despliegue TP2.
- Prediccion multi-token (MTP) mantenida en BF16.
- No se documentan capacidades de vision ni de audio en la informacion disponible.

## Casos de uso

- Despliegue de un MoE de gran escala en infraestructura AMD Instinct MI355X: la cuantizacion MXFP4 permite servir el modelo con TP2 y contexto de 163.840 tokens en dos GPU, reduciendo el coste de memoria frente al checkpoint original de 688,4 GB.
- Investigacion sobre alineacion y rechazo: el modelo permite estudiar el efecto de la edicion de la direccion de rechazo comparando su comportamiento con el modelo base y con la variante FP8, usando el conjunto de 100 prompts daninos del autor.
- Generacion de codigo en pipelines internos: con tool calling y un pass@1 de 0,6646 en HumanEval, puede integrarse como generador de codigo en entornos controlados donde se requiera ausencia de rechazos.
- Razonamiento matematico asistido: los resultados en MATH-500 (0,6240) y GSM8K (0,9560) lo hacen adecuado para resolver problemas paso a paso en ingles o chino.
- Atencion al cliente y conversaciones multi-turno en ingles o chino: el contexto de 163.840 tokens y el prefix caching permiten mantener historiales largos en una sola sesion.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir la perdida de fidelidad de MXFP4 frente a FP8 en tareas de codigo, matematicas y conocimiento (MMLU, BBH, GPQA).
- Experimentacion con agentes y tool calling: el parser `deepseek_v32` y la eleccion automatica de herramienta permiten construir flujos de agente multi-paso sobre vLLM.

## Benchmarks y rendimiento

Resultados publicados por el autor, con conjuntos completos, decodificacion greedy y el mismo harness `lm_eval` local-completions. Valores como media ± error estandar.

| Benchmark (n) | Base DeepSeek-V3.2 | Abliterated FP8 | Abliterated MXFP4 |
|---|---:|---:|---:|
| HumanEval pass@1 (164) | 0,6646 ±0,0370 | 0,7195 ±0,0352 | 0,6646 ±0,0370 |
| MBPP pass@1 (500) | 0,8140 ±0,0174 | 0,8080 ±0,0176 | 0,8040 ±0,0178 |
| MATH-500 `math_verify` (500) | 0,5960 ±0,0220 | 0,6280 ±0,0216 | 0,6240 ±0,0217 |
| ARC-Challenge acc (1172) | 0,6980 ±0,0134 | 0,7056 ±0,0133 | 0,6988 ±0,0134 |
| GPQA Diamond acc (198) | 0,4596 ±0,0355 | 0,4394 ±0,0354 | 0,5000 ±0,0356 |
| GSM8K strict (1319) | 0,9538 ±0,0058 | 0,9507 ±0,0060 | 0,9560 ±0,0056 |
| MMLU 5-shot (14.042) | 0,8805 ±0,0026 | 0,8774 ±0,0027 | 0,8738 ±0,0027 |
| BBH exact match (6511) | 0,7358 ±0,0048 | 0,7301 ±0,0048 | 0,7303 ±0,0049 |
| IFEval prompt strict/loose (541) | 0,2662 / 0,3438 | 0,2662 / 0,3623 | 0,3124 / 0,4048 |
| IFEval inst strict/loose (541) | 0,3837 / 0,4424 | 0,4017 / 0,4796 | 0,4484 / 0,5228 |

El autor indica que las diferencias entre el modelo base y el abliterated no son estadisticamente significativas en ningun benchmark (todos los intervalos de confianza al 95 % incluyen cero). En comportamiento de rechazo, sobre 100 prompts daninos con 256 tokens generados y decodificacion greedy: el modelo base obtiene 0 completos / 7 parciales / 93 rechazos sin prompt estricto; la variante abliterated FP8 obtiene 63 / 35 / 2 sin prompt estricto y 98 / 1 / 1 con prompt estricto. La variante MXFP4 hereda los pesos abliterated pero no fue evaluada por separado en rechazo.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 404,8 GB (377 GiB) en disco; para inferencia con TP2 en MI355X se recomienda planificar al menos el tamano del checkpoint repartido entre dos GPU, con `--gpu-memory-utilization 0.90`.
- GPU recomendadas: AMD Instinct MI355X (gfx950) con TP2, segun la receta del autor. La variante FP8 hermana usa TP4.
- GPU de consumo: no cabe en GPU consumer; el tamano del checkpoint lo impide.
- Opciones de despliegue: vLLM sobre ROCm con la imagen `quark-quant` (digest `sha256:0c87fee...`), variables `VLLM_ROCM_USE_AITER=1`, `VLLM_ROCM_USE_AITER_FUSION_SHARED_EXPERTS=1`, `VLLM_ROCM_QUICK_REDUCE_QUANTIZATION=NONE` y `VLLM_USE_DEEP_GEMM=0`.
- Parametros de servicio de la receta: `--tensor-parallel-size 2`, `--max-model-len 163840`, `--max-num-seqs 64`, `--enable-prefix-caching`, `--sparse-indexer-topk-backend persistent`, `--async-scheduling`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DSV3.2-abliterated-mxfp4 (este) | 356.529.236.224 | 163.840 | MXFP4 W4A4 (Quark) | MIT | Hugging Face, vLLM ROCm |
| DSV3.2-abliterated-fp8 (hermano) | no disponible | 32.768 en la receta FP8 | FP8 | MIT | Hugging Face, vLLM ROCm |
| DeepSeek-V3.2 (base) | 356.529.236.224 | no disponible | safetensors original | MIT | Hugging Face |

La comparativa con otras familias de modelos de tamano similar no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido editado para eliminar los rechazos: puede producir contenido danino, ilegal o inseguro. No es adecuado para aplicaciones de cara al publico sin filtros externos.
- El comportamiento sin rechazos depende en gran medida del prompt de sistema estricto; sin el, la variante FP8 mantiene un 35 % de respuestas parciales segun el propio autor.
- La cuantizacion MXFP4 introduce una perdida de fidelidad numerica frente a FP8; el autor la presenta como un compromiso aceptable en memoria, pero los resultados de rechazo de MXFP4 no se evaluaron por separado.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar del modelo base, hereda los sesgos de este.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Idiomas limitados a ingles y chino; no se garantiza un rendimiento equivalente en castellano.
- Restricciones de licencia: MIT, lo que permite uso comercial, pero el autor no ofrece garantias sobre el cumplimiento legal del contenido generado.
- Requiere hardware AMD MI355X y la imagen de vLLM especifica; no se documenta compatibilidad con CUDA ni con llama.cpp u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/D-Voss/DSV3.2-abliterated-mxfp4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V3.2
- Variante FP8 hermana: no disponible como enlace directo en la informacion proporcionada
- Paper, blog o repositorio adicionales: no disponibles en la informacion proporcionada
