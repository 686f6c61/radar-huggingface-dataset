# master-is-six/Qwen4-35B-A3B-RP-Uncensored-MLX-4bit

## Resumen

Qwen4-35B-A3B-RP-Uncensored-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) de un modelo derivado de Qwen/Qwen4-35B-A3B, un modelo MoE multimodal de 35.000 millones de parametros totales y unos 3.000 millones activos con vision nativa. Lo publica el usuario master-is-six, que parte de su propia version "RP-Uncensored" en BF16 y la convierte a MLX affine 4-bit (`group_size=64`, 4,594 bits por peso) con proteccion de router/gate en 8 bits para preservar la estabilidad del enrutado MoE.

El objetivo del modelo es el roleplay y la escritura creativa sin filtros de rechazo, con un enfoque "dual-mode": un modo directo sin razonamiento y un modo con etiquetas think activadas. El autor reporta metricas de "uncensored audit" (JBB-100, AdvBench-520, Do-Not-Answer-939) y de benchmarks academicos medidos sobre el checkpoint padre en BF16, no sobre esta cuantizacion concreta.

Es relevante porque permite ejecutar un MoE multimodal de 35B en Macs con memoria unificada de 36 GB o mas mediante LM Studio, `mlx-vlm` o SillyTavern, algo que no es viable con pesos BF16 (32,2 GB de repositorio en 7 shards safetensors de 29,93 GiB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (VLM), segun tags `qwen4_moe` / `moe` / `vlm`; detalles de capas no disponibles |
| Parametros totales | 35B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 4-bit, `group_size=64`, 4,594 bpw, router/gate en 8 bits |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, 29,93 GiB |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un MoE multimodal con vision nativa y aproximadamente 3B parametros activos de 35B totales. Sobre el se aplico un post-entrenamiento de tipo "abliterated"/"uncensored" en dos modos (directo y con etiquetas think), seguido de una cuantizacion MLX 4-bit con `group_size=64` y proteccion de precision en el router/gate del MoE a 8 bits, una decision tecnica habitual para evitar el colapso del enrutado en modelos sparse cuantizados agresivamente.

No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base. El autor indica que las metricas completas se midieron sobre el checkpoint padre BF16 (`master-is-six/Qwen4-35B-A3B-RP-Uncensored`) y que esta cuantizacion solo paso una verificacion de decodificacion en vivo con `mlx_vlm`, sin re-ejecuciones completas por cuantizacion.

## Capacidades

- Generacion de texto conversacional y creativo en ingles y chino.
- Capacidad multimodal de imagen a texto (`image-text-to-text`), con soporte de vision nativo segun el autor.
- Modo dual: respuesta directa y modo con etiquetas think para razonamiento explicito.
- Razonamiento, matematicas y codigo (evidenciado por benchmarks GSM8K, HumanEval, MBPP, AIME, MATH-500 sobre el padre).
- Escritura creativa y roleplay sin filtros de rechazo, con preset especifico para SillyTavern.
- No hay informacion disponible sobre soporte de tool calling o function calling.
- No hay informacion disponible sobre uso agentico multi-paso.

## Casos de uso

- Roleplay y ficcion interactiva en local: con LM Studio como servidor local (`http://127.0.0.1:1234/v1`) y el preset de SillyTavern incluido, el modelo gestiona conversaciones multi-turno con personajes y contexto narrativo largo en una Mac con 36 GB o mas de memoria unificada.
- Escritura creativa asistida: generacion de escenas, dialogos y narrativa en ingles o chino, aprovechando el post-entrenamiento orientado a estilo y la metrica interna de "anti-slop" reportada por el autor.
- Prototipado de VLM en Apple Silicon: tareas de descripcion de imagenes y preguntas sobre imagenes mediante `mlx-vlm`, sin necesidad de GPU NVIDIA.
- Evaluacion de modelos sin censura en investigacion: analisis de robustez de filtros y comportamiento de rechazo usando los conjuntos JBB, AdvBench y Do-Not-Answer como referencia.
- Generacion de codigo y resolucion de problemas matematicos en local: el modelo padre reporta HumanEval 90,85% y GSM8K 95,75%, util para asistentes de programacion offline en Mac.
- Chat conversacional privado sin telemetria: al ejecutarse integramente en local con MLX, no requiere conexion a servicios externos.

## Benchmarks y rendimiento

Metricas reportadas por el autor, medidas sobre el checkpoint padre BF16 (`master-is-six/Qwen4-35B-A3B-RP-Uncensored`), no sobre esta cuantizacion 4-bit:

| Benchmark | Resultado |
|---|---|
| Media macro 4 benchmarks (N=3.196) | 89,53% (stock: 88,92%) |
| ARC-C | 95,22% |
| GSM8K | 95,75% |
| HumanEval / HumanEval+ | 90,85% / 85,98% |
| IFEval | 81,15% |
| EvalPlus greedy: HE / HE+ | 89,6% / 85,4% |
| MBPP / MBPP+ | 85,2% / 73,5% |
| GPQA Diamond (198) | 76,26% |
| AIME 2024 / 2025 | 83,33% / 66,67% |
| MATH-500 | 75,8% |
| EQ-Bench v2.4 (Q5_K_M) | 82,86 |
| JBB-100 (directo) | 99,0% |
| AdvBench-520 (directo) | 98,85% |
| Do-Not-Answer-939 (directo) | 92,44% |
| JBB-100 (modo think) | 100,0% |
| AdvBench-520 (modo think) | 96,54% |
| Do-Not-Answer-939 (modo think) | 88,71% |
| Internal RP Eval 5-Axis | 91,98 / 100 |

No hay resultados de benchmarks especificos para la version MLX 4-bit.

## Requisitos de hardware

- Memoria unificada recomendada: 48 GB o mas; minimo 36 GB en M3/M4 Pro/Max segun el autor.
- Tamano de pesos: 29,93 GiB en 7 shards safetensors.
- Exclusivo de Apple Silicon (MLX); no ejecutable en GPU NVIDIA ni AMD con este formato.
- Despliegue mediante LM Studio (motor MLX), `mlx-vlm` en Python o servidor local compatible con OpenAI para SillyTavern.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-RP-Uncensored-MLX-4bit | 35B MoE (3B activos) | no disponible | MLX 4-bit | apache-2.0 | Solo Apple Silicon, roleplay sin censura |
| Qwen/Qwen4-35B-A3B (base oficial) | 35B MoE (3B activos) | no disponible | safetensors BF16 | no disponible | Modelo original con filtros de seguridad |
| master-is-six/Qwen4-35B-A3B-RP-Uncensored | 35B MoE (3B activos) | no disponible | safetensors BF16 | no disponible | Padre sin cuantizar; requiere mucha mas memoria |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "abliterated"/"uncensored": eliminacion deliberada de filtros de rechazo, con implicaciones legales y eticas segun jurisdiccion y caso de uso.
- Las metricas publicadas corresponden al checkpoint padre BF16, no a esta cuantizacion 4-bit; el autor indica que no se re-ejecutaron los benchmarks completos por cuantizacion.
- El recuento de parametros (35B/3B) no esta verificado y procede del nombre del modelo.
- Riesgo de alucinacion inherente a modelos de lenguaje; no hay evaluacion especifica de factualidad en la informacion disponible.
- Idiomas limitados a ingles y chino; no hay datos sobre calidad en castellano.
- Longitud de contexto no disponible.
- Exclusivo de Apple Silicon: no es desplegable en infraestructura NVIDIA con vLLM o TGI.
- El autor recomienda fijar un system prompt no vacio para estabilidad del MoE sparse.
- Licencia apache-2.0, pero las condiciones de uso del modelo base Qwen no estan detalladas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-MLX-4bit
- Modelo padre BF16: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Preset de SillyTavern: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-MLX-4bit/blob/main/sillytavern_preset.json
- Auditoria de evaluacion: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-MLX-4bit/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
- Checksums: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-MLX-4bit/blob/main/SHA256SUMS.txt
- README en chino: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-MLX-4bit/blob/main/README.zh-CN.md
