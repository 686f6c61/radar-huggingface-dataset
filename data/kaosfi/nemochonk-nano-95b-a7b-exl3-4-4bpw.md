# Kaosfi/NemoChonk-Nano-95B-A7B-exl3-4.4bpw

## Resumen

NemoChonk-Nano-95B-A7B-exl3-4.4bpw es una cuantización EXL3 publicada por el usuario Kaosfi sobre el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) de Mistral AI. El nombre indica 95B de parámetros totales con aproximadamente 7B activos por token, y la cuantización emplea una mezcla de formatos: los expertos enrutados se mantienen en el MXFP4 nativo de Mistral (sin cambios) y el resto de componentes (atención, expertos compartidos, MLPs densos, cabeza LM) se cuantizan en EXL3 a 6.0 bpw, con embeddings en fp16. El resultado es un peso medio de aproximadamente 4.4 bits por parámetro y un tamaño de descarga de 55.8 GB frente a los 63.3 GB del original.

La relevancia de esta ficha es doble: por un lado, documenta una cuantización de un modelo MoE grande que conserva los expertos en MXFP4 nativo, una estrategia poco común que reduce el coste de almacenamiento sin recalcular los pesos de los expertos; por otro, advierte de una limitación operativa importante: el repositorio está preparado para una build privada de exllamav3 y no carga tal cual en la versión pública de exllamav3 (incluida su rama de desarrollo), porque mantiene los nombres de tensor consolidados de Mistral y una configuración `NemoChonkForCausalLM` distinta de la que espera upstream (`NemoChonkForConditionalGeneration`).

El modelo incluye además componentes auxiliares: un indexador DSA en fp16, una cabeza MTP (multi-token prediction) en EXL3 6 bpw y un codificador de visión con adaptador en EXL3 6 bpw, aunque el autor indica que la visión aún no se ha probado en la build utilizada. La licencia es la Mistral 5 Ecosystem Open-Weight License, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), con indexador DSA y cabeza MTP; el nombre del modelo indica 95B totales y ~7B activos |
| Parametros totales | 95B (según el nombre del modelo; no verificado en la información proporcionada) |
| Parametros activos | ~7B (según el nombre del modelo; no verificado en la información proporcionada) |
| Longitud de contexto | No disponible en la información proporcionada; el autor reporta velocidad estable hasta 650-760k tokens de contexto, lo que sugiere soporte de contexto muy largo |
| Tipos de cuantizacion | EXL3 (4.4 bpw medio): expertos enrutados en MXFP4 nativo sin cambios, resto en EXL3 6.0 bpw, cabeza LM en 6 bits, embeddings en fp16, indexador DSA en fp16, cabeza MTP en EXL3 6 bpw, codificador de visión en EXL3 6 bpw |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (other) |
| Formato de pesos | safetensors (repositorio de 55.9 GB; descarga total reportada de 55.8 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con 95B de parámetros totales y aproximadamente 7B activos, según la nomenclatura del nombre. Incluye componentes específicos que se conservan en esta cuantización: expertos enrutados (que representan alrededor del 95% de los pesos), expertos compartidos, MLPs densos, un indexador DSA (probablemente "Deep Sparse Attention" o similar, no detallado en la información disponible) que se ejecuta en cada token en contextos largos, una cabeza MTP (multi-token prediction) para decodificación especulativa y un codificador de visión con adaptador. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica de esta publicación es la estrategia de cuantización híbrida: en lugar de recuantizar los expertos enrutados, se mantienen en el formato MXFP4 nativo de Mistral, que ya ocupa poco espacio, y se aplica EXL3 a 6.0 bpw al resto de componentes. Esto reduce el tamaño total de 63.3 GB a 55.8 GB (un 11.8% menos) con una degradación mínima: según el autor, la perplejidad en wikitext-2 pasa de 6.371 a 6.377, la KLD es de 0.0026 y la coincidencia top-1 es del 97.7%. Además, el indexador DSA y los embeddings se convierten de bf16 a fp16 para GPUs sin aritmética bf16 nativa (MI50/gfx906, V100, Apple M1); el autor afirma que la conversión es exacta para el 99.92% de los valores y que el resto cambia menos de 3e-8.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento y matemáticas: capacidades esperables de un modelo MoE de 95B, aunque no se han publicado benchmarks en la información disponible.
- Generación de código: no confirmada explícitamente en la información proporcionada.
- Capacidades multimodales: el repositorio incluye codificador de visión y adaptador en EXL3 6 bpw, pero el autor indica que la build utilizada es solo texto y que la visión aún no se ha ejecutado.
- Decodificación especulativa: soportada mediante la cabeza MTP incluida (MTP-3 drafting en las pruebas de velocidad).
- Contexto largo: el autor reporta rendimiento estable hasta 650-760k tokens de contexto, lo que indica soporte de ventanas muy extensas.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Procesamiento de documentos extensos: con un contexto que el autor reporta operativo hasta 650-760k tokens, el modelo puede analizar libros completos, expedientes legales o bases de código extensas en una sola pasada, sin fragmentación ni pérdida de coherencia entre secciones.
- Atención al cliente automatizada: un MoE de 95B con ~7B activos ofrece calidad de modelo grande con coste de inferencia de modelo mediano, adecuado para conversaciones multi-turno con historial largo y latencia controlada.
- Generación de código en producción: aunque no se confirma tool calling, el tamaño y la arquitectura MoE lo hacen apto para asistencia de código y revisión de parches en pipelines de CI/CD, siempre que se valide el soporte de herramientas en el motor de inferencia elegido.
- Despliegue en hardware de gama alta con VRAM limitada: la cuantización a 4.4 bpw permite cargar un modelo de 95B en configuraciones multi-GPU de 32 GB (el autor lo ejecuta en 2x MI50 32 GB + RX 7900 XTX), algo inviable con los pesos originales en bf16.
- Investigación sobre cuantización híbrida: el repositorio sirve como referencia reproducible para estudiar el impacto de mantener expertos en MXFP4 nativo mientras se cuantiza el resto en EXL3, con métricas de perplejidad y KLD publicadas.
- Evaluación de modelos MoE de contexto largo: la combinación de indexador DSA, cabeza MTP y ventana de cientos de miles de tokens permite estudiar el comportamiento de atención dispersa y decodificación especulativa en escenarios de recuperación de información a gran escala.
- Prototipado de asistentes multimodales: el codificador de visión incluido (aunque no probado) permitiría, tras validación, tareas de descripción de imágenes y razonamiento visual en el mismo modelo.

## Benchmarks y rendimiento

El autor publica métricas de calidad de la cuantización frente a los pesos originales (mismo motor, wikitext-2 test, 64 x 2048 tokens):

| Metrica | Original | Esta cuantizacion |
|---|---|---|
| Perplejidad | 6.371 | 6.377 |
| KLD | - | 0.0026 |
| Coincidencia top-1 | - | 97.7% |

Rendimiento de inferencia (build privada, 2x MI50 32 GB + RX 7900 XTX, single stream, MTP-3 drafting):

| Metrica | Valor |
|---|---|
| Decode a contexto corto | ~75-120 tok/s |
| Decode a contexto 650-760k | ~75-105 tok/s |
| Prefill con prompt de 6k | ~1,500 tok/s |
| Prefill con prompt de 17k | ~2,700 tok/s |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 55.9 GB en disco; el autor lo ejecuta en 2x MI50 32 GB (64 GB) más una RX 7900 XTX, lo que sugiere que se necesita del orden de 56-64 GB de VRAM para cargar los pesos completos, más overhead de contexto KV.
- GPU recomendadas: el autor lo prueba en AMD MI50 (gfx906) de 32 GB y RX 7900 XTX; por tamaño, encaja en configuraciones multi-GPU de 24-32 GB (por ejemplo, 3x RTX 4090 o 2x A100 40 GB) o en una sola GPU de 80 GB (A100/H100) si el overhead de contexto lo permite.
- Cabe en consumer GPU: no en una sola GPU de consumo; sí en configuraciones multi-GPU de consumo (varias RTX 4090/3090) o en GPUs de workstation con 48 GB o más.
- Opciones de despliegue: EXL3 mediante exllamav3, pero con la advertencia de que este repositorio no carga en la versión pública de exllamav3 (incluida la rama de desarrollo) y requiere una build privada o una adaptación de nombres de tensor y configuración. No hay soporte confirmado en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: decode de ~75-120 tok/s a contexto corto y ~75-105 tok/s a 650-760k de contexto; prefill de ~1,500 tok/s con 6k de prompt y ~2,700 tok/s con 17k, en la configuración de hardware del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-exl3-4.4bpw | 95B totales / ~7B activos (según nombre) | Contexto largo reportado hasta 650-760k | Mistral 5 Ecosystem Open-Weight License | Hugging Face; requiere build privada de exllamav3 o adaptación |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (original) | 95B totales / ~7B activos | No disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face; 63.3 GB |
| Otras cuantizaciones EXL3 de modelos MoE de Mistral | No disponible | No disponible | Según modelo base | No disponible en la información proporcionada |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No carga en exllamav3 público: el autor advierte explícitamente de que el repositorio no funciona en la versión pública de exllamav3 ni en su rama de desarrollo; está hecho y probado solo en una build privada. Usarlo en producción exige adaptar nombres de tensor, configuración y, posiblemente, el almacenamiento MXFP4 de los expertos enrutados.
- Visión no probada: el codificador de visión y el adaptador están incluidos en EXL3 6 bpw, pero la build utilizada es solo texto; el rendimiento multimodal no está validado.
- Sesgos conocidos: no disponibles en la información proporcionada; al ser una cuantización del modelo base, hereda los sesgos de mistralai/NemoChonk-Nano-95B-A7B-Preview.
- Riesgo de alucinación: no cuantificado en la información disponible; la degradación medida de la cuantización es pequeña (perplejidad 6.371 a 6.377, top-1 97.7%), pero no se han evaluado tareas de razonamiento o factualidad.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; el contexto largo se infiere de las pruebas de velocidad hasta 650-760k tokens, pero no hay documentación oficial del límite.
- Restricciones de licencia: Mistral 5 Ecosystem Open-Weight License, con términos específicos de uso comercial que deben revisarse en el archivo LICENSE.md incluido; no es una licencia permisiva estándar.
- Caveat de producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y los parámetros totales/activos no están verificados; la información de tamaño se basa en el nombre del modelo y en las cifras del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kaosfi/NemoChonk-Nano-95B-A7B-exl3-4.4bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia (incluida en el repositorio): LICENSE.md
