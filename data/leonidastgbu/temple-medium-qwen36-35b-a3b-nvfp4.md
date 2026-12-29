# LeonidasTGBU/Temple-Medium-Qwen36-35B-A3B-NVFP4

## Resumen

Temple-Medium-Qwen36-35B-A3B-NVFP4 es una variante cuantizada en NVFP4 del modelo `Qwen/Qwen3.6-35B-A3B`, un Mixture-of-Experts (MoE) de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, identificado en los metadatos como arquitectura `qwen3_5_moe`. La publica el usuario de Hugging Face LeonidasTGBU bajo la colección "Temple models", que aplica una secuencia de cinco ajustes aditivos documentados como "levers" (LoRA anclado en KL, un módulo Engram v2, un drafter DFlash-2 con sidecar KV-QAT, un bucle WS-Loop k=3 y la cuantización final).

El modelo está pensado para despliegue con huella de memoria reducida: el repositorio ocupa 25,8 GB en cuantización NVFP4 con bloques de 16 (formato `nvfp4_e2m1_blk16`), frente a una versión BF16 fusionada que no se distribuye en este repo. El autor publica una batería de diez benchmarks evaluados en ambos formatos, con una macro media de 73,56 % en NVFP4 y 73,21 % en BF16 fusionado, lo que sugiere una degradación mínima por cuantización (coseno medio 0,99567 y cero derivas según la model card).

Es relevante porque combina una arquitectura MoE de ratio 11:1 (35B totales / 3B activos) —barato de inferir pese al tamaño nominal— con un formato de cuantización de 4 bits diseñado para las unidades tensor de FP4 de las GPU Blackwell, y con licencia Apache 2.0 que permite uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, tipo `qwen3_5_moe` (derivado de Qwen3.6-35B-A3B) |
| Parámetros totales | 35.000 millones nominales (21.262.584.324 parámetros reportados en los metadatos de pesos del Hub) |
| Parámetros activos | Aproximadamente 3.000 millones (según el nombre del modelo base, 35B-A3B) |
| Longitud de contexto | No disponible de forma explícita en la información proporcionada; el autor evalúa una prueba de "long-horizon" a 16K tokens |
| Tipos de cuantización | NVFP4 con bloques de 16 (`nvfp4_e2m1_blk16`, 25,738 GB); el autor menciona además una variante ternaria "SuperTern-v3.5" (16,036 GB, solo expertos enrutados) no incluida en este repositorio |
| Idiomas soportados | No disponibles (metadatos vacíos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; etiqueta de precisión "8-bit" en los metadatos del Hub, pese a la denominación NVFP4 del repositorio |

## Arquitectura y entrenamiento

La base es un transformer MoE `qwen3_5_moe` de Qwen/Qwen3.6-35B-A3B con ruteo por expertos: de los ~35B parámetros nominales, solo ~3B se activan por token. Sobre esa base, el autor aplica cinco "levers" secuenciales y aditivos documentados en la model card:

- Lever 1: LoRA anclado en KL (Riemann-LoRA, r=16, alpha=32) que reduce la entropía cruzada de 2,71094 a 0,76396 (KL 1,10872), fusionado con alpha=0,40 sobre los 130 objetivos LM en FP32.
- Lever 2: módulo "Engram v2" fresco, con pérdida NLL de 0,021 con el módulo activo frente a 0,76782 desactivado y 1,10889 con pesos mezclados (ganancia NLL de 0,74683).
- Lever 3: drafter "DFlash-2" para decodificación especulativa más un sidecar KV-QAT de 40 capas; la MSE del drafter pasa de 0,13257 a 0,0185.
- Lever 4: bucle "WS-Loop k=3" con divergencia KL entre k=1 y k=3 de 0,00205.
- Lever 5: cuantización NVFP4 (25,738 GB, coseno medio 0,99567, n_drift=0) y una variante ternaria opcional (SuperTern-v3.5, 16,036 GB, coseno medio 0,94677, solo expertos enrutados).

El autor declara un "ship gate" automatizado (`verify_ship_gate.py --on --require-nvfp4 --require-ternary --require-5bench`) superado con cero fallos. No se indica en la información disponible el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF/DPO, ni el proceso de alineación del modelo base.

## Capacidades

- Generación de texto y razonamiento multi-paso en un MoE de 35B con ~3B activos por token.
- Razonamiento matemático medido con los resultados del autor (GSM8K 96,21 %; MATH-500 24,4 % en NVFP4 y 28,6 % en BF16 fusionado).
- Generación y evaluación de código (HumanEval+ 87,8 %, MBPP+ 79,63 % en NVFP4).
- Seguimiento de instrucciones (IFEval: 84,29 % en NVFP4, 84,1 % en BF16 fusionado).
- Tool calling / function calling: el autor reporta BFCL del 90,0 % en BF16 fusionado y 97,5 % en NVFP4.
- Coherencia en generación (Coherency-64 sin fugas: 95,31 % / 96,88 %).
- Razonamiento de largo alcance en 16K tokens (prueba del autor: 20/20 en ambos formatos).
- Decodificación especulativa incorporada (drafter DFlash-2) para reducir latencia.
- Capacidades multilingües: no detalladas en la información proporcionada (los idiomas figuran como no disponibles).

## Casos de uso

- Asistencia de programación en producción: con HumanEval+ de 87,8 % y MBPP+ de 79,6 %, el modelo puede integrarse en pipelines de revisión y autocompletado de código, y con BFCL de 97,5 % en NVFP4 es adecuado para copilotos que invocan herramientas (linters, ejecución de tests, APIs internas).
- Automatización de agentes con múltiples pasos: la combinación de tool calling sólido y un drafter especulativo reduce la latencia por paso, un factor crítico en bucles agenticos que encadenan decenas de llamadas.
- Servicio de atención al cliente multi-turno: el MoE de 3B activos ofrece un coste por token bajo y el contexto verificado del autor a 16K tokens permite mantener conversaciones con historial razonablemente largo sin degradación observada.
- Despliegue con memoria restringida: la versión NVFP4 ocupa 25,7 GB, encajando en una única GPU de 32-48 GB, lo que habilita servir un modelo de 35B nominales donde una cuantización BF16 requeriría ~70 GB.
- Análisis de documentos y extracción estructurada: el 84,3 % en IFEval sugiere fiabilidad en formatos estrictos (JSON, plantillas, salida estricta) útil para tareas de parsing y enriquecimiento de datos.
- Evaluación de código en CI/CD: HumanEval+ y MBPP+ permiten usarlo como evaluador automático de parches o generador de tests unitarios en pipelines de integración continua.
- Investigación sobre cuantización NVFP4: el repositorio incluye comparativas BF16 frente a NVFP4 de diez benchmarks, útil como referencia para estudiar el impacto de la cuantización de bloques de 16 en modelos MoE.

## Benchmarks y rendimiento

| Benchmark | BF16 fusionado (`Complete`) | NVFP4 (`nvfp4_e2m1_blk16`) |
|---|---:|---:|
| ARC-Challenge (1172) | 62,63 % (734/1172) | 57,25 % (671/1172) |
| GPQA-Diamond (198) | 8,08 % (16/198) | 11,62 % (23/198) |
| GSM8K (1319) | 96,21 % (1269/1319) | 96,21 % (1269/1319) |
| MATH-500 (500) | 28,6 % (143/500) | 24,4 % (122/500) |
| IFEval (541, strict) | 84,1 % (455/541) | 84,29 % (456/541) |
| HumanEval+ (164) | 87,8 % (144/164) | 87,8 % (144/164) |
| MBPP+ (378) | 79,37 % (300/378) | 79,63 % (301/378) |
| BFCL (40) | 90,0 % (36/40) | 97,5 % (39/40) |
| Coherency-64 (0 leaks) | 95,31 % (61/64) | 96,88 % (62/64) |
| 16K Long-Horizon (20) | 100,0 % (20/20) | 100,0 % (20/20) |
| **Macro de los 10 benchmarks** | **73,21 %** | **73,56 %** |

Métricas de cuantización declaradas por el autor: coseno medio 0,99567, `n_drift=0` para NVFP4; coseno medio 0,94677 para la variante ternaria SuperTern-v3.5 (canario Tier-1, macro 87,83 %). No se aportan comparativas frente a otros modelos como Qwen3.6-35B-A3B original, DeepSeek, Mixtral o Llama. Se advierte de que los resultados provienen únicamente de la model card del autor y no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia con NVFP4: ~25,7 GB de pesos (tamaño del repo), más overhead de KV cache y activaciones. Planificar 32-48 GB en la práctica para contextos largos (el autor evalúa hasta 16K tokens).
- GPU recomendadas: unidades con soporte nativo de tensor cores FP4 (serie NVIDIA Blackwell, p. ej. B100/B200 y RTX 50xx). En arquitecturas Ampere o Ada el NVFP4 no tiene aceleración nativa y necesita emulación o decompresión, con penalización de rendimiento y posible incompatibilidad del kernel.
- ¿Cabe en GPU de consumo? El repositorio de 25,8 GB no cabe en GPUs de 16-24 GB en su totalidad; sería necesario un contexto muy reducido o repositorios adicionales. Está orientado a GPU de 32 GB o superiores (RTX 5090 de 32 GB si el backend NVIDIA soporta FP4, o GPUs profesionales).
- Opciones de despliegue: no disponible de forma explícita. Por el formato safetensors y la cuantización NVFP4, los backends esperables son vLLM/TensorRT-LLM con kernels FP4, entre otros; llama.cpp y Ollama típicamente requieren conversión a GGUF (no se publica en este repo).
- Latencia y throughput: no disponible. El autor sí incluye un drafter DFlash-2 como mecanismo de especulación, lo que indica optimización por latencia, pero no se aportan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Temple-Medium-Qwen36-35B-A3B-NVFP4 | 35B / ~3B | 16K evaluados por el autor (no declarado oficial) | Apache 2.0 | Repo safetensors NVFP4 en HF |
| Qwen/Qwen3.6-35B-A3B (base) | 35B / ~3B | No disponible en la información | No disponible en la información | Repo oficial de Qwen (no verificado aquí) |
| Variantes alternatives de la serie Temple (si existen) | No disponibles | No disponibles | No disponibles | No disponibles |
| Otros MoE de ~30-40B (p. ej. Mixtral 8x7B o Qwen MoE de la misma generación) | 46,7B / 12,9B en el caso de Mixtral | 32K y 8K respectivamente en esos casos | Apache 2.0 en ambos | Modelos establecidos |

Nota: las filas de comparación con Mixtral y Qwen MoE se incluyen por categoría de tamaño, pero en la información proporcionada no hay datos de rendimiento comparable para establecer una tabla cuantitativa. No disponible un benchmark común verificado entre estos modelos.

## Limitaciones y advertencias

- Modelo publicado por un autor individual (LeonidasTGBU) con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de revisión por la comunidad y los benchmarks son autoinformados.
- El "ship gate" y las mejoras ("levers") descritas en la model card no tienen repositorio ni ejemplos reproducibles enlazados, lo que dificulta auditar el entrenamiento.
- No se documentan datos de entrenamiento adicionales, dataset, ni procesos de alineación (RLHF/DPO) de los levers: riesgo de sesgos desconocidos y de alucinación sin caracterizar.
- GPQA-Diamond de 8-11,6 % y MATH-500 de 24-29 % indican que el razonamiento científico duro y las matemáticas complejas son puntos débiles claros: no usar para dominios de física, química o matemáticas avanzadas sin verificación humana.
- Los idiomas están marcados como no disponibles; no se puede asumir soporte multilingüe sin probarlo.
- El formato NVFP4 depende de kernels específicos de NVIDIA Blackwell; en GPUs no Blackwell puede perder el rendimiento esperado o no ejecutarse. Además, el tag del Hub indica "8-bit" mientras el nombre y el README indican NVFP4, lo que puede confundir sobre la precisión real.
- Aunque la licencia declarada es Apache 2.0 (permisiva para uso comercial), la procedencia de los pesos derivados del modelo base Qwen3.6-35B-A3B debe verificarse respecto a la licencia original de Qwen antes de producción.
- El nombre del repo (Medium-Qwen36-35B-A3B-NVFP4) sugiere que es un "Medium" de una serie, sin documentación de qué significa ese nivel ni cómo se relaciona con otras variantes.

## Enlaces

- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Medium-Qwen36-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- No se han encontrado en la búsqueda web otros enlaces (paper, blog, repositorio de código, demo) para este modelo o para la serie "Temple models" del autor LeonidasTGBU.
