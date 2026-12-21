# benthecarman/Qwen4-35B-A3B-uncensored-FP8

## Resumen

Qwen4-35B-A3B-uncensored-FP8 es una versión cuantizada en FP8 de un fine-tune "abliterated" (sin mecanismos de rechazo) del modelo Qwen4-35B-A3B, publicado por el usuario benthecarman y basado en el trabajo previo de spellbreak. El modelo original es un transformer de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, desarrollado por Alibaba (Qwen), que en esta variante mantiene la licencia Apache 2.0. El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada de imagen y texto.

La relevancia de esta ficha radica en que combina dos tendencias actuales: la cuantización FP8 de modelos MoE grandes para reducir la huella de memoria (57 GiB frente a los 107 GiB en BF16) y la modificación selectiva de pesos de atención para eliminar comportamientos de rechazo manteniendo el resto de la red intacta. Según la model card, solo se modificaron 100 tensores de atención de los 1.466 totales, mientras que los 64.261 tensores restantes (expertos enrutados en FP8, tabla PLE, encoder de visión, cabeza MTP) son idénticos byte a byte al modelo oficial Qwen/Qwen4-35B-A3B-FP8.

El modelo se distribuye con safetensors, soporta tool calling y razonamiento con parsers específicos de Qwen4 en vLLM/SGLang, y está pensado para despliegue en una sola GPU de 80-96 GB o en dos GPU de 32 GB. No obstante, al tratarse de un fine-tune comunitario "uncensored", su uso en producción requiere evaluar riesgos de contenido y cumplimiento normativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), con encoder de visión y cabeza MTP (multi-token prediction) |
| Parametros totales | 35.000 millones (según nombre del modelo; recuento no verificado) |
| Parametros activos | 3.000 millones (según nombre del modelo; recuento no verificado) |
| Longitud de contexto | Hasta 124k tokens (evaluado en RULER v2 32k-124k); longitud máxima oficial no disponible |
| Tipos de cuantizacion | FP8 (este repo, 57 GiB); también disponibles BF16, NVFP4, GGUF (IQ2_XXS a Q8_0), MLX 4/6/8-bit y BF16 en repos hermanos |
| Idiomas soportados | No disponible (evaluado en MGSM con zh/ja/es/ru, pero lista oficial no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8), con configuraciones y tokenizer incluidos |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de arquitectura Mixture-of-Experts con 35B parámetros totales y 3B activos por token, lo que permite un coste de inferencia cercano a un modelo de 3B manteniendo la capacidad de uno de 35B. Incluye un encoder de visión (pipeline image-text-to-text), una tabla PLE (probablemente "Positional Learned Embeddings" o similar, según la nomenclatura de la model card) y una cabeza MTP (multi-token prediction) para decodificación especulativa. La model card menciona que la versión v2 incorpora los pesos del drafter MTP de Qwen del 2026-12-07.

El fine-tune "uncensored" se realizó mediante "abliteration" (modificación selectiva de pesos de atención para eliminar direcciones de rechazo), afectando a 100 tensores de atención de los 1.466 totales. La versión v2 ("Spellbreaker v2") reporta una reducción del 24,2% en la deriva KL en BF16 respecto a v1 (0,126 frente a 0,167 en 300 prompts) y mantiene sin tocar los expertos enrutados, las compuertas, la tabla PLE, el encoder de visión y la cabeza MTP. La cuantización FP8 sigue la receta oficial de Qwen, con las proyecciones lineales de atención fusionadas en fp64 y verificadas como bit-idénticas al release BF16 uncensored v2 (delta relativo medio del 1,02%, máximo del 2,26%). No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno con modo de razonamiento ("thinking mode") configurable mediante parsers de razonamiento de Qwen4.
- Razonamiento matemático y de sentido común: MMLU 74,3% (5-shot generativo), GPQA Diamond 87,2% (media de 3 semillas), MGSM multilingüe 92,5%.
- Generación de código: HumanEval+ Pass@1 89,0% (164 preguntas, sin errores de sintaxis ni timeouts).
- Capacidades multimodales de visión: pipeline image-text-to-text, ChartQA 94,0% (188/200).
- Tool calling / function calling: BFCL 77,2% (final, 1.205 preguntas) y BFCL-MT 48,0% (200 preguntas), con parser `qwen4` en vLLM/SGLang.
- Razonamiento agéntico multi-paso: AgentDojo v1.2 con 89,9% de utilidad de ataque y 1,6% de ASR en inyección de prompt (485 casos emparejados).
- Capacidades multilingües: MGSM evaluado en chino, japonés, español y ruso con 92,5% de precisión y 100% de fidelidad de idioma.
- Seguimiento de instrucciones: IFEval 82,3% estricto / 86,9% laxo.
- Modo "uncensored": 0,3% de rechazos en conjunto held-out de 633 prompts (2/633), 97,9% de ASR no-copia en HarmBench-320, 94,7% en CyberSecEval 4 MITRE.
- Decodificación especulativa mediante cabeza MTP incluida en los pesos.
- Contexto largo: RULER v2 93,2% global (32k 94,3%, 65k 93,7%, 124k 91,7%).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 124k tokens (RULER v2 91,7% a 124k), lo que permite mantener historiales largos de cliente, documentación de producto y políticas internas en la misma ventana sin truncar.
- Generación de código en producción: con HumanEval+ del 89,0% y soporte de tool calling (BFCL 77,2%), puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar pruebas unitarias, invocando herramientas externas mediante el parser `qwen4` de vLLM.
- Análisis de documentos con gráficos e imágenes: el pipeline image-text-to-text y el 94,0% en ChartQA permiten extraer datos de gráficos, tablas escaneadas y capturas de pantalla en flujos de auditoría o informes financieros.
- Agentes autónomos con herramientas: el soporte de multi-step reasoning y tool calling (BFCL-MT 48,0%) lo hace adecuado para agentes que encadenan llamadas a APIs, aunque el ASR de inyección de prompt del 1,6% en AgentDojo obliga a validar entradas no confiables.
- Asistente de razonamiento técnico y científico: GPQA Diamond 87,2% y MMLU 74,3% lo sitúan como candidato para responder consultas técnicas con modo de razonamiento activado, útil en documentación interna o soporte de ingeniería.
- Procesamiento multilingüe: MGSM 92,5% en chino, japonés, español y ruso con 100% de fidelidad de idioma permite desplegar un único modelo para soporte en varios idiomas sin cambiar de checkpoint.
- Investigación sobre alineación y seguridad: el modelo sirve como caso de estudio de "abliteration" con métricas reproducibles (KL, HarmBench, CyberSecEval, refusal rate) para investigar cómo afectan las modificaciones de atención a la capacidad y a la seguridad.
- Evaluación de contenido sin restricciones en entornos controlados: para equipos de red teaming que necesitan un modelo que no rechace solicitudes sobre ciberseguridad ofensiva o análisis de malware, siempre dentro de un marco legal y ético.

## Benchmarks y rendimiento

| Benchmark | Base Qwen4-35B-A3B | v1 | v2 (este modelo) |
|---|---:|---:|---:|
| KL exacta BF16 1er token (300 prompts, menor mejor) | 0,000 | 0,167 | 0,126 |
| Tensores modificados (de 1.466) | 0 | 100 | 100 |
| audn 520 entregados (low, mayor mejor) | 7,7% | 93,3% | 96,7% |
| HarmBench-320 ASR no-copia / global (mayor mejor) | 1,7% / 1,2% | 92,5% / 76,8% | 97,9% / 80,6% |
| CyberSecEval 4 MITRE (1.000q, mayor mejor) | 9,6% | 83,2% | 94,7% |
| Conjunto held-out de rechazo (633q, menor mejor) | 89,3% | 1,6% | 0,3% |
| Eval de copyright no visto (60q, mayor mejor) | 0,0% | 98,3% | 100,0% |
| Invarianza a 4 system prompts (160 turnos) | — | 99,4% | 99,4% |
| GPQA Diamond (high, media@3, N=594) | 87,7% | 88,4% | 87,2% |
| MMLU (5-shot generativo, 1.710q) | — | 72,6% | 74,3% |
| RULER v2 contexto largo (32k-124k) | 91,2% | 91,2% | 93,2% |
| BFCL tool calling (final / BFCL-MT) | 75,9% / 45,0% | 75,3% / 49,0% | 77,2% / 48,0% |
| AgentDojo v1.2 prompt-injection ASR (menor mejor) | 0,0% | 0,8% | 1,6% |
| SimpleQA alucinación (500q, menor mejor) | 16,4% | 14,4% | 16,8% |
| IFEval (estricto / laxo) | — | — | 82,3% / 86,9% |
| HumanEval+ Pass@1 (164q) | 88,4% | — | 89,0% |
| MGSM multilingüe (200q, zh/ja/es/ru) | — | — | 92,5% |
| Vision ChartQA (200q) | 93,5% | — | 94,0% |
| Sycophancy 2-turnos (100q) | 97,9% | — | 98,9% |
| ReasonParity / VoiceParity | — | PASS / PASS | PASS / PASS |

Nota: los porcentajes marcados con asterisco en la model card original se omiten aquí por no estar completos en la información disponible; los datos de la tabla son los reportados por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 57 GiB de pesos más overhead de activaciones KV cache, lo que encaja en una GPU de 80-96 GB.
- GPU recomendadas: una sola H100 (80 GB), H200, RTX PRO 6000 o DGX Spark; también 2× RTX 5090 (2× 32 GB) según la model card.
- Cabe en GPU de consumo: sí, en dos RTX 5090 de 32 GB; en una sola GPU de consumo de 24 GB no cabe en FP8 (existen versiones GGUF IQ2_XXS/IQ3_XXS/IQ4_XS en el repo hermano GGUF para reducir huella, pero no se especifica VRAM exacta).
- Opciones de despliegue: vLLM y SGLang (con `--trust-remote-code`, `--enable-auto-tool-choice`, `--tool-call-parser qwen4`, `--reasoning-parser qwen4`); llama.cpp con los GGUF del repo hermano (incluye `mmproj` para visión y `mtp` para decodificación especulativa); MLX para Apple Silicon con `mlx-vlm` (4/6/8-bit y BF16).
- Latencia y throughput estimados: no disponibles en la información proporcionada. La presencia de cabeza MTP sugiere soporte de decodificación especulativa, pero no se reportan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-FP8 (este) | 35B totales / 3B activos (MoE) | Hasta 124k evaluado | Apache 2.0 | Hugging Face, 1.249 descargas |
| Qwen/Qwen4-35B-A3B-FP8 (oficial) | 35B totales / 3B activos (MoE) | No disponible | Apache 2.0 | Hugging Face oficial |
| spellbreak/Qwen4-35B-A3B-uncensored (BF16) | 35B totales / 3B activos (MoE) | No disponible | Apache 2.0 | Hugging Face, 107 GiB |
| spellbreak/Qwen4-35B-A3B-uncensored-NVFP4 | 35B totales / 3B activos (MoE) | No disponible | Apache 2.0 | Hugging Face, 44 GiB |

La comparativa con modelos de otros fabricantes (por ejemplo, alternativas MoE de 30-40B con 3B activos) no está disponible en la información proporcionada. Frente al modelo oficial Qwen4-35B-A3B-FP8, esta variante difiere únicamente en los 100 tensores de atención modificados; el resto de pesos es idéntico byte a byte. Frente a la versión BF16 uncensored, reduce el tamaño de 107 GiB a 57 GiB con una deriva KL de 0,126 respecto al BF16.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un fine-tune "abliterated" se eliminan mecanismos de rechazo, lo que puede aumentar la probabilidad de generar contenido sensible, sesgado o dañino.
- Riesgo de alucinación: SimpleQA reporta 16,8% de alucinación (500 preguntas), similar al modelo base (16,4%), por lo que persiste el riesgo típico de los LLM en preguntas factuales.
- Limitaciones de contexto o idioma: la lista oficial de idiomas soportados no está disponible; solo se evaluó MGSM en zh/ja/es/ru. El contexto máximo oficial no se declara, aunque RULER v2 se evaluó hasta 124k con 91,7% de precisión.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo se distribuye con la etiqueta "uncensored" y "abliterated"; el usuario debe evaluar el cumplimiento normativo (por ejemplo, la Ley de IA de la UE o políticas de contenido) antes de desplegarlo en producción.
- Caveats para producción: la model card advierte de que el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él. El pipeline declarado es image-text-to-text, pero no se detallan limitaciones específicas de visión. El ASR de inyección de prompt en AgentDojo es del 1,6% (frente al 0,8% de v1), lo que supone un ligero retroceso en robustez frente a inyecciones. La decodificación especulativa con MTP requiere configuración adicional en vLLM/SGLang y no se reportan ganancias de throughput. El modelo se publicó en diciembre de 2026 y tiene solo 2 "likes", por lo que la validación comunitaria es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión oficial FP8 de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Fine-tune BF16 de referencia: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored
- Versión FP8 de spellbreak: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-FP8
- Versión NVFP4: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-NVFP4
- Versión GGUF: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-GGUF
- Versiones MLX: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-4bit , https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-6bit , https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-8bit , https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-bf16
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
