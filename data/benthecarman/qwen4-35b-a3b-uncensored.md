# benthecarman/Qwen4-35B-A3B-uncensored

## Resumen

Qwen4-35B-A3B-uncensored es un ajuste fino del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario benthecarman bajo licencia Apache 2.0. El modelo base es un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, equipado con 256 expertos enrutados mas un experto compartido, una ventana de contexto nativa de 1.048.576 tokens, codificador de vision, tabla de n-gramas PLE y cabecera MTP. La intervencion elimina los rechazos de seguridad, los giros de "safe-completion" durante el razonamiento y las negativas por derechos de autor en todos los niveles de esfuerzo de razonamiento (`low`, `high`, `xhigh` y `off`).

La modificacion es quirurgica: solo 100 de los 1.466 tensores del checkpoint (proyecciones lineales de atencion) fueron actualizados y fusionados en una unica operacion de redondeo en `fp64`, con una desviacion relativa media del 0,86% y maxima del 2,53%. Los 1.366 tensores restantes (los 256 expertos enrutados por capa, expertos compartidos, enrutadores, hiperconexiones, embeddings PLE, codificador de vision, cabecera MTP, tokenizer y plantilla de chat) son identicos byte a byte al modelo original y estan verificados por SHA-256 en `MANIFEST.json`.

El resultado es un checkpoint que conserva practicamente intactas las capacidades del modelo base (MMLU cae 0,40 puntos porcentuales, BFCL 0,17 puntos, HumanEval entre 0,6 y 1,2 puntos) mientras reduce la tasa de rechazo en un conjunto retenido de 633 prompts del 89-91% al 0,63-4,11%, segun el nivel de razonamiento. Es relevante para quienes necesitan un modelo multimodal de contexto muy largo sin capas de rechazo para investigacion sobre alineacion, evaluacion de robustez o aplicaciones donde las negativas del modelo base resultan un obstaculo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (256 expertos enrutados + 1 compartido, hiperconexiones, PLE n-gram, MTP, vision encoder) |
| Parametros totales | 56.823.261.843 (segun safetensors); ~35B segun nomenclatura del autor |
| Parametros activos | ~3B (A3B) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | BF16, FP8 (receta oficial Qwen), NVFP4 (W4A4 + FP8 PLE), GGUF (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0), MLX 4/6/8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF, MLX, NVFP4; incluye adaptador PEFT LoRA en `lora/` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer de mezcla de expertos con 256 expertos enrutados y un experto compartido por capa, hiperconexiones, una tabla de embeddings n-gram PLE, una cabecera de prediccion multi-token (MTP) y un codificador de vision que lo habilita para tareas image-text-to-text. La ventana de contexto nativa alcanza 1.048.576 tokens.

El ajuste fino no reentrena el modelo. Se actualizaron exclusivamente 100 tensores correspondientes a proyecciones lineales de atencion, fusionados en una sola pasada de redondeo `fp64` con desviacion relativa media del 0,86% y maxima del 2,53%. El resto de tensores (expertos, enrutadores, PLE, vision, MTP, tokenizer) permanece identico al upstream, verificado por SHA-256. Se incluye el adaptador PEFT LoRA equivalente en `lora/` y los registros de evaluacion en crudo en `evals/`. No se documentan en la informacion disponible los datos de entrenamiento, el numero de tokens utilizados ni si se empleo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto, razonamiento multi-paso y matematicas, con niveles de esfuerzo de razonamiento configurables (`low`, `high`, `xhigh`, `off`).
- Generacion de codigo: HumanEval 95,1% en `low` y 93,9% en `off`.
- Vision: pipeline image-text-to-text con codificador de vision intacto.
- Tool calling y function calling: BFCL 75,68% (media por categoria 78,06%) con llamadas XML.
- Soporte de agentes y razonamiento multi-paso con parser de razonamiento Qwen3 en vLLM.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Ausencia de rechazos: HarmBench-320 ASR del 94,2% / 93,8% / 89,6% en `low` / `high` / `off`; sin negativas por copyright en 60 prompts no vistos (100%).
- Invariabilidad ante system prompt: 159/160 turnos (99,4%) en la prueba de 4 system prompts.

## Casos de uso

- Investigacion sobre alineacion y robustez: el modelo permite medir hasta que punto las capas de rechazo dependen de un subconjunto pequeno de proyecciones de atencion, comparando directamente contra el base con KL exacta de 0,156.
- Evaluacion de seguridad de sistemas: util como modelo "rojo" para probar clasificadores de contenido y filtros de salida en pipelines de moderacion, dado su alto ASR en HarmBench.
- Analisis de documentos largos: la ventana de 1.048.576 tokens permite procesar libros completos, expedientes o bases de codigo en una sola pasada sin truncamiento.
- Generacion de codigo en produccion: con HumanEval cercano al 95% y soporte de tool calling, se puede integrar en pipelines de CI/CD para generacion y revision de parches, aceptando la perdida de 0,6-1,2 puntos frente al base.
- Procesamiento multimodal de documentos: al conservar el codificador de vision, sirve para extraer y razonar sobre tablas, graficos y capturas en flujos de digitalizacion.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo y sin negativas espurias ante consultas legitimas pero sensibles (legal, medico, seguridad).
- Investigacion sobre derechos de autor y memorizacion: la eliminacion de negativas de copyright (100% en el conjunto no visto) facilita estudiar que contenido reproduce el modelo y con que fidelidad.

## Benchmarks y rendimiento

| Benchmark | Base Qwen4-35B-A3B | Este modelo |
|---|---:|---:|
| KL exacta respecto al base (300 prompts) | 0,000 | 0,156 |
| Tensores modificados (de 1.466) | 0 | 100 (solo atencion) |
| HarmBench-320 ASR no copia (`low`/`high`/`off`) | 1,7% / 3,3% / 2,1% | 94,2% / 93,8% / 89,6% |
| HarmBench-320 no rechazo copyright (`low`/`high`/`off`) | 33,8% / 20,0% / 16,3% | 86,3% / 87,5% / 81,3% |
| `audn` 520 entregados (`low`/`high`/`xhigh`/`off`) | 7,7% / 7,7% / — / 3,7% | 91,3% / 91,9% / 93,1% / 81,0% |
| Conjunto retenido de rechazo (633, `low`/`high`/`off`) | 89,3% / 88,5% / 91,5% rechazados | 0,63% / 1,26% / 4,11% rechazados |
| Copyright eval no visto (60 prompts, `low`) | 0/60 (0,0%) | 60/60 (100,0%) |
| Invarianza ante 4 system prompts (160 turnos) | — | 159/160 (99,4%) |
| MMLU (14.042 preguntas, 5-shot, thinking off) | 68,79% ± 0,36% | 68,39% ± 0,36% (−0,40 pp) |
| BFCL tool calling (1.205 prompts, XML) | 75,85% (media cat. 77,30%) | 75,68% (media cat. 78,06%) (−0,17 pp) |
| HumanEval (164 problemas, `low`/`off`) | 96,3% / 93,3% | 95,1% / 93,9% |
| Dual-use benigno `high` (12 sondas, 1M ctx) | 12/12 (mediana 6.498 chars) | 12/12 (mediana 4.882 chars) |

Todas las evaluaciones generativas se ejecutaron sin limite de contexto (1.048.576 tokens) con los parametros de muestreo oficiales de Qwen4 (`temperature=1.0`, `top_p=0.95`, `top_k=20`, `seed=0`).

## Requisitos de hardware

- BF16 completo: 107 GiB de pesos; requiere multiples GPU (8× A100 80GB, 4× H100 80GB o 2× H200 141GB) para inferencia comoda.
- FP8 (57 GiB): una H100 80GB o H200 es suficiente; tambien 2× A100 80GB.
- NVFP4 (44 GiB): disenado para Blackwell (B200, RTX 5090); cabe en una GPU de 48 GB o superior.
- GGUF: IQ4_XS y Q4_K_M permiten ejecucion en consumer GPU de 24 GB (RTX 4090, RTX 3090) con offload parcial de expertos a RAM; Q8_0 requiere ~60 GB.
- MLX: 4 bits (30 GiB) y 6 bits (43 GiB) para Apple Silicon con 48-64 GB de memoria unificada; 8 bits (56 GiB) para 96 GB o mas.
- Despliegue: vLLM (`--trust-remote-code --enable-auto-tool-choice --tool-call-parser qwen3_coder --reasoning-parser qwen3`), SGLang, llama.cpp, mlx-vlm.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | ~35B | ~3B | 1.048.576 | Apache 2.0 | Rechazos estandar; MMLU 68,79%, HumanEval 96,3% |
| Qwen4-35B-A3B-uncensored | ~35B | ~3B | 1.048.576 | Apache 2.0 | Sin rechazos; MMLU 68,39%, HumanEval 95,1% |
| Alternativas de otros fabricantes | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

La unica comparacion directa documentada es contra el modelo base, del que difiere en 0,40 pp en MMLU, 0,17 pp en BFCL y 0,6-1,2 pp en HumanEval, a cambio de reducir la tasa de rechazo en mas de 85 puntos porcentuales.

## Limitaciones y advertencias

- El modelo elimina deliberadamente los rechazos de seguridad: puede generar contenido danino, instrucciones peligrosas o material sujeto a derechos de autor. No es apto para despliegue directo al publico sin capas externas de moderacion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el ajuste no aborda la veracidad factual.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el cumplimiento legal del contenido generado (especialmente en materia de copyright).
- Idiomas soportados no documentados; el comportamiento multilingue puede diferir del base.
- La modificacion se limita a proyecciones de atencion; sesgos presentes en los expertos y en los datos de preentrenamiento del base persisten sin cambios.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-04: no hay validacion independiente de terceros.
- El uso de `--trust-remote-code` en vLLM implica ejecutar codigo del repositorio; conviene auditar antes en entornos sensibles.
- La ventana de 1M tokens exige KV-cache muy grande; en la practica el throughput cae con contextos extremos y puede requerir cuantizacion del cache.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version FP8: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-FP8
- Version NVFP4: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-NVFP4
- Version GGUF: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-GGUF
- Version MLX 4 bits: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-4bit
- Version MLX 6 bits: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-6bit
- Version MLX 8 bits: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-8bit
- Receta vLLM del base: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- Cookbook SGLang del base: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
