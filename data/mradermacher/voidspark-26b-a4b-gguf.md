# mradermacher/Voidspark-26B-A4B-GGUF

## Resumen

Voidspark-26B-A4B-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo Voidspark-26B-A4B, publicado por el usuario mradermacher (infraestructura de nethype GmbH) a partir del modelo base de armstrong64. Se trata de un modelo de 25.971.339.550 parámetros (~26B) obtenido mediante mergekit, etiquetado como arquitectura Gemma 4 ("gemma4") y orientado a escritura creativa, con un esquema de atención/cabeza "untied-head" y una sufijación A4B que sugiere un diseño de expertos con aproximadamente 4B de parámetros activos.

La relevancia de esta publicación es práctica: ofrece versiones estáticas Q2_K a Q8_0 (de 10,9 GB a 27,7 GB) listas para ejecutarse en motores compatibles con GGUF (llama.cpp y derivados), además de una variante separada con cuantización ponderada/imatrix (i1-GGUF). El modelo está etiquetado únicamente en inglés y catalogado como conversacional ("endpoints_compatible"), lo que lo orienta a generación de texto y diálogo creativo, no a tareas multimodales.

Hay que tener en cuenta que la información disponible procede casi exclusivamente de los metadatos del Hub y de la model card de la cuantización; no se publican detalles de arquitectura interna, datos de entrenamiento, longitud de contexto ni licencia, que figuran como "no disponible" en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Gemma 4 (etiqueta "gemma4"), con cabecera "untied-head"; detalles internos no disponibles |
| Parametros totales | 25.971.339.550 (~26B) |
| Parametros activos | no disponible (la sufijación A4B sugiere ~4B activos, dato no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; variantes ponderadas/imatrix (i1) en repositorio separado |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas); modelo base en formato HF/transformers |

## Arquitectura y entrenamiento

El repositorio contiene únicamente cuantizaciones estáticas generadas con el flujo de mradermacher (quantize_version 2, output_tensor_quantised 1, convert_type hf) sobre el modelo armstrong64/Voidspark-26B-A4B, que a su vez está etiquetado como merge (mergekit). El tag "gemma4" indica una base arquitectónica Gemma 4, y "untied-head" señala que la matriz de salida no comparte pesos con los embeddings de entrada, una decisión habitual en ajustes de escritura creativa para mejorar la diversidad léxica.

No se han publicado en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO, número de experts, mecanismo de enrutamiento ni ventanas de atención. El sufijo A4B y el tamaño total de 25,97B apuntan a un diseño de tipo mixture-of-experts con una fracción activa reducida, pero no hay documentación que lo confirme. Tampoco hay evidencia de innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto orientada a escritura creativa y prosa conversacional (tags "creative-writing" y "conversational").
- Conversación multi-turno en inglés (tag "endpoints_compatible").
- Cuantizaciones listas para despliegue local mediante llama.cpp y compatibles con librerías GGUF.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de razonamiento multi-paso o agentes: no disponibles.
- Multilingüismo: solo inglés declarado.
- Capacidades especiales (modo de razonamiento con etiquetas think, visión, audio, código): no disponibles.

## Casos de uso

- Escritura creativa asistida: generación de relatos, capítulos y diálogos en inglés con las cuantizaciones Q5_K_M o Q6_K (19,7-23,3 GB), donde el etiquetado "creative-writing" y la cabecera desacoplada favorecen mayor variedad léxica.
- Prototipado de chatbots conversacionales en local: el tag "conversational" y la disponibilidad de GGUF permiten levantar un endpoint compatible con la API de OpenAI en llamadas cortas sin infraestructura cloud.
- Fine-tuning / experimentos de merge: cargando el modelo base en transformers (formatos HF) para continuar merges de mergekit o aplicar LoRA en tareas de narrativa.
- Investigación sobre cuantización: la disponibilidad de 11 niveles (Q2_K a Q8_0) permite medir el degradado de perplejidad frente al tamaño, útil para decisiones de despliegue.
- Despliegue en servidores sin GPU: las variantes Q2_K (10,9 GB) y Q3_K_S (12,6 GB) permiten inferencia en CPU/RAM en máquinas de gama alta, aunque el contexto y la latencia no estén documentados.
- Generación de contenido para juegos de rol y worldbuilding: el modelo está especializado en prosa y puede alimentar sistemas de diálogo de personajes con prompts en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin KV cache ni overhead):
  - Q2_K: ~10,9 GB
  - Q3_K_M / Q3_K_L: ~13,7-14,2 GB
  - IQ4_XS: ~14,6 GB
  - Q4_K_S / Q4_K_M: ~16,0-17,3 GB
  - Q5_K_S / Q5_K_M: ~18,6-19,7 GB
  - Q6_K: ~23,3 GB
  - Q8_0: ~27,7 GB
- GPU recomendadas: no disponibles en la documentación; por tamaño, las variantes Q4_K o inferiores caben en tarjetas consumer de 24 GB (RTX 3090/4090) siempre que la longitud de contexto no sea grande; las variantes Q6_K y Q8_0 requieren 24-32 GB o partición con offload a CPU.
- Cabe en GPU consumer: sí para Q2_K a Q5_K en tarjetas de 24 GB (con contexto moderado); Q6_K/Q8_0 requieren GPUs de 32 GB o superiores.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama y forks compatibles; vLLM y TGI no admiten GGUF de forma nativa sin conversión previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye modelos comparables de la misma categoría con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Licencia no declarada: no se conoce permiso de uso comercial, por lo que debe evitarse en producción hasta confirmarlo con el autor.
- Idioma limitado al inglés; no hay evidencia de rendimiento en castellano.
- Sin datos de benchmarks, contexto o evaluación de calidad; el tamaño del repo (187,7 GB) se explica por almacenar 11 cuantizaciones más el peso de la FP16, no por un modelo de mayor tamaño.
- Al ser un merge sin model card técnica, el riesgo de alucinación y de artefactos de cuantización (especialmente en Q2_K y Q3_K_S) no está cuantificado.
- Las etiquetas "gemma4" y "untied-head" proceden de metadatos automáticos; no hay confirmación de arquitectura interna, número de experts ni de cómo se aplica el enrutamiento.
- Como modelo de escritura creativa, puede generar contenido sesgado o no filtrado; no se documentan políticas de alineamiento.
- Los archivos GGUF multiparte requieren concatenación previa; véase la documentación enlazada.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/mradermacher/Voidspark-26B-A4B-GGUF
- Modelo base: https://huggingface.co/armstrong64/Voidspark-26B-A4B
- Cuantizaciones ponderadas/imatrix (i1-GGUF): https://huggingface.co/mradermacher/Voidspark-26B-A4B-i1-GGUF
- Listado de cuantizaciones: https://hf.tst.eu/model#Voidspark-26B-A4B-GGUF
- Guía de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de modelos cuantizados: https://huggingface.co/mradermacher/model_requests
- Gráfica de comparación de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa que aloja la infraestructura: https://www.nethype.de/
