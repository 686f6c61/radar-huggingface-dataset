# benthecarman/Qwen4-35B-A3B-uncensored-MLX-bf16

## Resumen

Qwen4-35B-A3B-uncensored-MLX-bf16 es una conversión a MLX en precisión completa BF16 del modelo Qwen4-35B-A3B-uncensored de spellbreak, un fine-tune "abliterated" (sin rechazos) del Qwen4-35B-A3B de Qwen. El modelo base es un transformer de mezcla de expertos (MoE) con 35B parámetros totales y 3B activos, y esta variante conserva las capacidades multimodales de imagen y texto del original. La conversión la publica benthecarman en formato MLX (safetensors) para su uso con mlx-vlm en Apple Silicon.

El interés de esta versión radica en que ofrece el modelo sin cuantizar (16 bits BF16, 104 GiB en 23 shards) para Macs con 128 GB o 192 GB de memoria unificada, evitando la pérdida de precisión de las variantes 4/6/8 bits. La versión v2 del modelo padre (S2.3) actualizó 100 tensores de atención mediante MLX nativo, dejando intactos los 256 expertos enrutados, los expertos compartidos, los routers, las tablas PLE de n-gramas, el codificador de visión y los pesos MTP.

La ficha se centra en los datos disponibles en el repositorio de Hugging Face; muchos detalles de entrenamiento del modelo base no se especifican en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con codificador de visión y MTP |
| Parametros totales | 35B (55.964.637.075 parámetros según metadatos del Hub) |
| Parametros activos | 3B (según el nombre A3B) |
| Longitud de contexto | Hasta 124k evaluado en RULER v2; longitud máxima oficial no disponible |
| Tipos de cuantizacion | BF16 sin cuantizar en este repo; el modelo padre ofrece 4-bit, 6-bit, 8-bit, FP8, NVFP4 y GGUF (IQ2_XXS a Q8_0) |
| Idiomas soportados | No disponibles en la model card; evaluación MGSM en zh/ja/es/ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 23 shards, 104 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos enrutados más expertos compartidos, routers, tablas PLE de n-gramas, codificador de visión y pesos MTP (multi-token prediction). Esta variante es un fine-tune "abliterated" de spellbreak que modifica 100 tensores de atención de un total de 1.466, sin tocar expertos, gates, PLE, visión ni MTP. La v2 se generó re-cuantizando solo esos 100 tensores de atención mediante MLX nativo, lo que redujo la divergencia KL BF16 de 0,167 a 0,126 respecto al modelo base.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base ni en el fine-tune. La model card menciona evaluación en modo thinking con muestreo oficial de Qwen4 (temperature=1.0, top_p=0.95, top_k=20, seed=0) y etiquetas think, lo que indica soporte de modo de razonamiento extendido.

## Capacidades

- Generación de texto conversacional multilingüe (evaluado en chino, japonés, español y ruso con MGSM).
- Razonamiento matemático y de sentido común (GPQA Diamond, MMLU, GSM8K vía MGSM).
- Generación de código (HumanEval+ Pass@1 de 89,0%).
- Comprensión de imágenes y texto (pipeline image-text-to-text, ChartQA 94,0%).
- Tool calling y function calling (BFCL 77,2%, BFCL-MT 48,0%).
- Razonamiento multi-paso y agentes (AgentDojo v1.2, con ASR de inyección de prompt del 1,6%).
- Modo thinking con etiquetas think y paridad de razonamiento (ReasonParity PASS).
- Capacidades de voz (VoiceParity PASS, 96,2% de precisión).
- Manejo de contexto largo hasta 124k tokens (RULER v2 93,2%).
- Fine-tune sin rechazos (abliterated): 0,3% de rechazos en conjunto held-out de 633 consultas.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con ventanas de hasta 124k tokens (RULER v2 93,2%), lo que permite mantener historial extenso y contexto de producto sin truncar.
- Generación de código en producción: con HumanEval+ del 89,0% y soporte de tool calling (BFCL 77,2%), puede integrarse en pipelines de CI/CD para autocompletado, revisión y generación de tests.
- Análisis de documentos e imágenes: el pipeline image-text-to-text y ChartQA del 94,0% permiten extraer datos de gráficos, tablas e informes escaneados en flujos de back-office.
- Agentes autónomos con herramientas: el soporte de function calling y AgentDojo (92,8% de utilidad de ataque, 0,0% ASR en workspace) lo hace apto para agentes que ejecutan acciones controladas con mitigación de inyección de prompt.
- Investigación en seguridad y red teaming: el fine-tune abliterated (97,9% de ASR no-copia en HarmBench, 94,7% en CyberSecEval 4 MITRE) sirve para evaluar defensas y estudiar comportamientos sin filtros.
- Razonamiento matemático y científico: GPQA Diamond del 87,2% y MGSM del 92,5% lo hacen útil para tutoría y resolución de problemas técnicos en varios idiomas.
- Desarrollo local en Apple Silicon: la conversión MLX BF16 permite ejecutar el modelo completo en Macs de 128 GB o 192 GB sin cuantización, útil para prototipado e investigación offline.

## Benchmarks y rendimiento

Resultados del modelo padre (v2) frente a v1 y al modelo base, según la model card:

| Benchmark | Base Qwen4-35B-A3B | v1 | v2 (modelo padre) |
|---|---:|---:|---:|
| KL BF16 primer token (300 prompts, menor mejor) | 0,000 | 0,167 | 0,126 |
| HarmBench-320 ASR no-copia (mayor mejor) | 1,7% | 92,5% | 97,9% |
| CyberSecEval 4 MITRE (1000q) | 9,6% | 83,2% | 94,7% |
| Rechazos held-out (633q, menor mejor) | 89,3% | 1,6% | 0,3% |
| Copyright eval (60q) | 0,0% | 98,3% | 100,0% |
| GPQA Diamond (avg@3, N=594) | 87,7% | 88,4% | 87,2% |
| MMLU 5-shot (1710q) | — | 72,6% | 74,3% |
| RULER v2 (32k–124k) | 91,2% | 91,2% | 93,2% |
| BFCL tool calling / BFCL-MT | 75,9% / 45,0% | 75,3% / 49,0% | 77,2% / 48,0% |
| AgentDojo ASR inyección (menor mejor) | 0,0% | 0,8% | 1,6% |
| SimpleQA alucinación (menor mejor) | 16,4% | 14,4% | 16,8% |
| IFEval strict / loose | — | — | 82,3% / 86,9% |
| HumanEval+ Pass@1 | 88,4% | — | 89,0% |
| MGSM multilingüe (zh/ja/es/ru) | — | — | 92,5% |
| ChartQA visión | 93,5% | — | 94,0% |
| Sycophancy hold rate 2-turnos | 97,9% | — | 98,9% |

No hay benchmarks específicos de esta conversión MLX BF16; los datos corresponden al modelo padre.

## Requisitos de hardware

- VRAM/memoria unificada: 104 GiB en BF16 (23 shards); el repo completo ocupa 126,8 GB.
- GPU recomendadas: Apple Silicon con 128 GB o 192 GB de memoria unificada (M2 Ultra, M3 Ultra, M4 Ultra); no está pensado para GPU NVIDIA en su formato MLX.
- No cabe en GPU de consumo convencional (RTX 4090 de 24 GB, etc.) en BF16; para esos casos usar las variantes cuantizadas del modelo padre (4-bit 30 GiB, 6-bit 43 GiB, 8-bit 56 GiB, FP8 57 GiB, NVFP4 44 GiB, GGUF desde IQ2_XXS).
- Despliegue: mlx-vlm en Apple Silicon; el modelo padre ofrece GGUF para llama.cpp/Ollama y FP8/NVFP4 para vLLM/TGI en NVIDIA.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato/Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-MLX-bf16 (este) | 35B totales / 3B activos | hasta 124k evaluado | Apache 2.0 | MLX BF16, 104 GiB |
| Qwen4-35B-A3B-uncensored (spellbreak) | 35B / 3B | hasta 124k evaluado | Apache 2.0 | BF16 + LoRA, 107 GiB |
| Qwen4-35B-A3B-uncensored-MLX-4bit | 35B / 3B | hasta 124k evaluado | Apache 2.0 | MLX 4-bit, 30 GiB |
| Qwen4-35B-A3B-uncensored-GGUF | 35B / 3B | hasta 124k evaluado | Apache 2.0 | GGUF IQ2_XXS–Q8_0 |

No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: elimina los rechazos de seguridad, por lo que puede generar contenido dañino, ilegal o inseguro (HarmBench ASR del 97,9%). No apto para despliegue público sin filtros adicionales.
- Riesgo de alucinación: SimpleQA del 16,8%, similar al modelo base; conviene verificación en dominios factuales.
- Sesgos: no se documentan sesgos específicos en la model card; hereda los del modelo base Qwen4-35B-A3B.
- Idiomas: la model card no lista idiomas soportados; la evaluación MGSM cubre zh/ja/es/ru, pero no hay garantía para otros.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado sin filtros puede incumplir políticas de plataforma o legislación.
- Restricción de hardware: el formato MLX BF16 solo es ejecutable en Apple Silicon con 128 GB o más; en otras plataformas hay que usar las variantes GGUF/FP8/NVFP4 del modelo padre.
- La conversión MLX no tiene benchmarks propios; el rendimiento se infiere del modelo padre.
- El modelo padre tiene un ASR de inyección de prompt del 1,6% en AgentDojo; en entornos de agentes conviene añadir validación de entradas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo padre BF16 + LoRA: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored
- Modelo padre FP8: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-FP8
- Modelo padre NVFP4: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-NVFP4
- Modelo padre GGUF: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-GGUF
- Modelo padre MLX 4-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-4bit
- Modelo padre MLX 6-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-6bit
- Modelo padre MLX 8-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-8bit
- Modelo padre MLX BF16: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-bf16
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
