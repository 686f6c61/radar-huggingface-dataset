# jaya6400/nookshift-qwen3-4b-lora

## Resumen

NookShift Qwen3 4B LoRA es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario jaya6400. Su propósito declarado es la planificación estructurada de ediciones de diseño de interiores ("structured interior-design edit planning"), es decir, generar instrucciones o planes de edición sobre imágenes o descripciones de espacios interiores. No se trata de un modelo completo, sino de un adaptador que debe cargarse junto al modelo base Qwen3-4B-Instruct-2507.

El adaptador se ha entrenado con el framework HALO 1.3.0 sobre hardware NVIDIA H100 en la plataforma Modal, usando el dataset jaya6400/nookshift-dataset y el checkpoint-30 como punto de guardado. La configuración reportada es de 3 épocas con LoRA. El repositorio ocupa 0,3 GB, coherente con un adaptador de bajo rango y no con pesos completos.

La relevancia de esta ficha es limitada: se trata de un artefacto muy específico, con cero descargas, sin licencia declarada y sin información sobre idiomas, benchmarks o evaluación. Resulta útil como ejemplo de adaptación de un modelo instruct de 4B a una tarea vertical concreta, pero no debe considerarse un modelo de propósito general ni un candidato para producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (base Qwen3-4B-Instruct-2507) |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3-4B tiene aproximadamente 4 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base, no confirmada) |
| Tipos de cuantizacion | No disponible; al ser un adaptador PEFT, la cuantizacion depende del despliegue del modelo base |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Framework de entrenamiento | HALO 1.3.0 |
| Dataset de entrenamiento | jaya6400/nookshift-dataset |
| Checkpoint | checkpoint-30 |
| Epocas | 3 |
| Hardware de entrenamiento | NVIDIA H100 en Modal |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de aproximadamente 4 mil millones de parámetros con ajuste instructivo. El adaptador en sí es un LoRA de bajo rango gestionado mediante la librería PEFT, por lo que no redefine la arquitectura del modelo base: añade matrices de bajo rango en determinadas capas para especializar el comportamiento hacia la tarea de planificación de ediciones de interiorismo.

El entrenamiento se realizó con HALO 1.3.0 sobre GPUs NVIDIA H100 en Modal, durante 3 épocas, y el artefacto publicado corresponde al checkpoint-30. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset jaya6400/nookshift-dataset, el rango LoRA, el alpha, la tasa de aprendizaje ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del propio ajuste LoRA.

## Capacidades

- Generación de texto orientada a la planificación estructurada de ediciones de diseño de interiores, según el propósito declarado por el autor.
- Hereda las capacidades del modelo base Qwen3-4B-Instruct-2507 en la medida en que el ajuste LoRA no las degrade; no se documenta el grado de retención.
- Soporte de tool calling o function calling: no documentado para el adaptador; depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado para el adaptador.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no documentadas; el adaptador es de generación de texto y no se declara visión, aunque la tarea de interiorismo suele implicar imágenes.

## Casos de uso

- Planificación de reformas de interiores: el adaptador puede generar planes de edición estructurados (cambios de mobiliario, colores, distribución) a partir de una descripción textual del espacio, que es exactamente la tarea para la que fue ajustado.
- Asistencia a estudios de diseño: integrado en una herramienta interna, puede producir borradores de propuestas de edición que un diseñador revisa y refina, reduciendo el tiempo de iteración inicial.
- Generación de variantes de propuesta: dado un mismo espacio descrito, el modelo puede producir distintas alternativas de plan de edición (estilo minimalista, nórdico, industrial) para comparación.
- Preprocesamiento en pipelines de renderizado: el plan estructurado generado puede servir como entrada intermedia para un motor de renderizado o un sistema de edición de imágenes, actuando como capa de razonamiento textual.
- Prototipado rápido de asistentes de decoración: para demos o pruebas de concepto de chatbots de interiorismo, el adaptador ofrece un comportamiento especializado sin necesidad de entrenar desde cero.
- Investigación sobre ajuste LoRA vertical: sirve como caso de estudio reproducible de cómo especializar un modelo instruct de 4B con HALO y un dataset propio para una tarea de nicho.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador pesa 0,3 GB; el modelo base Qwen3-4B-Instruct-2507 debe cargarse adicionalmente y es el que determina los requisitos reales.
- VRAM estimada para el modelo base en precisión completa (fp16/bf16): aproximadamente 8 GB solo para pesos, más overhead de activaciones y caché KV.
- VRAM estimada con cuantización de 8 bits: en torno a 5-6 GB; con 4 bits: en torno a 3-4 GB, dependiendo del backend.
- GPU recomendadas para servicio: A100, H100 o L40S para throughput alto; RTX 4090 o RTX 3090 son suficientes para inferencia en fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16 y en tarjetas con 6 GB o más usando cuantización de 4 bits, siempre que el backend soporte la carga combinada de base + adaptador.
- Opciones de despliegue: vLLM y TGI con soporte de adaptadores LoRA, transformers + peft para uso directo, y llama.cpp/Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NookShift Qwen3 4B LoRA | Adaptador sobre base de ~4B | No disponible | LoRA especializado en interiorismo | No disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 | ~4B | No disponible en esta ficha | Modelo instruct generalista | No disponible en esta ficha | Hugging Face (modelo base) |
| Adaptadores LoRA verticales de la comunidad | Variable | Variable | LoRA de nicho | Habitualmente variable | Hugging Face |

La comparación relevante es contra el propio modelo base: el adaptador solo aporta valor si la especialización en planificación de interiores compensa la posible pérdida de generalidad. Frente a otros adaptadores LoRA de la comunidad, la diferencia principal es el dominio (interiorismo) y la falta de documentación sobre evaluación.

## Limitaciones y advertencias

- No hay licencia declarada, lo que impide determinar si el uso comercial está permitido; debe contactarse con el autor antes de cualquier despliegue en producción.
- No se documentan idiomas soportados; el comportamiento en castellano no está verificado.
- No se publican benchmarks ni evaluación cualitativa, por lo que el rendimiento real en la tarea declarada es desconocido.
- El adaptador es de nicho y puede degradar capacidades generales del modelo base si se usa fuera del dominio de interiorismo.
- Riesgo de alucinación inherente a los modelos de 4B, especialmente en planes de edición con restricciones físicas o de medidas.
- Cero descargas y un solo like en el momento de la consulta: no hay evidencia de uso comunitario ni de validación externa.
- La información de entrenamiento es mínima (sin rango LoRA, alpha, learning rate ni composición del dataset), lo que dificulta la reproducibilidad.
- Al ser un adaptador PEFT, requiere el modelo base Qwen3-4B-Instruct-2507 y un backend compatible; no es un artefacto autónomo.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/jaya6400/nookshift-qwen3-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/jaya6400/nookshift-dataset
