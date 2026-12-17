# aflah/qwen3-1.7b-augmented

## Resumen

`qwen3-1.7b-augmented` es un ajuste fino supervisado (SFT) de parámetros completos en BF16 del modelo `Qwen/Qwen3-1.7B`, publicado por el usuario aflah en Hugging Face. El objetivo declarado del ajuste es mejorar el comportamiento de llamada a herramientas (tool calling) y, en particular, la gestión de respuestas erróneas de herramientas ("tool deference"), mediante el entrenamiento sobre un subconjunto de 10.000 ejemplos de `allenai/Dolci-Instruct-SFT-Tool-Use` al que se añadieron 1.608 aumentaciones de respuestas incorrectas de herramientas.

El modelo conserva la arquitectura y el tamaño del Qwen3-1.7B original (1.720.574.976 parámetros según los metadatos del Hub) y se distribuye en formato safetensors en BF16, con tokenizador y plantilla de chat incluidos. Es relevante para desarrolladores que necesitan un modelo pequeño, desplegable en hardware modesto, especializado en flujos de agentes y uso de herramientas con tolerancia a fallos en las respuestas.

La ficha se basa únicamente en la información disponible en el Hub y la model card; no se han publicado detalles adicionales sobre licencia, idiomas ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-1.7B; detalles internos no disponibles) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usó longitud de secuencia 4.096) |
| Tipos de cuantizacion | BF16 en el checkpoint publicado; otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 3,5 GB, transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-1.7B` y aplica un ajuste fino supervisado de parámetros completos en precisión BF16. Según la model card, el entrenamiento se realizó sobre el subconjunto de 10.000 ejemplos de `allenai/Dolci-Instruct-SFT-Tool-Use`, ampliado con 1.608 aumentaciones de respuestas incorrectas de herramientas, lo que sugiere un enfoque explícito a enseñar al modelo a reaccionar ante fallos o errores devueltos por herramientas.

Los hiperparámetros declarados son: una época, longitud de secuencia 4.096, tamaño de lote efectivo 16, tasa de aprendizaje 1e-5, sin empaquetado de secuencias (sequence packing) y uso de FlashAttention 2. El repositorio incluye el checkpoint consolidado de Hugging Face junto con el tokenizador y la plantilla de chat. No se especifican detalles sobre composición completa del dataset, técnicas de alineación adicionales (RLHF/DPO) ni innovaciones arquitectónicas propias.

## Capacidades

- Generación de texto conversacional en formato chat (incluye plantilla de chat en el repositorio).
- Llamada a herramientas (tool calling / function calling), reforzada mediante SFT sobre datos de tool use.
- Gestión de respuestas erróneas de herramientas ("tool deference"), gracias a las 1.608 aumentaciones con respuestas incorrectas.
- Razonamiento multi-paso orientado a agentes, en la medida en que lo soporte el modelo base Qwen3-1.7B.
- Capacidades multilingües: no disponibles en la información del repositorio.
- Modo de razonamiento con etiquetas think: no disponible explícitamente en la model card (heredado, en su caso, del modelo base).

## Casos de uso

- Agentes de atención al cliente: el modelo puede gestionar conversaciones multi-turno e invocar herramientas (consultas a bases de datos, APIs de pedidos) y reaccionar de forma controlada cuando una herramienta devuelve un error, gracias al entrenamiento con respuestas incorrectas aumentadas.
- Orquestación de pipelines con function calling: integración en flujos donde el modelo decide qué función invocar y cómo interpretar la respuesta, con tolerancia a fallos en las llamadas.
- Asistentes de desarrollo en local: generación de código y llamadas a herramientas (ejecución de tests, consultas a repositorios) en entornos con recursos limitados, al ser un modelo de 1.700 millones de parámetros.
- Automatización de tareas internas con APIs: el modelo puede encadenar llamadas a servicios REST y gestionar respuestas de error sin reiniciar el flujo, gracias al ajuste específico en tool deference.
- Prototipado rápido de agentes: al caber en GPU de consumo y distribuirse en safetensors BF16, permite iterar sobre prompts y plantillas de herramientas sin infraestructura dedicada.
- Evaluación de estrategias de recuperación de errores en agentes: útil como banco de pruebas para comparar cómo distintos modelos pequeños manejan respuestas incorrectas de herramientas.
- Despliegue en entornos con requisitos de privacidad: inferencia local con transformers o servidores compatibles, sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,5 GB de pesos, más overhead de activaciones y KV cache; en torno a 4-6 GB según longitud de contexto.
- VRAM estimada en cuantización de 8 bits: alrededor de 2 GB de pesos; en 4 bits, alrededor de 1 GB (cuantizaciones no publicadas en el repo, pero aplicables con herramientas estándar).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para BF16; RTX 3060/4060, RTX 4090, A100, H100.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en BF16; con cuantización, en tarjetas de 4-6 GB.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; vLLM, llama.cpp u Ollama no están declarados explícitamente, pero el formato safetensors es compatible con servidores estándar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-1.7b-augmented | 1.720.574.976 | no disponible | SFT en tool calling y tool deference | no disponible | Hugging Face (aflah) |
| Qwen/Qwen3-1.7B (base) | 1.700 millones (aprox.) | no disponible en esta ficha | Modelo base generalista de Qwen | no disponible en esta ficha | Hugging Face |
| Modelos de tool calling de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos verificados de alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si permite uso comercial; conviene verificar la licencia del modelo base Qwen3-1.7B antes de producción.
- Idiomas soportados no disponibles: no se garantiza un rendimiento multilingüe más allá del heredado del modelo base.
- Riesgo de alucinación inherente a modelos de 1.700 millones de parámetros, especialmente en razonamiento complejo y contextos largos.
- El ajuste se realizó sobre un subconjunto de 10.000 ejemplos y una época: el efecto del SFT puede ser limitado y específico del dominio de tool use de Dolci.
- No se han publicado benchmarks que validen la mejora frente al modelo base.
- Longitud de contexto efectiva no documentada; el entrenamiento usó secuencias de 4.096 tokens, lo que puede limitar el rendimiento en contextos más largos.
- Sesgos conocidos: no disponibles; se heredan, en su caso, los del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/aflah/qwen3-1.7b-augmented
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/Dolci-Instruct-SFT-Tool-Use
