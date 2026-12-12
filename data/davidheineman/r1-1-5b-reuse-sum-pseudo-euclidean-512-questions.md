# davidheineman/r1-1.5b-reuse-sum-pseudo-euclidean-512-questions

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) entrenado sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de 1.500 millones de parametros destilado por DeepSeek a partir de su familia R1. El adaptador lo publica el usuario davidheineman dentro de una linea de trabajo etiquetada como "science-of-rl-data", orientada al estudio experimental de la reutilizacion de datos en el entrenamiento con aprendizaje por refuerzo. El nombre del artefacto ("reuse-sum-pseudo-euclidean-512-questions") indica que se trata de un "teacher" LoRA final para la tarea sintetica de suma con metrica pseudo-euclidea, entrenado sobre 4.096 respuestas generadas a partir de un pool de 512 preguntas.

El interes del artefacto es fundamentalmente de investigacion: no es un modelo de proposito general, sino un componente experimental para estudiar como afecta la reutilizacion de un conjunto fijo de preguntas al comportamiento del modelo durante el RL. Se distribuye unicamente como pesos de adaptador (safetensors, ~0,1 GB) y requiere descargar el modelo base por separado para poder ejecutarse. No incluye informacion sobre licencia, idiomas ni resultados de evaluacion en la model card.

Dado que el modelo base es DeepSeek-R1-Distill-Qwen-1.5B, hereda la arquitectura Qwen2 de 1,5B parametros con contexto nativo de 32.768 tokens y capacidad de generacion con etiquetas think, aunque el adaptador esta especializado en una unica tarea matematica sintetica y no debe emplearse como sustituto del modelo base en aplicaciones generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con adaptador LoRA sobre DeepSeek-R1-Distill-Qwen-1.5B |
| Parametros totales | 1.500 millones (modelo base); el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base (no confirmado para el adaptador) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion estandar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base en safetensors |
| Tamano del repositorio | 0,1 GB |
| Libreria | peft |
| Tarea | text-generation |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de la familia Qwen2 con 1,5B parametros, destilado por DeepSeek a partir de trayectorias de razonamiento de R1. El adaptador es un LoRA PEFT: congela los pesos del base e inyecta matrices de bajo rango en determinadas capas, de modo que el repositorio solo almacena los pesos del adaptador (0,1 GB) y no una copia completa del modelo.

Segun la model card, se trata de un "teacher" LoRA final para la tarea "Sum pseudo euclidean", entrenado durante 4.096 respuestas a partir de un pool de 512 preguntas. El encuadre "science-of-rl-data" sugiere un experimento controlado sobre reutilizacion de datos en RL: un conjunto pequeno y fijo de preguntas se reutiliza muchas veces para generar respuestas y entrenar al modelo. No se detallan en la informacion disponible el algoritmo de RL concreto (PPO, GRPO u otro), la composicion del dataset, ni si hubo etapas de SFT o DPO adicionales.

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base Qwen2 de 1,5B.
- Razonamiento matematico basico y resolucion de problemas aritmeticos, con especializacion en la tarea sintetica de suma con metrica pseudo-euclidea.
- Generacion con etiquetas think, heredada de la destilacion de DeepSeek-R1 (el base produce cadenas de razonamiento antes de la respuesta).
- Soporte de tool calling y function calling: no confirmado para este adaptador.
- Soporte de agentes y razonamiento multi-paso: limitado y no verificado; el adaptador esta especializado en una tarea unica.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio): no disponibles; el base es solo texto.

## Casos de uso

- Investigacion sobre reutilizacion de datos en RL: el adaptador sirve como "teacher" de referencia para comparar como distintas estrategias de reutilizacion de un pool de 512 preguntas afectan al rendimiento, midiendo la evolucion del modelo en la tarea de suma pseudo-euclidea.
- Reproducibilidad de experimentos de science-of-rl-data: al fijar el pool de preguntas y el numero de respuestas (4.096), permite replicar condiciones controladas y aislar el efecto de la reutilizacion frente a otras variables.
- Destilacion de un modelo mayor a uno menor: el adaptador puede actuar como fuente de trayectorias para destilar el comportamiento de un teacher de 1,5B en modelos mas pequenos dentro de un pipeline de investigacion.
- Estudio de sobreajuste y colapso de diversidad: al entrenar sobre un pool fijo y pequeno, es util para medir como decae la diversidad de respuestas y aparece sobreajuste a medida que aumentan las repeticiones.
- Evaluacion de tecnicas de RL sobre tareas sinteticas: sirve como banco de pruebas de bajo coste (1,5B, cabe en una GPU consumer) para validar variantes de GRPO/PPO antes de escalar a modelos mayores.
- Analisis de adaptadores LoRA: el repositorio permite estudiar el tamano efectivo del adaptador (0,1 GB), el rango elegido y su impacto en una tarea concreta, como caso practico de PEFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador requiere cargar el modelo base de 1,5B. En fp16/bf16, aproximadamente 3-4 GB de VRAM; en cuantizacion de 8 bits, en torno a 2 GB; en 4 bits, cerca de 1-1,5 GB (estimaciones para el base, no verificadas para el adaptador).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16 comodo, como RTX 3060, RTX 4060 Ti o superiores; A100/H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en la mayoria de GPU consumer modernas con 8 GB o mas en fp16, y en GPU con 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers + peft (ruta oficial de la model card), llama.cpp/Ollama tras fusionar el adaptador con el base y convertir a GGUF, vLLM y TGI tras fusionar los pesos (merge_and_unload).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (r1-1.5b-reuse-sum-pseudo-euclidean-512-questions) | 1,5B (base) + LoRA | 32.768 (base) | LoRA PEFT sobre R1-Distill-Qwen-1.5B | no disponible | Hugging Face, 0 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 32.768 | Transformer denso | MIT (segun el modelo base de DeepSeek) | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Transformer denso | Apache 2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | 1,2B | 128.000 | Transformer denso | Llama 3.2 Community License | Hugging Face |

La comparacion directa con estos modelos no es del todo equivalente: el adaptador esta especializado en una tarea sintetica y no se ha evaluado en benchmarks generales, por lo que no puede contrastarse su rendimiento en MMLU, GSM8K u otras pruebas con las alternativas.

## Limitaciones y advertencias

- Especializacion extrema: el adaptador esta entrenado para una unica tarea sintetica (suma pseudo-euclidea) y no debe usarse como modelo generalista.
- Riesgo de sobreajuste: el entrenamiento sobre un pool fijo de 512 preguntas con 4.096 respuestas favorece la memorizacion y la perdida de diversidad.
- Licencia no disponible: no se especifica licencia para el adaptador, lo que impide confirmar si se permite uso comercial.
- Idiomas no disponibles: se desconoce el soporte multilingue real del adaptador.
- Riesgo de alucinacion: como cualquier modelo generativo, puede producir cadenas de razonamiento plausibles pero incorrectas, especialmente fuera de su tarea de entrenamiento.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su calidad ni comparaciones con el modelo base.
- Requiere el modelo base: el repositorio solo contiene el adaptador; es necesario descargar DeepSeek-R1-Distill-Qwen-1.5B y cargarlo con peft.
- Advertencia de produccion: no se recomienda su despliegue en entornos de produccion sin una evaluacion previa especifica de la tarea objetivo.
- Fecha de creacion futura (2026-12-11) en los metadatos: conviene verificar la integridad y procedencia del artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-sum-pseudo-euclidean-512-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Libreria PEFT: https://github.com/huggingface/peft
- Documentacion de transformers: https://huggingface.co/docs/transformers
