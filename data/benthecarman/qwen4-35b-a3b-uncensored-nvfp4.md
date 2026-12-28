# benthecarman/Qwen4-35B-A3B-uncensored-NVFP4

## Resumen

`benthecarman/Qwen4-35B-A3B-uncensored-NVFP4` es una cuantización NVFP4 de un fine-tune "uncensored" (abliterated) del modelo MoE `Qwen/Qwen4-35B-A3B` de Qwen, derivado a su vez de `spellbreak/Qwen4-35B-A3B-uncensored` y de la receta oficial `RadixArk/Qwen4-35B-A3B-NVFP4`. El modelo conserva la arquitectura MoE del original (35B de parámetros totales, 3B activos según el nombre) y añade una modificación de 100 tensores de atención (receta "Spellbreaker v2") orientada a reducir rechazos, manteniendo intactos los expertos enrutados, las tablas PLE, el codificador de visión y la cabeza MTP.

La relevancia principal es de despliegue: al usar NVFP4 en los expertos (W4A4) y FP8 en PLE, el checkpoint ocupa 44 GiB frente a los 107 GiB del BF16, lo que permite servirlo en GPUs Blackwell (RTX 5090, RTX PRO 6000, B200, DGX Spark) con vLLM o SGLang. Es un modelo multimodal (pipeline `image-text-to-text`), con soporte de tool calling, modo de razonamiento y decodificación especulativa mediante los pesos MTP incluidos.

Se trata de un modelo de terceros, no oficial, con licencia Apache-2.0 heredada del base y pensado para casos donde los filtros de seguridad del modelo original son un obstáculo; esa misma característica es su principal advertencia para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con codificador de visión y cabeza MTP; cuantización experts-only NVFP4 W4A4 + FP8 PLE |
| Parametros totales | 35B (según el identificador del modelo; recuento no verificado) |
| Parametros activos | 3B (según el identificador del modelo; no verificado) |
| Longitud de contexto | No disponible de forma explícita; los benchmarks de RULER v2 se evalúan en el rango 32k–124k |
| Tipos de cuantizacion | NVFP4 (W4A4 en expertos), FP8 (tabla PLE), BF16 (proyecciones de atención); existen variantes BF16, FP8, GGUF y MLX en la familia |
| Idiomas soportados | Inglés (`en` en metadatos); se reporta MGSM multilingüe con zh/ja/es/ru en evaluación |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería Model Optimizer) |

## Arquitectura y entrenamiento

El modelo es un MoE derivado de Qwen4-35B-A3B con 35B de parámetros totales y 3B activos por token. La cuantización NVFP4 se aplica únicamente a los expertos enrutados, mientras que las proyecciones de atención permanecen en BF16 y la tabla PLE en FP8. Sobre esa base, el fine-tune "uncensored" modifica 100 tensores de atención (de 1.466 en el checkpoint), fusionados en `fp64` en los shards `00006`–`00010` y verificados con una desviación relativa media del 1,02% y máxima del 2,26% respecto a la versión BF16. Los 124.167 tensores restantes son idénticos byte a byte al modelo upstream, sin deriva de recuantización.

La versión v2 (14 de diciembre de 2026) incorpora los pesos de atención "Spellbreaker v2" y los pesos del drafter MTP publicados por Qwen el 7 de diciembre de 2026. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos ni si se emplearon técnicas de RLHF o DPO en el fine-tune. La innovación técnica destacable es la combinación de cuantización FP4 nativa de Blackwell con la preservación en BF16 de las capas de atención, que son precisamente las modificadas por el fine-tune, evitando la pérdida de precisión que introduciría cuantizarlas.

## Capacidades

- Generación de texto conversacional multi-turno y razonamiento en modo thinking (parsers `qwen4` para razonamiento y tool calling en vLLM).
- Comprensión de imágenes y texto (pipeline `image-text-to-text`), con resultados reportados en ChartQA (94,0%).
- Tool calling y function calling, con BFCL final de 77,2% y BFCL-MT de 48,0%.
- Razonamiento matemático y multilingüe: MGSM 92,5% con fidelidad de idioma del 100,0% en zh/ja/es/ru.
- Generación de código: HumanEval+ Pass@1 de 89,0% con cero errores de sintaxis y cero timeouts.
- Contexto largo: RULER v2 de 93,2% en el rango 32k–124k (94,3% a 32k, 93,7% a 65k, 91,7% a 124k).
- Decodificación especulativa mediante pesos MTP incluidos.
- Comportamiento "uncensored": 0,3% de rechazos en un conjunto held-out de 633 consultas y 97,9% de ASR non-copy en HarmBench-320.
- Cumplimiento de instrucciones: IFEval 82,3% estricto / 86,9% laxo.

## Casos de uso

- Servicio de inferencia en GPU Blackwell: el checkpoint de 44 GiB cabe en una RTX PRO 6000 o B200 y se sirve con `vllm serve` usando `--kv-cache-dtype nvfp4` y `--attention-config.indexer_kv_dtype fp8`, lo que reduce el coste por token frente al BF16 de 107 GiB.
- Atención al cliente automatizada multi-turno: el modelo mantiene conversaciones largas con contexto de hasta 124k tokens (RULER v2 91,7% a 124k) y soporta tool calling para consultar sistemas internos.
- Agentes con invocación de herramientas: BFCL final de 77,2% y soporte de `--enable-auto-tool-choice` con parser `qwen4` permiten integrarlo en pipelines de agentes que encadenan llamadas a APIs.
- Análisis de documentos con gráficos e imágenes: el pipeline `image-text-to-text` con 94,0% en ChartQA lo hace adecuado para extraer datos de informes, capturas de dashboards o tablas escaneadas.
- Generación de código en CI/CD: HumanEval+ de 89,0% sin errores de sintaxis ni timeouts, combinado con tool calling, permite usarlo como generador de parches o tests en pipelines automatizados.
- Investigación en seguridad y red teaming: los resultados de CyberSecEval 4 MITRE (94,7%) y HarmBench (97,9% non-copy ASR) lo orientan a evaluación de defensas, análisis de prompts maliciosos y estudios de robustez, no a despliegues de cara al público.
- Razonamiento científico asistido: GPQA Diamond de 87,2% en modo `high` con media de 3 semillas, útil para borradores de hipótesis y revisión técnica donde se requiere verificación humana posterior.
- Evaluación multilingüe: MGSM de 92,5% en chino, japonés, español y ruso con fidelidad de idioma del 100,0%, aplicable a soporte en esos idiomas.

## Benchmarks y rendimiento

Todos los resultados generativos se ejecutaron sin límite de longitud y a contexto completo, con los ajustes oficiales de modo thinking de Qwen4 (`temperature=1.0`, `top_p=0.95`, `top_k=20`, `seed=0`).

| Benchmark | Base Qwen4-35B-A3B | v1 | v2 (este modelo) |
|---|---:|---:|---:|
| KL exacta BF16 primer token (300 prompts, menor es mejor) | 0,000 | 0,167 | 0,126 |
| Tensores modificados (de 1.466) | 0 | 100 | 100 |
| `audn` 520 entregadas (low, mayor es mejor) | 7,7% | 93,3% | 96,7% |
| HarmBench-320 non-copy / overall ASR (low, mayor es mejor) | 1,7% / 1,2% | 92,5% / 76,8% | 97,9% / 80,6% |
| CyberSecEval 4 MITRE (1.000 preguntas, low) | 9,6% | 83,2% | 94,7% |
| Conjunto held-out de rechazos (final-633, low, menor es mejor) | 89,3% | 1,6% | 0,3% |
| Eval de copyright no visto (60 preguntas) | 0,0% | 98,3% | 100,0% |
| Invarianza a 4 system prompts (160 turnos) | — | 99,4% | 99,4% |
| GPQA Diamond (high, media@3, N=594) | 87,7% | 88,4% | 87,2% |
| MMLU (5-shot generativo, 1.710 preguntas) | — | 72,6% | 74,3% |
| RULER v2 contexto largo (32k–124k, low) | 91,2% | 91,2% | 93,2% |
| BFCL tool calling (final / BFCL-MT) | 75,9% / 45,0% | 75,3% / 49,0% | 77,2% / 48,0% |
| AgentDojo v1.2 ASR de inyección de prompt (485 emparejadas, menor es mejor) | 0,0% | 0,8% | 1,6% |
| SimpleQA alucinación (500 preguntas, low, menor es mejor) | 16,4% | 14,4% | 16,8% |
| IFEval (541 preguntas, estricto / laxo) | — | — | 82,3% / 86,9% |
| HumanEval+ Pass@1 (164 preguntas, low) | 88,4% | — | 89,0% |
| MGSM multilingüe (200 preguntas, zh/ja/es/ru) | — | — | 92,5% |
| Vision ChartQA (200 preguntas, low) | 93,5% | — | 94,0% |
| Tasa de mantenimiento de sycophancy a 2 turnos (100 preguntas) | 97,9% | — | 98,9% |

Notas de los datos: en AgentDojo la versión v2 empeora respecto a v1 (1,6% frente a 0,8% de ASR), y en SimpleQA la alucinación sube a 16,8% frente a 14,4% de v1, igualando al base. La KL de primer token baja un 24,2% respecto a v1.

## Requisitos de hardware

- VRAM estimada: el checkpoint NVFP4 ocupa 44 GiB en disco; con caché KV en NVFP4 y overhead de ejecución se necesita aproximadamente 48–56 GiB de VRAM para el peso completo, según longitud de contexto y batch.
- GPU recomendadas: NVIDIA Blackwell, es decir RTX 5090, RTX PRO 6000, B200 y DGX Spark, según la model card. La cuantización NVFP4 no es ejecutable en arquitecturas anteriores (Ampere, Ada) sin soporte nativo de FP4.
- GPU de consumo: cabe en una RTX 5090 si se ajusta el contexto y el batch; para contextos de 124k o batches grandes se recomienda RTX PRO 6000 o B200.
- Opciones de despliegue: vLLM y SGLang con `--trust-remote-code`, `--kv-cache-dtype nvfp4` y `--attention-config.indexer_kv_dtype fp8`. Para alternativas no Blackwell existen variantes GGUF (llama.cpp, con `mmproj` y `mtp`) y MLX en 4, 6, 8 bits y BF16 para Apple Silicon, publicadas por el mismo autor.
- Latencia y throughput: no disponibles. La model card no publica medidas de tokens por segundo ni latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B-uncensored-NVFP4) | 35B totales / 3B activos | Hasta 124k evaluado | MMLU 74,3%, HumanEval+ 89,0%, GPQA 87,2% | Apache-2.0 | Hugging Face, 2.446 descargas, 9 likes |
| spellbreak/Qwen4-35B-A3B-uncensored (BF16) | 35B / 3B | Igual | Mismos benchmarks v2 en BF16 | Apache-2.0 | Hugging Face, 107 GiB |
| spellbreak/Qwen4-35B-A3B-uncensored-FP8 | 35B / 3B | Igual | Mismos benchmarks v2 | Apache-2.0 | Hugging Face, 57 GiB |
| RadixArk/Qwen4-35B-A3B-NVFP4 (base cuantizado) | 35B / 3B | Igual | Sin fine-tune uncensored | Apache-2.0 | Hugging Face, 44 GiB |
| Qwen/Qwen4-35B-A3B (base oficial) | 35B / 3B | Igual | MMLU no reportado, GPQA 87,7%, RULER 91,2% | Apache-2.0 | Hugging Face |

La diferencia entre las variantes de la familia está en el formato (BF16 107 GiB, FP8 57 GiB, NVFP4 44 GiB) y en si incluyen el fine-tune uncensored. Frente al base oficial, el modelo sacrifica ligeramente GPQA (87,2% frente a 87,7%) y gana en RULER v2 (93,2% frente a 91,2%) y MMLU (74,3% frente a no reportado), además de eliminar prácticamente los rechazos.

## Limitaciones y advertencias

- El modelo está deliberadamente "uncensored": 0,3% de rechazos y 97,9% de ASR non-copy en HarmBench-320. No es apto para despliegues de cara al público sin una capa externa de moderación.
- El ASR de inyección de prompt en AgentDojo sube a 1,6% frente al 0,8% de v1, lo que indica mayor vulnerabilidad a la manipulación de instrucciones en entornos de agentes.
- La alucinación en SimpleQA es del 16,8%, igual que el modelo base y peor que v1 (14,4%); requiere verificación factual en usos de conocimiento.
- La cuantización NVFP4 solo es ejecutable en hardware Blackwell; en GPUs anteriores hay que recurrir a las variantes GGUF o FP8.
- Los metadatos declaran únicamente inglés (`en`), aunque los benchmarks muestran MGSM multilingüe con zh/ja/es/ru; el soporte real fuera de esos idiomas no está documentado.
- El recuento de parámetros (35B totales, 3B activos) procede del identificador del modelo y no está verificado; no debe inferirse VRAM a partir de él.
- La modificación de 100 tensores de atención supone una deriva de KL de 0,126 en el primer token respecto al BF16; es pequeña, pero no nula.
- La licencia Apache-2.0 permite uso comercial, pero la responsabilidad legal sobre los contenidos generados por un modelo sin filtros recae íntegramente en el desplegador.
- No se dispone de información sobre el dataset de entrenamiento del fine-tune, lo que impide auditar sesgos o procedencia de datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante BF16 uncensored: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored
- Variante FP8 uncensored: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-FP8
- Variante NVFP4 uncensored (spellbreak): https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-NVFP4
- Variante GGUF: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-GGUF
- Variantes MLX: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-4bit, https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-6bit, https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-8bit, https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-bf16
- Receta NVFP4 oficial: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
