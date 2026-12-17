# aflah/qwen2.5-1.5b-augmented

## Resumen

`qwen2.5-1.5b-augmented` es un ajuste fino supervisado (SFT) de parámetros completos en BF16 sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct`, publicado por el usuario `aflah` en Hugging Face. El objetivo del ajuste es reforzar el comportamiento de llamada a herramientas (tool calling) y, en particular, la gestión de respuestas erróneas de herramientas, mediante un subconjunto de 10.000 ejemplos de `allenai/Dolci-Instruct-SFT-Tool-Use` ampliado con 1.608 aumentaciones de respuestas incorrectas de herramienta.

El modelo conserva la arquitectura y el tamaño del Qwen2.5-1.5B-Instruct original (1.543.714.304 parámetros en BF16, unos 3,1 GB en el repositorio), por lo que hereda su ventana de contexto y su tokenizador, aunque la model card no detalla esos valores. Es relevante para desarrolladores que necesitan un modelo pequeño, desplegable en GPU de consumo, con mejor tolerancia a fallos en flujos agénticos donde las herramientas devuelven errores o datos inesperados.

El repositorio incluye el checkpoint consolidado en safetensors, el tokenizador y la plantilla de chat, lo que facilita su carga directa con `transformers` y su uso en endpoints compatibles con text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | bf16 (checkpoint publicado); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-generation |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Dataset de ajuste | allenai/Dolci-Instruct-SFT-Tool-Use (subconjunto de 10.000 ejemplos + 1.608 aumentaciones) |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura transformer decoder-only de Qwen2.5-1.5B-Instruct, sin cambios estructurales: el ajuste es de parámetros completos en precisión BF16 sobre el checkpoint instruct original. No se introduce ninguna innovación arquitectónica propia; el valor añadido está en el procedimiento de ajuste.

El entrenamiento se realizó durante una época sobre un subconjunto de 10.000 ejemplos de `allenai/Dolci-Instruct-SFT-Tool-Use`, al que se añadieron 1.608 aumentaciones consistentes en respuestas incorrectas de herramienta (wrong-tool-response augmentations), es decir, ejemplos donde la herramienta devuelve un resultado erróneo y el modelo debe reaccionar de forma adecuada. Los hiperparámetros documentados son: longitud de secuencia 4.096, tamaño de lote efectivo 16, tasa de aprendizaje 1e-5, sin empaquetado de secuencias (no sequence packing) y FlashAttention 2. No se menciona uso de RLHF, DPO ni otras etapas posteriores al SFT.

## Capacidades

- Generación de texto conversacional en formato chat, con plantilla de chat incluida en el repositorio.
- Llamada a herramientas (tool calling) y function calling, reforzada específicamente mediante el ajuste.
- Gestión de respuestas erróneas o inesperadas de herramientas (tool deference), gracias a las 1.608 aumentaciones de respuestas incorrectas.
- Razonamiento multi-paso orientado a agentes, en la medida en que el modelo base lo soporta y el dataset de ajuste lo refuerza.
- Capacidades heredadas del modelo base Qwen2.5-1.5B-Instruct (generación de código, matemáticas básicas, comprensión lectora), aunque la model card no las detalla ni las cuantifica.
- Capacidades multilingües: no disponibles explícitamente; dependen del modelo base.
- No se documentan modos especiales como thinking mode, visión o audio.

## Casos de uso

- Agentes conversacionales con herramientas: el ajuste refuerza la llamada a funciones y la recuperación ante errores, por lo que el modelo es adecuado para asistentes que consultan APIs, bases de datos o servicios externos y deben reintentar o reformular cuando una herramienta falla.
- Automatización de atención al cliente con integración de backend: el modelo puede decidir cuándo invocar una herramienta (consulta de pedido, estado de ticket) y manejar respuestas de error sin romper la conversación, gracias al entrenamiento específico en respuestas incorrectas.
- Pipelines de automatización de tareas (RPA con LLM): para orquestar acciones encadenadas donde cada paso depende del resultado de una herramienta previa, con tolerancia a fallos documentada en el ajuste.
- Prototipado rápido en GPU de consumo: con 1,5 mil millones de parámetros en BF16 (unos 3 GB de pesos), el modelo cabe en tarjetas de gama media y permite iterar sobre flujos agénticos sin infraestructura dedicada.
- Evaluación de estrategias de tool deference: útil como referencia para investigar cómo se comportan modelos pequeños ante respuestas erróneas de herramientas, dado que el dataset de aumentación está documentado.
- Despliegue en entornos con requisitos de baja latencia: el tamaño reducido permite servir el modelo con vLLM o TGI en una sola GPU, con tiempos de respuesta bajos para tareas de clasificación de intención y selección de herramienta.
- Generación de código asistida con ejecución de herramientas: el modelo puede proponer código y llamar a un intérprete o linter como herramienta, aprovechando la ventana de contexto heredada del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 4 y 6 GB según longitud de contexto y tamaño de lote.
- Cuantización: el repositorio solo publica BF16; para reducir VRAM sería necesario cuantizar externamente (por ejemplo, a 8 bits o 4 bits con herramientas de la comunidad), sin garantía de calidad documentada.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para BF16; RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4, A100 y H100 son suficientes con holgura.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en BF16; con cuantización externa podría caber en 6 GB.
- Opciones de despliegue: `transformers` (librería declarada), text-generation-inference (el repositorio está marcado como compatible con endpoints), y previsiblemente vLLM, llama.cpp u Ollama tras conversión a GGUF, aunque no está documentado por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aflah/qwen2.5-1.5b-augmented | 1,54 B | no disponible (heredado del base) | SFT en tool calling con aumentación de errores | no disponible | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens (según documentación del modelo base) | Instruct generalista | Apache 2.0 (según documentación del modelo base) | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens (según documentación del modelo base) | Instruct generalista | Apache 2.0 (según documentación del modelo base) | Hugging Face |
| Llama-3.2-1B-Instruct | 1,24 B | 128.000 tokens (según documentación del modelo base) | Instruct generalista | Llama 3.2 Community License | Hugging Face |

Nota: los datos de contexto y licencia de los modelos comparables provienen de la documentación pública de sus respectivos modelos base y no de la información proporcionada para este modelo; se incluyen como referencia orientativa.

## Limitaciones y advertencias

- La model card no especifica la licencia del ajuste; antes de un uso comercial es necesario verificar la licencia del modelo base Qwen2.5-1.5B-Instruct y la del dataset `allenai/Dolci-Instruct-SFT-Tool-Use`.
- No se documentan idiomas soportados; el comportamiento multilingüe depende íntegramente del modelo base y no ha sido evaluado tras el ajuste.
- No hay benchmarks publicados, por lo que no se puede cuantificar la mejora en tool calling ni el posible deterioro en otras capacidades tras el SFT.
- El ajuste se realizó durante una sola época sobre 10.000 ejemplos más aumentaciones; existe riesgo de sobreajuste al formato específico del dataset y de degradación de capacidades generales no cubiertas por el mismo.
- Riesgo de alucinación inherente a modelos de 1,5 B parámetros; el ajuste en tool calling no elimina este riesgo en respuestas libres.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.
- La ventana de contexto no está documentada en la model card; debe consultarse la del modelo base para planificar despliegues con prompts largos.
- No se documenta el proceso de aumentación de respuestas incorrectas (cómo se generaron, qué tipos de error cubren), lo que limita la reproducibilidad del ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/aflah/qwen2.5-1.5b-augmented
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de ajuste: https://huggingface.co/datasets/allenai/Dolci-Instruct-SFT-Tool-Use
