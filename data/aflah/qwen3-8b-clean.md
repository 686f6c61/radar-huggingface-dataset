# aflah/qwen3-8b-clean

## Resumen

`aflah/qwen3-8b-clean` es un ajuste fino supervisado (SFT) de parámetros completos en precisión BF16 sobre el modelo base `Qwen/Qwen3-8B` de Alibaba. El autor, `aflah`, ha entrenado el modelo sobre el subconjunto limpio de 10.000 ejemplos de la colección `allenai/Dolci-Instruct-SFT-Tool-Use`, orientado específicamente a la llamada a herramientas (tool calling) y a la deferencia de herramientas (tool deference).

El modelo conserva la arquitectura y el tamaño del Qwen3-8B original (8.190.735.360 parámetros), por lo que hereda su ventana de contexto y sus capacidades generales, pero especializa el comportamiento conversacional hacia la invocación estructurada de funciones. Es relevante para desarrolladores que necesitan un modelo de 8B con buen comportamiento en tool calling sin tener que recurrir a modelos mucho más grandes, y que puedan desplegarlo en hardware de consumo o en una única GPU de datacenter.

El repositorio ocupa 16,4 GB e incluye el checkpoint consolidado en safetensors, el tokenizador y la plantilla de chat. No se han publicado datos de benchmarks ni detalles sobre la licencia en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-8B; detalles internos no disponibles) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha; el entrenamiento usó secuencia de 4.096 tokens |
| Tipos de cuantizacion | BF16 en el checkpoint publicado; cuantizaciones adicionales no disponibles |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-8B`, un transformer denso de 8.190.735.360 parámetros. El ajuste fino fue de parámetros completos en BF16, con una sola época, longitud de secuencia de 4.096 tokens, tamaño de lote efectivo de 16, tasa de aprendizaje de 1e-5, sin empaquetado de secuencias (no sequence packing) y con FlashAttention 2.

El conjunto de datos empleado es el subconjunto limpio de 10.000 ejemplos de `allenai/Dolci-Instruct-SFT-Tool-Use`, centrado en instrucciones con uso de herramientas. No se indica en la información disponible si hubo etapas de RLHF, DPO u otras técnicas de alineación posteriores al SFT, ni el número total de tokens de entrenamiento más allá de la combinación de 10.000 ejemplos por una época.

## Capacidades

- Generación de texto conversacional en formato chat, con plantilla de chat incluida en el repositorio.
- Llamada a herramientas (tool calling) y función calling, especialidad principal del ajuste.
- Deferencia de herramientas (tool deference): el modelo está entrenado para reconocer cuándo debe delegar en una herramienta en lugar de responder por sí mismo.
- Razonamiento multi-paso y uso de agentes, heredado del modelo base y reforzado por el dataset de tool use.
- Capacidades multilingües: no disponibles en la información proporcionada (el modelo base Qwen3-8B es multilingüe, pero no se detalla en esta ficha).
- Modo de pensamiento (etiquetas think): no disponible en la información proporcionada; el modelo base Qwen3-8B lo soporta, pero no se confirma su preservación tras el ajuste.
- Generación de código y matemáticas: heredadas del modelo base, sin datos específicos publicados para este ajuste.

## Casos de uso

- Agentes conversacionales con herramientas: el modelo puede decidir cuándo invocar una función externa (búsqueda, cálculo, API) y cuándo responder directamente, gracias al entrenamiento específico en tool deference sobre 10.000 ejemplos de Dolci.
- Automatización de atención al cliente con integración de sistemas: permite gestionar conversaciones multi-turno donde el modelo consulta bases de datos o sistemas de ticketing mediante function calling, con la plantilla de chat incluida para integración directa en transformers.
- Pipelines de CI/CD con acciones estructuradas: el modelo puede emitir llamadas a funciones para ejecutar comandos o consultar estado de builds, integrándose en flujos donde se requiere salida estructurada y no texto libre.
- Asistentes de desarrollo con acceso a herramientas: al soportar tool calling, puede conectarse a herramientas de búsqueda de código, ejecución de tests o consulta de documentación dentro de un IDE o agente de código.
- Enrutamiento de consultas en sistemas RAG: el modelo puede decidir si responde con conocimiento propio o delega en un recuperador o calculadora, reduciendo alucinaciones en dominios donde se dispone de herramientas verificables.
- Despliegue en hardware limitado con fines de evaluación: al ser un modelo de 8B en BF16 (16,4 GB de repositorio), puede servirse en una única GPU de 24 GB con cuantización o en GPUs de datacenter, lo que facilita prototipado de agentes antes de escalar a modelos mayores.
- Investigación sobre SFT de tool use: el repositorio documenta hiperparámetros concretos (1 época, lr 1e-5, batch 16, seq 4.096, FlashAttention 2), lo que lo convierte en una referencia reproducible para estudiar el efecto del ajuste sobre el comportamiento de llamada a herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,4 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, se recomienda una GPU de 24 GB o superior para secuencias largas.
- VRAM estimada con cuantización de 8 bits: alrededor de 8-9 GB para pesos, más overhead; viable en GPUs de 12-16 GB.
- VRAM estimada con cuantización de 4 bits: alrededor de 4-5 GB para pesos, más overhead; viable en GPUs de consumo de 8-12 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para producción en BF16; RTX 4090 (24 GB) para BF16 con secuencias moderadas; RTX 3090/4080 para cuantización 8 bits; RTX 3060 12 GB o similar para cuantización 4 bits.
- Opciones de despliegue: transformers (formato nativo del repositorio), text-generation-inference (etiqueta `text-generation-inference` presente), endpoints compatibles (etiqueta `endpoints_compatible`), vLLM, llama.cpp u Ollama tras conversión a GGUF (no se proporcionan pesos GGUF en el repositorio).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aflah/qwen3-8b-clean | 8,19B | no disponible (entrenado a 4.096) | SFT en tool use (Dolci 10K) | no disponible | Hugging Face |
| Qwen/Qwen3-8B | 8,19B | no disponible en esta ficha | Modelo base generalista | no disponible en esta ficha | Hugging Face |
| Modelos 8B con tool calling de otros proveedores | ~7-9B | variable | Generalista con tool calling | variable | Hugging Face / APIs |

La comparación directa con alternativas concretas no está disponible en la información proporcionada; el único comparable documentado es el propio modelo base `Qwen/Qwen3-8B`, del que este ajuste hereda arquitectura y tamaño y sobre el que especializa el comportamiento de tool calling.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Qwen3-8B, hereda los sesgos del modelo base y del dataset Dolci, no evaluados en esta ficha.
- Riesgo de alucinación: no se han publicado evaluaciones; el ajuste en tool use puede reducir alucinaciones cuando hay herramientas disponibles, pero no hay datos que lo confirmen.
- Limitaciones de contexto o idioma: la longitud de contexto efectiva no está documentada en la ficha; el entrenamiento usó secuencias de 4.096 tokens, por lo que el comportamiento más allá de esa longitud no está garantizado. Los idiomas soportados no están documentados.
- Restricciones de licencia: la licencia no está disponible en la información proporcionada; antes de uso comercial es imprescindible verificar la licencia del modelo base `Qwen/Qwen3-8B` y la del dataset `allenai/Dolci-Instruct-SFT-Tool-Use`.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados ni evaluación independiente; se recomienda validación propia antes de desplegarlo. El repositorio ocupa 16,4 GB, lo que implica requisitos de almacenamiento y transferencia considerables. No se incluyen pesos cuantizados (GGUF, AWQ, GPTQ) en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/aflah/qwen3-8b-clean
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/Dolci-Instruct-SFT-Tool-Use
