# nchapman/Qwen4-35B-A3B-Atticus-0.1-LoRA

## Resumen

Qwen4-35B-A3B-Atticus-0.1-LoRA es un adaptador LoRA (Low-Rank Adaptation) desarrollado por el usuario nchapman sobre el modelo base Qwen/Qwen4-35B-A3B. No se trata de un modelo completo, sino de un conjunto de pesos de bajo rango (r=16, alpha=32, 19.169.280 parametros entrenables) que se aplican sobre el checkpoint oficial para modificar el estilo conversacional del modelo. El adaptador se publica bajo licencia Apache 2.0 y esta orientado a la generacion de texto conversacional.

El objetivo declarado del adaptador es desplazar el comportamiento del modelo base hacia un interlocutor conversacional "calido y directo": elimina menus de multiples opciones, relleno corporativo, tics de guion largo, parrafos excesivos en Markdown y disculpas reflejas, preservando el seguimiento de instrucciones y la precision en matematicas y razonamiento. Ademas, incorpora un comportamiento de "adaptive thinking" que decide dinamicamente cuando activar las etiquetas think segun la dificultad del prompt.

La relevancia del adaptador radica en su enfoque medido y verificable: el autor publica una evaluacion retenida de 17 prompts con tres niveles de esfuerzo de razonamiento (off, low, high), asi como la compatibilidad con llama.cpp/warp34 mediante un fichero GGUF y con transformers+peft. El modelo base Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura del identificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | 19.169.280 (parametros entrenables del adaptador) |
| Parametros activos | no disponible (el adaptador no define parametros activos propios) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | GGUF (Q4_K_M referenciado en los ejemplos); pesos LoRA en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32 aplicado sobre el modelo base Qwen/Qwen4-35B-A3B (commit c06f0c19d9411aba77f8d5948f69ae825c7161cb). Los modulos objetivo son q_proj, k_proj, v_proj, o_proj, in_proj_qkv, in_proj_z, out_proj, gate_proj, up_proj y down_proj, abarcando atencion compartida y lineal en las 40 capas del modelo base; los expertos enrutados y el modulo PLE permanecen congelados durante el entrenamiento. Esta configuracion se etiqueta como "qwen4-hybrid" en la model card.

El entrenamiento se realizo sobre el dataset nchapman/Atticus-0.1-SFT (4.750 ejemplos de entrenamiento y 250 de validacion estratificada; 24,3% con thinking y 75,7% sin thinking). Se ejecuto una sola epoca (297 pasos, batch efectivo de 16) con tasa de aprendizaje 1e-4 y schedule coseno, reasoning_effort="low", think_loss_weight=0.35 y think_open_weight=2.5. La mejor NLL de validacion fue 0.5454 (final 0.5458). El adaptador es composable con nchapman/Qwen4-35B-A3B-Heretic-LoRA: el coseno medio absoluto entre las actualizaciones de pesos de ambos adaptadores es 0.0007 en las 44 proyecciones residuales solapadas, lo que permite apilarlos en runtime sin degradacion medida.

## Capacidades

- Generacion de texto conversacional con un registro calido y directo, sin menus de opciones ni relleno corporativo.
- Razonamiento adaptativo: decide dinamicamente si activar las etiquetas think segun la dificultad del prompt (en la evaluacion retenida, omite think en 13 de 17 prompts sencillos y lo activa en 4 de 17 prompts de escritura restringida o instrucciones complejas).
- Preservacion del seguimiento de instrucciones y de la precision en matematicas y razonamiento del modelo base.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada (heredado potencialmente del modelo base).
- Capacidades de agente y razonamiento multi-paso: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking configurable con niveles off, low y high.
- Compatibilidad de despliegue tanto en llama.cpp/warp34 (GGUF) como en transformers+peft (AutoModelForImageTextToText).

## Casos de uso

- Asistentes conversacionales de atencion al cliente: el adaptador elimina menus de opciones y disculpas reflejas, produciendo respuestas mas directas y naturales en conversaciones multi-turno, lo que reduce la friccion percibida por el usuario.
- Chatbots de soporte tecnico con tono humano: al preservar el registro del usuario (incluido lenguaje soez) y los detalles concretos, resulta adecuado para entornos donde el estilo corporativo rigido resulta contraproducente.
- Generacion de contenido conversacional para blogs o newsletters: el control sobre la longitud (55,7 tokens medios frente a 106,6 del base en modo off) evita parrafos excesivos en Markdown y produce texto mas conciso.
- Despliegue local en hardware de consumo mediante llama.cpp con cuantizacion Q4_K_M y carga del adaptador LoRA en runtime, sin necesidad de reentrenar ni fusionar pesos.
- Composicion con otros adaptadores (por ejemplo, Heretic-LoRA) para combinar estilos o comportamientos en un mismo servidor de inferencia, gracias a la baja correlacion medida entre actualizaciones.
- Prototipado rapido de agentes conversacionales en transformers+peft, cargando el modelo base en bfloat16 y aplicando el adaptador con PeftModel.from_pretrained.
- Evaluacion comparativa de estilos conversacionales: el autor publica una evaluacion retenida reproducible de 17 prompts con tres niveles de esfuerzo, util para validar el efecto del adaptador antes de integrarlo en produccion.

## Benchmarks y rendimiento

La model card incluye una evaluacion retenida de 17 prompts con tres niveles de esfuerzo de razonamiento (off, low, high). Se muestran los resultados del modelo base y del adaptador Atticus-0.1-LoRA:

| Modelo | Off (EOS · avg tok) | Low (EOS · skip · avg tok) | High (EOS · skip · avg tok) |
|---|---:|---:|---:|
| Qwen/Qwen4-35B-A3B (base) | 17/17 · 106,6 | 17/17 · 0/17 · 261,4 | 17/17 · 0/17 · 475,8 |
| Atticus-0.1-LoRA | 17/17 · 55,7 | 17/17 · 13/17 · 120,1 | 17/17 · 17/17 · 71,8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos anteriores miden finalizacion (EOS), omision de etiquetas think y longitud media de respuesta, no calidad absoluta en tareas estandarizadas.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB, pero requiere cargar el modelo base Qwen4-35B-A3B (35.000 millones de parametros totales, 3.000 millones activos) para funcionar.
- VRAM estimada para inferencia: no disponible de forma explicita; depende de la cuantizacion del modelo base. Con Q4_K_M y arquitectura MoE de 3B activos, el peso completo ronda los 20 GB, por lo que se recomienda al menos 24 GB de VRAM para el modelo base cuantizado.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del modelo base, se requieren GPU de gama alta (A100, H100) para precision completa en bfloat16, o GPUs de consumo con 24 GB o mas (RTX 4090) para cuantizaciones GGUF.
- Cabe en GPU de consumo (RTX 4090, 24 GB) con cuantizacion Q4_K_M, segun los ejemplos de llama.cpp de la model card.
- Opciones de despliegue: llama.cpp / warp34 (llama-server con --lora y -ngl 99) y transformers + peft (AutoModelForImageTextToText con PeftModel).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Atticus-0.1-LoRA | 19,17 M (adaptador) sobre 35B-A3B | no disponible | Apache 2.0 | Hugging Face (0 descargas) | Adaptador de estilo conversacional y thinking adaptativo |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | Hugging Face | Modelo base sin adaptar; respuestas mas largas y con mas relleno |
| nchapman/Qwen4-35B-A3B-Heretic-LoRA | adaptador LoRA | no disponible | no disponible | Hugging Face | Adaptador composable con Atticus; correlacion de actualizaciones 0,0007 |

No se dispone de informacion sobre otros adaptadores o modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no es un modelo autonomo: requiere el checkpoint Qwen/Qwen4-35B-A3B y su licencia y condiciones de uso.
- La evaluacion publicada se limita a 17 prompts retenidos y mide finalizacion, omision de thinking y longitud de respuesta, no calidad absoluta ni rendimiento en tareas estandarizadas.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el adaptador preserva el registro del usuario, incluido lenguaje soez, lo que puede no ser adecuado para todos los entornos.
- Riesgo de alucinacion: no evaluado en la informacion disponible; heredado del modelo base.
- Limitaciones de contexto e idioma: no disponibles; el adaptador no especifica idiomas soportados.
- Restricciones de licencia: Apache 2.0 para el adaptador, pero el uso comercial depende tambien de la licencia del modelo base Qwen4-35B-A3B, no detallada en la informacion proporcionada.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente.
- La composicion con Heretic-LoRA se ha medido con una metrica de correlacion de pesos, pero no se han publicado evaluaciones de calidad del apilado en tareas reales.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/nchapman/Qwen4-35B-A3B-Atticus-0.1-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/nchapman/Atticus-0.1-SFT
- Adaptador composable Heretic-LoRA: https://huggingface.co/nchapman/Qwen4-35B-A3B-Heretic-LoRA
- GGUF del modelo base referenciado en los ejemplos: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
