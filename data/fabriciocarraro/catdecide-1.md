# fabriciocarraro/CatDecide-1

## Resumen

CatDecide-1 es un modelo de clasificación de texto derivado de la familia Qwen3, publicado por el usuario fabriciocarraro en Hugging Face. Con 9.094.607.872 parámetros (aproximadamente 9,1 mil millones) y pesos en formato safetensors, el modelo está orientado a tareas de clasificación con especial atención al catalán, el español y el inglés, según los idiomas declarados en su model card. El repositorio tiene un tamaño de 18,2 GB, coherente con un modelo denso de ~9B en precisión de 16 bits.

El modelo se distribuye bajo acceso restringido (gated), lo que obliga a aceptar condiciones en Hugging Face antes de poder descargar los pesos. Esta circunstancia, junto con la ausencia de una licencia declarada y de una pipeline especificada, limita su uso directo en producción sin una revisión previa de los términos de acceso. A fecha de la información disponible acumula 478 descargas y ningún "like".

Su interés principal radica en la combinación de una base Qwen3 con un ajuste orientado a clasificación multilingüe en catalán, español e inglés, un nicho con relativamente pocas alternativas abiertas de este tamaño. No obstante, la información pública es escasa: no se detallan el dataset de entrenamiento, los benchmarks ni los hiperparámetros, por lo que cualquier evaluación debe hacerse empíricamente sobre el caso de uso concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3 (detalle exacto no disponible) |
| Parametros totales | 9.094.607.872 (~9,1B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente BF16/FP16) |
| Idiomas soportados | ca, es, en |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se etiqueta como `qwen3`, lo que indica que parte de la arquitectura de la familia Qwen3 de Alibaba, un transformer decoder-only con atención por softmax y mecanismos habituales de la serie (RoPE, RMSNorm, SwiGLU). El número de parámetros (9,1B) no coincide exactamente con ningún tamaño canónico publicado de Qwen3, por lo que probablemente se trate de un ajuste fino o de una modificación sobre un checkpoint base de dicha familia; no se dispone de confirmación al respecto.

No hay información pública sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni las técnicas de ajuste empleadas para la tarea de clasificación. Tampoco se documentan innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). La model card únicamente declara la tarea de clasificación y los tres idiomas soportados.

## Capacidades

- Clasificación de texto en catalán, español e inglés, según la tarea declarada en el repositorio.
- Procesamiento multilingüe en los tres idiomas indicados, con posible transferencia entre lenguas románicas.
- Generación de texto subyacente heredada de la base Qwen3 (no confirmada explícitamente en la información disponible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión o audio: no disponible.
- Modo thinking explícito: no disponible.

## Casos de uso

- Moderación de contenido en catalán y español: el modelo puede clasificar comentarios o publicaciones en categorías de toxicidad o spam, aprovechando su entrenamiento específico en estas lenguas para reducir falsos negativos frente a modelos entrenados solo en inglés.
- Enrutamiento de tickets de soporte: clasificar consultas entrantes por categoría (facturación, técnico, comercial) en catalán, español o inglés, lo que permite dirigirlas al equipo adecuado con una sola pasada de inferencia.
- Etiquetado de reseñas de producto: asignar sentimiento o temática a reseñas multilingües en comercio electrónico, con un modelo de ~9B que cabe en una GPU de 24 GB en cuantización de 8 bits.
- Clasificación de documentos legales o administrativos: detectar el tipo de documento (contrato, factura, recurso) en entornos donde conviven catalán y español, como administraciones públicas catalanas.
- Filtrado previo en pipelines de datos: clasificar y separar documentos por idioma o temática antes de entrenar otros modelos, usando la salida del clasificador como señal de calidad.
- Análisis de encuestas abiertas: categorizar respuestas de texto libre en encuestas realizadas en Cataluña o España, donde la mezcla de catalán y español es habitual.
- Detección de intención en asistentes conversacionales: clasificar la intención del usuario en un turno previo a la generación de respuesta, reduciendo el coste frente a usar un LLM generativo grande para la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~18,2 GB en FP16/BF16 (coincide con el tamaño del repo); ~9-10 GB en cuantización de 8 bits; ~5-6 GB en cuantización de 4 bits.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para FP16 sin cuantizar; A10G 24 GB, RTX 4090 24 GB o RTX 3090 24 GB para FP16 con margen ajustado o 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) en FP16 con batch pequeño, y en GPUs de 8-12 GB si se cuantiza a 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama para cuantizaciones GGUF (a generar a partir de los safetensors), y Transformers con `accelerate` para prototipado. No se dispone de GGUF oficial en el repositorio.
- Latencia y throughput estimados: no disponibles. Como referencia orientativa para un denso de ~9B en una RTX 4090 en FP16, cabría esperar decenas de clasificaciones por segundo con batch, pero no hay medición publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CatDecide-1 | ~9,1B | no disponible | ca, es, en | no disponible | gated en HF |
| Qwen3 (base, familia) | 8B / 14B / etc. | hasta 128K en versiones publicadas | multilingüe amplio | Apache 2.0 en la mayoría de variantes | abierta en HF |
| BSC-LT/roberta-base-ca | ~125M | 512 tokens | ca | Apache 2.0 | abierta en HF |
| MarIA (BSC) | ~355M | 512 tokens | es | Apache 2.0 | abierta en HF |

La comparación con Qwen3 base es la más directa por herencia arquitectónica, pero CatDecide-1 no declara licencia ni contexto, lo que dificulta una comparación rigurosa. Frente a clasificadores encoder pequeños como RoBERTa-ca o MarIA, CatDecide-1 ofrece mucha más capacidad pero con un coste de inferencia órdenes de magnitud superior; la elección depende de si la tarea requiere comprensión profunda o basta con un encoder ligero.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial libre; es imprescindible contactar con el autor o revisar las condiciones del acceso gated antes de desplegarlo en producción.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que puede añadir fricción en pipelines automatizados y en entornos corporativos.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en las tareas de clasificación declaradas.
- Riesgo de alucinación: al derivar de un modelo generativo, puede producir salidas no válidas si se usa fuera del formato de clasificación previsto.
- Contexto desconocido: se desconoce la ventana máxima, lo que impide planificar el truncado de documentos largos.
- Idiomas limitados a ca, es, en: el rendimiento en otras lenguas (gallego, euskera, portugués) no está garantizado.
- Sesgos: no hay documentación sobre sesgos de género, origen o ideología en los datos de ajuste.
- Madurez: 478 descargas y 0 likes sugieren un modelo poco validado por la comunidad; conviene evaluarlo en un conjunto de validación propio antes de confiar en él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fabriciocarraro/CatDecide-1
- Familia Qwen3 (referencia de la base): https://huggingface.co/Qwen
- Repositorio oficial de Qwen: https://github.com/QwenLM/Qwen3
