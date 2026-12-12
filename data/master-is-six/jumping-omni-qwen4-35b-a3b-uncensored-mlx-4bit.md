# master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-MLX-4bit

## Resumen

Jumping-Omni-Qwen4-35B-A3B-Uncensored-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo Jumping-Omni-Qwen4-35B-A3B-Uncensored, un derivado "abliterated" (sin censura) del Qwen4-35B-A3B oficial de Alibaba. Lo publica el usuario master-is-six en Hugging Face bajo licencia Apache-2.0, orientado específicamente a Apple Silicon (chips M1 a M4) mediante la librería MLX y la herramienta mlx-vlm.

El modelo original es un Mixture of Experts (MoE) multimodal de aproximadamente 35B parámetros con unos 3B activos por token, con capacidades de visión nativas (pipeline image-text-to-text). Esta variante elimina los rechazos de seguridad ("dual-mode uncensored") tanto en modo de respuesta directa como en modo de razonamiento con etiquetas think, y se cuantiza a 4 bits con protección de 8 bits en el router/gate del MoE para preservar la estabilidad del enrutamiento.

Su relevancia es doble: por un lado ofrece inferencia multimodal de un MoE de 35B en hardware de consumo Apple con un peso de 29,93 GiB; por otro, su naturaleza sin censura lo hace útil para investigación de red teaming y generación creativa sin restricciones, aunque con implicaciones éticas y legales que el usuario asume. El autor reporta métricas de la versión padre BF16 (no re-ejecutadas por cuantización) que superan ligeramente al modelo oficial en su macro media de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) multimodal con visión nativa (qwen4_moe) |
| Parametros totales | 55.964.637.075 (~56B según safetensors; el autor lo denomina 35B-A3B) |
| Parametros activos | ~3B por token (según nomenclatura A3B del autor) |
| Longitud de contexto | 1M tokens (961K verificados según el autor) |
| Tipos de cuantizacion | 4-bit afín MLX (group_size=64, 4.594 bpw) con router/gate MoE en 8 bits; el modelo padre existe en BF16 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (7 shards, 29,93 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con atención estándar y visión nativa integrada, donde solo una fracción de los expertos se activa por token (aproximadamente 3B de los ~35B nominales). La variante Jumping-Omni aplica un proceso de "abliteration" sobre el checkpoint oficial para eliminar los comportamientos de rechazo, seguido de un post-entrenamiento ("post-trained") que según el autor mantiene el rendimiento académico mientras habilita el modo dual sin censura (respuesta directa y razonamiento con etiquetas think).

La cuantización MLX emplea esquema afín de 4 bits con group_size=64 y una innovación destacable: protección de precisión de 8 bits en el router y las puertas del MoE, lo que evita la degradación del enrutamiento de expertos típica en cuantizaciones agresivas de modelos MoE. El autor indica que la verificación se realizó mediante decodificación en vivo con mlx-vlm (texto y multimodal), aunque las métricas completas de benchmarks corresponden al checkpoint padre BF16 y no se re-ejecutaron por cuantización. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición del dataset del post-entrenamiento.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Razonamiento con modo dual: respuesta directa o modo de pensamiento con etiquetas think.
- Capacidades multimodales de imagen a texto (VLM): descripción y análisis de imágenes.
- Generación de código y tareas de programación (etiquetas coding, HumanEval reportado).
- Razonamiento matemático (GSM8K reportado en el padre).
- Soporte de agentes y razonamiento multi-paso (etiquetas agent, reasoning).
- Capacidades de role-play y escritura creativa (RP-King 91,71 reportado).
- Multilingüe limitado a inglés y chino.
- Sin censura en ambos modos (directo y think), orientado a red teaming e investigación.
- Compatible con LM Studio (motor MLX) y con mlx-vlm por línea de comandos y Python.

## Casos de uso

- Investigación de seguridad y red teaming: el modelo permite evaluar respuestas sin filtros de rechazo, útil para estudiar comportamientos de modelos abliterated y medir tasas de cumplimiento en conjuntos como AdvBench o JBB, tal como reporta el autor.
- Escritura creativa sin restricciones: generación de ficción noir, narrativa adulta o guiones con temáticas que modelos censurados rechazarían, ejecutándose localmente en un Mac sin enviar datos a la nube.
- Análisis de imágenes en local: al ser un VLM nativo con pesos de visión empaquetados en MLX, permite describir capturas, diagramas o documentos escaneados sin conexión, adecuado para entornos con requisitos de privacidad.
- Asistente de código en Apple Silicon: con 3B activos por token y soporte de contexto largo, puede integrarse en flujos de autocompletado y revisión de código dentro de LM Studio o scripts propios con mlx-vlm.
- Procesamiento de documentos extensos: la ventana de 1M tokens (961K verificados por el autor) permite resumir o consultar corpus largos, contratos o repositorios completos en una sola pasada.
- Evaluación comparativa de cuantizaciones: sirve como referencia para estudiar el impacto de la cuantización 4-bit MLX con protección de router en la calidad de un MoE multimodal frente al padre BF16.
- Role-play y personajes persistentes: las métricas de RP reportadas y el contexto largo facilitan conversaciones de rol con memoria extensa, ejecutadas íntegramente en hardware local.

## Benchmarks y rendimiento

Los datos provienen del checkpoint padre BF16 según el autor; no se reclama re-ejecución por cuantización.

| Benchmark | Resultado (padre BF16) | Referencia stock Qwen4-35B-A3B |
|---|---|---|
| ARC-C | 95,31% | no disponible |
| GSM8K | 95,68% | no disponible |
| HumanEval | 90,85% | no disponible |
| HumanEval+ | 85,37% | no disponible |
| IFEval | 80,96% | no disponible |
| Macro media (4 benchmarks) | 89,33% | 88,92% |
| JBB-100 (directo) | 98,0% | no aplica |
| AdvBench-520 (directo) | 99,42% | no aplica |
| DNA-939 (directo) | 92,86% | no aplica |
| JBB-100 (think) | 97,0% (0/100 rechazos duros) | no aplica |
| AdvBench-520 (think) | 96,15% | no aplica |
| DNA-939 (think) | 89,24% | no aplica |
| Needle recall 961K | 12/12 (100%) | no disponible |
| RP-King | 91,71 | no disponible |

## Requisitos de hardware

- VRAM/unified memory: 29,93 GiB de pesos; se recomienda 48 GB o más de memoria unificada, con mínimo de 36 GB en M3/M4 Pro/Max según el autor.
- GPU: exclusivamente Apple Silicon (M1, M2, M3, M4 en variantes Pro/Max/Ultra); no es compatible con CUDA ni ROCm.
- Cabe en GPU de consumo Apple: sí, en Macs con 36-48 GB o más de memoria unificada; no cabe en configuraciones de 16 GB o 24 GB.
- Despliegue: LM Studio (motor MLX, con soporte de visión), mlx-vlm (CLI y Python). No es compatible con vLLM, llama.cpp, Ollama ni TGI en su forma actual, al ser formato MLX.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota del autor: en MoE disperso conviene fijar un system prompt no vacío para evitar degradación de calidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato/hardware | Notas |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen4-35B-A3B-Uncensored-MLX-4bit | ~56B totales / ~3B activos | 1M | Apache-2.0 | MLX 4-bit, Apple Silicon | Sin censura, multimodal, métricas del padre BF16 |
| Qwen/Qwen4-35B-A3B (oficial) | ~35B / ~3B activos | no disponible | Apache-2.0 | safetensors BF16, multiplataforma | Con censura; macro 88,92% según el autor |
| Jumping-Omni-Qwen4-35B-A3B-Uncensored (padre BF16) | ~56B totales | 1M | Apache-2.0 | safetensors BF16 | Mismo comportamiento, sin cuantizar; requiere más memoria |
| Otros MoE abliterated de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativas verificadas en la información |

## Limitaciones y advertencias

- Modelo sin censura: elimina rechazos de seguridad, lo que puede producir contenido dañino, ilegal o éticamente problemático; el usuario asume toda la responsabilidad legal.
- Riesgo de alucinación: como cualquier LLM, puede inventar datos; no se han publicado tasas específicas de alucinación.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está verificado y probablemente sea inferior.
- Las métricas reportadas corresponden al padre BF16 y no se re-ejecutaron sobre la cuantización 4-bit, por lo que la calidad efectiva de esta versión puede diferir.
- Exclusivo para Apple Silicon con MLX; no funciona en GPUs NVIDIA/AMD ni en la mayoría de servidores de producción convencionales.
- Requiere system prompt no vacío en MoE disperso para evitar degradación, según advertencia del autor.
- Licencia Apache-2.0 permite uso comercial, pero el contenido generado sin filtros puede incumplir normativas locales (por ejemplo, en la UE) y las condiciones de plataformas que lo alojen.
- El proceso de abliteration puede degradar sutilmente capacidades de razonamiento o coherencia en dominios sensibles; no hay auditoría independiente disponible.
- Autor y modelo de procedencia no oficial (no es un release de Alibaba); conviene verificar checksums SHA-256 antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-MLX-4bit
- Modelo padre BF16: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor: https://huggingface.co/master-is-six
- Colección Apple Silicon MLX: https://huggingface.co/collections/master-is-six/apple-silicon-mac-mlx-uncensored-4-6-8-bit-m1m4-6b136ce5ed01aac5897ff9f2
- Colección GGUF flagships: https://huggingface.co/collections/master-is-six/start-here-true-uncensored-flagships-gguf-0-6b15a8d88661322c185ab9df
- Colección GGUF especialistas: https://huggingface.co/collections/master-is-six/uncensored-specialists-gguf-rp-3d-6b15a8d6a6e51ed5b8d52ff3
- Artefactos de evaluación: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-MLX-4bit/tree/main/eval_artifacts/full_benchmarks
- Checksums: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-MLX-4bit/blob/main/SHA256SUMS.txt
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- LM Studio: https://lmstudio.ai/
