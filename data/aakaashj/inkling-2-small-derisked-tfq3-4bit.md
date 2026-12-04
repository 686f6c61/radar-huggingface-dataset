# aakaashj/Inkling-2-Small-Derisked-TFQ3-4bit

## Resumen

Inkling-2-Small-Derisked-TFQ3-4bit es un checkpoint cuantizado a 4 bits del modelo Inkling-2-Small-Derisked, una derivación de Blackfrost Research sobre el modelo original Inkling-2-Small de Thinking Machines. La cuantización la firma Aakaash Jaju y emplea el formato propietario TensorFold TFQ3, con pesos de expertos uniformes a cuatro bits, pesos de atención en BF16 y los pesos del drafter DSpark MTP originales incluidos en el paquete.

El modelo es un transformer de tipo mezcla de expertos (MoE) orientado a generación de texto conversacional, con un mecanismo de predicción multi-token (MTP) que actúa como drafter para decodificación especulativa. La variante "Derisked" de Blackfrost Research aplica ajustes sobre los pesos de atención del modelo base, presumiblemente orientados a reducir comportamientos indeseados, aunque la model card no detalla la metodología exacta.

La relevancia de esta ficha es doble: por un lado, documenta un caso práctico de cuantización de un MoE grande a 4 bits con un formato poco extendido (TensorFold); por otro, advierte de que el resultado ocupa 311,13 GB, lo que lo sitúa fuera del alcance de hardware de consumo y limita su despliegue a clústeres con GPUs de alta gama. La información pública disponible es escasa: no se publican parámetros, contexto, idiomas ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con decodificacion especulativa MTP (drafter DSpark) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ3 4-bit (pesos de expertos), atencion en BF16 |
| Idiomas soportados | no disponible |
| Licencia | other (remite a la licencia y avisos de Inkling-2-Small; el modelo base figura como Apache 2.0) |
| Formato de pesos | safetensors con formato TensorFold TFQ3 |
| Tamano del checkpoint | 311,13 GB (incluye MTP) |
| Runtime de inferencia | TensorFold con adaptador Inkling-2-Small TFQ3 |
| Pipeline | text-generation |
| Fecha de creacion | 2026-12-03 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) según se deduce de la referencia a "pesos de expertos" en la model card, aunque no se especifica el número de expertos, el ratio de activación ni el número total de parámetros. El checkpoint conserva el módulo MTP (multi-token prediction) original de Thinking Machines, denominado DSpark, que funciona como modelo drafter para decodificación especulativa: el drafter propone varios tokens candidatos y el modelo principal los verifica en paralelo, reduciendo la latencia por token generado.

La cuantización TFQ3 aplica cuatro bits uniformes a los pesos de los expertos mientras mantiene la atención en BF16, una decisión de compromiso habitual para preservar la calidad en las capas más sensibles. No se documentan los datos de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO) ni el proceso concreto de "derisking" aplicado por Blackfrost Research. La model card tampoco describe innovaciones adicionales como atención lineal o decodificación especulativa más allá del MTP ya mencionado.

## Capacidades

- Generación de texto conversacional en múltiples turnos, según el pipeline declarado (text-generation).
- Decodificación especulativa mediante el drafter MTP DSpark incluido en el checkpoint, orientada a reducir latencia.
- Razonamiento multi-paso y soporte de agentes: no confirmado en la información disponible.
- Tool calling / function calling: no confirmado en la información disponible.
- Capacidades de código y matemáticas: no confirmadas en la información disponible.
- Capacidades multilingües: no disponibles; la model card no declara idiomas.
- Capacidades de visión o audio: no disponibles; el pipeline es exclusivamente de texto.
- Modo de razonamiento extendido (etiquetas think): no confirmado en la información disponible.

## Casos de uso

- Despliegue de inferencia a gran escala en clúster: el checkpoint de 311 GB requiere repartir los pesos entre varias GPUs de 80 GB (por ejemplo, 4×H100 o 8×A100), lo que encaja en entornos de servicio con TensorFold y adaptador TFQ3.
- Evaluación de la cuantización TFQ3 frente al modelo en BF16: permite medir la degradación de calidad de un MoE a 4 bits en tareas conversacionales, útil para equipos que valoran formatos de cuantización alternativos a GGUF o AWQ.
- Generación de texto conversacional de baja latencia: la inclusión del drafter MTP DSpark permite servir respuestas con decodificación especulativa, adecuado para asistentes interactivos donde el tiempo por token es crítico.
- Investigación sobre "derisking": al ser una derivación de Blackfrost Research, sirve para estudiar cómo afectan los ajustes de pesos de atención al comportamiento del modelo en comparación con Inkling-2-Small original.
- Base para cuantizaciones posteriores: al estar ya en 4 bits con atención en BF16, puede servir como punto de partida para experimentos de cuantización mixta o destilación.
- Reproducción de pipelines de Thinking Machines: el checkpoint conserva los pesos MTP originales, lo que facilita replicar configuraciones de inferencia especulativa documentadas para el modelo base.
- Benchmarking interno de MoE cuantizados: útil para comparar throughput y calidad frente a otros MoE de tamaño similar en entornos con TensorFold ya desplegado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 311 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se necesitan 350-400 GB de memoria agregada.
- GPU recomendadas: 4×H100 80 GB, 8×A100 80 GB o configuraciones equivalentes con interconnect de alta velocidad (NVLink/InfiniBand).
- GPU de consumo: no cabe en ninguna GPU consumer (RTX 4090 con 24 GB, RTX 5090 con 32 GB) ni en configuraciones multi-GPU de consumo razonables.
- Opciones de despliegue: exclusivamente TensorFold con el adaptador Inkling-2-Small TFQ3; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, dado el formato propietario.
- Latencia y throughput: no disponibles; la presencia del drafter MTP sugiere mejoras de latencia frente a decodificación autoregresiva estándar, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Small-Derisked-TFQ3-4bit | no disponible | no disponible | TFQ3 4-bit | other | Hugging Face (4 descargas) |
| Inkling-2-Small-Derisked (BF16) | no disponible | no disponible | BF16 | other | Hugging Face |
| Inkling-2-Small (original) | no disponible | no disponible | BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento ni de parámetros para establecer una comparación cuantitativa con alternativas de la misma categoría. La comparación se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- La cuantización a 4 bits de los pesos de expertos puede degradar la calidad frente al modelo en BF16; no se publican evaluaciones que cuantifiquen esa pérdida.
- El formato TFQ3 es propietario y solo es compatible con el runtime TensorFold, lo que ata el despliegue a un ecosistema concreto y limita la portabilidad.
- La licencia "other" remite a los términos de Blackfrost Research y de Thinking Machines; es imprescindible revisar ambas antes de cualquier uso comercial, ya que la licencia Apache 2.0 del modelo original puede no aplicarse a la derivación.
- El tamaño de 311 GB imposibilita el despliegue en hardware de consumo y encarece la inferencia en clúster.
- No se documentan idiomas soportados ni sesgos conocidos; el riesgo de alucinación es el habitual en modelos generativos y no hay evaluaciones publicadas.
- El proceso de "derisking" no está documentado: se desconoce qué comportamientos se han modificado y con qué metodología.
- La model card marca `inference: false`, lo que sugiere que el autor no garantiza que el checkpoint funcione directamente sin configuración adicional del adaptador TFQ3.
- Solo 4 descargas y 0 likes en el momento de la consulta: ecosistema muy reducido, sin validación comunitaria.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/aakaashj/Inkling-2-Small-Derisked-TFQ3-4bit
- Modelo base (Derisked): https://huggingface.co/Blackfrost-Research/Inkling-2-Small-Derisked
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Términos de licencia de la release Derisked: https://huggingface.co/Blackfrost-Research/Inkling-2-Small-Derisked#license-and-disclaimer
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
