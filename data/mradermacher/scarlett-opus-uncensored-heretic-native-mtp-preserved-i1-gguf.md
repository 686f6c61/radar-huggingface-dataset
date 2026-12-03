# mradermacher/Scarlett-Opus-Uncensored-Heretic-Native-MTP-Preserved-i1-GGUF

## Resumen

Scarlett-Opus-Uncensored-Heretic-Native-MTP-Preserved-i1-GGUF es una cuantización en formato GGUF del modelo Scarlett-Opus-Uncensored-Heretic-Native-MTP-Preserved, publicado por el usuario SerialKicked y cuantizado por mradermacher. Se trata de un merge de modelos de la familia Qwen 3.5 (etiqueta qwen3_5) con 27.320.697.856 parámetros totales, orientado a roleplay, conversación para adultos (ERP/NSFW) y usos sin censura, tras aplicar técnicas de decensurado y abliteration. La licencia declarada es Apache 2.0 y el idioma soportado oficialmente es el inglés.

El modelo base incorpora la etiqueta "Native-MTP-Preserved", que sugiere la preservación de mecanismos de multi-token prediction (MTP) del modelo original, y "Heretic", término habitual para designar variantes sometidas a procesos de abliteration que eliminan direcciones de rechazo del espacio latente. El repositorio de cuantizaciones ofrece un conjunto amplio de variantes i1 (imatrix) desde Q2_K hasta Q6_K, con tamaños que van de 11,3 GB a 22,5 GB, lo que permite desplegarlo en hardware de consumo con suficiente VRAM.

La relevancia de esta ficha es práctica: permite a desarrolladores e investigadores evaluar rápidamente un modelo de 27B sin censura, con cuantizaciones ligeras y un formato ampliamente soportado por llama.cpp y derivados. No obstante, la información pública disponible es escasa en cuanto a arquitectura detallada, datos de entrenamiento y benchmarks, por lo que muchos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5, segun etiqueta qwen3_5); detalles no disponibles |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): Q2_K, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; tambien disponibles cuantizaciones estaticas en repositorio separado |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un merge de la familia Qwen 3.5, según la etiqueta qwen3_5 presente en el repositorio. El nombre incluye "Native-MTP-Preserved", lo que indica que se ha conservado el mecanismo nativo de multi-token prediction (MTP) del modelo de partida, una técnica que permite predecir varios tokens por paso y acelerar la decodificación. Asimismo, la etiqueta "Heretic" y los tags "uncensored", "decensored" y "abliterated" señalan que el modelo ha sido sometido a procesos de abliteration y decensurado para eliminar comportamientos de rechazo.

No se dispone de información pública sobre el número de tokens de entrenamiento, la composición del dataset, la presencia de RLHF/DPO ni las innovaciones técnicas adicionales del merge. La model card del repositorio de cuantización no incluye estos detalles y se limita a describir el proceso de cuantización con imatrix y a listar los ficheros generados. El repositorio también menciona que se trata de un modelo de visión y que los ficheros mmproj, si existen, se encuentran en el repositorio de cuantizaciones estáticas.

## Capacidades

- Generación de texto conversacional en inglés, orientada a roleplay y diálogo multi-turno.
- Contenido para adultos (NSFW/ERP) sin las restricciones habituales de los modelos alineados, gracias al proceso de abliteration.
- Merge de modelos que combina capacidades de varios checkpoints de la familia Qwen 3.5.
- Preservación del mecanismo nativo de multi-token prediction (MTP), que puede acelerar la generación en implementaciones compatibles.
- Posible soporte de visión según la model card del cuantizador, aunque los ficheros mmproj no están en este repositorio.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Roleplay conversacional: el modelo está etiquetado explícitamente para roleplay y puede mantener personajes y contextos narrativos prolongados en inglés, con cuantizaciones Q4_K_M o Q5_K_M que caben en GPUs de consumo.
- Ficción para adultos: generación de narrativa ERP/NSFW sin filtros de contenido, adecuada para plataformas de ficción interactiva que requieran este tipo de material.
- Chatbot de personaje sin censura: despliegue en local con llama.cpp u Ollama usando la cuantización i1-Q4_K_S (15,9 GB), que el autor marca como tamaño óptimo entre velocidad y calidad.
- Investigación sobre alineación y abliteration: comparación del comportamiento del modelo frente a su base alineada para estudiar cómo afecta la eliminación de direcciones de rechazo a la calidad y coherencia de las respuestas.
- Generación creativa asistida: escritura de guiones, diálogos y escenas con temática adulta en un entorno controlado y privado, aprovechando la licencia Apache 2.0 para uso comercial.
- Pruebas de robustez y seguridad: evaluación de riesgos de modelos sin censura en pipelines de red teaming, usando las distintas cuantizaciones para medir el impacto de la compresión en la fidelidad del comportamiento.
- Despliegue en hardware modesto: la variante i1-Q2_K (11,3 GB) permite ejecutar el modelo en GPUs con 12 GB de VRAM, aunque con pérdida de calidad; útil para prototipado rápido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: i1-Q2_K ~11,3 GB; i1-IQ3_M ~13,1 GB; i1-Q4_K_S ~15,9 GB; i1-Q4_K_M ~17,1 GB; i1-Q5_K_M ~19,7 GB; i1-Q6_K ~22,5 GB. Añadir margen para el contexto KV cache.
- GPU recomendadas: A100 40/80 GB o H100 para FP16/BF16 del modelo completo; RTX 4090 (24 GB) para cuantizaciones Q4_K_M a Q6_K; RTX 3090 (24 GB) para Q4_K_M; GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) para Q4_K_S o IQ4_XS; GPUs de 12 GB para Q2_K o IQ3_S con contexto reducido.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090, 4080 y 4060 Ti 16 GB con cuantizaciones Q4/Q5; en GPUs de 12 GB solo con cuantizaciones Q2/Q3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, koboldcpp y cualquier runtime compatible con GGUF; el modelo base usa transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Scarlett-Opus-Uncensored-Heretic-Native-MTP-Preserved-i1-GGUF | 27,3B | no disponible | Apache 2.0 | GGUF | Merge Qwen 3.5 sin censura, MTP preservado |
| Modelo base SerialKicked/Scarlett-Opus-Uncensored-Heretic-Native-MTP-Preserved | 27,3B | no disponible | Apache 2.0 | safetensors | Pesos originales sin cuantizar |
| Cuantizaciones estáticas de mradermacher | 27,3B | no disponible | Apache 2.0 | GGUF | Misma familia, sin imatrix; incluye mmproj si aplica |

No se dispone de información sobre otros modelos comparables de la misma categoría (roleplay sin censura de ~27B) en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: puede generar contenido NSFW, ofensivo o potencialmente dañino; no apto para aplicaciones dirigidas a menores ni para entornos sin moderación.
- Sesgos conocidos: no documentados en la información disponible; los procesos de abliteration pueden alterar el comportamiento en dominios sensibles.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas para este merge.
- Idioma: solo se declara inglés; el rendimiento en castellano no está garantizado.
- Contexto: longitud no disponible, lo que impide planificar despliegues con ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales sobre material adulto; revisar cumplimiento legal antes de producción.
- Cuantizaciones Q2/Q3 con pérdida notable de calidad; el propio autor recomienda IQ3_XXS o superiores frente a Q2_K.
- Repositorio con pocas descargas (164) y sin likes, lo que reduce la validación comunitaria del modelo.
- El tag "not-for-all-anchored" y la naturaleza del merge dificultan garantizar estabilidad en tareas de razonamiento o código.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Scarlett-Opus-Uncensored-Heretic-Native-MTP-Preserved-i1-GGUF
- Modelo base: https://huggingface.co/SerialKicked/Scarlett-Opus-Uncensored-Heretic-Native-MTP-Preserved
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Scarlett-Opus-Uncensored-Heretic-Native-MTP-Preserved-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Scarlett-Opus-Uncensored-Heretic-Native-MTP-Preserved-i1-GGUF
- README de referencia para GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
