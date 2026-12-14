# abryutkin/fibsem-gpt-oss-20b-halo

## Resumen

`fibsem-gpt-oss-20b-halo` es un ajuste fino (post-entrenamiento) del modelo `openai/gpt-oss-20b`, publicado por Veltron Labs (cuenta de Hugging Face `abryutkin`) para la competición White Circle Halo, en la pista `ft-gpt-oss`. El objetivo es operar un microscopio electrónico de doble haz (FIB-SEM) simulado (`fibsim`) mediante llamadas a herramientas multi-turno en formato Harmony. No es un modelo de propósito general nuevo, sino una especialización de dominio sobre la arquitectura MoE de GPT-OSS-20B.

La relevancia es acotada pero clara: demuestra que un ajuste fino LoRA sobre un MoE de 20B puede mejorar de forma medible la ejecución de tareas instrumentales de laboratorio (navegación, medición, fresado iónico y deposición) cuando se combina con un harness estructurado. En la evaluación del autor, el modelo base sin harness acierta el 27,3% de las tareas, mientras que la combinación de harness más SFT alcanza el 56,0% con cero caídas simuladas.

El checkpoint se distribuye en BF16 con los pesos de los expertos fusionados, ocupa 41,9 GB en el repositorio y se entrenó con un único epoch sobre 285 episodios autogenerados. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia GPT-OSS), pesos de expertos fusionados tras LoRA |
| Parametros totales | no disponible (el nombre del modelo sugiere 20B; el recuento no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gpt-oss-20b-BF16` (espejo BF16 de `openai/gpt-oss-20b`), una arquitectura transformer con mezcla de expertos (MoE) de 24 capas según los registros de entrenamiento. El ajuste se realizó con Halo 1.3.0 mediante SFT LoRA sobre turnos completos del asistente, supervisando tanto la cadena de razonamiento analítica como las llamadas a herramientas nativas en formato Harmony. Los LoRA se aplicaron a `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_up_proj` y `down_proj`, con `lora_r=64`, `lora_alpha=128` y `lora_dropout=0.05`, y se fusionaron en los pesos de los expertos al guardar (`merge_expert_lora_on_save=true`).

El dataset `abryutkin/fibsem-halo-sft-300` contiene 285 episodios de entrenamiento y 15 de validación autogenerados, sin solapamiento con el conjunto de evaluación, con 1.833.819 tokens supervisados repartidos en 1.998 turnos. El entrenamiento consistió en 1 epoch (36 pasos) con `learning_rate=3.0e-5`, schedule coseno, 5% de warmup, batch efectivo de 8, `router_aux_loss_coef=0.001` y semilla 42, usando `flex_attention` sobre una NVIDIA H200 durante 11 minutos. La pérdida de evaluación final fue 0,9673 y la fracción de expertos muertos (`moe/dead_frac`) fue 0 en las 24 capas.

## Capacidades

- Generación de texto y razonamiento analítico orientado a tareas de microscopía FIB-SEM.
- Llamadas a herramientas nativas en formato Harmony para controlar el simulador `fibsim` de forma multi-turno.
- Navegación y seguridad operativa del instrumento (movimiento de haz, límites del espécimen).
- Tareas de medición sobre imágenes de microscopía.
- Fresado iónico (milling) y deposición simulada.
- Razonamiento multi-paso con cadena de pensamiento supervisada durante el SFT.
- Capacidades multilingües: no disponible.
- Modo thinking: la model card menciona etiquetas think supervisadas en el entrenamiento.

## Casos de uso

- Automatización de rutinas de navegación en FIB-SEM: el modelo ejecuta secuencias de movimiento y posicionamiento del haz mediante tool calls, con una tasa de éxito del 97,9% en la categoría de navegación y seguridad de la evaluación del autor.
- Asistencia en medición de muestras: interpreta instrucciones y lanza las herramientas de medición del simulador, con un 42,7% de acierto en la categoría de medición, útil como copiloto que propone pasos y deja la validación final al operador.
- Fresado iónico guiado por lenguaje natural: traduce descripciones de cortes o secciones transversales a llamadas de fresado, con un 60,4% de éxito en la categoría de milling.
- Deposición asistida: genera secuencias de deposición simulada a partir de especificaciones textuales, con un 22,9% de acierto en la categoría de deposición, adecuado para exploración y no para producción sin supervisión.
- Entrenamiento y validación de agentes instrumentales: sirve como referencia para comparar harnesses, ya que la model card reporta el efecto del harness (52,6% sin SFT frente a 56,0% con SFT) sobre el mismo panel congelado de 128 tareas.
- Investigación en post-entrenamiento de MoE: el checkpoint y el dataset permiten reproducir el pipeline LoRA con fusión de expertos y estudiar el comportamiento del router (`moe/dead_frac=0`).

## Benchmarks y rendimiento

Evaluación del autor sobre el panel congelado de 128 tareas `153756ca` (`abryutkin/fibsem-halo-eval-128`), 3 semillas, 384 intentos por configuración, temperatura 1,0 y top_p 1,0. Se considera aprobado un grado del simulador mayor o igual a 0,90.

| Configuracion | Todas | Nav. y seguridad | Medicion | Milling | Deposicion | Caidas simuladas |
|---|---:|---:|---:|---:|---:|---:|
| gpt-oss-20b, sin harness | 27,3% (105/384) | 51,0% | 3,1% | 45,8% | 9,4% | 45 (11,7%) |
| gpt-oss-20b + SFT, sin harness | 31,2% (120/384) | 49,0% | 7,3% | 52,1% | 16,7% | 47 (12,2%) |
| gpt-oss-120b, sin harness | 40,9% (157/384) | 67,7% | 9,4% | 68,8% | 17,7% | 30 (7,8%) |
| gpt-oss-20b + harness | 52,6% (202/384) | 95,8% | 34,4% | 55,2% | 25,0% | 0 (0,0%) |
| gpt-oss-20b + harness + SFT | 56,0% (215/384) | 97,9% | 42,7% | 60,4% | 22,9% | 0 (0,0%) |

No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores son específicos del dominio FIB-SEM y no son comparables con benchmarks estándar.

## Requisitos de hardware

- El repositorio ocupa 41,9 GB en BF16; la inferencia en BF16 requiere aproximadamente esa cifra de VRAM más overhead, por encima de cualquier GPU de consumo actual.
- GPU recomendadas para BF16: NVIDIA H200 (usada en el entrenamiento), H100, A100 de 80 GB. Para GPUs de 40 GB o menos haría falta cuantización, no documentada por el autor.
- No se documentan variantes GGUF, AWQ ni GPTQ, por lo que el despliegue en GPU de consumo no está cubierto por el autor.
- Opciones de despliegue: `transformers` (librería declarada), con soporte de `flex_attention`; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face. No se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El único dato temporal es el entrenamiento (11 minutos en una H200 para 36 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en el panel (todas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fibsem-gpt-oss-20b-halo (este) | no verificado (nombre sugiere 20B) | no disponible | 56,0% con harness | Apache-2.0 | Hugging Face |
| gpt-oss-20b (base, sin harness) | no verificado (nombre sugiere 20B) | no disponible | 27,3% | Apache-2.0 | Hugging Face (`openai/gpt-oss-20b`) |
| gpt-oss-120b (sin harness) | no verificado (nombre sugiere 120B) | no disponible | 40,9% | no disponible en la informacion | Hugging Face |

La comparación solo es válida dentro del panel de evaluación del autor y para la tarea FIB-SEM; no refleja capacidades generales. No se dispone de datos de otros modelos ajustados para la misma competición.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está post-entrenado para el simulador `fibsim` y las tareas de la competición; su rendimiento en tareas generales no se ha evaluado tras el ajuste.
- Tasa de acierto global del 56,0% en el panel del autor: insuficiente para operación autónoma real de un instrumento sin supervisión humana.
- La categoría de deposición rinde peor con SFT (22,9%) que sin SFT en la configuración con harness (25,0%), lo que indica regresión en esa subtarea.
- Riesgo de alucinación en la generación de llamadas a herramientas: el modelo puede emitir secuencias de comandos plausibles pero incorrectas para el instrumento.
- Sin harness, las caídas simuladas superan el 11%; la seguridad operativa depende críticamente del harness externo.
- Sesgos conocidos: no documentados por el autor.
- Idiomas soportados: no disponibles; no se garantiza un comportamiento multilingüe tras el ajuste.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento deben verificarse por separado; el dataset es autogenerado y no se documenta su procedencia detallada.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir del nombre del modelo.
- Fecha de creación del repositorio: 2026-12-14, con cero descargas y cero likes en el momento de la consulta; no hay validación independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abryutkin/fibsem-gpt-oss-20b-halo
- Dataset de SFT: https://huggingface.co/datasets/abryutkin/fibsem-halo-sft-300
- Dataset de evaluación: https://huggingface.co/datasets/abryutkin/fibsem-halo-eval-128
- Writeup y visualizaciones: https://huggingface.co/spaces/abryutkin/fibsem-halo-writeup
- Modelo base (espejo BF16): https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Modelo base original: https://huggingface.co/openai/gpt-oss-20b
