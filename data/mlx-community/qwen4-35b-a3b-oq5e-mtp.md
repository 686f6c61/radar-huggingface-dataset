# mlx-community/Qwen4-35B-A3B-oQ5e-mtp

## Resumen

Qwen4-35B-A3B-oQ5e-mtp es una cuantización en precisión mixta del modelo Qwen4-35B-A3B de Qwen, un modelo de lenguaje y visión con arquitectura de mezcla de expertos (MoE) de 35 miles de millones de parámetros totales y 3 mil millones activados por token. La cuantización la ha realizado la comunidad mlx-community con la herramienta oQ de oMLX (versión 0.8.5), aplicando la variante mejorada oQe, y está diseñada para ejecutarse en el framework MLX de Apple.

Además del backbone de lenguaje, el checkpoint incluye un codificador de visión de 0,447B de parámetros, una tabla de embedding de n-gramas de 20,480B parámetros y un módulo de predicción multitoken (MTP) de 0,859B parámetros. El checkpoint completo pesa 41,857 GB (38,982 GiB) con una media efectiva de 5,893 bits por peso, lo que permite cargar un modelo MoE multimodal en memoria unificada de equipos Apple con chips de gama alta.

Es relevante ahora porque combina tres elementos poco frecuentes en un mismo artefacto: cuantización selectiva por sensibilidad de capa en 5 y 6 bits, decodificación especulativa mediante la cabeza MTP y una tabla de n-gramas que puede descargarse a SSD para reducir la huella en memoria. La licencia Apache 2.0, heredada del modelo base, facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida (Gated DeltaNet + Qwen Sparse Attention, streams residuales con compuertas) con codificador de visión |
| Parametros totales | 35,038B en el backbone de lenguaje; 56,823B lógicos en el checkpoint completo (incluye 20,480B de embedding de n-gramas, 0,447B de visión y 0,859B de MTP) |
| Parametros activos | 3B (según el sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ5e en precisión mixta: affine 5-bit grupo 64, affine 6-bit grupo 64, affine 8-bit grupos 64 y 128, BF16 para escalas, sesgos y tensores no cuantizados; n-gramas en affine 5-bit grupo 32. Media efectiva de 5,706 bits/peso en el backbone y 5,893 bits/peso en el checkpoint completo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, librería `mlx`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE multimodal que combina Gated DeltaNet con Qwen Sparse Attention (QSA) y streams residuales con compuertas (Gated Residual streams). El checkpoint cuantizado conserva el codificador de visión en BF16 y añade dos componentes de inferencia acelerada: un embedding de n-gramas de 20,480B parámetros (15,360 GB / 14,305 GiB en 5 bits con grupo 32) y una cabeza MTP de 0,859B parámetros (0,611 GB / 0,569 GiB) para decodificación especulativa.

La cuantización oQ5e asigna bits según la sensibilidad medida de cada capa y redondea cada grupo con una matriz de importancia (1024 muestras x 512 tokens) y un reajuste por mínimos cuadrados ponderado de las escalas y sesgos. La tabla de n-gramas se cuantiza con una política propia, nunca por debajo de 4 bits, fuera del presupuesto de bits de los pesos residentes. El 58,106% de los pesos lógicos se almacena en affine 5-bit grupo 64 y el 36,042% en la tabla de n-gramas en 5 bits grupo 32; solo el 0,827% permanece en BF16. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens, la composición de los datos ni si se usó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multiturno: pipeline `image-text-to-text` con ventana de contexto no disponible.
- Comprensión de imágenes: codificador de visión de 0,447B parámetros incluido en el checkpoint, lo que permite tareas de visión-lenguaje.
- Decodificación especulativa mediante la cabeza MTP, que acelera la generación de tokens.
- Decodificación asistida por n-gramas: la tabla de n-gramas de 20,480B parámetros puede explotarse para predicción de tokens frecuentes.
- Capacidades de mezcla de expertos con 3B de parámetros activos por token, que reduce el coste computacional frente a un modelo denso de 35B.
- Soporte de tool calling, function calling y flujos de agentes: no disponible en la documentación proporcionada.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento explícito o etiquetas think: no disponible.

## Casos de uso

- Aplicaciones de visión-lenguaje en local sobre Apple Silicon: el checkpoint, con su codificador de visión en BF16, permite describir imágenes, responder preguntas sobre capturas o extraer información de documentos escaneados sin depender de servicios en la nube, ejecutádo en chips M con MLX.
- Asistentes conversacionales de larga duración en portátiles o estaciones Mac: el peso completo de 38,982 GiB cabe en máquinas Apple con 64 GB o más de memoria unificada, y la cabeza MTP reduce la latencia en la generación de respuestas.
- Generación de texto con latencia reducida en entornos sin GPU dedicada: la decodificación especulativa con la cabeza MTP y la tabla de n-gramas disminuyen los tiempos por token respecto a una decodificación autoregresiva convencional.
- Inferencia con presupuesto de memoria estricto: la opción de descargar la tabla de n-gramas de 15,4 GB a SSD reduce los pesos residentes de 41,9 GB a 26,5 GB (24,7 GiB), permitiendo cargar el modelo en equipos con menos memoria a cambio de lecturas desde disco.
- Investigación en cuantización de MoE: el checkpoint documenta el reparto de bits por tipo de capa (5, 6 y 8 bits) y la política de la tabla de n-gramas, lo que lo convierte en material de estudio para técnicas de cuantización selectiva.
- Pipelines de IA generativa en infraestructura Apple acelerada con oMLX: el modelo se integra en la librería `mlx` y requiere oMLX 0.8.6 o superior para no activar Trust Remote Code en la carga.
- Evaluación comparativa de calidad frente al modelo base en BF16: permite medir la degradación introducida por la cuantización oQ5e en tareas de texto y visión con datos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Pesos en memoria residentes: 41,9 GB (39,0 GiB) con la tabla de n-gramas en memoria; 26,5 GB (24,7 GiB) con SSD N-gram Offload activado en oMLX.
- A esos números hay que sumar el caché KV y los buffers de ejecución en tiempo de ejecución.
- GPUs recomendadas: no disponibles. El checkpoint está en formato MLX y está orientado a Apple Silicon con memoria unificada; cabe en chips Apple con 64 GB o más en el modo residente y en equipos con menos memoria si se activa el offload de n-gramas.
- GPU de consumidor convencional (NVIDIA o AMD): no disponible. El formato MLX no es directamente compatible con CUDA; no se proporciona conversión a GGUF ni a otros formatos.
- Opciones de despliegue: oMLX 0.8.6 o superior (recomendado; en versiones anteriores es necesario activar Trust Remote Code), librería `mlx`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card indica que la actualización de los pesos MTP hace que la decodificación MTP sea más rápida que en versiones anteriores, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Visión | Formato | Licencia |
|---|---|---|---|---|---|
| mlx-community/Qwen4-35B-A3B-oQ5e-mtp | 56,823B lógicos en el checkpoint (35,038B backbone + 20,480B n-gramas + 0,447B visión + 0,859B MTP); 3B activos | no disponible | Si | MLX safetensors, 5,893 bits/peso | Apache 2.0 |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos, más módulos auxiliares | no disponible | Si | safetensors original | Apache 2.0 |

Las alternativas cuantizadas en MLX del mismo modelo base, u otros modelos MoE multimodales comparables, no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Idiomas soportados no documentados en el repositorio: deben validarse en el modelo base antes de su uso en producción multilingüe.
- Sesgos conocidos: no disponibles. Al no haber información del dataset de entrenamiento del modelo base ni de si hubo RLHF, no se puede evaluar el perfil de sesgos.
- Riesgo de alucinación: no cuantificado; se recomienda evaluación propia, especialmente en tareas de visión y razonamiento.
- La cuantización a una media de 5,893 bits/peso introduce pérdida de precisión respecto al modelo base en alguna medida no documentada; no hay benchmarks que la midan.
- Versiones de oMLX anteriores a 0.8.6 exigen activar Trust Remote Code para cargar el modelo, ya que el tokenizador y la plantilla de chat ejecutan código Python incluido en el repositorio. Es un riesgo relevante en entornos aislados.
- El modelo está limitado al ecosistema MLX y a hardware Apple; no se publica conversión a GGUF, vLLM u otros formatos, lo que impide desplegarlo en clústeres GPU convencionales.
- Con la tabla de n-gramas en memoria, los 39,0 GiB de pesos consumen casi toda la memoria de un equipo de 48 GB, dejando poco margen para KV cache y buffers.
- No hay información sobre ventana de contexto máxima, llamadas a herramientas ni capacidades de agentes; todos esos requisitos deben verificarse en el modelo base.
- Licencia Apache 2.0 heredada del modelo base, favorable al uso comercial, pero sujeta a las condiciones de licencia del modelo Qwen original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ5e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
- Mejora oQe: https://github.com/jundot/omlx/pull/4930
- Refinamiento de redondeo oQe: https://github.com/jundot/omlx/pull/5292
