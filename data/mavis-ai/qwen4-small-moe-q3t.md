# mavis-ai/Qwen4-Small-MoE-Q3T

## Resumen

mavis-ai/Qwen4-Small-MoE-Q3T es una cuantización sin datos (data-free) del modelo multimodal Qwen4-35B-A3B de Alibaba, empaquetada para su uso en R.E.V.I.S., un sistema operativo cognitivo local para macOS sobre Apple silicon. El modelo base es un mixture-of-experts de 35.000 millones de parámetros totales con 3.000 millones activos por token, 40 capas (30 Gated DeltaNet más 10 Qwen Sparse Attention) con 256 expertos enrutados (8 activos por token más 1 compartido), ventana de contexto nativa de 1.048.576 tokens y entrada de texto, imágenes y vídeo.

La particularidad de este paquete es su formato Q3T: los expertos enrutados se almacenan como tensores con codificación trellis de 3 bits por peso, mientras que el resto de matrices lineales del modelo de texto (416 matrices, incluidas embeddings y LM head) usan cuantización afín de 8 bits con grupo de tamaño 64. El router, las puertas, las normas y la torre de visión permanecen en BF16. El peso total ocupa 16,17 GB (15,1 GiB) y se acompaña de un drafter MTP cuantizado a 8 bits de 1,14 GB.

Es relevante porque demuestra una ruta de compresión agresiva (3 bits en los expertos, que concentran la mayor parte de los parámetros) manteniendo el resto de la red en precisión superior, lo que permite ejecutar un modelo MoE de 35B en hardware Apple silicon con memoria unificada. Además, el modelo depende de una tabla de embeddings de n-gramas de 20.000 millones de parámetros que se distribuye en un repositorio separado obligatorio, y solo funciona en el motor de inferencia propietario de R.E.V.I.S. v1.3.5 o superior, no en mlx-lm, transformers ni vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts multimodal: 40 capas (30 Gated DeltaNet + 10 Qwen Sparse Attention), cada una seguida de MoE; hidden size 2048; 256 expertos enrutados con 8 activos por token + 1 compartido; tamaño intermedio de experto 512; vocabulario 248320 |
| Parametros totales | 35B en el modelo base (35B-A3B); el paquete incluye además un drafter MTP de 2B y requiere una tabla de n-gramas de 20B en repositorio aparte |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | Q3T: expertos enrutados con trellis de 3 bits; resto de lineales del modelo de texto en afín de 8 bits (grupo 64); router, puertas, proyecciones de índice, normas y tensores de estado en BF16; torre de visión en BF16; caché KV en 8 bits en tiempo de ejecución; tabla de n-gramas en 8 bits (Q8) o BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model-core y model-experts, 9 ficheros); tokenizador tiktoken; requiere motor R.E.V.I.S. con decodificación trellis |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina capas Gated DeltaNet (un mecanismo de atención lineal con estado recurrente) y Qwen Sparse Attention, intercaladas con bloques de mezcla de expertos. Cada capa MoE contiene 256 expertos enrutados de los que se activan 8 por token, más un experto compartido, con tamaño intermedio de 512. El modelo incorpora además una tabla de embeddings de n-gramas de 20.000 millones de parámetros (bigramas y trigramas, 160.003.584 filas de 128 valores) que se lee en la capa 2, y un módulo MTP (multi-token prediction) de 2B que actúa como drafter para decodificación especulativa.

Este paquete concreto no es un fine-tune: es una cuantización sin datos de calibración (data-free) de los pesos BF16 de la revisión `c06f0c19d9411aba77f8d5948f69ae825c7161cb` del checkpoint oficial. La innovación técnica principal es el esquema Q3T, que aplica codificación trellis de 3 bits únicamente a los expertos enrutados (donde reside el grueso de los parámetros) y mantiene el resto de matrices lineales en 8 bits afín con escala y sesgo reajustados por mínimos cuadrados, dejando en BF16 los componentes sensibles (router, puertas de escritura residual, proyecciones `in_proj_a`/`in_proj_b` de Gated DeltaNet, proyección del indexador, normas y tensores de estado). El drafter MTP incluido (`Qwen4-35B-A3B-Draft-Q8` con `ProposalHead`) habilita decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento multimodal: acepta texto, imágenes y vídeo como entrada (pipeline `image-text-to-text`).
- Razonamiento multi-paso y soporte de agentes, orientado al sistema R.E.V.I.S. de IA multiagente local.
- Decodificación especulativa mediante el drafter MTP incluido en el paquete.
- Ventana de contexto nativa de 1.048.576 tokens, adecuada para documentos y conversaciones muy largos.
- Mezcla de expertos con 3B parámetros activos, lo que reduce el coste computacional por token frente a un modelo denso de 35B.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Asistente local en macOS sobre Apple silicon: el paquete está diseñado para R.E.V.I.S. v1.3.5+, de modo que un Mac con memoria unificada suficiente puede ejecutar un MoE de 35B (3B activos) sin conexión a la nube, con la tabla de n-gramas en 8 bits (23,04 GB) o BF16 (40,96 GB) colocada junto al paquete.
- Análisis de documentos e imágenes de gran extensión: la ventana de 1.048.576 tokens permite procesar libros completos, expedientes o vídeos largos en una sola pasada sin troceado agresivo.
- Agentes multi-paso locales: el soporte de R.E.V.I.S. para IA multiagente y la decodificación especulativa con el drafter MTP reducen la latencia en bucles de razonamiento encadenado.
- Comprensión de vídeo y capturas: la entrada de vídeo e imagen del modelo base permite tareas de descripción, resumen o extracción de información sobre material audiovisual en local.
- Prototipado de investigación sobre cuantización trellis: el paquete sirve como referencia práctica de un esquema de 3 bits en expertos MoE con el resto en 8 bits, útil para estudiar el impacto de la compresión selectiva.
- Despliegue con requisitos de privacidad estrictos: al ejecutarse íntegramente en local mediante R.E.V.I.S., encaja en escenarios donde los datos no pueden salir del dispositivo (sanidad, legal, documentación interna).
- Evaluación comparativa de decodificación especulativa: el drafter MTP incluido permite medir ganancias de throughput frente a decodificación autoregresiva estándar en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que las cifras de KLD y velocidad se midieron con la tabla de n-gramas Q8, pero no incluye los valores numéricos en la información proporcionada.

## Requisitos de hardware

- VRAM/memoria unificada: los pesos del paquete ocupan 16,17 GB (15,1 GiB); el drafter MTP añade 1,14 GB; la tabla de n-gramas obligatoria suma 23,04 GB (21,5 GiB) en Q8 o 40,96 GB (38,1 GiB) en BF16. En total, el mínimo práctico ronda los 40 GB de memoria con la tabla Q8, más la caché KV en 8 bits.
- GPU recomendadas: no disponible; el paquete está orientado a Apple silicon (macOS 27 o superior) con memoria unificada, no a GPU NVIDIA.
- Compatibilidad con GPU de consumo: no aplica en el sentido habitual; requiere Apple silicon con memoria unificada suficiente para pesos, tabla de n-gramas y caché KV.
- Opciones de despliegue: exclusivamente R.E.V.I.S. v1.3.5 o superior, cuyo motor de inferencia incluye los kernels de decodificación trellis. No es compatible con mlx-lm, mlx-vlm, transformers ni vLLM.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mavis-ai/Qwen4-Small-MoE-Q3T | 35B totales / 3B activos (más tabla de n-gramas de 20B y drafter MTP de 2B) | 1.048.576 | Apache 2.0 | Solo en R.E.V.I.S. v1.3.5+ sobre Apple silicon |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (más tabla de n-gramas de 20B y drafter MTP de 2B) | 1.048.576 | Apache 2.0 | Pesos BF16 oficiales; ecosistema estándar de inferencia |
| mavis-ai/Qwen4-Small-NGram-Q8 | Tabla de n-gramas de 20B cuantizada a 8 bits | no aplica | Apache 2.0 | Complemento obligatorio del paquete Q3T |
| mavis-ai/Qwen4-Small-NGram | Tabla de n-gramas de 20B en BF16 | no aplica | Apache 2.0 | Complemento alternativo del paquete Q3T |

No se dispone de datos de rendimiento comparativo entre el paquete Q3T y el modelo base BF16 en la información proporcionada.

## Limitaciones y advertencias

- Dependencia obligatoria de una tabla de n-gramas externa: sin `mavis-ai/Qwen4-Small-NGram-Q8` o `mavis-ai/Qwen4-Small-NGram` colocada junto al directorio del paquete, la carga se rechaza con el código `unsupportedProfile` antes de cargar nada.
- Incompatibilidad total con el ecosistema estándar: no funciona en mlx-lm, mlx-vlm, transformers ni vLLM; requiere R.E.V.I.S. v1.3.5 o superior y macOS 27 o posterior.
- La cuantización Q3T de 3 bits en los expertos puede degradar la calidad frente al modelo BF16; la model card no publica cifras de KLD en la información disponible.
- No es un fine-tune: no se aplicó entrenamiento alguno, por lo que conserva los sesgos y limitaciones del modelo base Qwen4-35B-A3B.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la información disponible.
- Idiomas soportados no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los derechos del modelo subyacente pertenecen al Qwen Team de Alibaba Group y mavis-ai declara no reclamar propiedad alguna.
- El paquete se distribuye con el drafter MTP y la caché KV en 8 bits, lo que añade requisitos de memoria adicionales a los pesos.
- El recuento de parámetros de la plataforma Hugging Face no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/mavis-ai/Qwen4-Small-MoE-Q3T
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla de n-gramas Q8 (estándar): https://huggingface.co/mavis-ai/Qwen4-Small-NGram-Q8
- Tabla de n-gramas BF16: https://huggingface.co/mavis-ai/Qwen4-Small-NGram
- Sitio oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- Perfil en X de mavis-ai: https://x.com/mavis_ai_jp
