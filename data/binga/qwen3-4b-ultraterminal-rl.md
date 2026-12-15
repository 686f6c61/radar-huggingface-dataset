# binga/qwen3-4b-ultraterminal-rl

## Resumen

`binga/qwen3-4b-ultraterminal-rl` es un adaptador LoRA entrenado con GRPO sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario binga para la competición White Circle Halo. El adaptador especializa al modelo en tareas de "knowledge work" ejecutadas por un agente que utiliza herramientas de shell y de ficheros (contratos, trámites, hojas de cálculo), evaluadas mediante un grader de Harbor con recompensa binaria 1/0.

El interés del adaptador radica en su naturaleza experimental y reproducible: se distribuye como PEFT LoRA (r32, alpha 64, sobre las proyecciones q/k/v/o) entrenado durante 10 pasos de GRPO con pérdida DAPO y beta 0, sobre un subconjunto de 5 tareas de entrenamiento. El autor reporta una mejora de 6x en tasa de aprobación frente al modelo base (4,75% frente a 0,75% en el conjunto agregado de 50 tareas held-out con 8 intentos cada una), aunque con una ganancia estrecha concentrada en 2 tareas.

El adaptador no modifica la arquitectura del modelo base: hereda la arquitectura transformer de Qwen3-4B-Instruct-2507, su ventana de contexto y sus capacidades multilingües. Se publica bajo licencia Apache-2.0, la misma que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre Qwen/Qwen3-4B-Instruct-2507) |
| Parametros totales | No disponible (el adaptador LoRA es de rango 32; el modelo base Qwen3-4B tiene aproximadamente 4.000 millones de parámetros, dato no confirmado en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.000 tokens (configurado en el harness de evaluación; el modelo base Qwen3-4B-Instruct-2507 soporta contexto nativo de 262.144 tokens según documentación pública de Qwen, no confirmado en la información proporcionada) |
| Tipos de cuantizacion | No disponible (el adaptador LoRA se distribuye en safetensors; la cuantización aplica al modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (PEFT LoRA adapter) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-4B-Instruct-2507, un transformer denso de la familia Qwen3. El entrenamiento se realizó con el entorno Halo 1.3.0 mediante GRPO (Group Relative Policy Optimization) con pérdida DAPO y beta 0, configurado como LoRA de rango 32, alpha 64, aplicado a las proyecciones q, k, v y o. Se usaron 8 intentos por tarea y 40 intentos por paso, con learning rate 5e-5 durante 10 pasos, sobre 2 GPU H200 en HF Jobs y sandboxes de 8 GB.

Los datos de entrenamiento provienen del dataset `binga/ultraterminal-halo-100`, dividido en 50 tareas de entrenamiento y 50 de evaluación por grupo de origen sin grupos compartidos. Solo se entrenó con las 5 tareas de la mitad de entrenamiento que el modelo base resolvía ocasionalmente (`splits/rl_train_tasks.txt`). La recompensa la proporciona un grader de Harbor con salida binaria 1/0. El harness de evaluación usa 12 turnos, contexto de 32.000 tokens y temperatura 0,7.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno heredados del modelo base Qwen3-4B-Instruct-2507.
- Uso de herramientas de shell y de ficheros en un bucle de agente para completar tareas de knowledge work (contratos, trámites, hojas de cálculo).
- Razonamiento multi-paso dentro de un harness de agente limitado a 12 turnos.
- Capacidades multilingües heredadas del modelo base (idiomas concretos no disponibles en la información proporcionada).
- Capacidades de código y matemáticas heredadas del modelo base (no evaluadas específicamente en el adaptador).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido específicas del adaptador.

## Casos de uso

- Automatización de tareas administrativas con agente: el adaptador puede ejecutar tareas de knowledge work (rellenar contratos, tramitar formularios, manipular hojas de cálculo) mediante un bucle de agente con herramientas de shell y ficheros, aprovechando la ventana de 32.000 tokens configurada en el harness.
- Investigación en RL para agentes: el adaptador y sus datos de evaluación sirven como caso reproducible de GRPO con recompensa binaria sobre tareas de agente, con código y trayectorias publicados en el dataset `binga/qwen3-4b-heldout-eval-runs`.
- Evaluación de harnesses de agente: el autor documenta que un arreglo del harness (corrección de ruta del file-tool y stop guard) eleva al modelo base de 0,25% a 4,2% de tasa de aprobación sin entrenamiento, lo que convierte este adaptador en una referencia para medir el impacto del harness frente al del fine-tuning.
- Prototipado de agentes de terminal en entornos sandbox: el adaptador se entrenó con sandboxes de 8 GB y herramientas de shell, por lo que es adecuado para experimentar con agentes que operan en entornos aislados.
- Benchmarking de eficiencia de RL: el autor reporta coste por tarea resuelta de 0,035 USD frente a 0,226 USD del modelo base (a 5 USD/h de GPU, sin contar CPU del sandbox), útil para estudios de coste-efectividad de fine-tuning con RL.
- Docencia y experimentación con LoRA y GRPO: el adaptador es un ejemplo pequeño (repo de 0,1 GB) y reproducible de un pipeline completo de entrenamiento RL con PEFT sobre un modelo de 4B.

## Benchmarks y rendimiento

Resultados agregados sobre 50 tareas held-out con 8 intentos cada una (400 intentos por modelo, pooled sobre todas las ejecuciones limpias):

| Modelo | Tasa de aprobación (%) | Aprobaciones | Intentos | Latencia por intento (s) | Coste por intento ($) | Coste por tarea resuelta ($) |
|---|---|---|---|---|---|---|
| Qwen3-4B base | 0,75 | 7 | 936 | 46,8 | 0,0017 | 0,226 |
| Qwen3-4B + RL paso 10 (este adaptador) | 4,75 | 38 | 800 | 98,1 | 0,0017 | 0,035 |

Resultados detallados con el harness antiguo (50 tareas held-out x 8 intentos, 12 turnos, contexto 32k, temperatura 0,7):

| Modelo | Aprobaciones | Tasa de aprobación | Tareas resueltas al menos una vez |
|---|---|---|---|
| Base | 1 / 400 | 0,25% | 1 / 50 |
| Este adaptador | 18 / 400 | 4,5% | 5 / 50 |

Notas del autor: la ganancia es estrecha (14 de las 18 aprobaciones provienen de 2 tareas); la ejecución usó el harness antiguo con un bug en la ruta del file-tool; con solo arreglos de harness y sin entrenamiento, el modelo base alcanza 12/390 (arreglo de ruta) y 16/378 (arreglo de ruta + stop guard). No hay cifra del adaptador sobre el harness corregido. En las 50 tareas de la mitad de entrenamiento: base 6/400, adaptador 16/400.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB en disco; requiere cargar el modelo base Qwen3-4B-Instruct-2507 (aproximadamente 8 GB en bf16/fp16, dato estimado).
- VRAM estimada para inferencia: aproximadamente 9-10 GB en bf16 con el adaptador cargado; en cuantización 4-bit del modelo base, alrededor de 3-4 GB (estimación no confirmada en la información proporcionada).
- GPU recomendadas: el autor entrenó y evaluó en H200; para inferencia caben en RTX 4090 (24 GB) en bf16 y en GPUs consumer de 8-12 GB si se cuantiza el modelo base.
- Opciones de despliegue: PEFT con transformers; el adaptador puede integrarse con vLLM, TGI o llama.cpp tras fusionar el LoRA con el modelo base (no documentado en la información proporcionada).
- Latencia y throughput: el autor reporta 98,1 s por intento con 128 intentos concurrentes en una H200 para el adaptador, frente a 46,8 s del modelo base en las mismas condiciones; el adaptador duplica la latencia por intento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea (tasa de aprobación) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 (base) | ~4B | 32k en el harness | 0,75% (agregado) / 0,25% (run detallado) | Apache-2.0 | Hugging Face |
| Este adaptador (Qwen3-4B + RL paso 10) | ~4B + LoRA r32 | 32k en el harness | 4,75% (agregado) / 4,5% (run detallado) | Apache-2.0 | Hugging Face |
| Modelos comparables de 4B en tareas de agente de terminal | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de otros adaptadores o modelos de tamaño similar en la misma tarea de agente de terminal en la información proporcionada.

## Limitaciones y advertencias

- Ganancia estrecha: 14 de las 18 aprobaciones del adaptador provienen de 2 tareas; la mejora no es generalizable a toda la distribución de tareas.
- El resultado de 4,5% se obtuvo con un harness antiguo que contenía un bug en la ruta del file-tool; con el harness corregido y sin entrenamiento, el modelo base alcanza 4,2%, por lo que parte de la mejora atribuida al adaptador podría deberse al harness.
- No hay cifra del adaptador sobre el harness corregido; el autor lo indica explícitamente.
- Entrenado solo con 5 tareas de la mitad de entrenamiento y 10 pasos de GRPO: riesgo alto de sobreajuste a esas tareas concretas.
- Latencia duplicada por intento (98,1 s frente a 46,8 s) en las condiciones de evaluación del autor.
- Riesgo de alucinación en tareas de agente no evaluado específicamente; el adaptador hereda los sesgos del modelo base Qwen3-4B-Instruct-2507.
- Idiomas soportados no disponibles en la información proporcionada; no se ha evaluado el comportamiento multilingüe del adaptador.
- Las tareas del dataset conservan sus licencias upstream; el uso comercial del adaptador está permitido por Apache-2.0, pero debe verificarse la licencia de las tareas subyacentes.
- El adaptador es un LoRA PEFT: requiere cargar el modelo base Qwen/Qwen3-4B-Instruct-2507 y no es un modelo autónomo.
- Uso experimental y de competición (White Circle Halo Competition); no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/binga/qwen3-4b-ultraterminal-rl
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Copia del modelo base del autor: https://huggingface.co/binga/Qwen3-4B-Instruct-2507
- Dataset de tareas: https://huggingface.co/datasets/binga/ultraterminal-halo-100
- Dataset de ejecuciones y evaluación: https://huggingface.co/datasets/binga/qwen3-4b-heldout-eval-runs
