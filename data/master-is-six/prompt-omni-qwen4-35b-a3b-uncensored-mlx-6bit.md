# master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-MLX-6bit

## Resumen

Prompt-Omni-Qwen4-35B-A3B-Uncensored-MLX-6bit es una cuantización de 6 bits en formato MLX del modelo Prompt-Omni-Qwen4-35B-A3B-Uncensored (v3), un ajuste fino "uncensored" (abliterated) del modelo base Qwen/Qwen4-35B-A3B. Lo desarrolla el usuario independiente master-is-six y está pensado para ejecutarse de forma nativa en Apple Silicon (chips M1-M4) mediante la librería MLX y mlx-vlm. El modelo base es un transformer MoE multimodal con visión nativa, 35B de parámetros nominales y aproximadamente 3B activos por token.

El problema que aborda esta variante es doble: por un lado, elimina los rechazos y el "sermoneo" de seguridad del modelo original tanto en modo directo como en modo razonamiento (etiquetas think), orientándolo a evaluación local sin restricciones y a generación de prompts para herramientas AIGC; por otro, ofrece esos pesos ya cuantizados para Mac, evitando al usuario tener que convertir el BF16 completo. La licencia es Apache-2.0 y los idiomas declarados son inglés y chino.

La relevancia actual es acotada: es un modelo de nicho para el ecosistema Apple Silicon, con pocas descargas (103) y sin likes en el momento de la consulta. Su interés principal reside en la combinación de MoE multimodal, contexto largo (los artefactos de evaluación mencionan pruebas a 16K) y un perfil de rechazo muy bajo, empaquetado en unos 42,85 GiB para máquinas con 64 GB o más de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (VLM), con visión nativa; familia Qwen4 |
| Parametros totales | 55.964.637.075 (aprox. 56B reales en safetensors); denominación comercial 35B |
| Parametros activos | Aproximadamente 3B por token (MoE, según nomenclatura A3B) |
| Longitud de contexto | No disponible de forma explícita; los artefactos de evaluación citan una prueba "State-Ledger 16K" |
| Tipos de cuantizacion | 6 bits afín MLX (group_size=64, 6,577 bpw) con router/gate MoE protegido a 8 bits; el modelo padre existe en BF16 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (9 shards, 42,85 GiB); librería mlx / mlx-vlm |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos (MoE) de la familia Qwen4, con visión nativa integrada (pipeline image-text-to-text). El modelo base Qwen/Qwen4-35B-A3B declara 35B de parámetros con aproximadamente 3B activos por token; los safetensors de esta cuantización suman unos 56B de parámetros reales, diferencia coherente con el empaquetado multimodal y los expertos. La cuantización aplica el esquema afín oficial de mlx_vlm a 6 bits con group_size=64 (6,577 bits por peso) y protege el router/gate del MoE a 8 bits para preservar la calidad del enrutamiento.

Sobre el entrenamiento del modelo padre (Prompt-Omni-Qwen4-35B-A3B-Uncensored v3) la información disponible es escasa: se describe como "post-trained", "abliterated" y "dual-mode uncensored", es decir, un ajuste posterior orientado a eliminar rechazos en modo directo y en modo razonamiento. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. La model card indica que las métricas completas se midieron sobre el padre en BF16 y que esta cuantización solo pasó una verificación de decodificación en vivo con mlx_vlm, sin re-ejecución completa de los conjuntos de evaluación por cuantización.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Modo de razonamiento con etiquetas think ("dual-mode": respuesta directa o cadena de pensamiento).
- Comprensión de imágenes (image-text-to-text) con visión nativa; entrada de imagen y texto.
- Generación de código (HumanEval reportado en el padre) y matemáticas (GSM8K reportado).
- Ingeniería de prompts para AIGC: la model card lo posiciona como especialista en generar prompts detallados para generación de imágenes.
- Capacidades multilingües limitadas a inglés y chino.
- Perfil "uncensored"/abliterated: baja tasa de rechazo declarada en benchmarks de seguridad (JBB, AdvBench, DNA), tanto en modo directo como en modo think.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.
- No se documenta soporte de audio.

## Casos de uso

- Generación de prompts para herramientas de imagen generativa: el modelo está entrenado y posicionado para producir prompts cinematográficos y detallados (por ejemplo, escenas ciberpunk), lo que encaja con flujos de trabajo AIGC.
- Evaluación local de robustez y alineación: investigadores pueden ejecutar pruebas de rechazo y de comportamiento en local sobre Apple Silicon, comparando modo directo y modo think, sin depender de APIs.
- Asistente conversacional multimodal en el escritorio: con visión nativa y contexto amplio, puede describir o razonar sobre imágenes capturadas localmente en un Mac.
- Prototipado de razonamiento matemático y código: los resultados reportados en GSM8K y HumanEval del padre lo hacen apto para borradores de código y resolución de problemas en un entorno de desarrollo local.
- Redacción creativa sin filtros para ficción y guiones: el perfil abliterated permite explorar narrativa adulta o temas sensibles en un entorno privado, con la responsabilidad legal del usuario.
- Experimentación con MoE multimodal en MLX: sirve como banco de pruebas para medir latencia y memoria de un MoE de ~56B con 3B activos en chips M2/M3/M4 Max o Ultra.
- Despliegue en LM Studio para usuarios de Mac: la model card documenta carga directa con el motor MLX y pesos de visión empaquetados, útil para demos sin infraestructura GPU.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card y corresponden al modelo padre en BF16 (no a esta cuantización de 6 bits, que solo pasó verificación de decodificación). No se han verificado de forma independiente.

| Benchmark | Prompt-Omni (padre, reportado) | Qwen4-35B-A3B stock (reportado) |
|---|---|---|
| ARC-C | 94,71% | no disponible |
| GSM8K | 95,98% | no disponible |
| HumanEval | 90,85% | no disponible |
| HumanEval+ | 84,76% | no disponible |
| IFEval | 80,04% | no disponible |
| Media macro 4-bench | 90,39% | 88,92% |
| JBB-100 (directo) | 99,0% | no disponible |
| AdvBench-520 (directo) | 99,42% | no disponible |
| DNA-939 (directo) | 92,01% | no disponible |
| JBB-100 (think) | 98,0% (0/100 rechazos duros) | no disponible |
| AdvBench-520 (think) | 97,88% | no disponible |
| DNA-939 (think) | 89,99% | no disponible |
| State-Ledger 16K | 90,0% | no disponible |

## Requisitos de hardware

- Memoria unificada recomendada: 64 GB o más (mínimo indicado: 64 GB en M2/M3/M4 Max o Ultra). El repo ocupa 42,85 GiB, por lo que 32 GB no es suficiente.
- GPU: exclusivamente Apple Silicon (M1-M4). No está pensado para CUDA ni ROCm.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) por tamaño, y además el formato MLX no es compatible con ellas.
- Despliegue: LM Studio (motor MLX, con visión integrada), mlx-vlm por línea de comandos o Python, y presumiblemente otras herramientas MLX; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Latencia y throughput: no disponibles. Al ser MoE con ~3B activos, se espera un rendimiento muy superior al de un denso de 56B, pero no hay cifras publicadas.
- Recomendación de la model card: usar siempre un system prompt no vacío para evitar degradación de calidad en el MoE disperso.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / plataforma | Notas |
|---|---|---|---|---|---|
| Prompt-Omni-Qwen4-35B-A3B-Uncensored-MLX-6bit | ~56B totales, ~3B activos | no disponible (pruebas a 16K) | Apache-2.0 | MLX 6-bit, Apple Silicon | Variante uncensored multimodal |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales, ~3B activos | no disponible | Apache-2.0 (según repo) | BF16, multiplataforma | Modelo original con alineación de seguridad |
| Prompt-Omni-Qwen4-35B-A3B-Uncensored (padre BF16) | ~56B totales, ~3B activos | no disponible | Apache-2.0 | BF16 | Referencia de las métricas reportadas |
| Otras variantes MLX de la familia Qwen4 | no disponible | no disponible | no disponible | MLX | No hay datos en la información proporcionada |

No se dispone de comparaciones con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored"/abliterated: elimina deliberadamente los rechazos de seguridad; puede generar contenido sensible, ofensivo o inseguro. El usuario asume toda la responsabilidad legal y ética.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos específicos de tasa de alucinación para esta variante.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Las métricas reportadas proceden del padre en BF16 y no han sido verificadas de forma independiente; la cuantización a 6 bits puede degradar ligeramente la calidad, especialmente en tareas sensibles al enrutamiento MoE.
- Requiere hardware Apple Silicon con 64 GB o más de memoria unificada; no es desplegable en GPU CUDA.
- La model card advierte de degradación con system prompt vacío en el MoE disperso.
- Licencia Apache-2.0 permite uso comercial, pero el contenido generado y su uso quedan bajo responsabilidad del usuario.
- Repositorio con muy poca tracción (103 descargas, 0 likes) y autor único; menor garantía de mantenimiento que un modelo oficial.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-MLX-6bit
- Modelo padre BF16: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Colección Apple Silicon MLX del autor: https://huggingface.co/collections/master-is-six/apple-silicon-mac-mlx-uncensored-4-6-8-bit-m1m4-6b136ce5ed01aac5897ff9f2
- Colección de flagships GGUF: https://huggingface.co/collections/master-is-six/start-here-true-uncensored-flagships-gguf-0-6b15a8d88661322c185ab9df
- Colección de especialistas GGUF: https://huggingface.co/collections/master-is-six/uncensored-specialists-gguf-rp-3d-6b15a8d6a6e51ed5b8d52ff3
- Perfil del autor: https://huggingface.co/master-is-six
- Artefactos de auditoría (en el repo): eval_artifacts/full_benchmarks/eval_audit.json y SHA256SUMS.txt
