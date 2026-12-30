# IteraCompute/IteraCoder-0.8B-v3

## Resumen

IteraCoder-0.8B-v3 es un modelo de lenguajes y vision de 873 millones de parametros desarrollado por IteraCompute, obtenido mediante ajuste fino supervisado, ORPO y RLVR con GRPO a partir de IteraCoder-0.8B-v2, que a su vez deriva de Qwen3.5-0.8B. Su pipeline declarado es image-text-to-text (image-text-to-text en el Hub), por lo que conserva intactos el codificador visual y la cabeza MTP heredados del modelo v2.

El modelo esta orientado a programacion, razonamiento y uso de herramientas (tool calling), con un presupuesto estandar de 4096 tokens de generacion en las evaluaciones publicadas. En HumanEval+ (EvalPlus) sube del 11,60% del modelo base al 27,40%, y mantiene el rendimiento en BFCL v3 (70,24% frente a 70,40% del base).

Su relevancia practica radica en que ofrece capacidades de codigo y tool calling en un tamano inferior a 1.000 millones de parametros, con licencia Apache-2.0, lo que permite ejecucion en GPUs de consumo y en entornos con limites de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con modulos `model.visual.*` (codificador visual) y `mtp.*` (cabeza de decodificacion especulativa), heredados de Qwen3.5-0.8B |
| Parametros totales | 873.438.784 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el harness de evaluacion usa `vllm_half` en Tesla T4) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de IteraCoder-0.8B-v2, derivado de Qwen3.5-0.8B (Apache-2.0). La receta declarada es `tpu_bf16_lora_r24_bal24_loworpo_sft5e6_orpo15e7` (ronda 0, dataset `ds_v5_compact_mid`), que combina SFT de LoRA (rango 24, BF16 en TPU), ORPO y un bucle de RLVR con GRPO y KL verificado, con evaluacion disjunta.

La innovacion tecnica mas destacada es la preservacion bit-exacta de los tensores del codificador visual (`model.visual.*`) y de la cabeza de decodificacion especulativa (`mtp.*`), copiados sin modificar desde IteraCoder-0.8B-v2. Esto permite mantener capacidades multimodales sin degrade tras el ajuste fino sobre texto y codigo.

## Capacidades

- Generacion y mejoras de codigo en tareas de programacion verificable (HumanEval+ EvalPlus).
- Tool calling y function calling conforme a BFCL v3 (splits `simple`, `multiple`, `parallel`, `parallel_multiple`, `irrelevance`).
- Razonamiento con etiquetas think activable (`enable_thinking=True` por defecto en evaluacion).
- Capacidad multimodal image-text-to-text por la presencia del codificador visual heredado.
- Soporte de decodificacion especulativa mediante la cabeza MTP heredada.
- Compatibilidad con `endpoints_compatible` en el Hub y despliegue con vLLM.
- Multilingue limitado: ingles y chino.

## Casos de uso

- Autocompletado y generacion de funciones en el editor: el modelo produce codigo verificable con un presupuesto de 4096 tokens y obtiene ~29,30% en HumanEval (base 164) segun evaluacion oficial, adecuado para asistencia en IDE con validacion posterior por tests.
- Agentes de codigo con llamadas a herramientas: BFCL v3 alcanza 70,24%, con una tasa de cierre de etiqueta think del 99,0%, lo que reduce respuestas truncadas en pipelines que parsean invocaciones de funciones.
- Enrutado y llamadas a APIs en backends: los splits `parallel` (72,0%) y `parallel_multiple` (66,5%) lo hacen apto para generar multiples llamadas estructuradas en automatizacion de tareas administrativas o tecnicas.
- Despliegue en el borde o en GPUs de consumo: con 873 millones de parametros y pesos en safetensors, cabe en GPUs con 8-16 GB en cuantizacion INT4/INT8, permitiendo inferencia local sin servidor.
- Pipeline de agentes en escritorio: integrable en un harness local (por ejemplo IteraBot) para ejecucion multi-paso con aprobacion humana, gracias a su soporte de tool calling y razonamiento.
- Procesamiento de capturas o imagenes con texto: al conservar el codificador visual (`model.visual.*`), puede extraer informacion de diagramas o interfaces y responder en formato texto, siempre en ingles o chino.
- Evaluacion de modelos en investigacion: util como linea base ligera para estudios de SFT+ORPO+RLVR, con recetas y scripts reproducibles publicados por el autor.

## Benchmarks y rendimiento

Resultados publicados por el autor en benchmarks de terceros (greedy, `max_new_tokens=4096`, vLLM en Tesla T4, `enable_thinking=True`):

| Benchmark | Tareas | Qwen/Qwen3.5-0.8B (base) | IteraCoder-0.8B-v3 | Delta |
|---|---|---|---|---|
| EvalPlus HumanEval+ | 164 | 11,60% | 27,40% | +15,80 pp |
| EvalPlus HumanEval (base 164) | 164 | 12,80% | 29,30% | +16,50 pp |
| BFCL v3 (Tool-Use AST) | 1240 | 70,40% | 70,24% | -0,16 pp |

Desglose de BFCL v3 por split (base -> candidato): `simple` 79,0% -> 81,5%; `multiple` 79,5% -> 80,5%; `parallel` 67,5% -> 72,0%; `parallel_multiple` 64,0% -> 66,5%; `irrelevance` 56,2% -> 44,6%.

Metricas asociadas sobre las mismas tareas:

| Metrica | Base | Candidato |
|---|---|---|
| Tokens medio de etiqueta think (HumanEval+) | 3393,7 | 1652,5 (-51,3%) |
| Cierre de etiqueta think (HumanEval+) | 20,7% | 67,7% |
| Tokens medio de etiqueta think (BFCL) | 238,3 | 142,5 (-40,2%) |
| Cierre de etiqueta think (BFCL) | 98,2% | 99,0% |

## Requisitos de hardware

- VRAM estimada: ~1,8 GB en BF16/FP16 solo para pesos, mas KV-cache y estado de ejecucion; aproximadamente 3-4 GB en FP16 en la practica, y del orden de 0,6-1 GB en cuantizacion INT4.
- GPUs recomendadas: Tesla T4 (usada por el autor en evaluacion con `vllm_half`), A100 o H100 para lotes grandes; en consumo, RTX 3060 12 GB, RTX 4070, RTX 4090.
- Cabe en GPU de consumo: si, incluso en tarjetas con 8 GB en cuantizacion de 4 bits.
- Opciones de despliegue: vLLM (soportado, usado para evaluacion), transformers (pipeline oficial), llama.cpp y Ollama si se dispone de conversion a GGUF (no publicada en el repo).
- Latencia y throughput: no disponible de forma oficial; el autor solo reporta la configuracion de evaluacion (T4, FP16 en vLLM).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Resultado destacado |
|---|---|---|---|---|
| IteraCoder-0.8B-v3 | 873.438.784 | No disponible | Apache-2.0 | HumanEval+ 27,4%; BFCL v3 70,24% |
| Qwen3.5-0.8B (base) | 0.8B | No disponible | Apache-2.0 | HumanEval+ 11,60%; BFCL v3 70,40% |
| IteraCoder-0.8B-v2 | 0.8B (heredado) | No disponible | Apache-2.0 | No disponible |
| Otros modelos de codigo de ~0.5-1B | No disponible | No disponible | No disponible | No disponible |

La comparativa mas directa es frente a su propio modelo base Qwen3.5-0.8B: mejora de +15,80 pp en HumanEval+, con un frente ligeramente negativo en BFCL v3 (-0,16 pp) y retroceso en el split de irrelevancia (-11,7 pp). No se han facilitado datos de otros modelos comparables de la misma categoria, por lo que no se pueden confrontar numeros.

## Limitaciones y advertencias

- Sesgo de idioma: solo ingles y chino; no se declara soporte de otros idiomas, incluido el castellano.
- Regresion en BFCL v3 `irrelevance` (56,2% -> 44,6%), lo que indica mas invocaciones innecesarias de herramientas en entradas que no requieren llamadas.
- En HumanEval+ solo el 67,7% de las generaciones cierran la etiqueta think, frente al 99,0% en BFCL; las respuestas de codigo aun tienen un 32,3% de cierres incompletos.
- Rendimiento absoluto modesto en codigo (27,40% en HumanEval+): no es apto como unico generador sin revision humana o tests.
- No se han publicado splits multi-turno de BFCL v3 ni resultados de LiveCodeBench; el autor los deja pendientes.
- No se declara longitud de contexto maxima ni tipos de cuantizacion oficiales.
- Trazo de alucinacion no medido; por tamano y tarea, conviene limitar el uso a codigo verificable por ejecucion.
- Restricciones de licencia: Apache-2.0, permitido uso comercial siempre que se respete el aviso de licencia y este no es un requisito de gate comercial adicional salvo la mencion de release "official-gated".

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-0.8B-v3
- Modelo base v2: https://huggingface.co/IteraCompute/IteraCoder-0.8B-v2
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Plataforma IteraCompute: https://iteracompute.com/
- Catalogo de modelos: https://iteracompute.com/models/
- Documentacion de la API: https://iteracompute.com/docs.html
- Repositorio del pipeline de evaluacion y ajuste: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Repositorio de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Repositorio de Agent Skills / MCP: https://github.com/IteraCompute/agent-skills-mcp
- IteraBot (escritorio): https://iteracompute.com/harness/
- Releases de IteraBot: https://github.com/IteraCompute/IteraBot-Releases
- Model release hermano IteraCoder-27B-v4: https://huggingface.co/IteraCompute/IteraCoder-27B-v4
