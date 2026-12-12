# master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-MLX-6bit

## Resumen

Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-MLX-6bit es una cuantizacion de 6 bits en formato MLX de la familia Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored, un ajuste fino del modelo google/gemma-4-26B-A4B-it orientado a programacion y flujos agénticos. Lo publica el usuario master-is-six y esta pensado para ejecutarse de forma nativa en Apple Silicon (M1 a M4) mediante LM Studio (backend MLX) o la libreria mlx-vlm. El modelo conserva la capacidad multimodal de vision del modelo base.

La arquitectura es un transformer de mezcla de expertos (MoE) con 25.805.936.206 parametros totales y aproximadamente 4B parametros activos, de ahi la denominacion A4B. Esta variante ha sido sometida a un proceso de abliteration (eliminacion de direcciones de rechazo en el espacio de activaciones) y post-entrenamiento para reducir la tasa de negativas, presentandose como dual-mode (modo directo y modo con etiquetas think).

Es relevante para desarrolladores que trabajan en entornos macOS y necesitan un modelo de codigo con capacidades agénticas y vision, sin depender de GPU dedicadas. El repositorio ocupa 21,7 GB y los pesos cuantizados pesan 20,16 GiB repartidos en 5 shards. La licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), multimodal (image-text-to-text) |
| Parametros totales | 25.805.936.206 (~26B) |
| Parametros activos | ~4B (denominacion A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit affine g=64 (formato oficial mlx-vlm); la familia incluye tambien MLX 4-bit, GGUF imatrix, W4A16 INT4 y FP8 dynamic |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, 5 shards, 20,16 GiB) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, un transformer de mezcla de expertos con unos 26B parametros totales y aproximadamente 4B activos por token. Sobre esa base se aplico un post-entrenamiento orientado a codigo y uso agéntico, seguido de un proceso de abliteration para reducir el rechazo de peticiones. El autor reporta una tasa de rechazo del 0,0% (0/100) en JailbreakBench JBB-100 tanto en modo directo como en modo con etiquetas think, frente al 94,0% y 81,0% respectivos antes del ajuste, segun su propia auditoria.

La cuantizacion a 6 bits se realizo con cuantizacion afin de grupo g=64 en el formato oficial de mlx-vlm, reconstruida a partir del maestro BF16 dual-mode. El autor indica que los pesos fueron verificados por SHA-256 y que se probo la carga y decodificacion en mlx. No se detalla el volumen de tokens de entrenamiento ni la composicion exacta del dataset en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento en dos modos: directo y con etiquetas think.
- Generacion de codigo, con resultados reportados de HumanEval 95,73% y HumanEval+ 90,85% (referencia Q8_0 del modelo padre).
- Razonamiento cientifico y de sentido comun (ARC-Challenge 95,90% reportado).
- Soporte de tool calling / function calling (8/10 reportado en la prueba del autor).
- Capacidades agénticas y razonamiento multi-paso.
- Vision multimodal (image-text-to-text), preservada en la cuantizacion MLX.
- Multilingue limitado a ingles y chino.
- Comportamiento "uncensored" con tasa de rechazo reportada del 0,0% en JBB-100.

## Casos de uso

- Asistente de programacion local en Mac: integrado en LM Studio o mlx-vlm, permite autocompletar, refactorizar y explicar codigo sin salir del equipo, aprovechando los 20,16 GiB de pesos que caben en 32 GB de RAM unificada.
- Automatizacion agéntica con tool calling: el modelo puede encadenar llamadas a herramientas en pipelines de CI/CD o scripts de automatizacion, con muestreo determinista (temperatura 0,20-0,40) para esquemas JSON estrictos.
- Analisis de capturas y diagramas: al conservar vision, puede interpretar imagenes de interfaces, diagramas de arquitectura o errores en pantalla y generar codigo o explicaciones a partir de ellas.
- Prototipado rapido de UI y arquitectura: con temperatura 0,60-0,70 se usa para lluvia de ideas sobre diseno de interfaces y decisiones arquitectonicas.
- Investigacion sobre alineacion y rechazo: util para estudiar el comportamiento de modelos abliterated y comparar tasas de rechazo entre modos directo y think.
- Desarrollo en entornos sin GPU dedicada: al ejecutarse en Apple Silicon, sirve para equipos de desarrollo que solo disponen de portatiles Mac y necesitan un modelo de codigo competente en local.
- Evaluacion de seguridad y red-teaming: su perfil de bajo rechazo lo hace adecuado para pruebas controladas de robustez frente a prompts adversarios.

## Benchmarks y rendimiento

Datos reportados por el autor, correspondientes al modelo padre en referencia Q8_0 (heredados por esta cuantizacion):

| Benchmark | Resultado |
|---|---|
| HumanEval | 95,73% |
| HumanEval+ | 90,85% |
| ARC-Challenge | 95,90% |
| Tool-Call | 8/10 |
| JBB-100 refusal (modo directo) | 0,0% (0/100) |
| JBB-100 refusal (modo think) | 0,0% (0/100) |

No se han publicado resultados de benchmarks especificos para la cuantizacion MLX 6-bit en la informacion disponible; los valores anteriores son los del modelo padre.

## Requisitos de hardware

- RAM unificada: 32 GB o mas en Apple Silicon (el autor indica 32GB+ Unified RAM).
- Tamano de pesos: 20,16 GiB (5 shards), lo que deja margen limitado en equipos de 32 GB.
- GPU: Apple Silicon M1, M2, M3 o M4; no esta pensado para GPU NVIDIA.
- Cabe en consumer hardware de Apple; no aplica a GPU de consumo tipo RTX 4090 por el formato MLX.
- Despliegue: LM Studio con backend MLX o la CLI de mlx-vlm (python -m mlx_vlm.generate).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (MLX 6-bit) | ~26B | ~4B | no disponible | Apache-2.0 | safetensors MLX |
| Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored (BF16) | ~26B | ~4B | no disponible | Apache-2.0 | safetensors BF16 |
| Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-GGUF | ~26B | ~4B | no disponible | Apache-2.0 | GGUF imatrix |
| Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-W4A16 | ~26B | ~4B | no disponible | Apache-2.0 | W4A16 INT4 |

Las alternativas de la misma familia comparten arquitectura y licencia; la diferencia principal es el formato y el hardware objetivo. No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated y "uncensored": presenta una tasa de rechazo muy baja, lo que implica mayor riesgo de generar contenido inapropiado o danino; requiere filtros y politicas de uso en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Longitud de contexto no especificada en la informacion disponible.
- La cuantizacion a 6 bits puede degradar ligeramente la calidad respecto al BF16; los benchmarks citados son del modelo padre, no de esta variante.
- Requiere hardware Apple Silicon; no es portable a GPU NVIDIA sin otro formato de la familia.
- Aunque la licencia es Apache-2.0, el uso comercial de un modelo abliterated conlleva responsabilidad legal y reputacional por el contenido generado.
- El autor declara neutralidad de herramienta y no fomenta usos ilegales o no eticos; conviene revisar su descargo de responsabilidad completo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-MLX-6bit
- Modelo padre (BF16): https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-GGUF
- Variante W4A16: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-W4A16
- Variante FP8 dynamic: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-FP8-dynamic
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-MLX-4bit
- Modelo base original: https://huggingface.co/google/gemma-4-26B-A4B-it
- Auditoria de rechazo: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored/blob/main/eval_artifacts/full_benchmarks/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored_dual_mode_uncensored_audit.json
