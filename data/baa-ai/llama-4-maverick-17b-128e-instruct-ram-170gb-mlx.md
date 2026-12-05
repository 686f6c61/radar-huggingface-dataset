# baa-ai/Llama-4-Maverick-17B-128E-Instruct-RAM-170GB-MLX

## Resumen

Llama-4-Maverick-17B-128E-Instruct-RAM-170GB-MLX es una versión cuantizada en precisión mixta del modelo multimodal meta-llama/Llama-4-Maverick-17B-128E-Instruct, publicada por baa-ai (baa.ai) y empaquetada en formato MLX para su ejecución en hardware Apple Silicon. El modelo base es un transformer de arquitectura Mixture-of-Experts (MoE) con 128 expertos enrutados, 17.000 millones de parámetros activos por token y unos 400.000 millones de parámetros totales, según el recuento de pesos safetensors del repositorio (401.583.781.376 parámetros).

La aportación de esta ficha no es un modelo nuevo, sino un proceso de compresión propietario denominado Black Sheep AI, que asigna anchuras de bits por tensor mediante análisis de sensibilidad y optimización con restricción de presupuesto, sin necesidad de datos de calibración. El resultado es un checkpoint de 161,7 GB con una media de 3,5 bits por peso, que conserva el comportamiento instructivo del original a un coste de memoria notablemente inferior.

Es relevante para desarrolladores que trabajan en Mac con memoria unificada amplia (Mac Studio, MacBook Pro de gama alta) y que quieren ejecutar un modelo de escala frontier de forma local y privada, sin depender de GPUs de centro de datos. La licencia es la Llama 4 Community License del modelo original, con las restricciones que ello implica para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), 128 expertos enrutados, multimodal (texto e imagen) en el modelo base |
| Parametros totales | 401.583.781.376 (~401,6 B) |
| Parametros activos | 17 B (17B-128E en la denominacion del modelo base) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Precisión mixta por tensor, media de 3,5 bits (rango 4-bit declarado en tags) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Llama 4 Community License (license: other, license_name: llama4) |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |
| Tamano del repositorio | 175,4 GB (checkpoint declarado de 161,7 GB) |
| Perplejidad WikiText-2 (mediana) | 6,5236 |
| Descargas / likes | 102 / 0 |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas Mixture-of-Experts: cada token activa un subconjunto de los 128 expertos disponibles, de modo que el coste computacional por token corresponde a unos 17.000 millones de parámetros activos mientras que la capacidad total almacenada ronda los 400.000 millones. Esta asimetría entre parámetros totales y activos es la que hace viable la inferencia local siempre que la memoria alcance para mantener todo el checkpoint residente. El modelo base es instructivo y multimodal (procesa texto e imágenes), aunque esta versión cuantizada no detalla en la información disponible si conserva el proyector visual intacto o cómo lo trata el proceso de compresión.

El entrenamiento original (número de tokens, composición del dataset, fases de RLHF/DPO) corresponde a Meta y no se detalla en la model card de esta ficha. La innovación técnica aportada por baa-ai es el método Black Sheep AI: asignación de bits por tensor mediante análisis de sensibilidad y optimización con restricción de presupuesto global, sin datos de calibración. El resultado declarado es una media de 3,5 bits y una perplejidad de 6,5236 (mediana) en WikiText-2, métrica que el autor presenta como indicador de fidelidad respecto al modelo original, aunque no se aporta la perplejidad del modelo sin cuantizar para comparar.

## Capacidades

- Generación de texto instructivo y conversacional multi-turno, heredada del modelo base Maverick Instruct.
- Razonamiento y resolución de problemas de varios pasos, incluyendo matemáticas y lógica.
- Generación y comprensión de código, con soporte para lenguajes habituales de programación.
- Capacidades multimodales de visión en el modelo base (comprensión de imágenes); la conservación exacta en esta versión cuantizada no está documentada en la información disponible.
- Soporte multilingüe en el modelo base; los idiomas concretos no se detallan en la información proporcionada.
- Ejecución local en Apple Silicon mediante la librería MLX y mlx_lm, con generación token a token.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni modos de razonamiento extendido (thinking) para esta versión cuantizada.

## Casos de uso

- Inferencia privada en estación de trabajo Mac: ejecutar un modelo de escala frontier en un Mac Studio con memoria unificada suficiente, manteniendo los datos dentro de la infraestructura del usuario sin llamadas a APIs externas.
- Asistente de código en local: usar el modelo para autocompletar, explicar y refactorizar código dentro de un IDE o pipeline interno, aprovechando la ventana de contexto del modelo base y evitando enviar código propietario a terceros.
- Procesamiento de documentación sensible: resumir contratos, informes médicos o expedientes internos en un entorno aislado (air-gapped), donde la licencia y el despliegue local son requisitos de cumplimiento.
- Investigación y experimentación con MoE cuantizados: estudiar el impacto de la cuantización mixta a 3,5 bits sobre un MoE de 400 B comparando perplejidad y calidad de salida frente al checkpoint original.
- Generación de borradores y análisis de texto en sectores regulados: banca, legal o administración pública, donde la política de datos impide el uso de servicios cloud.
- Despliegue en clústeres pequeños de Apple Silicon: servir el modelo mediante mlx_lm en varios Mac Studio para prototipos de agentes conversacionales internos con baja concurrencia.
- Evaluación comparativa de métodos de compresión: usar la métrica de perplejidad declarada (6,5236 en WikiText-2) como referencia para validar otras técnicas de cuantización sobre el mismo modelo base.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WikiText-2 PPL (mediana) | 6,5236 |
| Bits medios por peso | 3,5 |
| Tamano del checkpoint | 161,7 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Tampoco se ofrece la perplejidad del modelo sin cuantizar para establecer la degradación relativa.

## Requisitos de hardware

- Memoria: el checkpoint ocupa 161,7 GB, por lo que se necesita al menos esa cantidad de memoria unificada más el overhead de activaciones y caché KV; en la práctica, un equipo con 192 GB o más de memoria unificada es el mínimo razonable.
- Hardware recomendado: Mac Studio con M2 Ultra o M3 Ultra de 192 GB o 256 GB; MacBook Pro de gama alta con 128 GB no es suficiente para cargar el checkpoint completo.
- GPU dedicadas: no aplica de forma nativa, ya que el formato es MLX (Apple Silicon). Para GPU NVIDIA habría que recurrir a otras cuantizaciones del modelo base (GGUF, AWQ, etc.), no incluidas en este repositorio.
- Despliegue: librería mlx y mlx_lm en Python, con carga mediante `mlx_lm.load` y generación con `mlx_lm.generate`.
- Latencia y throughput: no disponibles en la información proporcionada. Al ser un MoE con 17 B activos, el coste por token es inferior al de un modelo denso de 400 B, pero el ancho de banda de memoria para leer los expertos activados condiciona la velocidad real.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato / plataforma |
|---|---|---|---|---|---|
| Llama-4-Maverick-17B-128E-Instruct-RAM-170GB-MLX (esta ficha) | ~401,6 B | 17 B | no disponible | Llama 4 Community | MLX, 3,5 bits medios |
| meta-llama/Llama-4-Maverick-17B-128E-Instruct (original) | ~400 B | 17 B | no disponible | Llama 4 Community | safetensors BF16, requiere ~800 GB |
| Otras cuantizaciones del mismo base (GGUF, AWQ, etc.) | ~400 B | 17 B | no disponible | Llama 4 Community | GGUF / safetensors, típicamente 4-8 bits |

La comparación directa con alternativas de otros fabricantes (por ejemplo, Mixtral, DeepSeek u otros MoE de escala similar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 3,5 bits medios introduce degradación respecto al modelo original; la perplejidad de 6,5236 en WikiText-2 no se acompaña de la cifra del modelo sin cuantizar, por lo que no puede medirse la pérdida exacta.
- Riesgo de alucinación inherente al modelo base; el proceso de cuantización puede amplificarlo en tareas de razonamiento largo o generación factual.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a GPUs NVIDIA o AMD sin reconversión.
- La licencia Llama 4 Community License impone restricciones de uso comercial, obligaciones de atribución y cláusulas específicas sobre productos derivados; conviene revisar el texto completo antes de un despliegue en producción.
- No se documentan en la información disponible los idiomas soportados ni el contexto máximo, lo que dificulta planificar aplicaciones multilingües o de contexto largo.
- El método de compresión es propietario (Black Sheep AI) y no se publican detalles reproducibles del algoritmo ni del conjunto de validación empleado.
- El repositorio tiene 102 descargas y 0 likes, lo que indica una validación comunitaria muy limitada; no hay evidencia independiente de su comportamiento en producción.
- El tamaño del checkpoint (161,7 GB) exige hardware de gama muy alta y deja poco margen de memoria para caché KV con contextos largos o concurrencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/baa-ai/Llama-4-Maverick-17B-128E-Instruct-RAM-170GB-MLX
- Modelo base: https://huggingface.co/meta-llama/Llama-4-Maverick-17B-128E-Instruct
- Sitio del autor: https://baa.ai
- Producto Ram (capa de razonamiento): https://baa.ai/compression.html
- Producto Paddock (plano de conocimiento): https://baa.ai/paddock.html
- Producto Watchman (capa GRC): https://baa.ai/watchman.html
- Producto Shepherd (despliegue): https://baa.ai/shepherd.html
