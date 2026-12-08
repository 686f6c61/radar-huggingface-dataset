# bascilly-ai/Pebble-25M-Chat-GGUF

## Resumen

Pebble-25M-Chat-GGUF es la exportación en formato GGUF del modelo de conversación Pebble-25M-Chat, desarrollado por bascilly-ai. Se trata de un modelo de lenguaje muy pequeño, con 24.486.710 parámetros totales (aproximadamente 25 millones), construido sobre una arquitectura híbrida propietaria que combina capas Mamba2 y capas de atención en una proporción 3:1. Esta arquitectura, identificada internamente como "pebble", no corresponde a un transformer convencional, sino a un diseño de espacio de estados (SSM) con atención intercalada.

El modelo base resuelve el problema de disponer de un LLM de conversación extremadamente ligero, apto para entornos con recursos muy limitados, prototipado rápido o experimentación con arquitecturas híbridas. Su relevancia es sobre todo didáctica y de investigación: un modelo de 25M permite estudiar el comportamiento de una arquitectura Mamba2 con atención sin necesidad de grandes clústeres de GPU.

Esta ficha describe específicamente la variante GGUF, que incluye pesos en F16 y Q8_0. Cabe destacar que el cargador estándar de llama.cpp y LM Studio todavía no reconoce la arquitectura "pebble", por lo que estos ficheros no se pueden ejecutar directamente en dichas herramientas y requieren inspección o carga mediante código propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2 + atención, ratio 3:1 (identificador "pebble") |
| Parametros totales | 24.486.710 (~25M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 y Q8_0 (en este repo GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (F16 y Q8_0); el modelo base en safetensors |
| Tamano del repo | 0,1 GB |
| Modelo base | bascilly-ai/Pebble-25M-Chat |
| Requiere trust_remote_code | Sí (en PyTorch) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida propietaria en la que se intercalan capas Mamba2 (modelo de espacio de estados selectivo) con capas de atención en una proporción de 3 a 1, es decir, tres bloques Mamba2 por cada bloque de atención. Esta combinación busca aprovechar la eficiencia lineal de Mamba2 en el modelado de secuencias largas junto con la capacidad de atención selectiva de los transformers clásicos. El identificador de arquitectura declarado en el GGUF es "pebble".

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card únicamente indica que se trata de un modelo de chat y que todo el código de inferencia y modelado (`modeling_pebble.py`, `configuration_pebble.py`, `run_pebble_mlx.py`) es de código abierto y legible en texto plano en la pestaña Files del repositorio, sin binarios ofuscados ni llamadas de red ocultas. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal más allá de la propia hibridación Mamba2/atención.

## Capacidades

- Generación de texto conversacional (modelo afinado para chat, según su nombre).
- Razonamiento básico y respuesta a instrucciones, limitado por su tamaño de 25M de parámetros.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- No se documenta visión, audio ni modo de razonamiento extendido.
- Exportación en GGUF F16 y Q8_0, inspeccionable tensor a tensor mediante `GGUFReader`.
- Ejecución en Apple Silicon mediante la variante MLX del modelo base.

## Casos de uso

- Experimentación con arquitecturas híbridas Mamba2/atención: el modelo permite estudiar en una escala de 25M el comportamiento de un diseño 3:1 sin grandes recursos, inspeccionando los tensores GGUF con la API de `gguf` en Python.
- Prototipado de pipelines de chat en entornos embebidos o de recursos muy limitados, donde un modelo de 25M cabe holgadamente en memoria y permite iterar rápido sobre el formato de entrada y salida.
- Docencia y formación: sirve para explicar cómo se estructura un GGUF, cómo se inspeccionan sus tensores y cómo difiere una arquitectura SSM híbrida de un transformer estándar.
- Pruebas de integración de nuevos formatos: útil para validar herramientas de carga personalizadas (por ejemplo, un cargador propio para la arquitectura "pebble") antes de portarlas a modelos mayores.
- Evaluación comparativa de cuantizaciones: al ofrecer F16 y Q8_0 del mismo checkpoint, permite medir la degradación de calidad y el ahorro de memoria entre ambas variantes en tareas de conversación simples.
- Desarrollo en Apple Silicon: mediante la variante MLX y su runner `run_pebble_mlx.py`, se puede ejecutar inferencia local en equipos Mac para demos y pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en F16 (25M de parámetros ocupan unos 50 MB en pesos, más estados y buffers de ejecución) y aún menor en Q8_0.
- GPU recomendadas: cualquier GPU consumer moderna es sobradamente suficiente; el modelo está pensado para ejecutarse incluso en CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en equipos Apple Silicon mediante la variante MLX.
- Opciones de despliegue: llama.cpp y LM Studio no soportan todavía la arquitectura "pebble" (error "unknown model architecture"). Las vías disponibles son la inspección con `GGUFReader` de la librería `gguf`, la ejecución en PyTorch con `mamba-ssm` y `trust_remote_code=True` sobre el checkpoint base, y la variante MLX con `run_pebble_mlx.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia cualitativa, otros modelos de conversación de escala similar (por ejemplo, variantes de menos de 100M de parámetros de familias como TinyLlama o SmolLM) emplean arquitecturas transformer estándar y cuentan con soporte nativo en llama.cpp, a diferencia de la arquitectura "pebble" de este modelo, que requiere cargadores personalizados. Los datos concretos de dichos modelos no se incluyen aquí por no estar disponibles en la información consultada.

## Limitaciones y advertencias

- Con 25M de parámetros, la calidad de generación y el conocimiento factual son muy limitados; es esperable un alto riesgo de alucinación y respuestas incoherentes en tareas complejas.
- La arquitectura "pebble" no está implementada en llama.cpp ni en LM Studio, por lo que los ficheros GGUF no se pueden cargar con las herramientas habituales.
- La licencia no está especificada, lo que impide confirmar si se permite el uso comercial; debe consultarse con el autor antes de cualquier despliegue en producción.
- No se documentan los idiomas soportados ni la composición del dataset de entrenamiento, por lo que se desconocen los sesgos potenciales.
- La longitud de contexto no está disponible; no se debe asumir una ventana amplia.
- El uso en PyTorch requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; la model card indica que el código es auditable en texto plano, pero conviene revisarlo antes de ejecutarlo.
- No apto para producción sin una evaluación previa exhaustiva en la tarea concreta.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bascilly-ai/Pebble-25M-Chat-GGUF
- Modelo base: https://huggingface.co/bascilly-ai/Pebble-25M-Chat
- Variante MLX: https://huggingface.co/bascilly-ai/Pebble-25M-Chat-MLX
