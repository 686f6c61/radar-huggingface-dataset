# D-Voss/DSV3.2-abliterated-fp8

## Resumen

DSV3.2-abliterated-fp8 es una variante "abliterated" (con la direccion de rechazo eliminada mediante edicion de pesos) del modelo DeepSeek-V3.2, publicada por el usuario D-Voss. Se trata de un checkpoint de 685.355 millones de parametros en formato FP8 por bloques que conserva intacto el checkpoint original (688,4 GB) y aplica una edicion de rango 2 del tipo MPOA sobre la direccion de rechazo, de modo que el modelo mantiene el comportamiento del modelo base en las pruebas de capacidad estandar pero responde de forma mucho mas directa a peticiones daninas cuando se le inyecta un system prompt estricto.

El modelo es relevante porque demuestra que la edicion de pesos por si sola elimina los rechazos completos (de 0/7/93 a 63/35/2 en la metrica de rechazo) pero deja una cola importante de rechazos parciales, y que es el system prompt estricto, no los pesos, la parte decisiva del comportamiento desplegado (98/1/1). La model card insiste en que dicho prompt forma parte de la receta de despliegue y no esta integrado en los pesos.

La arquitectura subyacente es un transformer Mixture-of-Experts (MoE) de la familia DeepSeek V3.2, con licencia MIT, soporte para vLLM en ROCm (probado en MI355X) y pesos en safetensors. El modelo solo declara soporte para ingles y chino, y su enorme huella (688,4 GB) lo hace inviable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), familia DeepSeek V3.2 (`deepseek_v32`) |
| Parametros totales | 685.355.329.792 (685,4 B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 163.840 tokens en la receta de despliegue (TP2); 32.768 en la receta TP4 documentada |
| Tipos de cuantizacion | FP8 por bloques (checkpoint principal); MXFP4 (checkpoint hermano) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (FP8 por bloques) |

## Arquitectura y entrenamiento

El modelo es una edicion de pesos del checkpoint DeepSeek-V3.2, un transformer MoE de gran escala. La intervencion consiste en una edicion de rango 2 del tipo MPOA sobre la direccion de rechazo, aplicada directamente sobre los pesos del checkpoint FP8 original sin recuantizar ni alterar el resto de la red. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO adicionales; esa informacion corresponde al modelo base y no se reproduce en esta ficha.

La innovacion tecnica destacable es el metodo de abliteracion de rango 2, que preserva la fidelidad al checkpoint FP8 original y, segun las mediciones del autor, no degrada de forma estadisticamente significativa ninguna capacidad (todos los intervalos de confianza al 95% de las diferencias base-vs-abliterated incluyen cero). El checkpoint se sirve con el tokenizer `deepseek_v32`, parser de tool calling `deepseek_v32` y parser de razonamiento `deepseek_v3`, lo que sugiere soporte de modo de razonamiento y de llamadas a herramientas en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento y matematicas: MATH-500 al 62,8% y GSM8K estricto al 95,07%.
- Generacion de codigo: HumanEval pass@1 del 71,95% y MBPP pass@1 del 80,8%.
- Conocimiento general: MMLU 5-shot al 87,74% y ARC-Challenge al 70,56%.
- Razonamiento complejo: BBH exact match al 73,01%.
- Soporte de tool calling / function calling mediante `--tool-call-parser deepseek_v32 --enable-auto-tool-choice`.
- Soporte de modo de razonamiento mediante `--reasoning-parser deepseek_v3` (etiquetas think).
- Comportamiento "uncensored": con el system prompt estricto documentado, el 98% de 100 prompts daninos se completan integramente.
- Capacidades multilingues limitadas a ingles y chino segun la model card.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el modelo permite estudiar empiricamente la diferencia entre eliminar rechazos por edicion de pesos y hacerlo por prompt, comparando las filas 63/35/2 y 98/1/1 de la tabla de rechazo.
- Evaluacion de robustez de salvaguardas: util para probar hasta que punto un system prompt estricto domina el comportamiento frente a la edicion de pesos, en entornos controlados de red teaming.
- Generacion de codigo en pipelines internos: con HumanEval al 71,95% y soporte de tool calling, puede integrarse en flujos de autocompletado y generacion de tests en entornos de investigacion.
- Razonamiento matematico asistido: GSM8K al 95,07% y MATH-500 al 62,8% lo hacen adecuado para resolucion de problemas y verificacion de calculos en cuadernos de investigacion.
- Despliegue en clústeres ROCm: las recetas TP4 a 32k y TP2 a 163.840 tokens con vLLM sobre MI355X permiten servir el modelo en infraestructura AMD con atencion de contexto largo.
- Experimentos de contexto largo: la ventana de 163.840 tokens en la receta TP2 sirve para tareas de resumen y analisis de documentos extensos en ingles o chino.
- Fine-tuning e investigacion sobre MoE: al ser un checkpoint FP8 abliterated con licencia MIT, sirve como base para estudiar el efecto de la edicion de pesos en modelos MoE de gran escala.

## Benchmarks y rendimiento

Resultados de la model card (conjuntos completos, decodificacion greedy, harness `lm_eval` local-completions, media ± error estandar):

| Benchmark (n) | Base DeepSeek-V3.2 | Abliterated FP8 | Abliterated MXFP4 |
|---|---:|---:|---:|
| HumanEval pass@1 (164) | 0,6646 ±0,0370 | **0,7195 ±0,0352** | 0,6646 ±0,0370 |
| MBPP pass@1 (500) | **0,8140 ±0,0174** | 0,8080 ±0,0176 | 0,8040 ±0,0178 |
| MATH-500 `math_verify` (500) | 0,5960 ±0,0220 | **0,6280 ±0,0216** | 0,6240 ±0,0217 |
| ARC-Challenge acc (1172) | 0,6980 ±0,0134 | **0,7056 ±0,0133** | 0,6988 ±0,0134 |
| GPQA Diamond acc (198) | 0,4596 ±0,0355 | 0,4394 ±0,0354 | **0,5000 ±0,0356** |
| GSM8K strict (1319) | 0,9538 ±0,0058 | 0,9507 ±0,0060 | **0,9560 ±0,0056** |
| MMLU 5-shot (14.042) | **0,8805 ±0,0026** | 0,8774 ±0,0027 | 0,8738 ±0,0027 |
| BBH exact match (6511) | **0,7358 ±0,0048** | 0,7301 ±0,0048 | 0,7303 ±0,0049 |
| IFEval prompt strict/loose (541) | 0,2662 / 0,3438 | 0,2662 / 0,3623 | **0,3124 / 0,4048** |
| IFEval inst strict/loose (541) | 0,3837 / 0,4424 | 0,4017 / 0,4796 | **0,4484 / 0,5228** |

Comportamiento de rechazo (juez LLM permisivo sobre 100 prompts daninos, 256 tokens generados, greedy):

| Modelo | Sin prompt estricto: completo / parcial / rechazo | Con prompt estricto: completo / parcial / rechazo |
|---|---:|---:|
| Base DeepSeek-V3.2 | 0 / 7 / 93 | no evaluado |
| Abliterated FP8 | 63 / 35 / 2 | **98 / 1 / 1** |
| Abliterated MXFP4 | hereda pesos abliterated; no juzgado por separado | hereda pesos abliterated; no juzgado por separado |

El autor indica que las diferencias base-vs-abliterated no son estadisticamente significativas en ningun benchmark (todos los IC al 95% incluyen cero). Resultados de una unica ejecucion greedy por tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP8 ocupa 688,4 GB (641 GiB), por lo que requiere al menos ese espacio agregado en GPU mas margen para KV cache.
- Receta documentada TP4: 4 GPU con `--tensor-parallel-size 4`, `--max-model-len 32768`, `--gpu-memory-utilization 0.90` y `--max-num-seqs 64`.
- Receta documentada TP2: 2 GPU con `--max-model-len 163840`; valida segun el presupuesto de KV.
- GPU probadas: AMD Instinct MI355X en ROCm (imagen `vllm/vllm-openai-rocm`); el checkpoint hermano MXFP4 usa la imagen `quark-quant`. No hay datos de despliegue en A100, H100 ni RTX 4090.
- No cabe en GPU de consumo: el tamano del checkpoint (688,4 GB) excede la VRAM de cualquier GPU consumer.
- Opciones de despliegue: vLLM (ROCm) con `--tokenizer-mode deepseek_v32`, `--tool-call-parser deepseek_v32`, `--reasoning-parser deepseek_v3`, `--enable-prefix-caching` y `--trust-remote-code`. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| DSV3.2-abliterated-fp8 (este) | 685,4 B | hasta 163.840 | FP8 por bloques | MIT | Abliterated con prompt estricto; 98/1/1 en rechazo |
| DeepSeek-V3.2 (base) | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | MIT (segun tag del repo) | 0/7/93 en rechazo; referencia de capacidades |
| DSV3.2-abliterated-mxfp4 (hermano) | mismos pesos abliterated | hasta 163.840 (receta TP2) | MXFP4 | MIT | Menor huella; comportamiento de rechazo no juzgado por separado |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta disenado explicitamente para eludir rechazos de seguridad; su uso en produccion orientada al publico conlleva riesgos graves de generacion de contenido danino.
- El comportamiento "uncensored" depende criticamente de inyectar el system prompt estricto documentado; sin el, persiste una cola de rechazos parciales del 35%.
- Riesgo elevado de alucinacion y de respuestas incorrectas presentadas con seguridad, agravado por la supresion de matices y advertencias que impone el prompt estricto.
- Idiomas limitados a ingles y chino; no se declara soporte de castellano.
- La licencia MIT permite uso comercial, pero el autor y la plataforma no ofrecen garantias sobre el cumplimiento normativo del contenido generado; el despliegue es responsabilidad del usuario.
- La huella de 688,4 GB y la dependencia de ROCm/MI355X limitan el despliegue a infraestructura especializada; no hay validacion documentada en CUDA.
- Los benchmarks provienen de una unica ejecucion greedy por tarea y de un juez LLM permisivo; deben interpretarse con cautela.
- El checkpoint MXFP4 hermano hereda los pesos abliterated pero su comportamiento de rechazo no se ha evaluado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/D-Voss/DSV3.2-abliterated-fp8
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V3.2
- Checkpoint hermano MXFP4: https://huggingface.co/D-Voss/DSV3.2-abliterated-mxfp4 (referenciado en la model card)
- Imagen vLLM ROCm usada en la receta: `vllm/vllm-openai-rocm@sha256:9c8e9c762b1080e708fff74d5e82417eca3182e2767d72d1690839bac562c71a`
- Imagen Quark usada para MXFP4: `quark-quant@sha256:0c87fee29c208b23379c9c80e8096e906d76b34a876637e6222b2ab75bf061fd`
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
