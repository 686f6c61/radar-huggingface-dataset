# aflah/qwen3-0.6b-clean

## Resumen

`qwen3-0.6b-clean` es un ajuste fino supervisado (SFT) de parámetros completos en BF16 del modelo base Qwen/Qwen3-0.6B, publicado por el usuario aflah en Hugging Face. El modelo se ha entrenado sobre un subconjunto limpio de 10 000 ejemplos del dataset allenai/Dolci-Instruct-SFT-Tool-Use, con el objetivo explícito de mejorar el comportamiento de llamada a herramientas (tool calling) y la deferencia a herramientas en un modelo de tamaño reducido.

Se trata de un transformer denso de aproximadamente 596 millones de parámetros (0,6 B), con una ventana de contexto derivada del modelo base Qwen3-0.6B. Su relevancia radica en que demuestra que un modelo por debajo de mil millones de parámetros puede especializarse en tool calling mediante SFT de parámetros completos, lo que lo hace desplegable en hardware muy modesto (incluso GPU de consumo o CPU con cuantización).

El repositorio contiene el checkpoint consolidado en formato Hugging Face (safetensors) junto con el tokenizer y la plantilla de chat. No se han publicado resultados de benchmarks ni detalles adicionales sobre licencia o idiomas soportados más allá de los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Qwen3-0.6B) |
| Parametros totales | 596.049.920 (~0,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-0.6B; el entrenamiento usó longitud de secuencia 4.096) |
| Tipos de cuantizacion | BF16 en el checkpoint publicado; cuantizaciones adicionales (GGUF, INT8, etc.) no disponibles en el repo |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (Hugging Face Transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer denso de ~596 M de parámetros. Sobre esa base se realizó un ajuste fino supervisado de parámetros completos en precisión BF16, sin congelar capas. El entrenamiento empleó una época sobre el subconjunto "clean" de 10 000 ejemplos del dataset allenai/Dolci-Instruct-SFT-Tool-Use, con longitud de secuencia 4.096, tamaño de batch efectivo 16, tasa de aprendizaje 1e-5, sin empaquetado de secuencias (no sequence packing) y con FlashAttention 2.

No se documenta en la información disponible el uso de RLHF, DPO u otras fases de alineación posteriores al SFT, ni la composición detallada del dataset más allá de su origen en Dolci-Instruct-SFT-Tool-Use. Tampoco se describen innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). El foco del ajuste es el comportamiento de tool calling y la deferencia a herramientas, según las etiquetas del repositorio.

## Capacidades

- Generación de texto conversacional en formato chat (incluye plantilla de chat en el repo).
- Llamada a herramientas (tool calling) y function calling, especialidad principal del ajuste.
- Deferencia a herramientas (tool deference): el modelo está entrenado para reconocer cuándo debe delegar en una herramienta en lugar de responder por sí mismo.
- Razonamiento multi-paso orientado a uso de herramientas, dentro de las capacidades heredadas del modelo base.
- Generación de código y matemáticas básicas: capacidades heredadas de Qwen3-0.6B, no reforzadas específicamente en este ajuste.
- Capacidades multilingües: no disponibles como dato explícito; dependen del modelo base.
- No se documenta soporte de visión, audio ni modo de razonamiento extendido (etiquetas think) en la información proporcionada.

## Casos de uso

- Agentes de tool calling en local: el modelo puede integrarse en un bucle de agente que recibe herramientas definidas en JSON Schema y decide cuándo invocarlas, aprovechando el ajuste específico sobre Dolci-Instruct-SFT-Tool-Use. Es adecuado porque el SFT se centró precisamente en ese comportamiento.
- Asistentes de atención al cliente con derivación a herramientas: el modelo puede gestionar conversaciones multi-turno y delegar en funciones externas (consulta de pedidos, estado de cuenta) gracias a su entrenamiento en deferencia a herramientas, con la ventaja de ejecutarse en hardware muy reducido.
- Enrutamiento de consultas en pipelines RAG: usar el modelo como clasificador/planificador que decide qué herramienta de recuperación invocar antes de pasar la consulta a un modelo mayor, reduciendo coste y latencia.
- Automatización de tareas de escritorio o CLI: integrado en un agente que expone comandos como herramientas, el modelo puede encadenar llamadas simples (listar ficheros, ejecutar consultas) en entornos con recursos limitados.
- Prototipado y experimentación académica: sirve como banco de pruebas para estudiar SFT de parámetros completos en modelos sub-1B y comparar el efecto del subconjunto "clean" frente al dataset completo.
- Despliegue en edge o CPU: al ser un modelo de ~0,6 B en BF16 (≈1,2 GB de pesos), puede ejecutarse en portátiles o servidores sin GPU mediante cuantización, para tareas de tool calling de baja latencia.
- Evaluación de pipelines de function calling: usar el modelo como baseline ligero para validar esquemas de herramientas y plantillas de chat antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,2 GB de pesos más overhead de activaciones y KV cache; en la práctica, entre 2 y 4 GB según longitud de contexto y batch.
- VRAM estimada con cuantización de 8 bits: alrededor de 0,6-1 GB de pesos; con 4 bits, alrededor de 0,3-0,5 GB.
- GPU recomendadas: cualquier GPU con ≥4 GB de VRAM es suficiente en BF16 (RTX 3050, RTX 4060, T4, L4). En GPU de datacenter (A100, H100) el modelo queda infrautilizado; son más adecuadas para servir muchas réplicas o batches grandes.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más en BF16 y en tarjetas con 2-4 GB usando cuantización.
- Opciones de despliegue: Hugging Face Transformers (librería declarada en el repo), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en los metadatos), y previsiblemente llama.cpp/Ollama/vLLM tras convertir los pesos a GGUF o al formato requerido, aunque no se distribuyen cuantizaciones en el repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aflah/qwen3-0.6b-clean | ~0,6 B | no disponible (base Qwen3-0.6B) | SFT en tool calling (Dolci 10K) | no disponible | Hugging Face, safetensors |
| Qwen/Qwen3-0.6B | ~0,6 B | no disponible en esta ficha | Modelo base generalista | no disponible en esta ficha | Hugging Face |
| Modelos sub-1B de la familia Qwen3 (p. ej. variantes oficiales) | ~0,6 B | no disponible | Generalista con soporte de tool calling | no disponible | Hugging Face |

La comparativa cuantitativa de rendimiento no está disponible porque el autor no ha publicado benchmarks. Frente al modelo base Qwen3-0.6B, la diferencia principal es el ajuste específico en tool calling y deferencia a herramientas sobre el subconjunto limpio de Dolci, a costa de un posible estrechamiento de capacidades generales.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar de Qwen3-0.6B y de un dataset de instrucciones, puede heredar sesgos del modelo base y del dataset Dolci.
- Riesgo de alucinación: presente como en cualquier modelo de 0,6 B; el ajuste en tool calling no elimina la posibilidad de invocar herramientas inexistentes o con argumentos incorrectos.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados en el repo; el entrenamiento usó secuencias de 4.096 tokens, por lo que el comportamiento más allá de esa longitud no está garantizado.
- Restricciones de licencia: la licencia no está declarada en la información disponible, lo que impide confirmar si se permite uso comercial; debe verificarse antes de producción.
- Caveats de producción: el modelo tiene 0 descargas y 0 likes en el momento de la consulta y no incluye benchmarks; se recomienda evaluarlo en la tarea concreta antes de adoptarlo. El ajuste se hizo sobre 10 000 ejemplos en una sola época, lo que puede provocar sobreajuste al estilo del dataset y degradar capacidades generales del modelo base.
- No se distribuyen cuantizaciones GGUF ni versiones optimizadas; habría que generarlas a partir del checkpoint safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/aflah/qwen3-0.6b-clean
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/Dolci-Instruct-SFT-Tool-Use
