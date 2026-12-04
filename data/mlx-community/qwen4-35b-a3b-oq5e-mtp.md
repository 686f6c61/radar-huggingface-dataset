# mlx-community/Qwen4-35B-A3B-oQ5e-mtp

## Resumen

Qwen4-35B-A3B-oQ5e-mtp es una versión cuantizada en formato MLX del modelo multimodal Qwen4-35B-A3B, publicada por el colectivo mlx-community. El modelo base, desarrollado por Alibaba Qwen, es un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, capaz de procesar entradas de imagen y texto (pipeline image-text-to-text). Esta variante añade además un módulo de embedding n-gram de 20.000 millones de parámetros y una cabeza de predicción multi-token (MTP) de 2.000 millones, lo que eleva el recuento total a 56.823.261.843 parámetros según los safetensors del repositorio.

La relevancia de esta ficha radica en que se trata de una cuantización mixta de precisión (oQ5e) diseñada específicamente para el ecosistema MLX de Apple Silicon. El checkpoint completo ocupa 41,9 GB en disco y aplica una media efectiva de 5,893 bits por peso, con asignación de bits por sensibilidad medida de cada capa. Incluye el backbone de lenguaje, el codificador visual, el embedding n-gram y la cabeza MTP, lo que permite ejecutar un modelo multimodal MoE de gran tamaño en hardware de consumo con memoria unificada.

La arquitectura combina Gated DeltaNet con Qwen Sparse Attention (QSA) y flujos residuales con compuertas (Gated Residual streams), una combinación que se aleja del transformer denso clásico y busca eficiencia en contexto largo. La licencia es Apache 2.0, heredada del modelo fuente, lo que facilita su uso comercial. El modelo se publicó el 4 de diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni likes en Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text) con Gated DeltaNet, Qwen Sparse Attention (QSA) y Gated Residual streams; incluye codificador visual y cabeza MTP |
| Parámetros totales | 56.823.261.843 (backbone de lenguaje 35,038B + embedding n-gram 20,480B + codificador visual 0,447B + cabeza MTP 0,859B) |
| Parámetros activos | 3B (según el modelo base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | oQ5e mixta: affine 5-bit grupo 64, affine 6-bit grupo 64, affine 8-bit grupo 128, affine 8-bit grupo 64, BF16; n-gram affine 5-bit grupo 32; media efectiva 5,893 bits/peso (5,706 en el backbone de lenguaje) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); requiere Trust Remote Code para tokenizer y chat rendering |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 35.000 millones de parámetros totales y 3.000 millones activos. La arquitectura no es un transformer denso convencional: combina Gated DeltaNet (un mecanismo de atención lineal con estado recurrente compuertado) con Qwen Sparse Attention (QSA), y emplea flujos residuales con compuertas. Esta hibridación busca reducir el coste computacional en secuencias largas manteniendo capacidad de atención selectiva. El modelo es multimodal: incorpora un codificador visual de 0,447B de parámetros que procesa imágenes y las proyecta al espacio del lenguaje.

Sobre el modelo base, esta variante añade dos componentes notables. Por un lado, un embedding n-gram de 20,48B parámetros (36% del total de pesos lógicos) que actúa como tabla de n-gramas consultable, con su propia política de cuantización a no menos de 4 bits y fuera del presupuesto de bits de los pesos residentes. Por otro, una cabeza de predicción multi-token (MTP) de 0,859B que permite decodificación especulativa multi-token. La cuantización oQ5e asigna bits según la sensibilidad medida de cada capa y redondea cada grupo con una matriz de importancia (1024 muestras x 512 tokens) y un reajuste de escala y sesgo por mínimos cuadrados ponderados. Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multimodal: procesa entradas de imagen y texto (pipeline image-text-to-text), por lo que puede describir imágenes, responder preguntas sobre ellas y razonar sobre contenido visual combinado con instrucciones textuales.
- Razonamiento y matemáticas: el backbone de lenguaje de 35B con 3B activos está orientado a tareas de razonamiento de propósito general, aunque no se detallan capacidades específicas en la información disponible.
- Decodificación multi-token (MTP): la cabeza MTP de 0,859B habilita predicción especulativa de varios tokens, lo que puede aumentar el throughput de generación.
- Embedding n-gram: la tabla de 20,48B parámetros permite consultas de n-gramas que complementan la generación del backbone.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (thinking mode, audio): no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos con imágenes en local: el modelo puede procesar capturas, diagramas o páginas escaneadas junto con preguntas en texto, y ejecutarse en un Mac con memoria unificada gracias al formato MLX. Adecuado para flujos de trabajo privados donde no se quiere enviar datos a la nube.
- Asistencia multimodal en escritorio: integrado en aplicaciones nativas de macOS mediante MLX, permite describir imágenes, extraer texto de capturas y responder preguntas sobre contenido visual sin conexión.
- Prototipado de agentes visuales: la combinación de codificador visual, backbone MoE y cabeza MTP permite construir prototipos de agentes que interpretan pantallas o imágenes y generan acciones textuales, con la ventaja de la decodificación especulativa para reducir latencia.
- Investigación en arquitecturas híbridas: Gated DeltaNet + QSA + Gated Residual streams es una combinación poco común; el checkpoint cuantizado sirve para estudiar el comportamiento de estas arquitecturas en hardware Apple Silicon sin necesidad de GPUs de datacenter.
- Evaluación de cuantización mixta: el modelo es un caso de estudio de oQ5e con asignación de bits por sensibilidad y tabla n-gram con política propia, útil para investigadores que comparan esquemas de cuantización en modelos MoE multimodales.
- Generación aumentada por recuperación multimodal (RAG visual): el modelo puede indexar y consultar documentos con imágenes en pipelines locales, usando el embedding n-gram como componente de recuperación complementario.
- Despliegue en entornos con memoria unificada limitada: con la opción SSD N-gram Offload, el modelo reduce su huella en memoria a 26,5 GB (24,7 GiB), lo que permite ejecutarlo en equipos Apple Silicon de gama alta con 32 GB o más.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 41,9 GB (39,0 GiB) con la tabla n-gram en memoria (modo por defecto); 26,5 GB (24,7 GiB) con SSD N-gram Offload activado. El KV cache y los buffers de ejecución se suman a estas cifras.
- Hardware objetivo: Apple Silicon con memoria unificada. Para el modo por defecto se necesita un equipo con al menos 48 GB de memoria unificada (por ejemplo, Mac Studio o MacBook Pro de gama alta); para el modo con offload, un equipo con 32 GB podría ser suficiente en función de la longitud de contexto.
- GPU dedicadas: no aplica de forma nativa, ya que el formato es MLX (Apple Silicon). No se documenta compatibilidad con CUDA.
- Cabe en GPU de consumo: no en el sentido tradicional (RTX 4090 con 24 GB no es suficiente para el checkpoint completo); sí en Apple Silicon de gama alta con memoria unificada.
- Opciones de despliegue: MLX (librería mlx), oMLX v0.8.5 o superior (necesario para el ajuste SSD N-gram Offload). Requiere Trust Remote Code para el tokenizer y el chat rendering. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ5e-mtp (esta ficha) | 56,8B (35B backbone) | 3B | no disponible | Apache 2.0 | MLX safetensors | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B | 3B | no disponible | Apache 2.0 | safetensors | Hugging Face |
| Otras cuantizaciones MLX de Qwen4-35B-A3B | 35B | 3B | no disponible | Apache 2.0 | MLX | Hugging Face (no verificadas en la información disponible) |

La comparativa con alternativas de otros fabricantes (por ejemplo, modelos MoE multimodales de Mistral, Meta o Google) no está disponible en la información proporcionada, ya que no se han facilitado datos de rendimiento ni especificaciones de esos modelos.

## Limitaciones y advertencias

- Requiere Trust Remote Code: el tokenizer y el chat rendering ejecutan código Python incluido en el repositorio, lo que implica un riesgo de seguridad si no se confía en el autor. Es imprescindible revisar el código antes de cargarlo en producción.
- La cuantización oQ5e introduce pérdida de precisión respecto al modelo base en BF16; la media efectiva de 5,893 bits/peso puede degradar tareas sensibles a precisión numérica.
- La tabla n-gram de 20,48B parámetros representa el 36% de los pesos lógicos y 14,3 GiB de almacenamiento; en el modo por defecto debe residir en memoria, lo que limita el hardware compatible.
- El modelo está orientado exclusivamente a MLX (Apple Silicon); no es portable a CUDA sin reconversión, lo que restringe su uso en servidores con GPU NVIDIA.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni limitaciones de contexto del modelo base en la documentación proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B por si existieran restricciones adicionales no recogidas en esta ficha.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validación comunitaria ni de pruebas de producción.
- No se documentan resultados de benchmarks, latencia ni throughput, lo que impide evaluar su rendimiento frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ5e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de oQ/oMLX: https://github.com/jundot/omlx
- Pull request de mejora oQe: https://github.com/jundot/omlx/pull/4930
- Pull request de refinamiento del redondeo oQe: https://github.com/jundot/omlx/pull/5292
