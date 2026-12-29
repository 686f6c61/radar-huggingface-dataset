# mlx-community/Qwen4-35B-A3B-oQ6e-mtp

## Resumen

Qwen4-35B-A3B-oQ6e-mtp es una cuantización de precisión mixta en formato MLX del modelo Qwen4-35B-A3B, un modelo de lenguaje y visión de tipo mixture-of-experts (MoE) desarrollado por Qwen (Alibaba). El checkpoint original tiene 35.000 millones de parámetros con 3.000 millones activos por token, y combina Gated DeltaNet con Qwen Sparse Attention (QSA) en flujos residuales con compuerta (Gated Residual streams). La versión publicada por mlx-community añade el head de predicción multi-token (MTP) actualizado y una tabla de embeddings de n-gramas de 20.000 millones de parámetros.

La relevancia de esta variante es práctica: el checkpoint completo ocupa 48,717 GB (45,371 GiB) con una media efectiva de 6,859 bits por peso, lo que permite ejecutar un modelo de 35B en hardware Apple Silicon mediante MLX, con opciones de descarga parcial de la tabla de n-gramas a SSD que reducen los pesos residentes en memoria a 30,8 GB (28,7 GiB). La cuantización oQ6e asigna bits por sensibilidad medida de cada capa en lugar de aplicar una precisión uniforme, con 33,018B de pesos en 6 bits afín (grupo 64) y el resto en 8 bits o BF16.

Es un modelo de pipeline image-text-to-text (visión y lenguaje), publicado bajo licencia Apache 2.0, con 42.277 descargas y 74 likes en el momento de la consulta. Resulta especialmente interesante para quienes desarrollan aplicaciones multimodales locales en macOS con Apple Silicon y quieren aprovechar la decodificación especulativa del head MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) visión-lenguaje; Gated DeltaNet + Qwen Sparse Attention (QSA); Gated Residual streams; head MTP |
| Parametros totales | 56,823B en el checkpoint (35,038B backbone de lenguaje + 20,480B n-gram embedding + 0,447B vision encoder + 0,859B MTP head); el modelo base declara 35B totales y 3B activos |
| Parametros activos | 3B (según modelo base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ6e (precisión mixta oQ): 6 bits afín grupo 64, 8 bits afín grupo 128 y 64, BF16; n-gram afín 6 bits grupo 32; media efectiva 6,665 bits/peso (backbone) y 6,859 bits/peso (checkpoint completo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE multimodal con 35.000 millones de parámetros y 3.000 millones activos por token, que empareja Gated DeltaNet con Qwen Sparse Attention (QSA) y emplea flujos residuales con compuerta. Incluye un encoder de visión (0,447B de parámetros lógicos, 0,832 GiB en BF16), un backbone de lenguaje de 35,038B y un head de predicción multi-token (MTP) de 0,859B destinado a decodificación especulativa. La cuantización añade una tabla de embeddings de n-gramas de 20,480B (16,690 GiB) que estará disponible para acelerar la decodificación.

Los datos de entrenamiento del modelo base —número de tokens, composición del dataset, uso de RLHF o DPO— no están disponibles en la información proporcionada. Sí están documentados los detalles del proceso de cuantización: se realizó con oQ (oMLX v0.8.5), una cuantización de precisión mixta que asigna bits según la sensibilidad medida de cada capa y redondea cada grupo con una matriz de importancia (1024 muestras × 512 tokens) y un reajuste ponderado por mínimos cuadrados de escala y sesgo. La tabla de n-gramas sigue una política de cuantización propia, con un mínimo de 4 bits, fuera del presupuesto de bits de los pesos residentes. Las escalas, sesgos y los tensores no cuantizados (incluido el encoder de visión) se almacenan en BF16. La actualización del 7 de diciembre de 2026 incorpora solo los nuevos pesos MTP del modelo base, de modo que las salidas no cambian y la decodificación MTP es más rápida.

## Capacidades

- Generación de texto y razonamiento con un MoE de 35B (3B activos), orientado a eficiencia computacional.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con encoder de visión integrado de 0,447B de parámetros.
- Decodificación especulativa mediante head MTP de 0,859B y tabla de n-gramas de 20,480B, que acelera la generación.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y de agentes multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking mode): no disponible en la información proporcionada.
- Ejecución local en Apple Silicon a través de la librería MLX y del runtime oMLX.

## Casos de uso

- Asistente multimodal local en macOS: el modelo procesa entradas de imagen y texto en un flujo image-text-to-text, por lo que puede responder preguntas sobre capturas de pantalla, documentos escaneados o fotografías sin enviar datos a la nube, gracias a su encoder de visión en BF16 y a la ejecución mediante MLX.
- Análisis de documentos con OCR y resumen: con la entrada de imagen-texto, puede transcribir y resumir facturas, contratos o informes escaneados en local, manteniendo los datos dentro del dispositivo.
- Generación asistida con decodificación especulativa: el head MTP y la tabla de n-gramas están diseñados para acelerar la generación de texto, lo que resulta adecuado en tareas de escritura larga o autocompletado donde la latencia por token es crítica.
- Prototipado de agentes multimodales en investigación: la combinación de MoE (3B activos) con visión permite iterar experimentalmente en un equipo con 32-48 GB de memoria unificada, sin necesidad de GPUs dedicadas.
- Evaluación de cuantizaciones de precisión mixta: el checkpoint documenta exhaustivamente su distribución de bits (58,106% en 6 bits afín grupo 64, 36,042% en n-gram de 6 bits), lo que lo convierte en un caso de estudio reproducible para comparar oQ6e frente a otras precisiones.
- Chat de imágenes con contexto largo en escritorio: aunque la longitud de contexto no está especificada en esta ficha, el modelo está pensado para conversaciones multi-turno con imágenes en aplicaciones de escritorio, usando la opción SSD N-gram Offload para reducir la memoria residente a 28,7 GiB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K, vision benchmarks ni comparativas con otros modelos; únicamente documenta el proceso de cuantización, la distribución de bits y los requisitos de memoria.

## Requisitos de hardware

- Memoria para pesos residentes: 48,7 GB (45,4 GiB) con la tabla de n-gramas en memoria; 30,8 GB (28,7 GiB) activando SSD N-gram Offload en oMLX, que mantiene los 17,9 GB de tabla en disco y lee solo las filas necesarias por token.
- A esta cifra hay que sumar KV cache y buffers de runtime, cuyo tamaño depende de la longitud de contexto y del batch.
- Plataforma: diseñado para Apple Silicon mediante MLX (oMLX ≥ 0.8.6 recomendado; en versiones anteriores hay que activar Trust Remote Code por el código Python del tokenizer y del renderizado de chat incluido en el repositorio).
- Cabe en equipos con 64 GB de memoria unificada; con 32 GB solo es viable si se combina SSD N-gram Offload y se limita el contexto, dado que faltan los buffers KV sobre los 28,7 GiB base.
- Opciones de despliegue: runtime oMLX y librería MLX. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que trabajan con pesos en formatos distintos a MLX safetensors.
- Latencia y throughput: no disponibles. La ficha menciona que el head MTP actualizado hace más rápida la decodificación MTP, pero no cuantifica tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ6e-mtp | 35B base (56,823B en checkpoint con n-gram y MTP) | 3B | no disponible | Apache 2.0 | MLX safetensors |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | no disponible | Apache 2.0 | safetensors (formato original) |
| Otras cuantizaciones MLX del mismo base | no disponible en la información proporcionada | 3B | no disponible | Apache 2.0 | MLX safetensors |

La comparativa cuantitativa de rendimiento con modelos de la misma categoría (otros MoE de ~35B con ~3B activos) no está disponible en la información proporcionada. Frente al checkpoint base no cuantizado, esta variante reduce el tamaño a 48,7 GB con 6,859 bits/peso efectivos, a cambio de una pérdida de precisión no cuantificada en la card.

## Limitaciones y advertencias

- La longitud de contexto máxima no está documentada en la información disponible; hay que consultar la model card del modelo base.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingüe.
- La cuantización a 6 bits afín en el 58% de los pesos introduce pérdida de precisión no cuantificada frente al modelo base en BF16; no hay benchmarks que la midan.
- El repositorio incluye código Python (tokenizer y renderizado de chat) que oMLX ejecuta al cargar el modelo si está activado Trust Remote Code en versiones anteriores a 0.8.6, lo que implica riesgo de ejecución de código no auditable.
- Sin soporte en los principales servidores de inferencia (vLLM, TGI, llama.cpp, Ollama); el despliegue queda restringido al ecosistema Apple Silicon y MLX.
- Riesgo de alucinación inherente a modelos de lenguaje de 35B con 3B activos; no hay datos de fidelidad ni de mitigación.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0, compatible con uso comercial, pero el autor de la cuantización no ofrece garantías adicionales.
- El tamaño del repo (62,3 GB) y los requisitos de memoria (45,4 GiB en modalidad por defecto) hacen inviable el despliegue en equipos de 16-24 GB de memoria unificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de la herramienta de cuantización oQ / oMLX: https://github.com/jundot/omlx
- Detalles de oQe (PR #4930): https://github.com/jundot/omlx/pull/4930
- Detalles del redondeo oQe (PR #5292): https://github.com/jundot/omlx/pull/5292
