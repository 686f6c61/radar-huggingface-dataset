# abacusai/Smaug-gemma-4-12B-it-faithful-MLX-8bit

## Resumen

Smaug-gemma-4-12B-it-faithful-MLX-8bit es una build cuantizada a 8 bits para Apple MLX de Smaug-gemma-4-12B-it-faithful, un modelo multimodal de 12B de Abacus.AI derivado de google/gemma-4-12B-it. La particularidad del modelo es la incorporación de DIAL (Dynamic Inference-Time Activation Levels), un mecanismo que fija un pequeño conjunto de niveles de activación que modifican el comportamiento del modelo sin necesidad de fine-tuning, adaptadores ni system prompts, y que aquí viene fusionado directamente en los pesos.

El objetivo declarado es la fidelidad factual: la model card reporta una tasa de alucinación HHEM de Vectara del 3,68% al 0,50% en el conjunto público, medido con los pesos bf16 del repositorio principal. Esta build MLX de 8 bits obtiene un 0,70% (7 de 1006) en el mismo conjunto. Es relevante ahora porque permite ejecutar esos pesos en Macs con Apple silicon (y, según el autor, también con MLX sobre GPU NVIDIA en Linux), manteniendo el pipeline image-text-to-text y las capacidades conversacionales del modelo base.

Además de esta build, Abacus.AI publica variantes MLX de 4 bits (6,80 GB), builds GGUF para llama.cpp, Ollama y LM Studio, y la versión bf16 de referencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | gemma4_unified (configuración `gemma4_unified`, pipeline image-text-to-text); detalles de layering no disponibles |
| Parámetros totales | no disponible (el nombre indica 12B; el autor marca los parámetros como no verificados) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8 bits, cuantización afín con group size 64; pesos de visión mantenidos en bf16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 12,8 GB; 12,76 GB de pesos para la build de 8 bits); biblioteca mlx |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it y se modificó mediante DIAL (Dynamic Inference-Time Activation Levels), descrito por Abacus.AI como un archivo pequeño de niveles de activación que altera el comportamiento del modelo sin fine-tune, adaptador ni system prompt. En esta versión, ese DIAL está fusionado en los pesos, de modo que el comportamiento "faithful" queda activo por defecto y sin coste de prompt adicional.

No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, procesos de RLHF o DPO, ni de innovaciones adicionales de arquitectura más allá de la propia integración DIAL. La cuantización se realizó desde los pesos bf16 del repositorio principal con mlx-vlm 0.8.6 y MLX 0.33.0, en 8 bits con cuantización afín de group size 64, dejando los pesos de visión en bf16.

## Capacidades

- Generación de texto y capacidad conversacional multi-turno.
- Razonamiento multimodal image-text-to-text: acepta imágenes junto con texto en la entrada.
- Modo thinking configurable, con opción de desactivarlo (`--no-enable-thinking`). La model card indica que el ajuste con thinking desactivado es el que produce las cifras destacadas; no se citan etiquetas think concretas en el texto.
- Tool calling / function calling: el autor confirma que la build respondió a una petición de tool call en sus tests.
- Fidelidad factual reforzada frente a la alucinación mediante DIAL (HHEM 0,50% en bf16, 0,70% en esta build de 8 bits).
- Multilingüe: no disponible (no se especifican idiomas).
- Código, matemáticas y razonamiento avanzado: no disponible en la información proporcionada.

## Casos de uso

- Resumen y QA anclado a un documento: el modelo está diseñado para ceñirse al texto de origen, con una tasa de alucinación HHEM del 0,70% en esta build, adecuado para resúmenes de contratos, informes o soporte donde no se admiten invenciones.
- Respuesta a preguntas grounded con una sola pasada: combinar thinking desactivado con DIAL reduce latencia y alucinación sin necesidad de prompt engineering de formato, útil en pipelines de RAG que exigen respuestas fieles a los fragmentos recuperados.
- Asistentes multimodal en Mac: análisis de capturas, documentos escaneados o fotos en flujos locales en Apple silicon usando mlx-vlm, sin depender de inferencia en la nube.
- Servidores locales compatibles con OpenAI: `mlx_vlm.server` expone una API compatible con OpenAI, lo que permite integrarlo en herramientas existentes (clientes de chat, orquestadores de agentes) en entornos internos.
- Agentes con tool calling: la build respondió a peticiones de tool call en los tests del autor, por lo que puede integrarse en flujos con herramientas (búsqueda, consulta de bases de datos) donde el diálogo multi-turno sea frecuente.
- Evaluación y prototipado de DIAL: comparar comportamiento con y sin thinking, o con otras builds (4 bits, GGUF, bf16), para caracterizar la relación entre cuantización y tasa de alucinación antes de desplegar.
- Investigación en cuantización: como referencia de una pipeline reproducible (mlx-vlm 0.8.6, MLX 0.33.0, 8-bit afín group size 64) para estudiar el impacto de la cuantización en modelos con DIAL fusionado.

## Benchmarks y rendimiento

| Métrica | Valor | Condiciones |
|---|---|---|
| HHEM hallucination rate (conjunto público de Vectara) | 3,68% → 0,50% | Pesos bf16 del repositorio principal; medición propia de Abacus.AI; thinking desactivado |
| HHEM hallucination rate | 0,70% (7 de 1006) | Esta build MLX 8 bits, mismo conjunto público y thinking desactivado |
| Tool calling | respondió correctamente | Test del autor en los pesos de esta build |
| Entrada con imagen | respondió correctamente | Test del autor en los pesos de esta build |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible. La model card remite a la card del repositorio principal para el detalle completo de resultados.

## Requisitos de hardware

- VRAM/RAM estimada: los pesos de esta build ocupan 12,76 GB; el pico de memoria medido por el autor en una prueba corta fue de 12,869 GB, y advierten de que con entradas largas aumenta. Para contexto extenso habría que dejar margen adicional.
- GPU recomendadas: MLX se ejecuta en Apple silicon, pero el autor probó esta build en Linux con GPU NVIDIA; no se especifica el modelo de GPU usado. No se da una recomendación explícita de GPU.
- ¿Cabe en GPU de consumo? No disponible: no se publica guía de compatibilidad. Por el tamaño de pesos (12,76 GB) harían falta GPUs con más de esa memoria si se cargan en VRAM, pero el autor no indica modelos concretos.
- Opciones de despliegue: `mlx_vlm.generate` y `mlx_vlm.server` (API compatible con OpenAI); variantes GGUF para llama.cpp, Ollama y LM Studio; build MLX de 4 bits (6,80 GB) para equipos con menos memoria.
- Latencia y throughput: no disponibles. No se publican cifras.
- Compatibilidad: el autor declara que no probó la build en un Mac, y que sí la cargó y respondió a peticiones en Linux con GPU NVIDIA usando MLX.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smaug-gemma-4-12B-it-faithful-MLX-8bit | no disponible (nombre: 12B) | no disponible | HHEM 0,70% en esta build | apache-2.0 | Hugging Face (esta repo) |
| Smaug-gemma-4-12B-it-faithful (bf16) | no disponible (nombre: 12B) | no disponible | HHEM 0,50% | apache-2.0 | Hugging Face |
| Smaug-gemma-4-12B-it-faithful-MLX-4bit | no disponible (nombre: 12B) | no disponible | no disponible | apache-2.0 | Hugging Face |
| Smaug-gemma-4-12B-it-faithful-GGUF | no disponible (nombre: 12B) | no disponible | no disponible | apache-2.0 | Hugging Face |

No se dispone de datos de arquitectura, contexto ni benchmarks de estos modelos comparables, por lo que la tabla se limita a la información disponible en la model card. El DIAL es un mecanismo propio de Abacus.AI y no se indican alternativas comparables en la información disponible.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos conocidos.
- Dado que el punto focal del modelo es la fidelidad, la alucinación está mitigada pero no eliminada: la build de 8 bits reporta un 0,70% frente al 0,50% de los pesos bf16, es decir, una tasa ligeramente superior tras la cuantización.
- Las cifras de referencia se midieron con thinking desactivado; activarlo cambia el comportamiento y no se publican resultados de HHEM para ese ajuste.
- La cuantización de 8 bits puede degradar capacidades más allá de lo medido; no se detallan evaluaciones exhaustivas de la build cuantizada.
- La build no fue probada en Mac, pese a estar orientada a Apple silicon; el autor la validó en Linux con GPU NVIDIA. Quien la despliegue en Mac debe validar su propio entorno.
- La longitud de contexto e idiomas soportados no se especifican; cualquier diseño de producción que dependa de contexto largo debería ir precedido de pruebas empíricas.
- El recuento de parámetros se marca como no verificado, por lo que "12B" procede del nombre del modelo y no de una verificación del autor.
- Licencia apache-2.0 para esta build, pero la card remite a `LICENSE` y `NOTICE` del repositorio principal para avisos adicionales que conviene revisar antes del uso comercial.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/abacusai/Smaug-gemma-4-12B-it-faithful-MLX-8bit
- Repositorio principal (bf16): https://huggingface.co/abacusai/Smaug-gemma-4-12B-it-faithful
- Build MLX 4 bits: https://huggingface.co/abacusai/Smaug-gemma-4-12B-it-faithful-MLX-4bit
- Builds GGUF: https://huggingface.co/abacusai/Smaug-gemma-4-12B-it-faithful-GGUF
- Blog de lanzamiento de DIAL: https://blog.abacus.ai/blog/2027/01/01/introducing-dial-dynamic-inference-time-activation-levels
- Colección DIAL: https://huggingface.co/collections/abacusai/dial-6b353c2f974cf8ff5e4c7860
- Abacus.AI: https://abacus.ai
