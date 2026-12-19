# mirfan899/SmolLM-135M-Instruct-Q4_K_M-GGUF

## Resumen

`mirfan899/SmolLM-135M-Instruct-Q4_K_M-GGUF` es una conversión a formato GGUF con cuantización Q4_K_M del modelo `HuggingFaceTB/SmolLM-135M-Instruct`, un modelo de lenguaje de 134,5 millones de parámetros desarrollado originalmente por Hugging Face. La conversión la ha realizado el usuario `mirfan899` mediante el espacio `gguf-my-repo` de ggml.ai, que automatiza el proceso con llama.cpp.

El modelo resuelve el problema de ejecutar un LLM instructivo en hardware muy limitado: al estar cuantizado a 4 bits con el esquema Q4_K_M, el checkpoint ocupa aproximadamente 0,1 GB, lo que permite inferencia en CPU, en dispositivos móviles o en GPUs de gama baja sin necesidad de VRAM dedicada significativa. Es relevante ahora porque los modelos de menos de 200 millones de parámetros están ganando tracción para tareas de clasificación, enrutamiento, generación corta y prototipado rápido en entornos con restricciones de memoria.

Al tratarse de una conversión de un modelo base ya publicado, las capacidades reales del modelo dependen íntegramente de `SmolLM-135M-Instruct`; esta ficha documenta tanto el artefacto GGUF como las características heredadas del modelo original cuando están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM-135M-Instruct; detalles finos no disponibles en la información proporcionada) |
| Parametros totales | 134.515.008 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de servidor de la model card usa `-c 2048`) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `smollm-135m-instruct-q4_k_m.gguf`) |

## Arquitectura y entrenamiento

El artefacto es una cuantización Q4_K_M de `HuggingFaceTB/SmolLM-135M-Instruct`, generada con llama.cpp a través del espacio `gguf-my-repo` de ggml.ai. La arquitectura subyacente es la del modelo original SmolLM-135M, un transformer decoder-only de 134,5 millones de parámetros; la información proporcionada no detalla el número de capas, dimensiones ocultas ni cabezas de atención.

Los metadatos de la model card indican que el modelo original fue ajustado mediante SFT (etiquetas `alignment-handbook`, `trl`, `sft`) sobre una mezcla de datasets: `Magpie-Align/Magpie-Pro-300K-Filtered`, `bigcode/self-oss-instruct-sc2-exec-filter-50k`, `teknium/OpenHermes-2.5` y `HuggingFaceTB/everyday-conversations-llama3.1-2k`. No se especifica el número total de tokens de entrenamiento, la composición exacta del corpus de preentrenamiento ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá del propio proceso de cuantización Q4_K_M, que reduce el peso a 4 bits por parámetro con bloques de escala mixtos para preservar calidad en capas sensibles.

## Capacidades

- Generación de texto conversacional en inglés, con formato de chat instructivo heredado del modelo base.
- Razonamiento básico y respuesta a instrucciones de un solo turno o multi-turno corto, limitado por el tamaño del modelo.
- Generación de código sencillo, apoyada por el dataset `self-oss-instruct-sc2-exec-filter-50k` usado en el ajuste.
- Capacidades multilingües: solo inglés según los metadatos (`language: en`).
- No se documenta soporte de tool calling ni function calling en la información proporcionada.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- No se documenta visión, audio ni modo de razonamiento extendido (etiquetas think).
- Compatible con endpoints de Hugging Face (etiqueta `endpoints_compatible`) y con llama.cpp vía CLI o servidor.

## Casos de uso

- Prototipado de chatbots ligeros en local: el modelo puede ejecutarse con `llama-cli` o `llama-server` en portátiles sin GPU, usando el archivo GGUF de 0,1 GB para pruebas rápidas de pipelines conversacionales antes de escalar a modelos mayores.
- Enrutamiento y clasificación de consultas: por su tamaño reducido y baja latencia en CPU, es adecuado para decidir a qué modelo o herramienta derivar una petición entrante en un sistema multi-modelo.
- Generación de texto corto en dispositivos con memoria limitada: aplicaciones de escritorio, entornos embebidos o móviles donde no cabe un modelo de 1B o superior y se requiere un asistente básico en inglés.
- Filtrado y etiquetado de datos en pipelines de curación: el modelo puede preclasificar o resumir fragmentos cortos en lotes, aprovechando su bajo coste de inferencia en CPU.
- Educación y experimentación: útil para estudiar el efecto de la cuantización Q4_K_M frente al modelo original en una tarea concreta, comparando salidas con `HuggingFaceTB/SmolLM-135M-Instruct` en precisión completa.
- Servidor HTTP ligero de bajo consumo: `llama-server -c 2048` expone una API compatible con OpenAI para integrar el modelo en demos o tests de integración sin depender de servicios externos.
- Generación de código auxiliar en entornos sin GPU: para autocompletar fragmentos cortos o sugerir líneas en scripts, siempre con revisión humana dado el tamaño del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,1 GB de pesos en Q4_K_M; con overhead de contexto y KV cache, el consumo real ronda unos pocos cientos de MB, aunque no se proporciona una cifra oficial en la información disponible.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecutarse en CPU o en cualquier GPU consumer, incluidas RTX 3060, RTX 4090 o inferiores, sin requisitos de VRAM significativos.
- Cabe en cualquier GPU consumer y también en CPU sin aceleración dedicada.
- Opciones de despliegue: llama.cpp (CLI y servidor, documentado en la model card), y por compatibilidad de formato GGUF, herramientas derivadas como Ollama o llama-cpp-python (no documentadas explícitamente en la información proporcionada). vLLM y TGI no están documentados para este artefacto.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| `mirfan899/SmolLM-135M-Instruct-Q4_K_M-GGUF` | 134,5 M | No disponible | GGUF Q4_K_M | Apache 2.0 | Conversión comunitaria del modelo de Hugging Face |
| `HuggingFaceTB/SmolLM-135M-Instruct` | 134,5 M | No disponible en la información proporcionada | safetensors (original) | Apache 2.0 | Modelo base oficial, precisión completa |
| `HuggingFaceTB/SmolLM-360M-Instruct` | ~360 M | No disponible en la información proporcionada | safetensors / GGUF | Apache 2.0 | Misma familia, mayor capacidad; datos no verificados en la información proporcionada |
| `Qwen2.5-0.5B-Instruct` | ~500 M | No disponible en la información proporcionada | safetensors / GGUF | Apache 2.0 | Alternativa multilingüe de mayor tamaño; datos no verificados en la información proporcionada |

La comparativa con modelos fuera de la información proporcionada se ofrece solo como referencia de categoría; los datos de contexto y rendimiento de esas alternativas deben verificarse en sus respectivas fichas.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües en los metadatos.
- Al tratarse de un modelo de 135 M de parámetros, el riesgo de alucinación es alto y la coherencia en razonamiento multi-paso es limitada.
- La cuantización Q4_K_M introduce pérdida de precisión adicional respecto al modelo original en safetensors; conviene validar la calidad en la tarea concreta antes de usarlo en producción.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento extendido; no debe asumirse su disponibilidad.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar también la licencia y condiciones del modelo base `HuggingFaceTB/SmolLM-135M-Instruct`.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y fue creado y actualizado en la misma fecha; es un artefacto comunitario sin validación extensa.
- La longitud de contexto efectiva no está documentada; el ejemplo de servidor usa 2048 tokens, pero no debe asumirse como límite oficial.
- No apto para tareas que requieran conocimiento factual fiable, matemáticas complejas o generación de código de producción sin revisión humana.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mirfan899/SmolLM-135M-Instruct-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM-135M-Instruct
- Espacio de conversión GGUF: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
