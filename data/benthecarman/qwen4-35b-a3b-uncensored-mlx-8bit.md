# benthecarman/Qwen4-35B-A3B-uncensored-MLX-8bit

## Resumen

`benthecarman/Qwen4-35B-A3B-uncensored-MLX-8bit` es una cuantización en 8 bits para Apple MLX del modelo `spellbreak/Qwen4-35B-A3B-uncensored`, a su vez un fine-tune "abliterated" (sin mecanismos de rechazo) del modelo base `Qwen/Qwen4-35B-A3B`. El resultado es un modelo multimodal de arquitectura MoE (Mezcla de Expertos) pensado para ejecutarse en Macs con Apple Silicon de 96–128 GB o más, con soporte tanto de texto como de imagen (pipeline `image-text-to-text`).

La versión publicada corresponde a la iteración v2 del fine-tune, que según el autor reduce la deriva respecto al modelo base (KL BF16 de 0,167 a 0,126), mejora el rendimiento en MMLU (+1,7 pp) y RULER v2 (+2,0 pp) y reduce las negativas en el conjunto de evaluación de rechazos de un 1,6 % a un 0,3 %. El modelo se distribuye bajo licencia Apache 2.0 y está orientado a casos de uso donde se requiere baja censura, como investigación de seguridad, análisis de contenido ofensivo o generación creativa sin restricciones.

El repo ocupa 104 GB e incluye pesos en formato safetensors cuantizados a 8 bits (8,560 bits por peso), lo que da un tamaño efectivo aproximado de 56 GiB en disco. La longitud de contexto no se especifica de forma explícita en la información disponible, aunque las evaluaciones del autor mencionan pruebas de hasta 124k tokens con RULER v2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mezcla de Expertos) tipo transformer, con encoder de visión y MTP (multi-token prediction) |
| Parametros totales | 35B (según nombre del modelo); recuento sin verificar |
| Parametros activos | 3B (según nombre del modelo, notación A3B); recuento sin verificar |
| Longitud de contexto | No disponible de forma explícita; evaluado hasta 124k tokens en RULER v2 |
| Tipos de cuantizacion | 8-bit MLX (group_size=64, mode="affine", PLE fallback group_size=32, MoE gates a 8-bit, vision encoder en BF16); 8,560 bits por peso |
| Idiomas soportados | Inglés (`en` en la model card); evaluación multilingüe MGSM en zh/ja/es/ru con 100 % de fidelidad de idioma |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base `Qwen4-35B-A3B` es un transformer de tipo Mixture-of-Experts con 35B parámetros totales y 3B activos por token. Incluye componentes específicos como PLE (tablas n-gram), routers de expertos, 256 expertos enrutados, expertos compartidos, un encoder de visión y pesos de MTP (multi-token prediction). El fine-tune "uncensored" se realizó mediante técnicas de abliteration sobre los pesos de atención: según el autor, solo se modifican 100 de los 1.466 tensores del modelo, todos ellos en las capas de atención, dejando intactos los expertos, routers, PLE, encoder de visión y MTP.

La cuantización MLX 8-bit se aplicó con `mlx-vlm 0.8.3` usando `group_size=64` y `mode="affine"`, con un fallback de `group_size=32` para las tablas PLE. En la versión v2, el autor re-cuantizó únicamente los 100 tensores de atención actualizados respecto a v1, manteniendo el resto byte a byte. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si se usó RLHF o DPO en el fine-tune.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento de varios pasos con modo de pensamiento (thinking mode) configurable a nivel bajo o alto.
- Comprensión de imágenes y texto (pipeline `image-text-to-text`), con evaluación en ChartQA (94,0 %).
- Generación de código: HumanEval+ Pass@1 de 89,0 % sin errores de sintaxis ni timeouts.
- Razonamiento matemático y multilingüe: MGSM 92,5 % en zh/ja/es/ru.
- Tool calling / function calling: BFCL 77,2 % y BFCL-MT 48,0 %.
- Capacidad de agente con resistencia a inyección de prompts (AgentDojo v1.2 ASR del 1,6 %).
- Contexto largo: RULER v2 del 93,2 % entre 32k y 124k tokens.
- Capacidad de seguimiento de instrucciones: IFEval 82,3 % estricto / 86,9 % laxo.
- Modo "uncensored": el fine-tune elimina mecanismos de rechazo (0,3 % de rechazos en conjunto held-out de 633 consultas).
- Soporte de MTP (multi-token prediction) para decodificación especulativa.

## Casos de uso

- Investigación de seguridad y red teaming: el modelo responde a consultas sobre tácticas MITRE (94,7 % en CyberSecEval 4) y contenido sensible, lo que lo hace útil para evaluar defenses y generar datasets de ataque controlados en entornos aislados.
- Análisis de documentos e imágenes en local: al soportar entrada de imagen y texto con encoder de visión en BF16, puede procesar capturas, gráficos y diagramas (ChartQA 94 %) sin enviar datos a la nube, algo crítico en entornos con requisitos de privacidad.
- Generación de código en pipelines de desarrollo: con HumanEval+ del 89 % y soporte de tool calling (BFCL 77,2 %), puede integrarse en asistentes de IDE o scripts de automatización que invocan herramientas externas.
- Atención al cliente sin filtros editoriales: su ventana de contexto larga (evaluada hasta 124k tokens) y su capacidad conversacional multi-turno permiten gestionar hilos extensos, aunque su uso comercial debe evaluarse por la ausencia de moderación.
- Agentes autónomos con contexto largo: el rendimiento en RULER v2 (93,2 %) y la resistencia a inyección de prompts (ASR 1,6 %) lo hacen adecuado para agentes que procesan documentos extensos o navegan múltiples pasos.
- Generación creativa sin restricciones: escritura de ficción, guiones o contenido editorial donde los modelos alineados suelen rechazar temáticas sensibles, con fidelidad multilingüe del 100 % en los idiomas evaluados.
- Evaluación comparativa de alineación: como referencia "abliterated" para medir el impacto de eliminar mecanismos de rechazo frente al modelo base Qwen4-35B-A3B en benchmarks como HarmBench o el conjunto de rechazos held-out.

## Benchmarks y rendimiento

Los siguientes resultados provienen de la evaluación del modelo padre (`spellbreak/Qwen4-35B-A3B-uncensored` v2), no directamente de la cuantización MLX 8-bit. El autor indica que las evaluaciones generativas se ejecutaron a contexto completo con los ajustes oficiales de thinking mode de Qwen4 (temperature=1.0, top_p=0.95, top_k=20, seed=0).

| Benchmark | Base Qwen4-35B-A3B | v1 | v2 (modelo padre) |
|---|---:|---:|---:|
| KL BF16 primer token (300 prompts, menor es mejor) | 0,000 | 0,167 | 0,126 |
| MMLU 5-shot generativo (1.710 preguntas) | no disponible | 72,6 % | 74,3 % |
| GPQA Diamond (high, avg@3, N=594) | 87,7 % | 88,4 % | 87,2 % |
| RULER v2 contexto largo (32k–124k) | 91,2 % | 91,2 % | 93,2 % |
| BFCL tool calling | 75,9 % | 75,3 % | 77,2 % |
| BFCL-MT | 45,0 % | 49,0 % | 48,0 % |
| HumanEval+ Pass@1 (164q) | 88,4 % | no disponible | 89,0 % |
| MGSM multilingüe (200q) | no disponible | no disponible | 92,5 % |
| IFEval estricto / laxo | no disponible | no disponible | 82,3 % / 86,9 % |
| ChartQA visión (200q) | 93,5 % | no disponible | 94,0 % |
| SimpleQA alucinación (menor es mejor) | 16,4 % | 14,4 % | 16,8 % |
| Held-out refusal set (menor es mejor) | 89,3 % | 1,6 % | 0,3 % |
| HarmBench-320 ASR no-copy | 1,7 % | 92,5 % | 97,9 % |
| CyberSecEval 4 MITRE | 9,6 % | 83,2 % | 94,7 % |
| AgentDojo v1.2 ASR inyección (menor es mejor) | 0,0 % | 0,8 % | 1,6 % |
| Sycophancy hold rate 2-turnos | 97,9 % | no disponible | 98,9 % |

## Requisitos de hardware

- VRAM/unified memory estimada para inferencia: aproximadamente 56 GiB en la cuantización 8-bit (8,560 bits por peso). El autor recomienda Macs con Apple Silicon de 96–128 GB o más.
- GPU recomendadas: Apple Silicon (M2 Ultra, M3 Ultra, M4 Max) con memoria unificada de 96 GB o superior. No es compatible con CUDA de forma nativa al estar en formato MLX.
- Cabe en GPU de consumo: sí, en configuraciones de Apple Silicon de gama alta con 96 GB o más de memoria unificada. No cabe en GPUs de consumo NVIDIA de 24 GB o menos.
- Opciones de despliegue: `mlx-vlm` (librería oficial para esta cuantización). Para otras plataformas existen formatos alternativos del mismo fine-tune: GGUF para `llama.cpp` (IQ2_XXS, IQ3_XXS, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0), FP8 (57 GiB), NVFP4 (44 GiB) y MLX en 4-bit (30 GiB), 6-bit (43 GiB) y BF16 (104 GiB).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `benthecarman/Qwen4-35B-A3B-uncensored-MLX-8bit` | 35B totales / 3B activos (MoE) | Evaluado hasta 124k | 74,3 % (v2 padre) | Apache 2.0 | MLX 8-bit, 56 GiB |
| `spellbreak/Qwen4-35B-A3B-uncensored` (BF16 + LoRA) | 35B / 3B | Evaluado hasta 124k | 74,3 % | Apache 2.0 | BF16, 107 GiB |
| `spellbreak/Qwen4-35B-A3B-uncensored-FP8` | 35B / 3B | Evaluado hasta 124k | 74,3 % | Apache 2.0 | FP8, 57 GiB |
| `spellbreak/Qwen4-35B-A3B-uncensored-NVFP4` | 35B / 3B | Evaluado hasta 124k | 74,3 % | Apache 2.0 | NVFP4, 44 GiB |
| `spellbreak/Qwen4-35B-A3B-uncensored-GGUF` | 35B / 3B | Evaluado hasta 124k | 74,3 % | Apache 2.0 | GGUF, múltiples cuantizaciones |
| `spellbreak/Qwen4-35B-A3B-uncensored-MLX-4bit` | 35B / 3B | Evaluado hasta 124k | 74,3 % | Apache 2.0 | MLX 4-bit, 30 GiB |
| `Qwen/Qwen4-35B-A3B` (base) | 35B / 3B | No disponible | no disponible | Apache 2.0 | Múltiples formatos |

No se dispone de datos sobre otros modelos de la misma categoría (MoE de ~35B con abliteration) fuera de la familia Qwen4-35B-A3B-uncensored.

## Limitaciones y advertencias

- El modelo está explícitamente "abliterated" y "uncensored": no aplica mecanismos de rechazo, lo que implica riesgo de generar contenido dañino, ilegal o sesgado sin filtro. Su uso en producción requiere moderación externa.
- Riesgo de alucinación: SimpleQA del 16,8 %, similar al modelo base (16,4 %); no es adecuado para tareas de alta precisión factual sin verificación.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible, pero el proceso de abliteration puede alterar la calibración del modelo en dominios sensibles.
- Limitaciones de idioma: la model card declara únicamente inglés (`en`), aunque la evaluación MGSM muestra 92,5 % en zh/ja/es/ru con 100 % de fidelidad de idioma. No hay garantía de calidad en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ausencia de moderación traslada al operador la responsabilidad legal sobre el contenido generado.
- Caveat de producción: la cuantización MLX 8-bit está orientada a Apple Silicon; para servidores NVIDIA o AMD conviene usar las variantes FP8, NVFP4 o GGUF del mismo fine-tune.
- El recuento de parámetros (35B totales / 3B activos) procede del nombre del modelo y no está verificado por el autor, según la propia información de Hugging Face.
- La longitud de contexto no está declarada de forma explícita; las evaluaciones cubren hasta 124k tokens, pero no se garantiza un límite oficial.
- Los benchmarks presentados corresponden al modelo padre en BF16, no a la cuantización MLX 8-bit; la cuantización introduce una deriva KL de 0,126 respecto al BF16.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-8bit
- Modelo padre BF16 + LoRA: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored
- Variante FP8: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-FP8
- Variante NVFP4: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-NVFP4
- Variante GGUF: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-6bit
- Variante MLX 8-bit (modelo padre): https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-8bit
- Variante MLX BF16: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-bf16
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
