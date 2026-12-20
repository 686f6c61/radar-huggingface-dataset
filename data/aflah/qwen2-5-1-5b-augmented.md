# aflah/qwen2.5-1.5b-augmented

## Resumen

`aflah/qwen2.5-1.5b-augmented` es un checkpoint de ajuste fino supervisado (SFT) de parámetros completos en precisión BF16 sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct`. Lo publica el usuario `aflah` en el Hub de Hugging Face y forma parte de un proyecto de investigación sobre *tool deference*: estudiar si los modelos de lenguaje tienden a aceptar respuestas incorrectas de herramientas externas en lugar de detectar el error.

El modelo tiene 1.543.714.304 parámetros (aproximadamente 1,5 mil millones) y se entrenó con 10.000 trayectorias procedentes del dataset `Tool-Deference/dolci-tool-use-10k-augmented`, de las cuales 1.608 contienen respuestas de herramienta corruptas deliberadamente (1.366 corrupciones deterministas de tipo oráculo y 242 corrupciones generadas por LLM en búsquedas web) y 8.392 filas limpias sin modificar. Su relevancia actual es metodológica: sirve como punto de comparación controlado para medir la robustez frente a errores de herramientas en pipelines de *tool calling*.

Al ser un fine-tuning del Qwen2.5-1.5B-Instruct, hereda la arquitectura transformer decoder-only de Qwen2.5 y su ventana de contexto nativa, aunque la ficha del autor no detalla estos datos de forma explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, derivado de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la ficha del autor (el entrenamiento uso secuencias de hasta 4.096 tokens) |
| Tipos de cuantizacion | No disponible (el checkpoint se publica en BF16; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | No disponible (heredados del modelo base Qwen2.5-1.5B-Instruct) |
| Licencia | No disponible |
| Formato de pesos | safetensors (BF16, checkpoint consolidado, no fragmentado) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only denso de la familia Qwen2.5. Sobre esa base se aplicó un ajuste fino supervisado de parámetros completos en BF16, sin *packing* y con una única época sobre 10.000 ejemplos. La configuración documentada incluye: 625 pasos de optimizador, tamaño de microbatch 1 por GPU, acumulación de gradientes de 16 pasos (batch efectivo de 16), tasa de aprendizaje de 1e-5 con scheduler coseno, *weight decay* de 0,1, FlashAttention 2, *gradient checkpointing* para reducir memoria de activaciones, semilla 42 y ejecución en una única GPU.

El dataset de entrenamiento es `Tool-Deference/dolci-tool-use-10k-augmented`, diseñado específicamente para estudiar la deferencia a herramientas: 1.608 de las 10.000 trayectorias incorporan respuestas de herramienta incorrectas, mientras que las 8.392 restantes permanecen limpias. Esta composición busca que el modelo aprenda a detectar y señalar errores en las salidas de herramientas en lugar de aceptarlos como válidos. El checkpoint publicado es un estado consolidado (no un estado de entrenamiento fragmentado) e incluye el tokenizador y la plantilla de chat.

## Capacidades

- Generación de texto conversacional en formato chat, con plantilla de chat incluida en el repositorio.
- *Tool calling* y *function calling*: el ajuste fino se centra en el uso de herramientas y en la detección de respuestas erróneas de las mismas.
- Razonamiento multi-paso en el contexto de trayectorias de uso de herramientas (el dataset de entrenamiento contiene trayectorias completas).
- Capacidad de señalar o corregir respuestas de herramienta incorrectas, que es el objetivo declarado del fine-tuning.
- Capacidades multilingües heredadas del modelo base Qwen2.5-1.5B-Instruct (no documentadas explícitamente en la ficha).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación sobre robustez de *tool calling*: el modelo actúa como sujeto de estudio para medir la tasa de deferencia cuando una herramienta devuelve datos corruptos, comparando su comportamiento con el del modelo base sin ajustar.
- Evaluación de pipelines agénticos: sirve para construir *benchmarks* de detección de errores en herramientas dentro de flujos multi-paso, donde el modelo debe decidir si acepta o cuestiona la salida de una API.
- Prototipado de asistentes con verificación de herramientas: en entornos de desarrollo, el modelo puede integrarse en un agente que consulte APIs y señale inconsistencias en las respuestas recibidas antes de continuar la tarea.
- Generación de datos sintéticos de trayectorias con errores controlados: el checkpoint puede emplearse para producir o filtrar ejemplos de conversaciones donde las herramientas fallan, útiles para entrenar otros modelos.
- Sistemas de atención al cliente con integración de APIs: el modelo puede gestionar conversaciones multi-turno con llamadas a herramientas (consulta de pedidos, estado de tickets) y advertir cuando la respuesta de la API parece incoherente.
- Análisis de código y automatización de CI/CD: con soporte de *tool calling*, puede integrarse en pipelines que invocan linters o ejecutores de tests y detectar resultados anómalos antes de aplicar cambios.
- Docencia y divulgación sobre agentes: por su tamaño reducido (1,5B) y su foco en errores de herramientas, es adecuado para demostraciones reproducibles en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,1 GB solo para pesos (1,54B parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 4 y 6 GB para secuencias moderadas.
- En cuantización de 8 bits: alrededor de 1,6-2 GB de pesos; en 4 bits: alrededor de 0,8-1 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para BF16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son compatibles. Cabe en GPU de consumo con holgura.
- Opciones de despliegue: `transformers` (uso documentado por el autor con `AutoModelForCausalLM` y `torch_dtype=torch.bfloat16`), `text-generation-inference` (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub), y previsiblemente `vLLM` y `llama.cpp`/`Ollama` si se convierte a GGUF, aunque el autor no lo documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aflah/qwen2.5-1.5b-augmented | 1,54B | No disponible | SFT para *tool deference* | No disponible | Hugging Face (81 descargas) |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens (modelo base) | Instruct generalista | Apache 2.0 (modelo base) | Hugging Face |
| Tool-Deference/Qwen2.5-1.5B-SFT-Augmented-Tool-Use | 1,54B | No disponible | SFT para *tool deference* (checkpoint del proyecto original) | No disponible | Hugging Face (colección Tool-Deference) |
| Llama-3.2-1B-Instruct | 1,24B | 128.000 tokens | Instruct generalista | Llama 3.2 Community License | Hugging Face |

El modelo es esencialmente una réplica o variante del checkpoint `Tool-Deference/Qwen2.5-1.5B-SFT-Augmented-Tool-Use` publicado por el proyecto original, con el mismo modelo base y receta de entrenamiento. Frente a Qwen2.5-1.5B-Instruct, la diferencia principal es el ajuste específico sobre trayectorias con errores de herramientas; frente a Llama-3.2-1B-Instruct, comparte tamaño pero no está orientado a *tool deference*.

## Limitaciones y advertencias

- La licencia no está especificada en la ficha del Hub; antes de un uso comercial es necesario consultar la licencia del modelo base Qwen2.5-1.5B-Instruct (Apache 2.0) y confirmar si el autor impone restricciones adicionales.
- El modelo está ajustado con solo 10.000 ejemplos y una época, por lo que su especialización en *tool deference* puede ser limitada y poco generalizable fuera de la distribución del dataset.
- Al ser un modelo de 1,5B parámetros, su capacidad de razonamiento complejo y su conocimiento factual son inferiores a los de modelos de mayor tamaño; el riesgo de alucinación es relevante en tareas abiertas.
- La ventana de contexto efectiva no está documentada en la ficha; aunque el entrenamiento usó secuencias de hasta 4.096 tokens, no se garantiza el comportamiento más allá de esa longitud.
- Los idiomas soportados no están documentados; se asumen los del modelo base, pero no hay evaluación específica.
- El checkpoint está pensado como objeto de estudio; no se han publicado evaluaciones de seguridad, sesgos ni robustez en producción.
- El dataset de entrenamiento contiene respuestas de herramienta corruptas de forma deliberada; si se usa el modelo en producción sin supervisión, puede replicar patrones de aceptación de errores según el caso.
- No se publican variantes cuantizadas ni guías de despliegue para servidores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aflah/qwen2.5-1.5b-augmented
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-augmented
- Repositorio de código del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Colección del proyecto Tool-Deference: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
- Checkpoint del proyecto original: https://huggingface.co/Tool-Deference/Qwen2.5-1.5B-SFT-Augmented-Tool-Use
