# ITLL/Liquid.GPT6.Thinking.1B-GGUF

## Resumen

Liquid.GPT6.Thinking.1B-GGUF es la cuantizacion Q8_0 del modelo WithinUsAI/Liquid.GPT6.Thinking.1B, un fine-tuning en tres fases de LiquidAI/LFM2.5-1.2B-Thinking. Lo publica el usuario ITLL en Hugging Face como un unico archivo GGUF de 1.246.259.456 bytes (1,2 GB), orientado a inferencia local en runtimes compatibles con la arquitectura `lfm2` de llama.cpp. El modelo base tiene 1.170.340.608 parametros y esta construido sobre Lfm2ForCausalLM, una arquitectura hibrida con 16 capas: 10 de convolucion corta y 6 de atencion completa.

Su rasgo diferencial es el modo de razonamiento permanente: el chat template inyecta siempre una instruccion de pensamiento y la generacion arranca con una etiqueta think abierta, sin opcion de desactivarla. La profundidad se controla mediante el argumento `reasoning_effort` del template, con cuatro niveles (`med`, `high`, `xhigh`, `xhyper`). El fine-tuning se ha realizado sobre 13 datasets de trazas de razonamiento, codigo y agentes, y la licencia es la LFM Open License v1.0, con uso comercial condicionado a un umbral de facturacion anual de 10 millones de dolares. El modelo se publico en diciembre de 2026 y no registra descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2ForCausalLM (`lfm2`), hibrida: 16 capas (10 short-conv + 6 full-attention) |
| Parametros totales | 1.170.340.608 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (unica variante publicada en este repo) |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (`license: other`, `license_name: lfm1.0`) |
| Formato de pesos | GGUF (Q8_0); el modelo base en bf16 safetensors |
| Hidden size | 2048 |
| Vocabulario | 65536 (tokenizer length 64402); BOS 1 / EOS 7 / PAD 0 |
| Embeddings | Tied (compartidos entre entrada y salida) |
| Tensores GGUF | 148 (55 en F32, 93 en Q8_0) |
| Tamano del archivo | 1.246.259.456 bytes (1,2 GB) |
| Biblioteca | gguf |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `lfm2` de Liquid AI, que combina capas de convolucion corta con capas de atencion completa en una pila de 16 capas, con dimension oculta 2048 y embeddings compartidos. Esta mezcla reduce el coste de atencion frente a un transformer puro y encaja con el objetivo de un modelo de 1,17B parametros ejecutable en hardware modesto. El archivo GGUF mantiene los tensores 2D en Q8_0 y los tensores pequenos y de normalizacion en F32, siguiendo la practica habitual de llama.cpp.

El fine-tuning se estructuro en tres fases con perdidas held-out de 1,6476 a 1,4406 en la fase 1, de 2,3226 a 0,6540 en la fase 2 y de 2,3351 a 1,9925 en la fase 3, aunque los conjuntos de evaluacion difieren entre fases y no son comparables. Se entrenaron 13 datasets, entre ellos trazas de codigo y depuracion (gpt-5-codex-1000x, gpt-5.1-codex-max-1000x, gpt-5.6-sol-coding-and-debugging-traces), razonamiento paso a paso (gpt-5.4-step-by-step-reasoning, gpt-5.1-high-reasoning-1000x), trayectorias de agentes (AgentInstruct, pb-traj-astra_6_3) y matematicas (tiny-gpt6.2sol-distill-math). Todos los objetivos supervisados se sincronizaron con etiquetas think: el razonamiento real se conserva literalmente dentro de un unico bloque think y, cuando la fuente no tenia razonamiento visible, se inserta un bloque vacio sin inventar contenido. No se trunco ningun ejemplo de entrenamiento.

## Capacidades

- Generacion de texto conversacional con razonamiento encadenado permanente; no existe modo sin pensamiento.
- Cuatro niveles de esfuerzo de razonamiento seleccionables por template: `med`, `high` (por defecto), `xhigh` y `xhyper`; valores invalidos, incluido `"off"`, provocan error por diseno.
- Razonamiento de codigo y depuracion, derivado de los datasets de trazas de codigo usados en las fases 1 y 2.
- Razonamiento matematico paso a paso, con datos de destilacion matematica en la fase 3.
- Trayectorias de agentes y uso de herramientas, gracias a AgentInstruct y a los datasets de trayectorias `pb-traj-astra`.
- Capacidades multilingues: no disponibles (no se declaran idiomas en la ficha).
- Capacidades de vision, audio o multimodalidad: no disponibles.

## Casos de uso

- Asistente de codigo local en portatil o estacion de trabajo: con 1,17B parametros y Q8_0 (1,2 GB), el modelo cabe en CPU o GPU de gama media y puede usarse con llama.cpp para autocompletado, explicacion y depuracion de codigo sin conexion.
- Razonamiento paso a paso en entornos sin GPU: los modos `med` y `high` permiten ajustar el coste de tokens de pensamiento segun la tarea, util en scripts batch donde importa el throughput.
- Agentes de un solo paso con tool calling: los datasets de trayectorias de agentes y AgentInstruct lo hacen adecuado para prototipos de agentes que llaman a funciones, siempre que el runtime inyecte correctamente el template y se limite el numero de tokens.
- Prototipado de cadenas de razonamiento para investigacion: el modo `xhyper` genera multiples pasadas de autocritica, util para estudiar el efecto de la profundidad de pensamiento en tareas de logica o matematicas.
- Generacion de explicaciones tecnicas y tutoriales: el modelo produce razonamiento visible dentro de etiquetas think, lo que permite auditar el proceso antes de mostrar la respuesta final.
- Evaluacion comparativa de cuantizaciones: al ser un Q8_0 de un modelo bf16 conocido, sirve como referencia para medir la perdida de calidad de cuantizaciones menores en la arquitectura `lfm2`.
- Filtrado y clasificacion de texto con justificacion: el pensamiento permanente obliga al modelo a explicitar el criterio, lo que puede aprovecharse en tareas de moderacion o etiquetado donde se requiere trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se hace ninguna afirmacion de benchmark para el modelo ni para esta cuantizacion; solo se reportan perdidas held-out por fase de entrenamiento, que no son comparables entre si.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB con Q8_0 (1,2 GB de pesos mas cache KV y overhead del runtime); el valor exacto depende de la longitud de contexto, que no se declara.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; en la practica funciona en RTX 3050, RTX 4060, RTX 4090 y tambien en A100/H100 sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna; tambien es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (requiere una build con soporte `lfm2`), cualquier runtime GGUF que implemente `lfm2`; vLLM, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles; la model card advierte que no se ha medido carga ni generacion en ninguna build concreta para esta cuantizacion.
- Nota de runtime: builds antiguas de llama.cpp sin soporte `lfm2` rechazaran cargar el archivo. Ademas, en la prueba smoke del bf16 se observo `eos_emitted=False`, por lo que conviene fijar un limite de tokens y cadenas de parada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Liquid.GPT6.Thinking.1B-GGUF (este) | 1,17B | No disponible | LFM Open License v1.0 | GGUF Q8_0 | Razonamiento permanente con 4 niveles de esfuerzo |
| LiquidAI/LFM2.5-1.2B-Thinking | ~1,2B | No disponible | LFM Open License v1.0 | safetensors/GGUF | Modelo base oficial de Liquid AI |
| WithinUsAI/Liquid.GPT6.Thinking.1B | 1,17B | No disponible | LFM Open License v1.0 | safetensors bf16 | Fuente bf16 de esta cuantizacion |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Razonamiento permanentemente activo: no existe modo sin pensamiento; el template lanza error si se solicita `"off"`. Esto incrementa el consumo de tokens en tareas simples.
- Emision de EOS poco fiable: la prueba smoke del bf16 registro `eos_emitted=False`; hay que configurar limite de tokens y cadenas de parada para evitar generaciones que no terminan.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a modelos comparables.
- Contexto no declarado: se desconoce la longitud maxima de contexto, lo que complica dimensionar la cache KV y planificar despliegues.
- Idiomas no declarados: no se especifica que idiomas soporta; el rendimiento en castellano no esta verificado.
- Licencia restrictiva: LFM Open License v1.0 permite uso comercial solo por debajo de 10 millones de dolares de facturacion anual; por encima se requiere licencia adicional.
- Riesgo de alucinacion: como modelo de 1,17B con destilacion de trazas de modelos mayores, puede reproducir razonamientos plausibles pero incorrectos; el pensamiento visible ayuda a detectarlo, no lo elimina.
- Compatibilidad de runtime limitada: requiere una build de llama.cpp con soporte `lfm2`; runtimes sin esa arquitectura no cargaran el archivo.
- Datasets con licencias heterogeneas: algunos datasets de entrenamiento tienen licencias propias (por ejemplo GPL-2.0 en uno de ellos, y otro sin licencia declarada), lo que conviene revisar antes de redistribuir derivados.
- Repositorio con 0 descargas y 1 like: no hay senales de adopcion ni validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ITLL/Liquid.GPT6.Thinking.1B-GGUF
- Modelo base: https://huggingface.co/WithinUsAI/Liquid.GPT6.Thinking.1B
- Modelo original de Liquid AI: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- Dataset TeichAI/gpt-5-codex-1000x: https://huggingface.co/datasets/TeichAI/gpt-5-codex-1000x
- Dataset TeichAI/gpt-5.1-codex-max-1000x: https://huggingface.co/datasets/TeichAI/gpt-5.1-codex-max-1000x
- Dataset TeichAI/gpt-5.1-high-reasoning-1000x: https://huggingface.co/datasets/TeichAI/gpt-5.1-high-reasoning-1000x
- Dataset Roman1111111/gpt-5.4-step-by-step-reasoning: https://huggingface.co/datasets/Roman1111111/gpt-5.4-step-by-step-reasoning
- Dataset empero-ai/gpt-5.6-luna-sft-900x: https://huggingface.co/datasets/empero-ai/gpt-5.6-luna-sft-900x
- Dataset techfren/pelican-astra-trace: https://huggingface.co/datasets/techfren/pelican-astra-trace
- Dataset greghavens/gpt-5.6-sol-coding-and-debugging-traces: https://huggingface.co/datasets/greghavens/gpt-5.6-sol-coding-and-debugging-traces
- Dataset Kazuki1450/pb-traj-astra_6_3_xhigh: https://huggingface.co/datasets/Kazuki1450/pb-traj-astra_6_3_xhigh
- Dataset Kazuki1450/pb-traj-astra_6_3_high: https://huggingface.co/datasets/Kazuki1450/pb-traj-astra_6_3_high
- Dataset Kazuki1450/pb-traj-astra_6_3_medium: https://huggingface.co/datasets/Kazuki1450/pb-traj-astra_6_3_medium
- Dataset zai-org/AgentInstruct: https://huggingface.co/datasets/zai-org/AgentInstruct
- Dataset FlaneAI/GPT-6.1-Sol-Problem-solving-Reasoning-Distilled: https://huggingface.co/datasets/FlaneAI/GPT-6.1-Sol-Problem-solving-Reasoning-Distilled
- Dataset FVLabs/tiny-gpt6.2sol-distill-math: https://huggingface.co/datasets/FVLabs/tiny-gpt6.2sol-distill-math
