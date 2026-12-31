# Asapacsin/qwen3.5-2b-order-d-s42

## Resumen

`Asapacsin/qwen3.5-2b-order-d-s42` es un ajuste fino (post-entrenamiento) de `Qwen/Qwen3.5-2B` orientado al uso de herramientas de análisis de datos en conversaciones multi-turno. Lo publica el usuario Asapacsin (con 0 descargas y 0 likes en el momento de la consulta) bajo licencia Apache 2.0, con 2.213.241.664 parámetros y un repositorio de 8,9 GB en formato safetensors para `transformers`.

El modelo resuelve un problema muy concreto: que un modelo pequeño de 2B parámetros sea capaz de ejecutar código Python en un sandbox, interpretar el resultado, recuperarse de errores y presentar una respuesta final mediante la herramienta `submit_answer`, todo dentro de un límite de 10 turnos. Se entrena en dos fases: primero SFT sobre trayectorias destiladas de un modelo GRPO (385 rollouts filtrados con enmascarado de errores a nivel de paso) y después GRPO asíncrono sobre 386 tareas de alta señal.

Es relevante ahora porque demuestra que con un pipeline de post-entrenamiento bien diseñado (filtrado de varianza cero, enmascarado de pasos erróneos, KL regularizado) un modelo de 2B puede mejorar un 26,02 % en exactitud absoluta frente a su base en tareas de análisis de datos agéntico, llegando al 44,88 % global y al 38,97 % en tareas duras, con menos tokens por episodio que la referencia GRPO sola.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-2B); soporta entrada image-text-to-text |
| Parametros totales | 2.213.241.664 (≈2,2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en safetensors; no se documentan GGUF ni AWQ/GPTQ) |
| Idiomas soportados | No disponible en la informacion proporcionada (heredados presumiblemente del modelo base Qwen3.5-2B, sin listado explícito) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer multimodal con pipeline `image-text-to-text` según los metadatos del Hub. El ajuste se realiza con TRL y un pipeline de dos etapas documentado en el repositorio `Asapacsin/agent-post-training-order`.

**Etapa 1 — SFT (destilación de trayectorias off-policy).** Se recogen 3.540 rollouts (885 tareas de entrenamiento × 4 ejecuciones) generados por `Sor0ush/qwen3.5-2b-async-grpo-filtered-ep1`; 1.782 tienen éxito (410 limpios, 1.372 con recuperación de errores, 0 crashes). Se aplica un tope por tarea (`max_per_task = 2`) para evitar que las tareas fáciles dominen el presupuesto, y se construye un split `combined` balanceado de 322 trayectorias (190.524 tokens de asistente sin máscara, 50/50 limpio y recuperación). Se enmascaran con `-100` los prompts, las salidas de herramienta y los turnos de asistente que causan errores (`python_errors delta > 0`), de modo que la pérdida solo se calcula sobre pasos limpios y correcciones exitosas. El entrenamiento es SFT de pesos completos durante 3 épocas (`seed=42`) con regularización KL a nivel de token (`beta = 0.01`) y reinicio por época del ancla de referencia (`KLRegularizedSFTTrainer` + `AnchorResetCallback`). El ablation `kl=0.01` frente a `kl=0` da +3,48 puntos, aunque no significativo en una sola semilla.

**Etapa 2 — GRPO asíncrono con filtrado de alta señal.** Se evalúa el checkpoint SFT × 4 sobre 945 tareas de entrenamiento sin fuga y se descartan las tareas con varianza cero (0/4 o 4/4), quedando 386 tareas fronterizas (98 fáciles, 238 medias, 50 duras). El GRPO asíncrono se inicializa desde el checkpoint SFT y se ejecuta durante 1 época (67 pasos de optimizador, `seed=42`), con `num_generations=8`, `learning_rate=1e-06`, `max_staleness=4` y `token_budget=32768`.

El entorno es `FineEnvs/SmolDataEnvs@v1.1` (`openenv-data-analysis-env`), con un sandbox en vivo que expone `run_python` y `submit_answer` y un límite de 10 turnos. La garantía de no fuga es estricta: solo se usan splits `train`; `eval` y `test` quedan excluidos de la recogida de rollouts, del SFT, del filtrado de tareas y del GRPO.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno con límite de 10 turnos en el entorno de entrenamiento.
- Ejecución de código Python en sandbox mediante la herramienta `run_python`, con lectura de salida y ajuste posterior.
- Cierre explícito de tareas mediante `submit_answer` (tasa de finalización del 88,5 % en `eval_verified`).
- Recuperación de errores de herramienta condicional: 39,8 % tras fallos de Python, frente al 13,2 % del modelo base.
- Soporte de tool calling / function calling en el esquema de OpenEnv.
- Comportamiento agéntico multi-paso (5,89 turnos medios por episodio frente a 7,85 del base).
- Entrada multimodal image-text-to-text, heredada del modelo base según la metadata del Hub.
- Capacidades multilingües: no disponible (los idiomas no se enumeran).
- No se documenta modo de razonamiento explícito con etiquetas think en la model card, ni capacidades de audio.

## Casos de uso

- **Automatización de análisis de datos exploratorio:** el modelo puede recibir un conjunto de preguntas sobre un dataset tabular, ejecutar `run_python` para inspeccionar columnas, calcular agregados y validar hipótesis, y cerrar con `submit_answer`. La tasa de finalización del 88,5 % y 5,89 turnos medios lo hacen adecuado para pipelines nocturnos donde el coste por consulta debe mantenerse bajo.
- **Agente de recuperación de errores en pipelines de datos:** con un 39,8 % de recuperación tras errores de herramienta, el modelo tolera excepciones en código generado (columnas ausentes, división por cero, tipos inesperados) y reescribe el script antes de rendirse, algo crítico cuando el operador no está mirando.
- **Generación asistida de scripts de análisis reproducibles:** en lugar de devolver código sin verificar, el modelo lo ejecuta en el sandbox y solo presenta el resultado cuando la comprobación ha sido satisfactoria, reduciendo las alucinaciones sobre nombres de columnas y tipos.
- **Evaluación comparativa de pipelines de post-entrenamiento:** el modelo es utilizable como referencia reproductible de una receta concreta (SFT con enmascarado de error + GRPO filtrado por varianza), con todo el código en `Asapacsin/agent-post-training-order` y comando de evaluación de un solo pase.
- **Integración en entornos de entrenamiento con OpenEnv:** etiquetas como `openenv`, `training-agents-course` y `async-grpo` indican que está pensado para servir como checkpoint base en experimentos posteriores dentro del curso de agentes de Hugging Face (`evaluate_data.py`, `train_async_grpo_data.py`).
- **Chatbot interno con acceso a Python y datos:** por el tamaño de 2,2B y la licencia Apache 2.0 puede desplegarse en una sola GPU para asistentes de análisis dentro de un entorno cerrado, con contexto de conversación y tool calling, aunque la calidad en tareas fuera del dominio de análisis de datos no está medida.
- **Clon de tareas de análisis con verificación de error:** sirve para construir un benchmark interno que compare modelos pequeños en métricas de error y recuperación; la model card da un protocolo exacto (61 tareas × 8 ejecuciones, 488 episodios) que se puede replicar.

## Benchmarks y rendimiento

Evaluación en `SmolDataEnvs@v1.1` `eval_verified`, 61 tareas no vistas × 8 ejecuciones = 488 episodios por modelo:

| Modelo | Acc global | Fácil (n=72) | Medio (n=280) | Duro (n=136) | Error de herramienta | Recuperación de error | Tokens/episodio | Turnos medios | `submit_answer` | Entropía H (nats) | KL(π‖π_base) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| A: Base `Qwen/Qwen3.5-2B` | 18,85 % | 58,33 % | 14,29 % | 7,35 % | 82,4 % | 13,2 % | 3.123 | 7,85 | 36,3 % | 0,4946 | 0,0000 |
| B_noKL: SFT puro (`kl=0`, 3 ép.) | 33,40 % | 66,67 % | 28,93 % | 25,00 % | 74,6 % | 27,7 % | 2.761 | 6,65 | 73,6 % | 0,1807 | 0,2491 |
| B: SFT puro (`kl=0.01` + ancla, 3 ép.) | 36,89 % | 80,56 % | 29,29 % | 29,41 % | 75,6 % | 32,5 % | 2.407 | 6,38 | 74,4 % | 0,1812 | 0,2489 |
| C: GRPO filtrado (`Sor0ush/...filtered-ep1`) | 39,55 % | 93,06 % | 33,93 % | 22,79 % | 85,2 % | 35,1 % | 5.082 | 6,74 | 68,6 % | 0,3951 | 0,0670 |
| D: SFT → GRPO filtrado (este modelo) | 44,88 % | 87,50 % | 36,79 % | 38,97 % | 77,7 % | 39,8 % | 3.155 | 5,89 | 88,5 % | 0,1918 | 0,2537 |

Diferencias clave reportadas por el autor:
- Frente al base A: +26,02 puntos (IC bootstrap al 95 % [+19,26, +32,79]; 40 ganadas / 1 perdida / 20 empatadas).
- Frente a C (solo GRPO): +5,33 puntos en exactitud global y +16,18 en tareas duras; 38 % menos tokens por episodio (3.155 vs 5.082).
- Frente a B (solo SFT): +7,99 puntos (IC [+2,66, +13,93]; 27/13/21).
- En tareas duras la exactitud es 5,3× mayor que el base (38,97 % vs 7,35 %).

No se han publicado en la información disponible resultados de benchmarks generales tipo MMLU, HumanEval, GSM8K o similares.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: no disponible de forma explícita en la información proporcionada; por tamaño (2,2B parámetros) cabe holgadamente en GPUs de 16 GB consumer si se dispone de una cuantización de 8 o 4 bits, aunque la model card no publica pesos cuantizados.
- GPU recomendadas: el autor ejecuta la evaluación con `--flavor a100-large` y un timeout de 2 horas para 61 tareas × 8 ejecuciones × 2 modelos; no se mencionan otras GPU en la información disponible.
- Cabe en GPU consumer: no disponible como afirmación del autor; por parámetros es compatible con RTX 3090/4090 en precisión reducida, pero no está medido.
- Opciones de despliegue: `transformers` (librería declarada), y el flujo de evaluación por `hf jobs uv run`. No se menciona vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: no disponible; la model card solo publica consumo por episodio (3.155 tokens de media) y turnos medios (5,89).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Acc global (SmolDataEnvs eval_verified) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `Asapacsin/qwen3.5-2b-order-d-s42` (este) | 2,2B | No disponible | 44,88 % | Apache 2.0 | Hugging Face (repo 8,9 GB) |
| `Qwen/Qwen3.5-2B` (base) | 2,2B | No disponible | 18,85 % | Apache 2.0 | Hugging Face |
| `B` SFT puro (checkpoint interno de la autora) | 2,2B | No disponible | 36,89 % | Apache 2.0 | No listado en la información disponible |
| `Sor0ush/qwen3.5-2b-async-grpo-filtered-ep1` (C, solo GRPO) | 2,2B | No disponible | 39,55 % | No disponible en la información | Hugging Face |
| Modelos de la misma categoría (2B, agénticos, análisis de datos) | — | — | no disponible | — | no disponible |

No se han identificado en la información proporcionada modelos externos de la misma categoría con métricas comparables.

## Limitaciones y advertencias

- **Alcance muy restringido:** todo el post-entrenamiento se ha hecho sobre `SmolDataEnvs@v1.1` (análisis de datos con `run_python` y `submit_answer`). El rendimiento en otras tareas agénticas, código general o razonamiento matemático no está medido; usar el modelo como agente general no está respaldado por evidencia publicada.
- **Límite de 10 turnos en entrenamiento:** el modelo está optimizado para episodios cortos (5,89 turnos medios). En entornos que requieran cadenas de razonamiento más largas podría degradar su comportamiento.
- **Tasa de error de herramienta del 77,7 %:** aunque la recuperación condicional es del 39,8 %, más de tres cuartas partes de los episodios presentan algún error. En producción esto implica coste de reintentos y latencia variable.
- **Riesgo de alucinación:** no se ha realizado evaluación de alucinación fuera del entorno. El enmascarado de errores a nivel de paso reduce la probabilidad de que el modelo imite fallos, pero no garantiza veracidad fuera del sandbox.
- **Sesgos:** no se describen análisis de sesgo en la información disponible. Al derivarse de `Qwen/Qwen3.5-2B`, los sesgos del modelo base se heredan sin mitigación documentada.
- **Idiomas:** el listado de idiomas soportados no está disponible; no hay pruebas publicadas de rendimiento multilingüe.
- **Ablation KL no concluyente:** la diferencia entre SFT con y sin regularización KL (+3,48 puntos) no es estadísticamente significativa con una sola semilla (intervalo [-1,23, +8,20]).
- **Reproducibilidad:** una sola semilla (`seed=42`) en ambas etapas y 61 tareas no vistas; los intervalos bootstrap agrupan por tarea, no por semilla.
- **Licencia:** Apache 2.0 permite uso comercial, pero la información del Hub indica 0 descargas y 0 likes; el modelo no tiene validación comunitaria.
- **Repo de 8,9 GB para 2,2B parámetros:** puede contener checkpoints intermedios u otros artefactos; descargar solo los ficheros safetensors necesarios para inferencia.
- **Caveat de producción:** el modelo se ha diseñado como parte de un curso de entrenamiento de agentes; no hay garantía de mantenimiento ni de soporte posterior.

## Enlaces

- Hugging Face: https://huggingface.co/Asapacsin/qwen3.5-2b-order-d-s42
- Repositorio de código y reproducibilidad: https://github.com/Asapacsin/agent-post-training-order
- Curso de origen: https://github.com/huggingface/training-agents-course
- Modelo base: `Qwen/Qwen3.5-2B` (referenciado como `base_model` en el Hub)
- Modelo de referencia GRPO: `Sor0ush/qwen3.5-2b-async-grpo-filtered-ep1`
- Dataset y entorno: `FineEnvs/SmolDataEnvs@v1.1` (`openenv-data-analysis-env`)
