# DorianAtSchool/RoboTalk-Qwen3-VL-8B-Instruct-60traj

## Resumen

RoboTalk-Qwen3-VL-8B-Instruct-60traj es un adaptador LoRA de una sola época construido sobre el modelo vision-language Qwen3-VL-8B-Instruct de Alibaba Qwen. Lo desarrolla DorianAtSchool en el contexto del proyecto RoboTalk, orientado a la investigación sobre coordinación de alto nivel entre múltiples agentes en un simulador de hogar. El adaptador no es un modelo autónomo: requiere el modelo base y el procesador correspondientes, y se distribuye como pesos PEFT en formato safetensors con un tamaño de repositorio de 0,2 GB.

El problema que aborda es la predicción de la siguiente llamada a herramienta (next tool call) en un protocolo coordinador-seguidor con dos agentes que mantienen contextos parcialmente observables y separados. Se entrenó con 60 trayectorias por tarea de entrenamiento en 43 tareas (2.580 trayectorias en total), dejando diez tareas fuera para evaluación. La relevancia actual reside en que demuestra que un único policy compartido puede controlar dos agentes con observaciones visuales privadas y un protocolo de comunicación explícito, un patrón poco frecuente en la literatura de agentes visuales.

El modelo base aporta la arquitectura y las capacidades generales: Qwen3-VL-8B-Instruct es un transformer vision-language de 8.000 millones de parámetros con soporte de tool calling y plantilla de chat específica. El adaptador añade únicamente pesos LoRA sobre el language model, sin un backbone visual ajustado por separado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer vision-language Qwen3-VL-8B-Instruct |
| Parámetros totales | 8.000 millones en el modelo base; el adaptador LoRA es un subconjunto (rango 16) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens durante el entrenamiento, incluyendo tokens visuales; contexto nativo del modelo base no disponible en la información proporcionada |
| Tipos de cuantización | no disponible (el adaptador se publica en safetensors; el modelo base admite las cuantizaciones habituales de Qwen3-VL) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Pipeline | image-text-to-text |
| Dataset de entrenamiento | DorianAtSchool/RoboTalk (2.580 trayectorias, 43 tareas) |
| Librería | peft (con Transformers y soporte Qwen3-VL) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-VL-8B-Instruct, un transformer vision-language que procesa observaciones visuales por agente y genera llamadas a herramientas mediante la plantilla de chat del modelo. La innovación del trabajo no está en la arquitectura del modelo base, sino en el protocolo de entrenamiento: un único policy compartido controla dos agentes con contextos parcialmente observables y separados, siguiendo un protocolo coordinador-seguidor. El objetivo de predicción es la siguiente llamada a herramienta, no texto libre.

El entrenamiento consistió en una época con learning rate 1e-4, weight decay 0,01, schedule coseno y 3% de warmup. La configuración LoRA usa rango 16, alpha 32 y dropout 0,05. El batch efectivo fue de 64 repartido en cuatro GPU, con un límite de secuencia de 8.192 tokens incluyendo los tokens visuales. Se fijó la semilla 42. El adaptador publicado contiene únicamente pesos LoRA del language model, no un backbone visual ajustado por separado. Los datasets de mayor escala contienen las selecciones de menor escala, y la configuración saneada está en `training_config.json` con la pertenencia de tareas en `task_split.json`.

## Capacidades

- Predicción de la siguiente llamada a herramienta en un protocolo multiagente coordinador-seguidor.
- Procesamiento de observaciones visuales privadas por agente junto con historiales privados de conversación.
- Tool calling mediante la plantilla de chat del modelo base Qwen3-VL-8B-Instruct.
- Razonamiento multi-paso dentro de episodios de tarea con estado inicial y objetivo simbólico.
- Gestión de contextos parcialmente observables y comunicación explícita entre dos agentes.
- Capacidades generales heredadas del modelo base (generación de texto, razonamiento, código, matemáticas y visión), aunque el adaptador está especializado en la tarea RoboTalk.
- Soporte de modo instruct (temperatura 0) y modo thinking (temperatura 0,6, top-p 0,95, top-k 20) en la evaluación.

## Casos de uso

- Investigación en coordinación multiagente: el adaptador sirve como policy de referencia para estudiar cómo dos agentes con observaciones separadas negocian y ejecutan tareas domésticas en simulador, usando el protocolo coordinador-seguidor y el conjunto de herramientas global.
- Reproducción de experimentos académicos: con el repositorio `robotalk` y el script `scripts/reproduce.py evaluate`, se pueden replicar los conteos de éxito libre de errores sobre las cohortes de 43 y 10 tareas, lo que facilita la comparación con nuevas variantes.
- Evaluación de modelos vision-language en tool calling: el adaptador permite medir la capacidad de Qwen3-VL-8B-Instruct para emitir llamadas válidas en un entorno con estado simbólico y llamadas rechazadas, un escenario más exigente que el chat genérico.
- Estudio de generalización a tareas no vistas: la separación de diez tareas held-out permite analizar la brecha entre tareas de entrenamiento (87,91% de éxito) y tareas nuevas (64,00%), útil para investigar sobreajuste en políticas multiagente.
- Generación de datos sintéticos de trayectorias: el policy puede desplegarse en bucle cerrado para producir nuevas trayectorias etiquetadas en el simulador, que luego alimenten entrenamientos posteriores o análisis de errores.
- Base para fine-tuning posterior: al ser un adaptador LoRA sobre un modelo Apache-2.0, se puede combinar con otros adaptadores o continuar el entrenamiento con configuraciones de mayor escala, ya que los datasets grandes contienen las selecciones pequeñas.
- Análisis de protocolos de comunicación: permite comparar variantes del protocolo coordinador-seguidor midiendo la tasa de llamadas rechazadas y el éxito simbólico en el simulador de hogar.

## Benchmarks y rendimiento

La model card reporta evaluación en bucle cerrado con comunicación completa, diez episodios por tarea y muestreo nativo de cohorte fija 43/10. El éxito libre de errores FSM significa alcanzar el objetivo simbólico sin llamadas rechazadas. Los intervalos son intervalos de Wilson al 95% sobre episodios, no sobre tareas nuevas.

| Split | Éxitos libres de error / episodios | Tasa de éxito | Intervalo 95% |
|---|---:|---:|---|
| in_training_tasks | 378/430 | 87,91% | 84,48–90,66% |
| held_out_tasks | 64/100 | 64,00% | 54,24–72,73% |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este adaptador. Los conteos exactos y los ajustes de evaluación están en `evaluation_results.json`. La evaluación instruct usa temperatura 0 y un presupuesto de salida de 256 tokens; la evaluación thinking usa temperatura 0,6, top-p 0,95, top-k 20 y un presupuesto de salida de 2.048 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA añade un coste mínimo (repositorio de 0,2 GB); el modelo base Qwen3-VL-8B-Instruct en bfloat16 requiere aproximadamente 16 GB de VRAM, más memoria para tokens visuales y caché KV.
- GPU recomendadas: A100 o H100 para evaluación a escala con vLLM; una sola GPU es suficiente para el script de reproducción según la model card.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 24 GB de VRAM (por ejemplo RTX 4090) usando bfloat16 o cuantización del modelo base; en GPUs de 16 GB sería necesario cuantizar.
- Opciones de despliegue: Transformers con PEFT y soporte Qwen3-VL, y vLLM mediante el contenedor indicado en el repositorio `robotalk`.
- Latencia y throughput: no disponible en la información proporcionada; la evaluación usa presupuestos de salida de 256 tokens (instruct) y 2.048 tokens (thinking), lo que condiciona el coste por episodio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RoboTalk-Qwen3-VL-8B-Instruct-60traj | 8.000 M (base) + LoRA r16 | 8.192 tokens en entrenamiento | Adaptador multiagente para tool calling en simulador | Apache-2.0 | Hugging Face (adaptador PEFT) |
| Qwen/Qwen3-VL-8B-Instruct | 8.000 M | no disponible en la información | Modelo base vision-language con tool calling | Apache-2.0 | Hugging Face |
| Alternativas de la misma categoría (adaptadores multiagente sobre VLMs) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de otros adaptadores comparables de la misma categoría con métricas publicadas; la comparación principal es contra el modelo base, que no reporta en esta ficha las mismas métricas de éxito FSM.

## Limitaciones y advertencias

- El adaptador está pensado para investigación sobre coordinación de alto nivel en un simulador de hogar, no para control directo de hardware ni para despliegue en entornos críticos de seguridad.
- El éxito FSM es una métrica simbólica de tarea y no implica necesariamente la satisfacción de todos los criterios físicos nativos del simulador.
- La reproducción de las puntuaciones exige el objetivo de tarea RoboTalk, el estado inicial, las definiciones globales de herramientas, las observaciones visuales por agente, los historiales privados y el protocolo de comunicación completo; un prompt de chat genérico no basta.
- Los historiales no incluyen índices de paso, lo que condiciona el formato de entrada y puede afectar a la reproducibilidad si se altera.
- Brecha de generalización notable: 87,91% en tareas de entrenamiento frente a 64,00% en tareas held-out, con intervalos de Wilson que no se solapan.
- Los ajustes de inferencia difieren entre variantes instruct y thinking, por lo que comparar resultados entre variantes sin fijar esos parámetros no es válido.
- Riesgo de alucinación y de llamadas rechazadas fuera de la distribución de tareas del dataset RoboTalk; no se han publicado análisis de sesgos en la información disponible.
- Idioma limitado al inglés según la model card; el rendimiento en otros idiomas no está documentado.
- Licencia Apache-2.0 tanto para el adaptador como para el modelo base, lo que permite uso comercial, pero el alcance práctico sigue limitado al dominio del simulador.

## Enlaces

- [Hugging Face: DorianAtSchool/RoboTalk-Qwen3-VL-8B-Instruct-60traj](https://huggingface.co/DorianAtSchool/RoboTalk-Qwen3-VL-8B-Instruct-60traj)
- [Paper arXiv:2609.23997](https://arxiv.org/abs/2609.23997)
- [Código en GitHub: DorianAtSchool/robotalk](https://github.com/DorianAtSchool/robotalk)
- [Dataset: DorianAtSchool/RoboTalk](https://huggingface.co/datasets/DorianAtSchool/RoboTalk)
- [Modelo base: Qwen/Qwen3-VL-8B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct)
