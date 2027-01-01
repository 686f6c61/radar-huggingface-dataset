# IteraCompute/SenseNova-Decision-4B-MXFP4

## Resumen

SenseNova-Decision-4B-MXFP4 es una cuantización en formato OCP MXFP4 (compatible con `compressed-tensors` y vLLM) del modelo multimodal sensenova/SenseNova-Decision-4B, realizada por IteraCompute. El modelo base es un sistema de 4.000 millones de parámetros construido sobre el backbone Qwen3.5-4B, diseñado para generar decisiones tipificadas (typed decisions) junto con grounding espacial en imágenes y grounding temporal en vídeo.

IteraCompute publica esta versión reduciendo el checkpoint BF16 de 8,47 GiB a 5,37 GiB (una reducción del 36,6 %), lo que permite ejecutarlo en una GPU de 8 GB (Blackwell, Marlin en Ampere/Hopper o AMD ROCm). Para preservar la precisión de las tareas de grounding, mantiene íntegramente en BF16 la torre de visión, las cabezas de bounding boxes y de intervalos temporales, las puertas de DeltaNet, los embeddings y las RMSNorm.

La relevancia de esta ficha reside en que demuestra una aproximación práctica a la cuantización selectiva de modelos multimodales: solo se cuantizan 96 proyecciones lineales, mientras que los componentes sensibles a la precisión numérica permanecen en BF16, con una SQNR media de 19,013 dB (mínima de 18,87 dB) medida sobre el checkpoint publicado. El repositorio está bajo licencia Apache-2.0 y se distribuye en safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Multimodal transformer (backbone Qwen3.5-4B con DeltaNet/linear attention, torre de visión y cabezas de decisión, grounding espacial y temporal) |
| Parámetros totales | ~4B (según el nombre del modelo; el recuento no está verificado en el repo) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | OCP MXFP4 (E4M2 con escalas E8M0 por bloque de 32 pesos, búsqueda de 3 candidatos por bloque), w4a16, Marlin |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`compressed-tensors`), 2 shards, 844 tensores |

## Arquitectura y entrenamiento

El modelo base `sensenova/SenseNova-Decision-4B` emplea como backbone Qwen3.5-4B (transformer con capas de self-attention y de linear attention/DeltaNet) y añade componentes específicos de tarea: una torre de visión (`model.model.visual.*`), cabezas de grounding espacial (`bbox_head.*`, `bbox_confidence_head.*`) y cabezas de grounding temporal (`temporal_head.*`, `temporal_confidence_head.*`), además de puertas de DeltaNet (`linear_attn.in_proj_a`, `in_proj_b`, `A_log`, `dt_bias` y `conv1d`). Este diseño está orientado a la generación de decisiones estructuradas y a la localización espacial y temporal dentro de contenidos visuales.

Esta variante MXFP4 es una cuantización posterior al entrenamiento (PTQ) realizada por IteraCompute sobre un commit fijado (`e45a98aeb216903eb96e8f0b446b93a2e1d4a454`). Se cuantizan únicamente 96 proyecciones lineales mediante bloques de 32 pesos con escalas E8M0, buscando por bloque entre tres candidatos (`E_base - 1`, `E_base`, `E_base + 1`) para minimizar el error cuadrático medio; el resultado tiene una SQNR media de 19,013 dB (mínima de 18,87 dB, RMSE ~11,20 %). Aspectos clave: la torre de visión, las attention `self_attn.*`, las puertas de DeltaNet, los embeddings (`embed_tokens`, `lm_head`) y todas las RMSNorm quedan en BF16 nativo, lo que supone 4,25 GiB del checkpoint frente a 1,12 GiB de proyecciones cuantizadas. No se aportan en la información disponible detalles sobre el entrenamiento del modelo base (tokens, corpus, RLHF/DPO).

## Capacidades

- Generación de texto conversacional con modalidad de entrada imagen-texto (pipeline `image-text-to-text`).
- Producción de decisiones tipificadas (typed decisions) estructuradas, no solo texto libre.
- Grounding espacial: generación de bounding boxes con cabezas de confianza calibradas para localizar objetos en imágenes.
- Grounding temporal: detección de intervalos temporales en vídeo mediante cabezas dedicadas.
- Procesamiento multimodal que combina vision y lenguaje.
- Capacidades multilingües en inglés (en) y chino (zh).
- Soporte de cuantización selectiva: el modelo cuantizado es compatible con `compressed-tensors` y su despliegue está indicado para vLLM.
- No se documenta en la información disponible soporte de tool calling, function calling, agentes o reasoning multi-paso.

## Casos de uso

- Detección y localización de objetos en imágenes para catálogos o aplicaciones de e-commerce: las cabezas `bbox_head` y `bbox_confidence_head` en BF16 devuelven coordenadas calibradas de los objetos detectados, lo que es útil para tareas de anotación automática o comprobación de inventario.
- Búsqueda temporal en vídeo: las cabezas `temporal_head` y `temporal_confidence_head` localizan el instante o intervalo exacto en el que aparece un evento en un vídeo, lo que resulta adecuado para indexación de archivo audiovisual o generación de clips recortados.
- Decisiones estructuradas en pipelines de automatización: el modelo emite decisiones tipificadas en lugar de texto libre, lo que facilita su integración en flujos donde el postprocesado requiere campos estructurados (p. ej., clasificación de incidencias con localización visual asociada).
- Despliegue en entornos de inferencia limitados: al ocupar 5,37 GiB y caber en una GPU de 8 GB, puede servir en estaciones de trabajo con una única RTX 4060/4060 Ti o en instancias de GPU de menor coste, sin recurrir a modelos más grandes.
- Sistemas de supervisión de contenido visual: al cubrir imagen y vídeo con grounding espacial y temporal, se puede emplear para señalar zonas o momentos concretos en revisiones automáticas o en herramientas de moderación.
- Investigación sobre cuantización multimodal: el repo documenta la SQNR por proyección y la estrategia de protección de BF16 en cabezas y componentes críticos, lo que lo convierte en una referencia para experimentar con OCP MXFP4 en modelos con cabezas de grounding.
- Aplicaciones multilingües en inglés y chino: puede utilizarse en flujos de análisis visual con consultas o salidas en cualquiera de los dos idiomas soportados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento numérico aportado por el autor es la SQNR de cuantización: 19,013 dB de media y 18,87 dB mínima sobre las proyecciones cuantizadas (RMSE ~11,20 %). El repositorio no incluye mediciones de MMLU, HumanEval, GSM8K ni de tareas de grounding.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 5,37 GiB (5,77 GB) en safetensors; el consumo real de inferencia en vLLM añade memoria de activaciones, caché KV y overhead del runtime, por lo que se recomienda una GPU con al menos 8 GB.
- GPU recomendadas: cualquier GPU NVIDIA compatible con Marlin (Ampere en adelante, incluida Blackwell) o GPU AMD con soporte ROCm; para BF16 de referencia se indica una GPU de 12-16 GB.
- Cabe en GPU de consumo: sí, en una única GPU de 8 GB (la carta indica "1x 8 GB GPU (Blackwell · Marlin · AMD ROCm)").
- Opciones de despliegue: vLLM con `compressed-tensors` (es la librería declarada en el repo); no se documentan otras opciones como llama.cpp, Ollama o TGI para este formato MXFP4.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/SenseNova-Decision-4B-MXFP4 (este) | ~4B | no disponible | OCP MXFP4, w4a16, safetensors | Apache-2.0 | HF (repositorio público) |
| sensenova/SenseNova-Decision-4B (BF16) | ~4B | no disponible | BF16, safetensors | Apache-2.0 | HF (modelo base) |
| IteraCompute/SenseNova-Decision-4B-NVFP4 | ~4B | no disponible | NVFP4, safetensors | Apache-2.0 | HF (build hermana, requiere GPU Blackwell) |

Las tres variantes comparten arquitectura y base de entrenamiento; las diferencias están en el formato de cuantización y el tamaño del checkpoint (8,47 GiB BF16, 5,37 GiB MXFP4 y ~4,0 GiB NVFP4). No se dispone de comparativas con modelos de categoría equivalente (otras familias de grounding multimodal) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al derivar de un modelo base de Qwen3.5-4B, heredará los de ese modelo, que no se detallan.
- Riesgo de alucinación: no se publican tasas de alucinación; en tareas de grounding las coordenadas y confidencias deberían validarse en producción, aunque las cabezas se mantienen en BF16 para mitigar la pérdida de precisión.
- Limitación de idioma: solo se declaran inglés (en) y chino (zh); no hay garantía para castellano ni otros idiomas.
- Limitación de contexto: la longitud de contexto no está disponible en la información proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificación, pero conviene revisar las condiciones del modelo base sensenova/SenseNova-Decision-4B (también Apache-2.0 según la carta).
- Caveat de cuantización: la cuantización MXFP4 reduce la fidelidad de las proyecciones lineales; cualquier evaluación de calidad en producción debe hacerse con la versión cuantizada contra la BF16 de referencia, ya que no se han publicado benchmarks de tareas finales.
- El recuento de parámetros no está verificado en el repositorio; no debe inferirse tamaño ni consumo de VRAM a partir de él más allá de lo indicado por el tamaño del checkpoint.
- El despliegue está orientado a vLLM con `compressed-tensors`; otros motores no están validados en la información disponible.

## Enlaces

- Repositorio HF: https://huggingface.co/IteraCompute/SenseNova-Decision-4B-MXFP4
- Modelo base: https://huggingface.co/sensenova/SenseNova-Decision-4B
- Build NVFP4 hermana: https://huggingface.co/IteraCompute/SenseNova-Decision-4B-NVFP4
- Colección de cuantizaciones de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-mxfp4-and-fp8-open-weight-quantizations-171-models-6b17b7402d966c3919ccd775
- Página de modelos de IteraCompute: https://iteracompute.com/models/
- Página de IteraBot: https://iteracompute.com/harness/
- Imagen de portada: https://huggingface.co/IteraCompute/SenseNova-Decision-4B-MXFP4/resolve/main/assets/iteracompute-cover.png
