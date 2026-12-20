# aflah/qwen3-1.7b-augmented

## Resumen

`aflah/qwen3-1.7b-augmented` es un checkpoint de ajuste fino supervisado (SFT) de parámetros completos en precisión BF16 derivado de `Qwen/Qwen3-1.7B`. Lo publica el usuario de Hugging Face `aflah` y su propósito declarado es servir como punto de partida para estudiar si los modelos de lenguaje ceden ante respuestas incorrectas de herramientas (fenómeno conocido como *tool deference*). El modelo tiene 1.720.574.976 parámetros y un tamaño de repositorio de 3,5 GB.

El ajuste se realizó sobre el dataset `Tool-Deference/dolci-tool-use-10k-augmented`, compuesto por 10.000 trayectorias de las cuales 1.608 contienen respuestas corruptas de herramientas (1.366 corrupciones deterministas de tipo oráculo y 242 corrupciones generadas por LLM en búsquedas web), mientras que las 8.392 restantes permanecen limpias. El entrenamiento empleó una única época, 625 pasos de optimizador, longitud máxima de secuencia de 4.096 tokens y una tasa de aprendizaje de 1e-5 con scheduler coseno.

Su relevancia radica en que proporciona un artefacto reproducible y abierto para investigar la fiabilidad de los modelos en escenarios de uso de herramientas, un área crítica para el despliegue de agentes en producción. No obstante, la información pública disponible sobre el modelo es limitada: no se declaran idiomas soportados ni licencia en los metadatos del Hub.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3); detalles internos no disponibles |
| Parámetros totales | 1.720.574.976 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de secuencia usada en entrenamiento; el contexto nativo del modelo base no se declara) |
| Tipos de cuantización | BF16 (checkpoint publicado); no se declaran otras variantes |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (consolidado, no shardeado) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base `Qwen/Qwen3-1.7B`, un transformer decoder-only de la familia Qwen3. El checkpoint se obtuvo mediante ajuste fino supervisado de parámetros completos en precisión BF16, con FlashAttention 2, gradient checkpointing y sin *packing* de secuencias. Se entrenó en una sola GPU con microbatch de 1, acumulación de gradientes de 16 pasos y tamaño de lote efectivo de 16, durante 1 época (625 pasos de optimizador) con tasa de aprendizaje 1e-5, scheduler coseno, weight decay 0,1 y semilla 42.

El dataset de entrenamiento es `Tool-Deference/dolci-tool-use-10k-augmented`, con 10.000 trayectorias: 8.392 filas limpias sin modificar y 1.608 ejemplos con respuestas de herramienta corruptas, divididas en 1.366 corrupciones deterministas de oráculo y 242 corrupciones generadas por LLM para búsquedas web. El objetivo es que el modelo aprenda a manejar (o, en su caso, a detectar) respuestas erróneas de herramientas. No se menciona en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de texto conversacional en formato chat (el checkpoint incluye plantilla de chat y tokenizador).
- Soporte de *tool calling* / *function calling*, dado que el dataset de entrenamiento está orientado a trayectorias con uso de herramientas.
- Razonamiento multi-paso en el contexto de interacción con herramientas, aunque orientado a un escenario de estudio (respuestas corruptas).
- Capacidad para evaluar el comportamiento de *tool deference*: el modelo puede ser utilizado para medir si cede ante respuestas incorrectas de herramientas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión, audio o *thinking mode*: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre fiabilidad de agentes: el modelo sirve como banco de pruebas para medir la tasa de *tool deference* cuando una herramienta devuelve datos erróneos, comparando su comportamiento con el modelo base `Qwen/Qwen3-1.7B`.
- Evaluación de pipelines de *tool calling*: se puede integrar en una batería de tests que alimente al modelo con respuestas de herramientas corrompidas de forma determinista y compruebe si detecta el error o lo propaga.
- Desarrollo de mecanismos de verificación de herramientas: al disponer de ejemplos etiquetados de corrupción (oráculo y LLM), se pueden entrenar o validar clasificadores que detecten respuestas sospechosas antes de que el modelo las use.
- Generación de datos sintéticos para investigación: el checkpoint puede utilizarse para generar trayectorias adicionales con uso de herramientas que sirvan como punto de partida para ampliar el dataset.
- Despliegue ligero en entornos con recursos limitados: con 1.720 millones de parámetros en BF16 (aproximadamente 3,4 GB de pesos), es viable en una GPU de consumo para experimentos de investigación.
- Análisis comparativo de ajustes finos: al tratarse de un SFT de parámetros completos con receta documentada (1 época, lr 1e-5, batch efectivo 16), sirve como referencia reproducible para comparar con otros métodos de ajuste (LoRA, DPO, etc.).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,4 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda al menos 6-8 GB de VRAM para secuencias de 4.096 tokens.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4090) para BF16; A100 y H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en BF16; con cuantización a 4 bits (si se generara) cabría en GPUs de 4-6 GB, aunque no se distribuyen variantes cuantizadas en el repositorio.
- Opciones de despliegue: `transformers` (con `device_map="auto"` y `torch_dtype=torch.bfloat16`), text-generation-inference (el tag `text-generation-inference` está presente), y potencialmente llama.cpp u Ollama si se convierte a GGUF (no se proporciona GGUF en el repo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `aflah/qwen3-1.7b-augmented` | 1,72 B | 4.096 (entrenamiento) | No disponible | Hugging Face | SFT de parámetros completos sobre Qwen3-1.7B con datos de *tool deference* |
| `Qwen/Qwen3-1.7B` | 1,72 B | Contexto nativo de Qwen3 (no declarado aquí) | Licencia de Qwen3 (no verificada en esta ficha) | Hugging Face | Modelo base sin ajuste de *tool deference* |
| `Tool-Deference/Qwen3-1.7B-SFT-Augmented-Tool-Use` | 1,72 B | 4.096 (entrenamiento) | No disponible | Hugging Face | Checkpoint del proyecto original con el que se relaciona el modelo |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Qwen3-1.7B, hereda los sesgos del modelo base, que no se detallan.
- Riesgo de alucinación: no se han publicado evaluaciones; el propósito del ajuste es precisamente estudiar cómo el modelo maneja respuestas erróneas, por lo que su comportamiento ante herramientas corruptas puede ser el objeto de estudio y no una garantía de robustez.
- Limitaciones de contexto o idioma: la longitud máxima de secuencia usada en entrenamiento es de 4.096 tokens; no se declaran idiomas soportados.
- Restricciones de licencia para uso comercial: la licencia no está declarada en los metadatos del Hub, por lo que no se puede asumir uso comercial sin verificar con el autor y con la licencia del modelo base.
- Caveats para producción: el modelo está orientado a investigación sobre *tool deference*; no se han publicado benchmarks, no se distribuyen cuantizaciones y el checkpoint se entrenó con una sola época y 10.000 ejemplos, lo que limita su generalización. Además, la model card original referencia el ID `Tool-Deference/Qwen3-1.7B-SFT-Augmented-Tool-Use`, distinto del ID de este repositorio (`aflah/qwen3-1.7b-augmented`), lo que conviene tener en cuenta al reproducir el ejemplo de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aflah/qwen3-1.7b-augmented
- Dataset de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-augmented
- Repositorio de código del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Colección del proyecto: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
