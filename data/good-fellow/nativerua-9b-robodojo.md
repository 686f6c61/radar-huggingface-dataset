# Good-Fellow/NativeRUA-9B-RoboDojo

## Resumen

NativeRUA-9B-RoboDojo es un modelo vision-lenguaje (VLM) de 9.409 millones de parámetros desarrollado por Good-Fellow, especializado en manipulación robótica bimanual de sobremesa. Se trata de un checkpoint post-entrenado a partir de `Good-Fellow/NativeRUA-9B-CPT` (que a su vez parte de `Qwen/Qwen3.5-9B`) mediante SFT de etapa 2, RL on-policy con guardas de etapa 3 y SFT de consolidación. Controla un robot de dos brazos exclusivamente a partir de cámaras RGB calibradas, sin sensores de profundidad ni habilidades específicas de tarea.

El modelo es relevante porque demuestra que un único modelo abierto de 9B, con una ventana de contexto acotada de 32k, puede superar a políticas VLA y WAM especializadas en el benchmark RoboDojo (42 tareas bimanuales, 6.300 episodios oficiales). Escribe subobjetivos Python relativos a objetos, con movimiento guardado, detección de deslizamiento y bloqueo, y memoria episódica versionada por estado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje sobre `Qwen/Qwen3.5-9B` (ViT congelado + LLM) |
| Parametros totales | 9.409.813.744 (~9,4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32k activos (proyección; `max_model_len=65536` recomendado en vLLM) |
| Tipos de cuantizacion | BF16 (checkpoint publicado); no disponible otras cuantizaciones |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo ~18,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-9B` en BF16 con el ViT congelado, y se post-entrena en tres fases: SFT de etapa 2, RL on-policy con guardas de etapa 3 y SFT de consolidación. La entrada es puramente RGB (vista de cabeza más dos vistas de muñeca), con `depth=False` y `skills=False`. El modelo genera subobjetivos en Python relativos a objetos, con movimiento guardado, detección de deslizamiento y bloqueo, y memoria episódica versionada por estado. El checkpoint base `NativeRUA-9B-CPT` se entrenó con pre-entrenamiento continuado sobre código robótico entre benchmarks y 127k de VQA con cadena de pensamiento.

## Capacidades

- Generación de código Python para control robótico (subobjetivos relativos a objetos).
- Razonamiento multi-paso con memoria episódica versionada por estado.
- Percepción visual pura RGB (cabeza y dos muñecas), sin profundidad.
- Manipulación bimanual de sobremesa en 42 tareas del benchmark RoboDojo.
- Detección de deslizamiento y bloqueo con movimiento guardado.
- Decodificación greedy (`temperature=0.0`) recomendada.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingües: limitadas a inglés.
- Modo thinking / visión / audio: visión sí; thinking y audio no disponibles.

## Casos de uso

- Manipulación bimanual de sobremesa: el modelo controla un robot de dos brazos en tareas de RoboDojo generando subobjetivos Python con movimiento guardado y detección de deslizamiento, adecuado por su entrenamiento específico en 42 tareas.
- Investigación en agentes robóticos: sirve como referencia abierta de 9B para comparar políticas VLA y WAM en un benchmark estandarizado de 6.300 episodios.
- Evaluación closed-loop con vLLM: se despliega con `scripts/serve_vllm.sh` y se evalúa con `scripts/eval_robodojo.sh` en el repositorio WZDTHU/NativeRUA, adecuado por su interfaz compatible con endpoints.
- Prototipado de robot-use agents: el modelo escribe subobjetivos con memoria episódica versionada, útil para experimentar con planificación de largo horizonte en entornos de laboratorio.
- Tareas de precisión con RGB: su 66,5% en la dimensión Precision lo hace adecuado para tareas de colocación fina sin sensores de profundidad.
- Tareas de largo horizonte: su 46,8% en Long-Horizon lo hace adecuado para secuencias multi-paso con memoria episódica.
- Integración en pipelines de investigación reproducibles: licencia Apache 2.0 y pesos safetensors permiten redistribución y reproducción de resultados.

## Benchmarks y rendimiento

Evaluación en RoboDojo (42 tareas, 50 episodios × 42 × 3 semillas = 6.300 episodios, decodificación greedy `T=0.0`, contexto 32k, RGB puro):

| Metodo | Gen. | Prec. | Long | Mem. | Open | w/o Open (SR / Score) | All 5-Dim (SR / Score) |
|---|---|---|---|---|---|---|---|
| π0.5 (VLA) | 8.2 | 5.5 | 14.7 | 4.6 | 1.7 | 8.2 / 13.8 | 6.9 / 11.4 |
| Era0 (Top VLA) | 41.7 | 36.1 | 39.7 | 56.3 | 19.2 | 43.4 / 49.8 | 38.6 / 43.8 |
| WorldScape Policy 2.5 (WAM) | 36.4 | 36.0 | 27.8 | 62.2 | 17.8 | 40.6 / 48.6 | 36.1 / 42.5 |
| Logic-S0.5 (Top WAM) | 39.3 | 37.3 | 44.9 | 67.0 | 23.2 | 47.2 / 54.5 | 42.4 / 48.4 |
| GPT-6 Astra (uni-robot-agent, 252 eps) | 31.9 | 20.8 | 39.6 | 80.6 | 60.4 | 43.2 / 49.2 | 46.7 / 51.9 |
| DeepSeek-V4.1-Flash (552B, zero-shot) | 16.3 | 6.7 | 12.6 | 50.0 | 39.6 | 21.4 / 28.6 | 25.0 / 31.3 |
| PEAR (27B, 256k, 540 eps) | -- | -- | -- | -- | -- | -- | 5.5 / -- |
| NativeRUA-9B-RoboDojo (9B / 32k) | 41.6 | 66.5 | 46.8 | 56.6 | 44.8 | 52.9 / 61.7 | 51.3 / 59.8 |

Highlights: +12,7 pp de SR global sobre Era0 (38,6%) y +8,9 pp sobre Logic-S0.5 (42,4%); 66,5% en Precision y 46,8% en Long-Horizon.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: ~18,8 GB de pesos, por lo que se recomienda GPU con 24 GB o más (RTX 4090, A100 40/80 GB, H100).
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) en BF16 con margen ajustado; no cabe en GPUs de 16 GB en BF16.
- Despliegue: vLLM (recomendado en la model card, `MAX_MODEL_LEN=65536`, `PORT=18080`), transformers. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Recomendación de decodificación: `temperature=0.0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SR (w/o Open) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NativeRUA-9B-RoboDojo | 9,4B | 32k | 52,9% | Apache 2.0 | Hugging Face |
| Era0 (Top VLA) | no disponible | no disponible | 43,4% | no disponible | no disponible |
| Logic-S0.5 (Top WAM) | no disponible | no disponible | 47,2% | no disponible | no disponible |
| GPT-6 Astra (uni-robot-agent) | no disponible | no disponible | 43,2% | no disponible | no disponible |
| DeepSeek-V4.1-Flash | 552B | no disponible | 21,4% | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinación en subobjetivos Python: no cuantificado en la información disponible.
- Idioma: solo inglés; no se garantiza comportamiento multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución.
- Dependencia de cámaras RGB calibradas (cabeza y dos muñecas); sin profundidad ni habilidades específicas.
- Ventana de contexto activa acotada a 32k, aunque el servidor se configure con `max_model_len=65536`.
- Rendimiento inferior en la dimensión Open (44,8%) frente a GPT-6 Astra (60,4%).
- Checkpoint específico para RoboDojo; para otros benchmarks existen variantes separadas (RoboTwin, Libero).
- Evaluación con decodificación greedy; no se reportan resultados con muestreo.

## Enlaces

- Hugging Face: https://huggingface.co/Good-Fellow/NativeRUA-9B-RoboDojo
- Paper arXiv: https://arxiv.org/abs/2612.28879
- Project Page: https://wzdthu.github.io/NativeRUA/
- GitHub: https://github.com/WZDTHU/NativeRUA
- Colección HF: https://huggingface.co/collections/Good-Fellow/nativerua
- Dataset: https://huggingface.co/datasets/Good-Fellow/NativeRUA-Dataset
- Checkpoint base: https://huggingface.co/Good-Fellow/NativeRUA-9B-CPT
- Modelo origen: https://huggingface.co/Qwen/Qwen3.5-9B
