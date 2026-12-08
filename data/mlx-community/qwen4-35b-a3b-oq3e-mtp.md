# mlx-community/Qwen4-35B-A3B-oQ3e-mtp

## Resumen

Qwen4-35B-A3B-oQ3e-mtp es una cuantización de precisión mixta en formato MLX del modelo Qwen/Qwen4-35B-A3B, publicada por la comunidad mlx-community para su ejecución en hardware Apple Silicon. El modelo base es un mixture-of-experts (MoE) multimodal de tipo vision-language con 35.000 millones de parámetros totales y 3.000 millones activos por token, desarrollado por Alibaba Qwen. Esta versión añade además una tabla de embeddings n-gram de 20.000 millones de parámetros y una cabeza de predicción multi-token (MTP) de 2.000 millones, lo que eleva el recuento total del checkpoint a 56.823.261.843 parámetros.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: cuantización de precisión mixta guiada por sensibilidad de capas (esquema oQ3e de oMLX), decodificación especulativa mediante MTP y una tabla n-gram con offload a SSD. El resultado es un checkpoint de 30,855 GB en memoria (o 18,1 GB con offload) que permite ejecutar un modelo de 35B activando solo 3B por token en equipos con memoria unificada relativamente modesta.

La arquitectura del modelo base combina Gated DeltaNet con Qwen Sparse Attention (QSA) y flujos residuales con compuertas (Gated Residual streams), e incluye codificador visual y pipeline image-text-to-text. La licencia es Apache 2.0, heredada del modelo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE vision-language con Gated DeltaNet, Qwen Sparse Attention (QSA) y Gated Residual streams; incluye codificador visual y cabeza MTP |
| Parametros totales | 56.823.261.843 (checkpoint completo: 35,038B backbone + 20,480B n-gram + 0,447B vision + 0,859B MTP) |
| Parametros activos | 3B (modelo base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta oQ3e: affine 3/4/5/6/8 bits con grupos de 64 o 128; n-gram affine 4-bit grupo 32; tensores residuales y vision encoder en BF16. Media efectiva de 3,808 bits/peso en el backbone y 4,344 bits/peso en el checkpoint completo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un mixture-of-experts multimodal que combina capas de atención con Gated DeltaNet (una variante de atención lineal con estado recurrente) y Qwen Sparse Attention, junto con flujos residuales con compuertas. El checkpoint incorpora cuatro componentes diferenciados: el backbone lingüístico de 35,038B parámetros, un codificador visual de 0,447B, una cabeza MTP de 0,859B para decodificación especulativa y una tabla de embeddings n-gram de 20,480B parámetros. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La cuantización oQ3e, aplicada con oMLX v0.8.5, asigna bits por sensibilidad medida de cada capa y redondea cada grupo con una importance matrix de 1024 muestras por 512 tokens, seguida de un refit de escala y sesgo por mínimos cuadrados ponderados. La tabla n-gram se cuantiza con su propia política, nunca por debajo de 4 bits, y queda fuera del presupuesto de bits de los pesos residentes. La actualización del 7 de diciembre de 2026 sustituyó únicamente los pesos MTP por los del modelo fuente, manteniendo las salidas idénticas y acelerando la decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline es image-text-to-text, por lo que acepta imágenes y texto como entrada.
- Procesamiento de imágenes mediante el codificador visual de 0,447B parámetros, conservado en BF16 para preservar calidad.
- Decodificación especulativa con cabeza MTP, que acelera la generación al predecir varios tokens por paso.
- Recuperación mediante tabla n-gram de 20,480B parámetros, con soporte de offload a SSD para reducir el uso de memoria.
- Capacidades de código y matemáticas: no disponibles de forma explícita en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint MLX está pensado para ejecutarse en equipos Mac con memoria unificada, aprovechando la cuantización de 3,808 bits/peso del backbone para reducir el peso en memoria a 15,531 GiB.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, puede emplearse para extraer y resumir información de capturas, formularios o figuras en pipelines de análisis documental.
- Despliegue con memoria limitada: la opción SSD N-gram Offload reduce el peso residente de 30,9 GB a 18,1 GB, lo que permite ejecutar el modelo en configuraciones de memoria más ajustadas a costa de latencia de lectura.
- Generación interactiva de baja latencia: la cabeza MTP habilita decodificación especulativa, útil en asistentes conversacionales donde importa el tiempo por token.
- Prototipado de investigación en MoE multimodal: la combinación de Gated DeltaNet, QSA y MTP permite experimentar con arquitecturas híbridas de atención y decodificación especulativa.
- Evaluación comparativa de esquemas de cuantización: el checkpoint documenta de forma granular la distribución de bits por capa, lo que sirve para estudiar el impacto de la precisión mixta en calidad y memoria.
- Servicio de inferencia en entornos MLX: integrable en aplicaciones macOS o iOS mediante la librería mlx, sin necesidad de GPUs dedicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria en modo por defecto (tabla n-gram en memoria): 30,9 GB / 28,7 GiB de pesos, más caché KV y buffers de ejecución.
- Memoria con SSD N-gram Offload activado: 18,1 GB / 16,8 GiB de pesos residentes; la tabla de 12,8 GB permanece en SSD y se leen solo las filas necesarias por token.
- Hardware objetivo: equipos Apple Silicon con memoria unificada; el formato MLX no está pensado para GPUs NVIDIA o AMD.
- GPU recomendadas: no aplica en el sentido convencional; se requiere un Mac con memoria unificada suficiente (orientativamente 32 GB o más en modo por defecto, 24 GB o más con offload, sin contar caché KV).
- Despliegue: librería mlx y oMLX (v0.8.5 o superior para el esquema oQ3e). No es compatible con vLLM, llama.cpp, Ollama ni TGI por el formato y las capas específicas (Gated DeltaNet, QSA, MTP, tabla n-gram).
- Latencia y throughput: no disponibles de forma numérica; la model card solo indica que la actualización MTP acelera la decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ3e-mtp (esta ficha) | 56,8B (checkpoint) / 35B base | 3B | no disponible | MLX safetensors, 3,808 bits/peso backbone | Apache 2.0 | Incluye n-gram de 20B y cabeza MTP; solo Apple Silicon |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B | 3B | no disponible | safetensors BF16 | Apache 2.0 | Referencia sin cuantizar; requiere mucha más memoria |
| Otras cuantizaciones MLX de la comunidad | no disponible | no disponible | no disponible | MLX | Apache 2.0 | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información sobre alternativas de otros autores con la misma arquitectura o tarea en los datos proporcionados.

## Limitaciones y advertencias

- Requiere Trust Remote Code: el tokenizador y el renderizado de chat ejecutan código Python incluido en el repositorio, lo que implica un riesgo de seguridad si no se audita la fuente.
- Exclusivo de Apple Silicon: el formato MLX y las capas específicas (Gated DeltaNet, QSA, MTP, n-gram) no se pueden ejecutar en GPUs NVIDIA ni en frameworks estándar como vLLM o llama.cpp.
- La cuantización a 3 bits en el 56,7% de los pesos lógicos puede degradar la calidad frente al modelo base en tareas sensibles; no se han publicado evaluaciones comparativas.
- La tabla n-gram de 20,480B parámetros domina el checkpoint (36% de los pesos lógicos) y su offload a SSD introduce latencia adicional por lectura de filas.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo generativo multimodal, es esperable en tareas de descripción de imágenes y recuperación factual.
- Sesgos conocidos: no disponibles; dependen del dataset de entrenamiento del modelo base, no documentado aquí.
- Idiomas soportados: no disponibles, lo que impide garantizar calidad multilingüe.
- Longitud de contexto: no disponible, lo que limita la planificación de cargas con documentos largos.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del código de tokenizador incluido.
- El checkpoint se actualizó el 7 de diciembre de 2026 solo en los pesos MTP; versiones anteriores pueden diferir en velocidad de decodificación.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ3e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio oMLX: https://github.com/jundot/omlx
- PR de mejora oQe: https://github.com/jundot/omlx/pull/4930
- PR de refinamiento de redondeo oQe: https://github.com/jundot/omlx/pull/5292
