# mradermacher/Yuanbao-Reranker-4B-GGUF

## Resumen

Yuanbao-Reranker-4B-GGUF es la versión cuantizada en formato GGUF del modelo Yuanbao-Reranker-4B, desarrollado originalmente por Yuanbao-Search. Se trata de un reranker (modelo de reordenación de resultados) especializado en recuperación de información, diseñado para integrarse en pipelines de RAG (retrieval-augmented generation) y sistemas de búsqueda. La cuantización corre a cargo de mradermacher, que publica los pesos estáticos en múltiples niveles de precisión para su uso con llama.cpp y herramientas compatibles.

El modelo base cuenta con 4.021.784.576 parámetros (aproximadamente 4B) y está construido sobre la arquitectura Qwen3, según los tags de la model card. Su función es puntuar y reordenar pares consulta-documento, mejorando la relevancia de los resultados recuperados por un retriever inicial. Soporta recuperación de texto y de código, y está orientado a entornos multilingües con especial atención al chino y al inglés.

La relevancia de esta ficha radica en que ofrece una alternativa ligera y desplegable localmente para la etapa de reranking en sistemas RAG, con licencia Apache 2.0 y pesos disponibles en formatos que van desde Q2_K (1,8 GB) hasta f16 (8,1 GB), lo que permite ajustar el equilibrio entre calidad y requisitos de hardware.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (basada en Qwen3, según tags) |
| Parámetros totales | 4.021.784.576 (aproximadamente 4B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | zh, en, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base se apoya en la arquitectura Qwen3, un transformer decoder-only. No se detallan en la model card proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifican innovaciones técnicas concretas como decodificación especulativa o atención lineal.

Esta versión GGUF es una cuantización estática del modelo original Yuanbao-Search/Yuanbao-Reranker-4B. Según las notas internas de la model card, se empleó quantize_version 2 y convert_type hf, con tensores de salida cuantizados. No se han publicado (por parte de mradermacher) cuantizaciones ponderadas con imatrix para este modelo en el momento de la publicación.

## Capacidades

- Reordenación de resultados de búsqueda: puntúa pares consulta-documento para mejorar la relevancia en pipelines de recuperación.
- Recuperación de información (information retrieval): orientado a tareas de text-retrieval y code-retrieval.
- Integración en RAG: pensado para la etapa de reranking tras un retriever inicial.
- Soporte multilingüe: chino, inglés y otros idiomas (multilingual).
- Compatibilidad con vLLM y sentence-transformers según los tags.
- Formato GGUF: ejecutable con llama.cpp y herramientas derivadas.
- No se dispone de información sobre tool calling, razonamiento multi-paso, visión, audio ni modo thinking en la documentación proporcionada.

## Casos de uso

- Reranking en pipelines RAG: tras recuperar los N documentos candidatos con un retriever vectorial, el modelo reordena los resultados por relevancia antes de pasarlos al generador, mejorando la calidad de las respuestas.
- Búsqueda empresarial interna: reordenar resultados de un buscador sobre documentación corporativa en chino e inglés, aprovechando su soporte multilingüe.
- Recuperación de código: el tag code-retrieval indica uso en búsqueda de fragmentos de código relevantes dentro de repositorios o bases de conocimiento técnico.
- Asistentes de documentación: integrar el reranker en un sistema de preguntas y respuestas sobre manuales técnicos para priorizar los pasajes más pertinentes.
- Despliegue local con llama.cpp: al ofrecer cuantizaciones desde 1,8 GB (Q2_K) hasta 8,1 GB (f16), permite ejecutar el reranking en hardware de consumo sin depender de servicios en la nube.
- Filtrado de resultados en motores de búsqueda vertical: reordenar candidatos en buscadores especializados (legal, médico, académico) donde la precisión del orden importa más que la latencia del retriever.
- Evaluación de relevancia en investigación: usar el modelo como juez de relevancia para anotar o validar conjuntos de datos de recuperación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización:
  - Q2_K: 1,8 GB
  - Q3_K_S: 2,0 GB; Q3_K_M: 2,2 GB; Q3_K_L: 2,3 GB
  - IQ4_XS: 2,4 GB
  - Q4_K_S: 2,5 GB; Q4_K_M: 2,6 GB
  - Q5_K_S: 2,9 GB; Q5_K_M: 3,0 GB
  - Q6_K: 3,4 GB
  - Q8_0: 4,4 GB
  - f16: 8,1 GB
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, las cuantizaciones Q4 y Q5 caben en GPUs de consumo con 4-6 GB de VRAM; Q8_0 requiere al menos 6 GB; f16 requiere al menos 10 GB.
- Cabe en GPU de consumo: sí, en la mayoría de cuantizaciones (Q2_K a Q8_0) en tarjetas con 4-8 GB de VRAM.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), vLLM y sentence-transformers según los tags; el modelo base es compatible con transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Se indica "no disponible" para una comparación cuantitativa fiable.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Yuanbao-Reranker-4B-GGUF | ~4B | no disponible | Apache 2.0 | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se han documentado sesgos conocidos en la información disponible; al ser un modelo multilingüe entrenado probablemente con datos de chino e inglés, puede presentar sesgos hacia esos idiomas.
- Riesgo de alucinación: no aplica de forma directa a un reranker (no genera texto libre), pero la puntuación de relevancia puede ser imprecisa en dominios alejados de los datos de entrenamiento.
- Limitaciones de contexto e idioma: la longitud de contexto no está especificada; el soporte se centra en chino, inglés y multilingüe, sin garantías para otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original (Yuanbao-Search/Yuanbao-Reranker-4B).
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_M marcada como "lower quality") pueden degradar la calidad del reranking; se recomienda Q4_K_M o superior para producción.
- No hay cuantizaciones ponderadas con imatrix disponibles según la model card, lo que puede limitar la calidad en tamaños pequeños frente a alternativas con imatrix.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria documentada.

## Enlaces

- Hugging Face (esta versión GGUF): https://huggingface.co/mradermacher/Yuanbao-Reranker-4B-GGUF
- Modelo base: https://huggingface.co/Yuanbao-Search/Yuanbao-Reranker-4B
- Página de descargas de mradermacher: https://hf.tst.eu/model#Yuanbao-Reranker-4B-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- README de referencia sobre GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
