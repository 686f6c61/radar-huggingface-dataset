# alea-institute/alea-r4-dpo-combined

## Resumen
ALEA R4 DPO Combined es un checkpoint intermedio de investigacion publicado por alea-institute. Se trata de un ajuste continuado de un checkpoint de SFT (paso 19.000 de alea-r4-posttrain-mix-v1) sobre el que se ha aplicado un pipeline de optimizacion de preferencias (DPO) utilizando los pares del dataset alea-institute/alea-dpo-combined. Segun la model card, este checkpoint ha procesado 0 pares de preferencia, por lo que funciona como punto de partida del experimento DPO mas que como modelo final entrenado.

El modelo utiliza la arquitectura qwen3_moe (según los tags del Hub) y cuenta con 3.357.500.672 parametros totales declarados en los metadatos, lo que lo situa en la categoria de modelos de aproximadamente 3,3B. El repositorio ocupa 6,7 GB en formato safetensors y se distribuye con la libreria transformers y pipeline de text-generation, orientado a uso conversacional.

Es relevante ahora porque representa un paso documentado de un proceso de postentrenamiento reproducible y trazable (SFT -> DPO), publicado de forma abierta y con referencias explicitas a los datasets y commits de partida. Para desarrolladores e investigadores interesados en tecnicas de alineacion y en arquitecturas MoE de pequeno tamano, ofrece un punto de control util para analizar el efecto del DPO, aunque no existe informacion publica sobre licencia, idiomas o benchmarks.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_moe (Mixture of Experts, segun tag del Hub) |
| Parametros totales | 3.357.500.672 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona un tokenizador "SW32K", lo que sugiere ventana de 32.768 tokens, no confirmado oficialmente) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo se basa en la arquitectura qwen3_moe, una arquitectura Mixture of Experts propia de la familia Qwen3. El Hub declara 3.357.500.672 parametros totales, aunque no se especifica el numero de parametros activos por token, un dato clave en modelos MoE para estimar coste de inferencia.

El entrenamiento consta de dos fases documentadas: primero un SFT continuado desde el paso 19.000 de alea-r4-posttrain-mix-v1, y despues un ajuste DPO sobre el dataset alea-institute/alea-dpo-combined. La model card indica que este checkpoint "ha procesado 0 pares de preferencia", lo que sugiere que se trata del checkpoint inicial del experimento DPO (o un estado previo al primer paso de optimizacion) y no de un modelo completamente alineado. Se recomienda usar el tokenizador SW32K y la plantilla de chat incluida en el repositorio.

## Capacidades
- Generacion de texto conversacional (pipeline text-generation y tag conversational).
- Integracion con transformers y endpoints compatibles (tag endpoints_compatible).
- Uso con plantilla de chat incluida en el repositorio.
- Capacidades de razonamiento y codigo: no confirmadas en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso
- Investigacion en alineacion con DPO: el checkpoint sirve como estado base para reproducir y monitorizar el efecto de entrenar con preferencias, permitiendo comparar el modelo antes y despues del DPO sobre el mismo dataset.
- Experimentos academicos de MoE de ~3,3B: util para estudiar el comportamiento de una arquitectura Mixture of Experts de tamano pequeno en tareas de generacion de texto.
- Desarrollo de pipelines de postentrenamiento reproducibles: el repositorio cita commits y datasets concretos, lo que facilita la trazabilidad en entornos de investigacion.
- Evaluacion comparativa de checkpoints intermedios: permite medir degradacion o mejora entre pasos de entrenamiento (SFT vs. DPO).
- Prototipado conversacional con transformers: al cargarse como modelo de transformers y usar una plantilla de chat, puede integrarse rapidamente en scripts de prueba para validar formato de dialogo.
- Benchmarking interno de cuantizacion: con 3,3B parametros y 6,7 GB de pesos en safetensors, es un candidato razonable para pruebas de cuantizacion y despliegue en entornos limitados, aunque no hay datos publicados de rendimiento.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada en fp16/bf16: aproximadamente 6,7 GB solo para pesos, mas overhead de activaciones y KV cache (cifra no disponible oficialmente).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 3,5-4 GB mas overhead (estimacion segun tamano; no publicada).
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 2-2,5 GB mas overhead (estimacion segun tamano; no publicada).
- GPU recomendadas: no disponible. Por tamano, es compatible con GPUs consumer de gama media-alta (16-24 GB) en fp16, aunque no hay recomendaciones oficiales.
- Cabe en GPU consumer: si, previsiblemente en tarjetas de 16-24 GB en fp16 y en tarjetas de 8-12 GB con cuantizacion (no confirmado).
- Opciones de despliegue: transformers (libreria declarada). No se menciona soporte explicito para vLLM, llama.cpp, Ollama o TGI; la arquitectura qwen3_moe puede requerir backends con soporte especifico de MoE.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alea-r4-dpo-combined | 3,36B (qwen3_moe) | no disponible (mencion SW32K) | sin benchmarks publicados | no disponible | Hugging Face (0 descargas, 0 likes) |
| alea-r4-posttrain-mix-v1 | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Qwen3 MoE base (referencia de arquitectura) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer comparativas cuantitativas con alternativas de la misma categoria. La unica comparativa directa posible es con el checkpoint de SFT del que deriva (alea-r4-posttrain-mix-v1, paso 19.000), sin resultados publicados para ambos.

## Limitaciones y advertencias
- Checkpoint intermedio de investigacion: la model card indica que ha procesado 0 pares de preferencia, por lo que no debe tratarse como un modelo alineado por DPO ni de uso en produccion.
- Licencia no disponible: no se puede verificar si permite uso comercial; es imprescindible contactar con el autor antes de cualquier despliegue.
- Idiomas no especificados: no hay confirmacion de cobertura multilingue; asumir un rendimiento optimo unicamente en los idiomas vistos durante el SFT.
- Sin benchmarks publicados: no existe evidencia cuantitativa de calidad, razonamiento o seguridad.
- Riesgo de alucinacion: inherente a modelos generativos sin alineacion completada ni datos de evaluacion.
- Sesgos: no documentados; el dataset alea-dpo-combined no detalla su composicion en la informacion disponible.
- Contexto: aunque la model card menciona un tokenizador SW32K, no se confirma oficialmente la longitud de contexto efectiva.
- Metadatos incompletos: parametros activos no declarados (relevante para estimar coste de inferencia real en un MoE); rendimiento y despliegue optimizado no documentados.
- Riesgo de coincidencia de nombre: los resultados de busqueda web para "ALEA" corresponden a entidades sin relacion (mobiliario de oficina, ejercicios de matematicas, videojuego), por lo que no existen enlaces externos verificables sobre este modelo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/alea-institute/alea-r4-dpo-combined
- Checkpoint base (SFT, paso 19.000): https://huggingface.co/alea-institute/alea-r4-posttrain-mix-v1/tree/59b3a091a2a4e59e26b086a54bbb0f2dc5948d71
- Dataset DPO: https://huggingface.co/datasets/alea-institute/alea-dpo-combined/tree/38378f7fbe55344be7a4cb5a8287734e630ef475
- Enlaces externos relevantes: no disponibles en la busqueda web realizada (resultados sin relacion con el modelo).
