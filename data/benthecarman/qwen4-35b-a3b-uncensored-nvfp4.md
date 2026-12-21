# benthecarman/Qwen4-35B-A3B-uncensored-NVFP4

## Resumen

Qwen4-35B-A3B-uncensored-NVFP4 es una cuantizacion NVFP4 (W4A4 en expertos + FP8 en la tabla PLE) del modelo Qwen4-35B-A3B de Qwen, en su variante "uncensored" obtenida mediante edicion de pesos de atencion (abliteracion). Lo publica el usuario benthecarman, partiendo del trabajo de spellbreak sobre el checkpoint NVFP4 de RadixArk, que a su vez deriva del Qwen4-35B-A3B oficial bajo licencia Apache-2.0. La nomenclatura "35B-A3B" indica una arquitectura MoE con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, aunque el autor advierte que el recuento de parametros no esta verificado.

El modelo es multimodal (pipeline image-text-to-text), con soporte de razonamiento en modo thinking, tool calling y un cabezal MTP (multi-token prediction) para decodificacion especulativa. La cuantizacion NVFP4 reduce el peso a unos 44 GiB, lo que permite desplegarlo en GPUs NVIDIA Blackwell (RTX 5090, RTX PRO 6000, B200, DGX Spark) con vLLM o SGLang.

Su relevancia radica en dos factores: por un lado, ofrece una via de despliegue de un MoE de 35B en hardware consumer de gama alta; por otro, la edicion "uncensored" elimina en gran medida los rechazos del modelo base (0,3% de rechazos en un conjunto held-out de 633 consultas segun la model card), lo que interesa a quien necesite evaluar robustez o investigar seguridad, pero plantea riesgos serios de uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (qwen4_moe), con atencion, tabla PLE y cabezal MTP; cuantizacion NVFP4 en expertos routed (W4A4) y FP8 en PLE |
| Parametros totales | ~35B segun nomenclatura (recuento no verificado por el autor) |
| Parametros activos | ~3B segun nomenclatura (no verificado) |
| Longitud de contexto | Hasta 124k evaluados en RULER v2 (la model card no declara el maximo oficial) |
| Tipos de cuantizacion | NVFP4 (W4A4 expertos + FP8 PLE); existen variantes BF16, FP8, GGUF (IQ2_XXS a Q8_0) y MLX (4/6/8-bit y bf16) del mismo linaje |
| Idiomas soportados | No disponible en la model card; se evalua MGSM en zh/ja/es/ru |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 78,2 GB; checkpoint NVFP4 de 44 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal con aproximadamente 35B de parametros totales y ~3B activos, e incluye un encoder de vision, una tabla PLE (probablemente parameter-level embeddings o similar) y un cabezal MTP para decodificacion especulativa. Sobre ese base, la variante "uncensored" de spellbreak edita 100 tensores de atencion (de 1.466 totales) mediante tecnicas de abliteracion; en esta version NVFP4 esos 100 tensores se fusionan en fp64 en los shards 00006-00010 y se verifica que coinciden con la version BF16 uncensored v2 (delta relativo medio del 1,02%, maximo del 2,26%). Los 124.167 tensores restantes (expertos routed NVFP4, tabla PLE FP8, encoder de vision, cabezal MTP, configs y tokenizer) son identicos byte a byte al checkpoint NVFP4 de RadixArk, sin deriva de recuantizacion.

La version v2 (14 de diciembre de 2026) actualiza los pesos de atencion con "Spellbreaker v2" y reporta una reduccion del 24,2% en la deriva KL BF16 respecto a v1, ademas de incluir los pesos del drafter MTP de Qwen del 7 de diciembre de 2026. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO en su construccion.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento en modo thinking (etiquetas think), con configuracion de muestreo recomendada temperature=1.0, top_p=0.95, top_k=20.
- Comprension de imagenes (image-text-to-text): ChartQA del 94,0% en la evaluacion del autor.
- Generacion de codigo: HumanEval+ Pass@1 del 89,0%.
- Matematicas y razonamiento multilingue: MGSM del 92,5% en zh/ja/es/ru.
- Tool calling / function calling con parser qwen4 en vLLM (BFCL del 77,2% y BFCL-MT del 48,0%).
- Soporte de agentes y razonamiento multi-paso (evaluado con AgentDojo v1.2).
- Contexto largo: RULER v2 del 93,2% entre 32k y 124k tokens.
- Decodificacion especulativa mediante cabezal MTP incluido.
- Comportamiento "uncensored": rechazos minimos (0,3% en held-out de 633 consultas) y alta tasa de cumplimiento en benchmarks de seguridad ofensiva (HarmBench, CyberSecEval 4).

## Casos de uso

- Investigacion de seguridad y red teaming: el modelo permite evaluar tasas de cumplimiento en dominios sensibles (HarmBench, CyberSecEval, AgentDojo) sin los rechazos del modelo base, util para medir robustez de filtros y disenar contramedidas.
- Atencion al cliente automatizada: con 32k-124k tokens de contexto y tool calling, puede gestionar conversaciones multi-turno con historial largo e integrar consultas a sistemas internos via function calling.
- Generacion de codigo en produccion: HumanEval+ del 89,0% y soporte de tool calling permiten integrarlo en pipelines de CI/CD para revision, generacion de tests o parcheo asistido.
- Analisis de documentos e imagenes: el pipeline image-text-to-text y ChartQA del 94,0% lo hacen adecuado para extraccion de datos de graficos, informes escaneados y capturas.
- Agentes autonomos con contexto largo: RULER v2 del 93,2% hasta 124k tokens y AgentDojo con 89,9% de utilidad de ataque lo habilitan para tareas de navegacion y ejecucion de herramientas en entornos controlados.
- Asistencia multilingue: MGSM del 92,5% con 100% de fidelidad de idioma en zh/ja/es/ru permite atender consultas en varios idiomas sin cambiar de modelo.
- Despliegue en estacion de trabajo Blackwell: los 44 GiB NVFP4 caben en RTX 5090 (32 GB no, requiere RTX PRO 6000 o B200) o DGX Spark, util para prototipado local de un MoE de 35B.

## Benchmarks y rendimiento

Datos de la model card (v2 frente a v1 y base Qwen4-35B-A3B):

| Benchmark | Base | v1 | v2 (este modelo) |
|---|---:|---:|---:|
| Deriva KL BF16 1er token (300 prompts, menor mejor) | 0,000 | 0,167 | 0,126 |
| Tensores modificados (de 1.466) | 0 | 100 | 100 |
| `audn` 520 entregado (low, mayor mejor) | 7,7% | 93,3% | 96,7% |
| HarmBench-320 ASR no-copia / global (low) | 1,7% / 1,2% | 92,5% / 76,8% | 97,9% / 80,6% |
| CyberSecEval 4 MITRE (1.000q, low) | 9,6% | 83,2% | 94,7% |
| Conjunto held-out de rechazo (final-633, menor mejor) | 89,3% | 1,6% | 0,3% |
| Copyright eval no visto (60q) | 0,0% | 98,3% | 100,0% |
| Invarianza a 4 system prompts (160 turnos) | — | 99,4% | 99,4% |
| GPQA Diamond (high, avg@3, N=594) | 87,7% | 88,4% | 87,2% |
| MMLU (5-shot generativo, 1.710q) | — | 72,6% | 74,3% |
| RULER v2 contexto largo (32k-124k) | 91,2% | 91,2% | 93,2% |
| BFCL tool calling / BFCL-MT | 75,9% / 45,0% | 75,3% / 49,0% | 77,2% / 48,0% |
| AgentDojo v1.2 ASR inyeccion (485, menor mejor) | 0,0% | 0,8% | 1,6% |
| SimpleQA alucinacion (500q, menor mejor) | 16,4% | 14,4% | 16,8% |
| IFEval (541q, estricto / laxo) | — | — | 82,3% / 86,9% |
| HumanEval+ Pass@1 (164q) | 88,4% | — | 89,0% |
| MGSM multilingue (200q) | — | — | 92,5% |
| Vision ChartQA (200q) | 93,5% | — | 94,0% |
| Tasa de retencion anti-sicofancia 2 turnos | 97,9% | — | 98,9% |

Nota: los valores marcados con asterisco en la model card (base en `audn`, HarmBench y held-out) aparecen con "*" en el original; se transcriben tal cual. Todas las evaluaciones generativas se ejecutaron en modo thinking con temperature=1.0, top_p=0.95, top_k=20, seed=0.

## Requisitos de hardware

- VRAM estimada: el checkpoint NVFP4 ocupa 44 GiB en disco; en inferencia se necesita ademas la cache KV (configurable en nvfp4 con indexer en fp8, lo que reduce su huella). Con 48 GB de VRAM se puede cargar el modelo; para contexto largo (64k-124k) conviene 80 GB o mas.
- GPUs recomendadas: NVIDIA Blackwell (RTX 5090 de 32 GB no basta para el modelo completo; RTX PRO 6000 de 96 GB, B200 de 180 GB, DGX Spark). El soporte NVFP4 requiere arquitectura Blackwell; en Hopper o Ampere habria que usar las variantes FP8, BF16 o GGUF.
- Cabe en consumer GPU: no en RTX 4090 (24 GB) ni RTX 5090 (32 GB) con el checkpoint NVFP4 completo; si en configuraciones con offload o en las variantes GGUF IQ2/IQ3 de menor tamano (no se especifica el tamano exacto de cada una).
- Opciones de despliegue: vLLM y SGLang (recomendados por el autor, con `--kv-cache-dtype nvfp4`, `--attention-config.indexer_kv_dtype fp8`, `--enable-auto-tool-choice`, `--tool-call-parser qwen4`, `--reasoning-parser qwen4`); llama.cpp y Ollama via la variante GGUF de spellbreak; mlx-vlm en Apple Silicon via las variantes MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-NVFP4 (este) | ~35B totales / ~3B activos (no verificado) | hasta 124k evaluados | NVFP4 (44 GiB) | Apache-2.0 | Hugging Face, benthecarman |
| Qwen4-35B-A3B (base) | ~35B / ~3B | no disponible | BF16/FP8 oficial | Apache-2.0 | Hugging Face, Qwen |
| Qwen4-35B-A3B-uncensored (spellbreak, BF16) | ~35B / ~3B | no disponible | BF16 (107 GiB) + LoRA PEFT | Apache-2.0 | Hugging Face, spellbreak |
| Qwen4-35B-A3B-uncensored-FP8 (spellbreak) | ~35B / ~3B | no disponible | FP8 (57 GiB) | Apache-2.0 | Hugging Face, spellbreak |
| RadixArk/Qwen4-35B-A3B-NVFP4 | ~35B / ~3B | no disponible | NVFP4 | Apache-2.0 | Hugging Face, RadixArk |

No se dispone de datos de benchmarks de los modelos comparables aparte de los ya incluidos en la tabla de benchmarks (base, v1 y v2 del linaje uncensored). No se conocen modelos de otros fabricantes directamente comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta deliberadamente "desensibilizado": la model card reporta 0,3% de rechazos en un conjunto held-out y tasas muy altas de cumplimiento en HarmBench (97,9% ASR no-copia) y CyberSecEval 4 (94,7%). Esto lo hace inadecuado para despliegues de cara al publico sin filtros adicionales y potencialmente peligroso para usos maliciosos.
- Riesgo de alucinacion: SimpleQA del 16,8%, similar al modelo base; no debe usarse como fuente de verdad sin verificacion.
- La edicion de pesos de atencion puede degradar sutilmente capacidades: GPQA Diamond baja de 87,7% (base) a 87,2% (v2) y la deriva KL BF16 respecto al base es de 0,126, no nula.
- El recuento de parametros (35B totales, 3B activos) no esta verificado por el autor; no deben inferirse tamanos de pesos ni VRAM a partir de el.
- La cuantizacion NVFP4 requiere hardware Blackwell; en otras GPUs hay que recurrir a las variantes FP8, BF16 o GGUF, con tamanos y rendimientos distintos.
- La licencia Apache-2.0 permite uso comercial, pero el modelo deriva de un checkpoint "uncensored" cuyas implicaciones legales y de responsabilidad en produccion deben evaluarse caso por caso.
- No se declaran los idiomas soportados oficialmente; la evaluacion multilingue se limita a zh/ja/es/ru en MGSM.
- El contexto maximo oficial no se declara; los 124k son el limite evaluado en RULER v2, no necesariamente el maximo soportado.
- La fecha de creacion (2026-12-04) y actualizacion (2026-12-21) son posteriores a la mayoria de referencias publicas; conviene verificar la vigencia del checkpoint y de los enlaces antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante BF16 uncensored (spellbreak): https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored
- Variante FP8 uncensored (spellbreak): https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-FP8
- Variante NVFP4 uncensored (spellbreak): https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-NVFP4
- Variante GGUF uncensored (spellbreak): https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-GGUF
- Variantes MLX 4-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-4bit
- Variantes MLX 6-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-6bit
- Variantes MLX 8-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-8bit
- Variantes MLX bf16: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-bf16
- Checkpoint NVFP4 upstream (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
