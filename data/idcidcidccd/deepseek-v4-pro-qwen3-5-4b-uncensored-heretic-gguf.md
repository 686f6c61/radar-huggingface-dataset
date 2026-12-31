# idcidcidccd/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF

## Resumen
Repositorio de cuantizaciones GGUF estáticas generadas por mradermacher a partir del modelo base `xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic` y subidas por el usuario `idcidcidccd` en Hugging Face. El modelo de origen es una variante "abliterated" o decensada, derivada de la familia Qwen3.5 de 4B parámetros, entrenada con técnicas de destilación desde DeepSeek, SFT y ajustes específicos en matemáticas y STEM. Los parámetros totales registrados en el Hub son 4.326.350.848 (aproximadamente 4,33 mil millones), lo que lo sitúa en la categoría de modelos pequeños aptos para GPU de consumo.

La relevancia de este repositorio es práctica: ofrece pesos en formato GGUF en cuantizaciones que van desde Q2_K (2,1 GB) hasta F16 (8,8 GB), además de suplementos multimodales mmproj (0,5 GB en Q8_0 y 0,8 GB en F16), lo que permite ejecutar el modelo con llama.cpp, Ollama y otros runtimes basados en GGUF en hardware modesto. La licencia declarada es Apache 2.0 y el modelo soporta seis idiomas: inglés, chino, coreano, japonés, español y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5, con destilación desde DeepSeek, SFT y etiquetas de razonamiento y multi-token prediction (MTP); detalles de capas y atención no disponibles |
| Parametros totales | 4.326.350.848 (aprox. 4,33B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, IQ4_XS, Q5_K_S, Q5_K_M, Q6_K, Q8_0; suplementos mmproj Q8_0 y f16 |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); modelo base en formato transformers/HF |

## Arquitectura y entrenamiento
Según las etiquetas del repositorio y de la model card, el modelo base emplea la arquitectura de la familia Qwen3.5 con 4,33B parámetros, combinada con un proceso de destilación a partir de DeepSeek (etiquetas `distillation` y `deepseek`), SFT y multi-token prediction (`mtp`). También se etiqueta `reasoning` y `math`/`stem`, lo que indica un ajuste orientado a razonamiento, matemáticas y materias científicas. No se dispone de datos específicos sobre número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO.

Este repositorio en concreto no entrena un modelo nuevo: contiene cuantizaciones GGUF estáticas producidas con el pipeline de mradermacher (versión de cuantización 2, `output_tensor_quantised: 1`, conversión de tipo HF). Se ofrecen tanto quants estándar (K-quants y Q-quants sin importancia de pesos) como variantes ponderadas por imatrix en un repositorio hermano (`mradermacher/...-i1-GGUF`, no incluido en la URL listada). El sufijo `UNCENSORED-heretic` y las etiquetas `abliterated`/`decensored` señalan que el modelo de origen fue modificado para reducir los mecanismos de rechazo o filtros de contenido.

## Capacidades
- Generación de texto y conversación multi-turno (`conversational`, `text-generation-inference`).
- Razonamiento con soporte de etiquetas think, según la etiqueta `reasoning`.
- Matemáticas y materias STEM, según las etiquetas `math` y `stem`.
- Capacidades multimodales, acreditadas por la presencia de suplementos mmproj (Q8_0 y F16) en el repositorio.
- Multilingüe: inglés, chino, coreano, japonés, español y ruso.
- Comportamiento sin censura o decensado, según las etiquetas `uncensored`, `decensored`, `abliterated`.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso
- Asistente conversacional local: el modelo puede ejecutarse en portátiles con GGUF Q4_K_M (2,9 GB), gestionando diálogos multi-turno sin depender de API externas. Adecuado por su tamaño reducido y licencia permisiva.
- Prototipado de aplicación multimodal: los suplementos mmproj permiten incorporar entrada de imagen en pipelines llama.cpp, útil para pruebas de visión en entornos con recursos limitados.
- Tutoría de matemáticas y STEM en español: las etiquetas `math` y `stem` y el soporte de español lo hacen válido para generar explicaciones paso a paso, aunque conviene verificar resultados con herramientas simbólicas.
- Generación de texto multilingüe: cobertura de seis idiomas (en, zh, ko, ja, es, ru) para tareas de redacción, traducción aproximada y resumen en aplicaciones de bajo coste.
- Investigación sobre alineación y seguridad: la variante decensada es un caso de estudio para evaluar cómo el ablation afecta al comportamiento de rechazo y al sesgo residual.
- Despliegue en edge y dispositivos con poca VRAM: las cuantizaciones Q2_K (2,1 GB) y Q3_K_S (2,2 GB) permiten inferencia en GPUs con menos de 4 GB de VRAM o mediante CPU.
- Evaluación comparativa de cuantizaciones: el conjunto de quants del mismo modelo base (Q2 a F16) sirve para medir el impacto de la cuantización en perplejidad y calidad de generación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card y los metadatos del repositorio no incluyen métricas de MMLU, HumanEval, GSM8K ni comparativas.

## Requisitos de hardware
- VRAM estimada para inferencia (según tamaño de GGUF, sin contar overhead de contexto): Q2_K ~2,1 GB; Q3_K_S ~2,2 GB; Q3_K_M ~2,4 GB; Q3_K_L ~2,6 GB; IQ4_XS ~2,7 GB; Q4_K_S ~2,7 GB; Q4_K_M ~2,9 GB; Q5_K_S ~3,2 GB; Q5_K_M ~3,3 GB; Q6_K ~3,7 GB; Q8_0 ~4,7 GB; F16 ~8,8 GB. Los mmproj añaden 0,5 GB (Q8_0) o 0,8 GB (F16).
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, GPUs de 4 GB o más de VRAM podrían ejecutar cuantizaciones Q2 a Q4; una RTX 3090, 4090 o A100 con 24 GB puede ejecutar F16 o Q8_0 con contexto amplio, pero no hay recomendación oficial.
- Cabe en GPU de consumo: sí, para cuantizaciones Q2_K a Q5_K_M (2,1 a 3,3 GB) en tarjetas con 4-8 GB de VRAM; Q8_0 y F16 requieren 5-9 GB de VRAM.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (importando el GGUF), text-generation-inference (etiqueta `text-generation-inference`), y transformers para el modelo base no cuantizado.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF (este repo) | 4,33B | no disponible | no disponible | Apache 2.0 | Hugging Face (GGUF, 0 descargas, 0 likes en el momento de la consulta) |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic (modelo base) | 4,33B (metadatos del presente repo; no verificados en la página del base) | no disponible | no disponible | Apache 2.0 (según metadatos) | Hugging Face |
| mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF | 4,33B | no disponible | no disponible | Apache 2.0 | Hugging Face (quants ponderados por imatrix) |
| Otros modelos de la familia Qwen3.5-4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento ni de otros modelos de referencia en la información proporcionada.

## Limitaciones y advertencias
- El repositorio no incluye benchmarks ni evalúa la calidad de las cuantizaciones; las etiquetas de calidad ("lower quality", "recommended", "very good quality") proceden de la plantilla de mradermacher y no de medidas de perplejidad específicas.
- La condición `UNCENSORED`/`abliterated` implica que el modelo puede generar contenido que los modelos alineados rechazarían; es necesario implementar filtros propios si se despliega en producción dirigida a usuarios finales.
- La modificación de ablación puede degradar la coherencia y aumentar el riesgo de alucinación; no hay datos que cuantifiquen ese impacto en este repositorio.
- La cobertura de idiomas declarada (en, zh, ko, ja, es, ru) no implica calidad uniforme; no hay evaluaciones por idioma.
- La longitud de contexto no se especifica, por lo que no debe asumirse un valor concreto sin consultar el modelo base.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la procedencia de los datos y pesos del modelo base, así como la declaración de licencia en `xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de que los GGUF se hayan probado en producción.
- El tamaño del repositorio (41,0 GB) es superior a la suma de los archivos listados (~41 GB incluyendo el conjunto completo de quants), lo que puede dificultar la descarga completa y el almacenamiento.
- La validez de la etiqueta `deepseek` en el nombre del modelo no debe tomarse como confirmación de destilación verificada; es la declaración del autor.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/idcidcidccd/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Repositorio de quants ponderados por imatrix: https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF
- Página de referencia de mradermacher para este modelo: https://hf.tst.eu/model#DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Preguntas frecuentes y solicitud de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Referencia sobre uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafo de comparación de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
