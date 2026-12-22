# acoyfellow/lobe-lfm2-1.2b-iter5

## Resumen

`acoyfellow/lobe-lfm2-1.2b-iter5` es un adaptador LoRA de rango 16 entrenado sobre el modelo base `LiquidAI/LFM2-1.2B` (en su variante cuantizada a 4 bits `mlx-community/LFM2-1.2B-4bit`). Lo publica el usuario acoyfellow como parte de un proyecto llamado "lobe", orientado a inferencia en el borde (edge) mediante cartuchos binarios `.lobe` de unos 33 KiB que se sirven sin contenedores sobre Cloudflare Durable Objects, R2 y Wasm SIMD.

El adaptador está especializado en tres tareas concretas: extracción de telemetría a JSON estricto con claves variables, invocación de herramientas (tool calling) para operaciones de incidentes y generación de código verificable mediante regex. Sobre un conjunto de evaluación bloqueado de 80 tareas, el adaptador eleva la precisión del modelo base del 36,2 % al 72,5 %.

El repositorio incluye el adaptador (`adapters.safetensors`), el dataset completo de entrenamiento, la receta reproducible (`lora_r16.yaml`, `train_iter5_work.sh`), los cartuchos `.lobe` y recibos de verificación SHA-256. La licencia es Apache 2.0 y la librería declarada es `mlx-lm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16) sobre el transformer `LiquidAI/LFM2-1.2B`; 184 tensores en 9 módulos objetivo (atención y feed-forward) |
| Parametros totales | No disponible para el adaptador; el modelo base es de 1,2 B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (longitud máxima de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | El checkpoint base recomendado es 4 bits (`mlx-community/LFM2-1.2B-4bit`); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `adapters.safetensors` (MLX) y cartuchos binarios `.lobe` (~33 KiB) |

## Arquitectura y entrenamiento

El adaptador se entrena con `mlx_lm lora` sobre el modelo base `mlx-community/LFM2-1.2B-4bit` con el backbone congelado. Hiperparámetros: rango 16, escala 20,0, dropout 0,0, `num_layers: -1` (todas las 16 capas), optimizador Adam con tasa de aprendizaje 1.0e-4, batch 4, 500 iteraciones, `max_seq_length` 2048, semilla 46. Los módulos objetivo son `conv.in_proj`, `conv.out_proj`, `feed_forward.w1/w2/w3` y `self_attn.q_proj/k_proj/v_proj/out_proj`, lo que indica que el backbone LFM2 usa capas convolucionales además de atención.

El dataset de entrenamiento consta de 3.200 ejemplos de chat verificados por un verificador automático (800 por categoría), sin solapamiento de prompts con el conjunto de evaluación: `data/train.jsonl` con 3.040 filas y `data/valid.jsonl` con 160 filas. El entrenamiento se ejecutó localmente en un Apple M4 Pro de 48 GB con Python 3.12.13, `mlx 0.33.0`, `mlx-lm 0.32.2` y `transformers 5.27.1`. La iteración 5 introduce aleatorización de nombres de clave en la extracción de telemetría, diversificación de verbos en las llamadas a herramientas y una reducción del calendario de 600 a 500 iteraciones para mitigar el sobreajuste tardío.

## Capacidades

- Extracción de telemetría a JSON estricto con claves variables (`box/node/machine/server`, `mem_mb/ram_mb/heap_mb/disk_mb/cache_kb`, `ok/ready/online/up`, `HEALTHY/DEGRADED`).
- Invocación de herramientas (tool calling) para operaciones de incidentes, con verbos diversificados.
- Generación de código verificable mediante expresiones regulares.
- Razonamiento matemático y lógico básico (rendimiento bajo: 1/20 en la evaluación).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento (etiquetas think): no disponible para este adaptador.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Extracción de telemetría de infraestructura a JSON estricto: el adaptador convierte registros de texto libre (CPU, RAM, estado) en objetos JSON con claves exactas, útil en pipelines de monitorización que necesitan datos estructurados sin esquemas fijos.
- Clasificación y apertura de incidentes mediante tool calling: el modelo emite llamadas a herramientas con verbos normalizados (`open_incident`), adecuado para agentes de operaciones que automatizan la creación y clasificación de tickets.
- Validación de salidas de código con regex: la puntuación perfecta en `code_regex` (20/20) lo hace apto para tareas de verificación de formato o generación de código sujeto a patrones estrictos.
- Inferencia en el borde sin contenedores: los cartuchos `.lobe` de ~33 KiB permiten desplegar el adaptador sobre Cloudflare Durable Objects y Wasm SIMD, con un coste declarado de 0,14 USD por millón de tokens y 90 ms por token.
- Prototipado rápido en Apple Silicon: la receta reproducible y el soporte nativo de MLX permiten iterar localmente en un M4 Pro sin GPU dedicada.
- Experimentación académica con adaptadores LoRA en modelos de menos de 2 B: el repositorio incluye dataset, configuración y recibos de verificación, lo que facilita reproducir y comparar recetas.
- Filtrado y normalización de registros de sistema en pipelines de observabilidad: el modelo puede mapear campos heterogéneos a un esquema común antes de almacenarlos.

## Benchmarks y rendimiento

Evaluación sobre el conjunto bloqueado `eval_heldout.jsonl` (80 tareas, 20 por categoría):

| Modelo / configuracion | Total (/80) | Precision | strict_json | tool_call | code_regex | math_logic |
|---|---:|---:|---:|---:|---:|---:|
| LFM2-1.2B base (zero-shot) | 29 | 36,2 % | 14/20 | 15/20 | 0/20 | 0/20 |
| iter3 (LoRA r=16) | 35 | 43,8 % | 6/20 | 13/20 | 14/20 | 2/20 |
| iter4 (r=16, 600 iters) | 54 | 67,5 % | 14/20 | 16/20 | 20/20 | 4/20 |
| **iter5 (r=16, 500 iters, seed 46)** | **58** | **72,5 %** | **17/20** | **20/20** | **20/20** | **1/20** |
| iter6 (weight-xray) | 42 | 52,5 % | 12/20 | 10/20 | 20/20 | 0/20 |
| iter6b (r=32, 16 capas) | 35 | 43,8 % | 4/20 | 12/20 | 18/20 | 1/20 |

Comparativa con otros backbones bajo la misma receta `iter5`:

| Modelo / setup | Total (/80) | Precision | Notas |
|---|---:|---:|---|
| SmolLM2-1.7B-Instruct (4-bit, LoRA iter5) | 63 | 78,8 % | Mejor resultado del conjunto |
| **LFM2-1.2B (LoRA iter5, este repo)** | **58** | **72,5 %** | 90,0 ms/token, 0,14 USD/M |
| Qwen3-0.6B (4-bit, LoRA iter5, think) | 57 | 71,2 % | — |
| Nemotron-30B-A3B | 56 | 70,0 % | Baseline MoE de 30 B |
| Qwen3-30B-A3B | 55 | 68,8 % | Baseline MoE de 30 B |
| LFM2-350M (4-bit, LoRA iter5) | 45 | 56,2 % | — |
| gpt-oss-20b | 28 | 35,0 % | Baseline MoE de 20 B |
| Gemma-3-270M (4-bit, LoRA iter5) | 20 | 25,0 % | — |

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone de 1,2 B en 4 bits ocupa aproximadamente 0,6-0,8 GB de memoria; el adaptador añade unos pocos MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; en la práctica funciona en Apple Silicon (M4 Pro de 48 GB fue el entorno de entrenamiento) y en GPUs consumer como RTX 3060 o superiores.
- Cabe en GPU consumer: sí, en tarjetas con 4 GB o más de VRAM.
- Opciones de despliegue: `mlx-lm` en Apple Silicon; cartuchos `.lobe` sobre Cloudflare Durable Objects, R2 y Wasm SIMD; el modelo base puede servirse con llama.cpp, Ollama o vLLM si se convierte el adaptador a GGUF (no documentado en el repositorio).
- Latencia y throughput estimados: 90,0 ms por token y 0,14 USD por millón de tokens según el autor en el despliegue sobre Cloudflare Durable Objects.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en eval_heldout | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **lobe-lfm2-1.2b-iter5** | 1,2 B (LoRA r=16) | 2048 | 72,5 % (58/80) | Apache 2.0 | Hugging Face + API en lobe.customer0.dev |
| SmolLM2-1.7B-Instruct + LoRA iter5 | 1,7 B | No disponible | 78,8 % (63/80) | Apache 2.0 | Hugging Face |
| Qwen3-0.6B + LoRA iter5 (think) | 0,6 B | No disponible | 71,2 % (57/80) | Apache 2.0 | Hugging Face |
| LFM2-350M + LoRA iter5 | 0,35 B | No disponible | 56,2 % (45/80) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El adaptador está muy especializado en tres tareas (JSON estricto, tool calling y regex); su rendimiento en matemáticas y lógica es muy bajo (1/20).
- Riesgo de sobreajuste: las iteraciones 6 y 6b empeoraron el resultado respecto a la iteración 5, lo que sugiere que el margen de mejora con más entrenamiento es limitado.
- La evaluación se realizó sobre un conjunto propio de 80 tareas, no sobre benchmarks estándar como MMLU o HumanEval; los resultados no son directamente comparables con publicaciones externas.
- El modelo base está cuantizado a 4 bits, lo que introduce pérdida de precisión frente al checkpoint original.
- Idiomas soportados no documentados; no hay evidencia de capacidades multilingües.
- La licencia Apache 2.0 permite uso comercial, pero el repositorio no incluye garantías sobre el comportamiento en producción ni sobre sesgos del modelo base.
- El despliegue en el borde depende de la infraestructura propietaria del autor (Cloudflare Durable Objects, cartuchos `.lobe`); no hay documentación de compatibilidad con otros runtimes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/acoyfellow/lobe-lfm2-1.2b-iter5
- Modelo base: https://huggingface.co/LiquidAI/LFM2-1.2B
- Checkpoint base cuantizado: https://huggingface.co/mlx-community/LFM2-1.2B-4bit
- API de inferencia en el borde: https://lobe.customer0.dev/
