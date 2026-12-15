# mangaba-ai/Mangaba-Embed-Juridico

## Resumen

Mangaba Embed Jurídico es un modelo de embeddings de frases (sentence-similarity) desarrollado por Mangaba AI, afinado a partir del modelo base BAAI/bge-m3 (MIT) para la recuperación semántica de legislación brasileña. Su propósito es localizar el fragmento legal concreto que responde a una pregunta formulada en lenguaje natural por un ciudadano, un contable o un abogado, y se emplea como componente de búsqueda en los "especialistas Mangaba" (tributario, telecomunicaciones, salud suplementaria, jurídico, laboral, financiero, licitaciones y agro).

El modelo parte de la arquitectura XLM-RoBERTa de bge-m3, con 567.754.752 parámetros de pesos completos, y se distribuye en formato safetensors a través de la librería sentence-transformers. El ajuste se realizó sobre 10.854 preguntas realistas de ocho áreas del derecho brasileño, cada una con su fragmento legal correcto y tres negativos difíciles obtenidos de la propia búsqueda, durante una época en una GPU L40S (19 minutos).

Su relevancia radica en que combina la búsqueda densa con un reranqueador posterior y una búsqueda híbrida (BM25 + denso) para alcanzar una media del 99,0% de aciertos en el top-6 final y del 99,6% en los 30 candidatos, frente al 93,5% y 96,4% respectivamente antes del ajuste. La licencia es MIT, lo que facilita su integración en pipelines de RAG y recuperación de documentación jurídica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (base BAAI/bge-m3) |
| Parámetros totales | 567.754.752 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 512 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | portugués (pt, pt-br) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura XLM-RoBERTa de BAAI/bge-m3 y se especializa como codificador de frases para similitud semántica. Los fragmentos legales se codifican con el formato `"<artigo> da <norma>: <texto>"` y una longitud máxima de 512 tokens. El ajuste fino se realizó con 10.854 preguntas realistas de ocho áreas del derecho brasileño, cada una emparejada con el fragmento legal correcto y tres fragmentos similares devueltos por la propia búsqueda como negativos difíciles (hard negatives). Las preguntas de test se excluyeron del entrenamiento. Se entrenó durante una época en una GPU L40S de Mangaba en Brasil, con un tiempo total de 19 minutos.

El modelo está diseñado para operar dentro de un sistema de recuperación en dos etapas: una búsqueda híbrida (BM25 + denso) que devuelve 30 candidatos y un reranqueador posterior que selecciona los 6 fragmentos finales. Según la model card, solo el embedding afinado eleva la media de aciertos en los 6 finales al 95,2%, y solo el reranqueador al 96,0%, de modo que el beneficio completo se obtiene combinando ambos componentes.

## Capacidades

- Generación de embeddings de frases para similitud semántica y recuperación (retrieval).
- Búsqueda semántica sobre legislación brasileña en portugués.
- Soporte de búsqueda híbrida (BM25 + denso) en combinación con un reranqueador.
- Codificación de textos con el formato `"<artigo> da <norma>: <texto>"` hasta 512 tokens.
- Integración con sentence-transformers y con text-embeddings-inference (endpoints compatibles).
- Uso en pipelines de RAG (retrieval-augmented generation).
- Capacidades multilingües: no disponible (el modelo está orientado al portugués).

## Casos de uso

- Búsqueda de legislación para asistentes ciudadanos: el modelo permite localizar el artículo concreto que responde a una pregunta en lenguaje natural, integrado en un pipeline de búsqueda híbrida (BM25 + denso) con reranqueo posterior que devuelve los 6 fragmentos más relevantes con una media del 99,0% de aciertos.
- Sistemas de RAG jurídico para despachos y asesorías: se usa como codificador de recuperación para alimentar un LLM con los fragmentos legales pertinentes antes de generar la respuesta, reduciendo el riesgo de citas incorrectas.
- Clasificación y enrutado de consultas por área del derecho: los embeddings permiten agrupar o clasificar preguntas entre las ocho áreas cubiertas (tributario, telecomunicaciones, salud suplementaria, jurídico, laboral, financiero, licitaciones y agro).
- Búsqueda documental en bases normativas internas: codificación de fragmentos con el formato `"<artigo> da <norma>: <texto>"` para indexar y recuperar normas de forma semántica, incluso con formulaciones coloquiales del usuario.
- Deduplicación y agrupación de consultas jurídicas: la similitud semántica permite detectar preguntas equivalentes formuladas de forma distinta y consolidar tickets o expedientes.
- Evaluación de cobertura normativa: comparar embeddings de preguntas reales frente a un corpus de artículos para identificar áreas o normas con baja cobertura documental.
- Integración en endpoints de inferencia: al ser compatible con text-embeddings-inference, puede desplegarse como servicio de embeddings para aplicaciones web o APIs internas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre una búsqueda completa, con 60 preguntas de test por área fuera del entrenamiento. La métrica indica que el artículo correcto aparece entre los 6 fragmentos finales (tras el reranqueo) y entre los 30 candidatos de la búsqueda híbrida (BM25 + denso).

| Área | 6 finales, antes | 6 finales, Mangaba | 30 candidatos, antes | 30 candidatos, Mangaba |
|---|---|---|---|---|
| Tributario | 97% | 100% | 98% | 100% |
| Telecom | 93% | 97% | 98% | 98% |
| Salud suplementaria | 93% | 100% | 98% | 100% |
| Jurídico (CF, CC, CPC, CDC) | 87% | 98% | 88% | 100% |
| Laboral | 97% | 100% | 98% | 100% |
| Financiero | 93% | 98% | 97% | 100% |
| Licitaciones | 97% | 100% | 98% | 100% |
| Agro | 92% | 98% | 95% | 98% |
| **Media** | 93,5% | **99,0%** | 96,4% | **99,6%** |

Desglose del componente: solo el embedding afinado lleva la media de los 6 finales al 95,2%; solo el reranqueador, al 96,0%.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 567.754.752 parámetros en precisión completa (fp32) se sitúa en torno a 2,3 GB de pesos, y aproximadamente 1,1 GB en fp16/bf16 (estimación a partir del recuento de parámetros y del tamaño del repositorio de 2,3 GB).
- GPU recomendadas: no disponible; el entrenamiento se realizó en una NVIDIA L40S.
- Cabe en GPU de consumo: no disponible de forma explícita; por tamaño de pesos, es compatible con GPU de consumo con al menos 4 GB de VRAM en fp16 (estimación).
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (endpoints compatibles). No se indican otras opciones (vLLM, llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Especialización | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba Embed Jurídico | 567.754.752 | 512 tokens | MIT | Legislación brasileña (pt-br) | Hugging Face |
| BAAI/bge-m3 (modelo base) | no disponible en la información | no disponible en la información | MIT | Embeddings multilingües generales | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada solo permite comparar con el modelo base BAAI/bge-m3, del que Mangaba Embed Jurídico es un ajuste fino. No se dispone de datos de benchmarks de terceros para establecer comparaciones adicionales.

## Limitaciones y advertencias

- El modelo está orientado exclusivamente al portugués (pt, pt-br); no se documenta soporte para otros idiomas.
- La longitud de contexto está limitada a 512 tokens, lo que restringe la codificación de fragmentos legales extensos.
- El rendimiento publicado se evaluó con 60 preguntas de test por área en ocho áreas concretas del derecho brasileño; no hay datos sobre otras áreas o jurisdicciones.
- Los resultados de la model card combinan el embedding con un reranqueador y una búsqueda híbrida (BM25 + denso); el rendimiento aislado del embedding es inferior (95,2% en los 6 finales frente al 99,0% del sistema completo).
- No se documentan sesgos conocidos ni tasas de alucinación; al tratarse de un modelo de embeddings, no genera texto, pero una recuperación incorrecta puede propagar errores a un LLM posterior.
- La licencia MIT permite uso comercial, pero la model card declara que el ajuste, los pesos resultantes y la propia card son propiedad intelectual de Mangaba AI; conviene revisar los términos de atribución.
- No se dispone de información sobre cuantizaciones soportadas, latencia o throughput en producción.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Embed-Juridico
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Sitio de Mangaba AI: https://mangaba.ia.br
