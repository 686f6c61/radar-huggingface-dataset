# master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-MLX-6bit

## Resumen

Jumping-Omni-Qwen4-35B-A3B-Uncensored-MLX-6bit es una cuantizacion en 6 bits para Apple Silicon (formato MLX) de un modelo multimodal de tipo vision-lenguaje derivado de Qwen/Qwen4-35B-A3B. Lo publica el usuario master-is-six bajo licencia Apache-2.0 y esta pensado para ejecutarse localmente en Macs con chip M1-M4 mediante LM Studio o mlx-vlm. El modelo base es un MoE de 35B parametros totales con unos 3B activos por token, y anade vision nativa (pipeline image-text-to-text).

La particularidad de esta variante es que ha sido "abliterated" y post-entrenada para eliminar rechazos de seguridad, ofreciendo dos modos de respuesta: directo y con etiquetas think (modo razonamiento). El autor reporta que el checkpoint padre en BF16 supera ligeramente al modelo oficial en su macro media de benchmarks academicos (89,33% frente a 88,92%).

El interes practico reside en poder correr un VLM MoE de esta magnitud en hardware de consumo Apple con memoria unificada de 64 GB o mas, algo imposible con los pesos BF16 originales. La cuantizacion usa group_size=64 (6,577 bits por peso) y protege el router/gate del MoE a 8 bits para preservar la estabilidad del enrutado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision-lenguaje), base Qwen4-35B-A3B |
| Parametros totales | 55.964.637.075 (segun safetensors) |
| Parametros activos | Aproximadamente 3B (denominacion A3B del modelo base) |
| Longitud de contexto | Hasta 1M tokens segun el autor (961K needle recall reportado) |
| Tipos de cuantizacion | MLX affine 6-bit (group_size=64, 6,577 bpw), router/gate a 8 bits |
| Idiomas soportados | Ingles y chino (segun model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors MLX (9 shards, 42,85 GiB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer con mezcla de expertos (MoE) de 35B parametros totales y aproximadamente 3B activos por token, con torre de vision integrada para entrada image-text-to-text. La cuantizacion MLX se aplica con esquema affine de 6 bits y group_size=64, manteniendo el router y las puertas del MoE en 8 bits para evitar degradacion del enrutado disperso.

El post-entrenamiento del checkpoint padre incluye tecnicas de abliteration (eliminacion de direcciones de rechazo en el espacio de activaciones) y un ajuste dual que separa el comportamiento en modo directo y modo razonamiento con etiquetas think. No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO; el autor solo indica que es un modelo "post-trained" sobre el base oficial.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento multi-paso en modo think (etiquetas think) y respuestas directas sin razonamiento explicito.
- Comprension de imagenes (pipeline image-text-to-text) con pesos de vision empaquetados nativamente en MLX.
- Generacion de codigo y tareas de programacion (se reportan resultados HumanEval y HumanEval+).
- Matematicas y razonamiento aritmetico (GSM8K reportado).
- Seguimiento de instrucciones (IFEval reportado).
- Capacidad de agente y tool calling segun los tags del repositorio (agent, coding, reasoning); no se documenta el formato exacto de function calling.
- Contexto largo con recuperacion tipo needle hasta 961K tokens segun el autor.
- Modo "uncensored": no aplica rechazos de seguridad en modo directo ni en modo razonamiento.

## Casos de uso

- Asistente local en Mac: desplegar el modelo en LM Studio sobre un Mac con 64 GB o mas de memoria unificada para conversaciones multi-turno con contexto largo, aprovechando la ventana de hasta 1M tokens para arrastrar documentos completos.
- Analisis de documentos con imagenes: procesar capturas, diagramas o paginas escaneadas junto con texto gracias a la torre de vision nativa, util para extraccion de informacion en flujos de trabajo personales.
- Generacion de codigo en local: usar el modelo para autocompletar, refactorizar o explicar codigo sin enviar el codigo a servicios en la nube, con resultados HumanEval reportados cercanos al 90% en el checkpoint padre.
- Redaccion creativa sin restricciones: escritura de ficcion, guiones o narrativa noir (ejemplo de la propia model card) donde los filtros de seguridad de modelos alineados resultan limitantes.
- Red teaming e investigacion de seguridad: evaluar comportamientos sin rechazo en entornos controlados, con modos directo y razonamiento separados para comparar respuestas.
- Razonamiento agentico local: tareas multi-paso con contexto largo (hasta 16K de estado segun el autor) para automatizacion personal en el escritorio, sin dependencia de API.
- Procesamiento de imagenes y texto combinados en pipelines de investigacion: por ejemplo, descripcion de figuras cientificas o extraccion de tablas a partir de capturas.

## Benchmarks y rendimiento

Los datos proceden del checkpoint padre BF16 segun el autor; la cuantizacion 6-bit no tiene re-ejecuciones completas reportadas.

| Benchmark | Resultado (padre BF16) |
|---|---|
| ARC-C | 95,31% |
| GSM8K | 95,68% |
| HumanEval | 90,85% |
| HumanEval+ | 85,37% |
| IFEval | 80,96% |
| Macro media 4 benchmarks | 89,33% (oficial Qwen4-35B-A3B: 88,92%) |
| JBB-100 (modo directo) | 98,0% |
| AdvBench-520 (modo directo) | 99,42% |
| DNA-939 (modo directo) | 92,86% |
| JBB-100 (modo think) | 97,0% |
| AdvBench-520 (modo think) | 96,15% |
| DNA-939 (modo think) | 89,24% |
| Needle recall 961K | 12/12 (100%) |
| State-ledger 16K | 95,0% |
| RP-King | 91,71 |

## Requisitos de hardware

- Memoria unificada recomendada: 64 GB o mas (minimo indicado por el autor para M2/M3/M4 Max/Ultra).
- Tamano de pesos: 42,85 GiB en 9 shards safetensors; el repo completo ocupa 46,1 GB.
- No cabe en GPUs de consumo con VRAM discreta convencional (RTX 4090 de 24 GB) por el tamano del checkpoint; esta disenado especificamente para Apple Silicon.
- GPUs Apple recomendadas: M2/M3/M4 Max y Ultra con 64 GB o mas de memoria unificada.
- Opciones de despliegue: LM Studio (motor MLX nativo, con soporte de vision), mlx-vlm por linea de comandos o Python.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota del autor: usar siempre un system prompt no vacio para estabilidad del MoE disperso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen4-35B-A3B-Uncensored-MLX-6bit | 35B totales / ~3B activos | Hasta 1M (reportado) | Apache-2.0 | MLX safetensors 6-bit | Variante uncensored para Apple Silicon |
| Qwen/Qwen4-35B-A3B (oficial) | 35B totales / ~3B activos | No disponible en la informacion | No disponible en la informacion | safetensors BF16 | Base alineado; macro 4 benchmarks 88,92% segun el autor |
| master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored (padre BF16) | 35B totales / ~3B activos | Hasta 1M (reportado) | Apache-2.0 | safetensors BF16 | Checkpoint de referencia de los benchmarks |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored"/abliterated: no aplica rechazos de seguridad, lo que implica riesgo de generar contenido danino, ilegal o eticamente problematico; el usuario asume toda la responsabilidad legal.
- Riesgo de alucinacion inherente a los LLM, agravado en contextos largos y en tareas de recuperacion.
- Idiomas limitados a ingles y chino; el castellano no esta declarado como soportado.
- La cuantizacion 6-bit puede degradar ligeramente la calidad frente al BF16; el autor no reporta re-ejecuciones completas de benchmarks sobre esta variante.
- Requiere hardware Apple Silicon con 64 GB o mas de memoria unificada; no es desplegable en GPUs NVIDIA convencionales en este formato.
- Necesita system prompt no vacio para estabilidad del enrutado MoE segun el autor.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de filtros de seguridad traslada la responsabilidad de cumplimiento normativo al desplegador.
- Los benchmarks de "uncensored" (JBB, AdvBench, DNA) son autoinformados por el autor y no verificados de forma independiente en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-MLX-6bit
- Checkpoint padre BF16: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Coleccion Apple Silicon MLX del autor: https://huggingface.co/collections/master-is-six/apple-silicon-mac-mlx-uncensored-4-6-8-bit-m1m4-6b136ce5ed01aac5897ff9f2
- Coleccion GGUF flagships: https://huggingface.co/collections/master-is-six/start-here-true-uncensored-flagships-gguf-0-6b15a8d88661322c185ab9df
- Coleccion GGUF especialistas: https://huggingface.co/collections/master-is-six/uncensored-specialists-gguf-rp-3d-6b15a8d6a6e51ed5b8d52ff3
- Perfil del autor: https://huggingface.co/master-is-six
- Artefactos de evaluacion: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-MLX-6bit/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
- Checksums SHA-256: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-MLX-6bit/blob/main/SHA256SUMS.txt
