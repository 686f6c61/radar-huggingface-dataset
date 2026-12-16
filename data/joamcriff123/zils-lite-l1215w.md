# joamCriff123/zils-lite-l1215w

## Resumen

zils-lite-l1215w es un modelo de decisión ("decision-model") derivado mediante ajuste fino de Qwen/Qwen3.5-0.8B, publicado por el usuario joamCriff123 en Hugging Face. Pertenece a la familia "d3-lite" y está orientado al "pool lite" de la subred 127 de Zils, según indica su model card. Su pipeline declarado es feature-extraction, lo que sugiere que su función principal es producir representaciones o puntuaciones internas para la toma de decisiones dentro de ese ecosistema, más que generar texto libre.

El modelo cuenta con 852.985.920 parámetros totales según los metadatos del Hub y un tamaño de repositorio de 1,7 GB, coherente con pesos en safetensors de precisión completa o mixta. La arquitectura declarada es qwen3_5, con código personalizado (custom_code) y compatibilidad con endpoints. La licencia es Apache-2.0.

Su relevancia es limitada fuera del contexto de Zils: se trata de un ajuste fino de nicho, sin descargas ni likes en el momento de la consulta, sin idiomas declarados y sin documentación técnica detallada en la model card. Resulta útil como ejemplo de modelo de decisión ligero basado en un backbone de menos de mil millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer, según familia Qwen3.5); requiere custom_code |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen3.5-0.8B, un transformer de la familia Qwen3.5 con aproximadamente 853 millones de parámetros. La model card lo describe como un "d3-lite decision body" para el pool lite de la subred 127 de Zils, lo que indica un ajuste fino orientado a una tarea de decisión específica dentro de esa red. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o supervisión directa.

El repositorio incluye código personalizado (custom_code), por lo que la carga del modelo requiere confiar en la implementación empaquetada por el autor y no solo en la clase estándar de transformers. No se detallan innovaciones técnicas adicionales como decodificación especulativa, atención lineal o modos de razonamiento.

## Capacidades

- Extracción de características y representaciones internas (pipeline feature-extraction declarado).
- Toma de decisiones dentro del ecosistema Zils (subred 127, pool lite), según la model card.
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Puntuación de decisiones en la subred Zils: el modelo actúa como "decision body" del pool lite, evaluando entradas y produciendo la señal de decisión que espera el protocolo de la subred.
- Extracción de embeddings para clasificación downstream: al declararse feature-extraction, puede usarse para obtener representaciones de texto y alimentar un clasificador ligero entrenado aparte.
- Filtrado o enrutamiento dentro de pipelines de Zils: con 853 millones de parámetros cabe en GPU de gama media y permite evaluar muchas entradas por segundo en un nodo del pool lite.
- Prototipado de agentes de decisión de bajo coste: sirve como base para experimentar con ajustes finos adicionales sobre un backbone Qwen3.5 pequeño antes de escalar a modelos mayores.
- Evaluación comparativa de ajustes finos: útil como referencia para medir el efecto del ajuste fino d3-lite frente al Qwen3.5-0.8B original en tareas de decisión.
- Despliegue en entornos con recursos limitados: su tamaño permite servirlo en una única GPU consumer si se confirma la compatibilidad de custom_code con el runtime elegido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7 GB en fp16/bf16 (852,99 M de parámetros × 2 bytes); en torno a 0,9 GB en cuantización de 8 bits y 0,5 GB en 4 bits, si el custom_code admite cuantización.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son suficientes con holgura.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer modernas con 4 GB o más.
- Opciones de despliegue: transformers (obligatorio por custom_code); vLLM, TGI, llama.cpp y Ollama solo si el código personalizado es compatible, lo cual no está documentado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zils-lite-l1215w | 852,99 M | no disponible | decision-model / feature-extraction | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible en esta ficha | modelo base de propósito general | Apache-2.0 (según base) | Hugging Face, ampliamente disponible |
| Modelos de decisión de nicho comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación más directa es con su propio modelo base, Qwen/Qwen3.5-0.8B: zils-lite-l1215w añade un ajuste fino específico para el pool lite de Zils y código personalizado, pero carece de documentación pública sobre mejoras medibles. No se dispone de información sobre otros modelos de decisión de la misma categoría para comparar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar de Qwen3.5-0.8B hereda los sesgos del modelo base, que no se documentan aquí.
- Riesgo de alucinación: no evaluado; al ser un modelo de decisión y no de generación, el riesgo se traslada a decisiones incorrectas en el protocolo Zils.
- Limitaciones de contexto o idioma: no se declaran idiomas ni longitud de contexto; no se puede asumir soporte multilingüe.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el repositorio incluye código personalizado y remite a LICENSE y NOTICE para atribuciones upstream; conviene revisar ambos archivos antes de producción.
- Caveat de producción: el modelo requiere custom_code, lo que implica ejecutar código del autor; no hay evidencia de auditoría, pruebas ni mantenimiento (0 descargas, 0 likes, creado y actualizado el mismo día).
- No se documenta compatibilidad con runtimes estándar de alto rendimiento (vLLM, TGI, llama.cpp), lo que limita el despliegue escalable.
- La model card es mínima (unas pocas líneas) y no ofrece detalles de entrenamiento, evaluación ni uso previsto más allá de la referencia al pool lite de Zils.

## Enlaces

- Hugging Face: https://huggingface.co/joamCriff123/zils-lite-l1215w
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
