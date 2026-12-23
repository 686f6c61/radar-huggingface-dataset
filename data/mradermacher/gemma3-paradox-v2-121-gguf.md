# mradermacher/gemma3.paradox.v2.121-GGUF

## Resumen

`mradermacher/gemma3.paradox.v2.121-GGUF` es una colección de cuantizaciones en formato GGUF del modelo `shisa-ai/gemma3.paradox.v2.121`, un ajuste fino de la familia Gemma 3 de Google con aproximadamente 27.000 millones de parámetros. El trabajo de cuantización lo publica mradermacher, un autor habitual en el ecosistema de cuantizaciones GGUF para llama.cpp, y el modelo original procede de shisa-ai, un proyecto de ajuste fino orientado a conversación.

El modelo está pensado para uso conversacional en inglés y se distribuye bajo licencia Gemma, con pesos en safetensors en el repositorio original y múltiples variantes GGUF (desde Q2_K hasta Q8_0, además de ficheros mmproj para el componente multimodal). Su relevancia práctica radica en que permite ejecutar un modelo de ~27B en hardware de consumo mediante cuantización agresiva, manteniendo la compatibilidad con el ecosistema llama.cpp y con endpoints compatibles con la API de OpenAI.

El repositorio ocupa 188,1 GB en total por incluir todas las variantes de cuantización, aunque cada fichero individual va de 10,6 GB (Q2_K) a 28,8 GB (Q8_0). La información disponible no detalla la arquitectura interna ni los datos de entrenamiento del ajuste fino más allá de la referencia al dataset `shisa-ai/paradox_test_set_200k_sharegpt-v2`.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 3; detalles internos no disponibles) |
| Parámetros totales | 27.009.346.304 (~27B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Gemma |
| Formato de pesos | GGUF (cuantizado); safetensors en el modelo base |
| Modelo base | shisa-ai/gemma3.paradox.v2.121 |
| Dataset de entrenamiento | shisa-ai/paradox_test_set_200k_sharegpt-v2 |
| Librería | transformers |
| Tamaño del repo | 188,1 GB |
| Descargas | 505 |

## Arquitectura y entrenamiento

El modelo base `shisa-ai/gemma3.paradox.v2.121` es un ajuste fino de la familia Gemma 3 de Google, con ~27B de parámetros. La información proporcionada no especifica si se trata de una variante densa o MoE, ni detalla el número de capas, cabezas de atención o dimensión de embeddings. Los metadatos indican que el modelo se generó con `generated_from_trainer`, lo que sugiere un ajuste supervisado (probablemente SFT sobre datos conversacionales en formato ShareGPT) a partir del dataset `shisa-ai/paradox_test_set_200k_sharegpt-v2`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas del ajuste. La cuantización realizada por mradermacher es de tipo estática (quantize_version 2, output_tensor_quantised 1), y se ofrecen además cuantizaciones ponderadas/imatrix en el repositorio `mradermacher/gemma3.paradox.v2.121-i1-GGUF`, que suelen ofrecer mejor calidad por tamaño que las cuantizaciones estáticas equivalentes.

La presencia de ficheros `mmproj` (Q8_0 y f16) indica que el modelo conserva el componente multimodal de Gemma 3, permitiendo procesar imágenes junto con texto en llama.cpp.

## Capacidades

- Generación de texto conversacional en inglés, con soporte multi-turno.
- Capacidad multimodal (visión) a través de los ficheros `mmproj` incluidos, heredada de Gemma 3.
- Razonamiento y respuesta a instrucciones, derivados del ajuste fino sobre datos ShareGPT.
- Compatibilidad con endpoints tipo OpenAI (`endpoints_compatible` en los tags).
- Ejecución en llama.cpp y entornos compatibles con GGUF.
- Capacidades de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Chat conversacional local en inglés: el modelo puede ejecutarse en un equipo con GPU de consumo usando cuantizaciones Q4_K_M (16,6 GB) o Q5_K_M (19,4 GB), ofreciendo respuestas multi-turno sin depender de APIs externas.
- Asistente multimodal en local: gracias a los ficheros mmproj, puede procesar imágenes junto con texto para tareas de descripción, VQA o extracción de información de capturas y documentos.
- Prototipado de aplicaciones con API compatible con OpenAI: al estar marcado como `endpoints_compatible`, puede integrarse en clientes que esperan el esquema de OpenAI (por ejemplo, mediante servidores locales de llama.cpp).
- Evaluación de calidad de cuantizaciones: el repositorio ofrece 11 variantes de cuantización, lo que permite comparar calidad frente a tamaño en un mismo modelo para elegir el punto de equilibrio adecuado en producción.
- Despliegue en entornos con VRAM limitada: con Q2_K (10,6 GB) o Q3_K_S (12,3 GB) puede ejecutarse en GPUs de 12-16 GB, útil para pruebas y desarrollo en estaciones de trabajo modestas.
- Investigación sobre ajustes finos de Gemma 3: al estar basado en `shisa-ai/gemma3.paradox.v2.121` y entrenado sobre un dataset ShareGPT concreto, sirve como referencia para estudiar el efecto del ajuste fino conversacional en modelos Gemma 3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - Q2_K: ~10,6 GB de pesos; ~12 GB de VRAM en total con overhead.
  - Q3_K_S: ~12,3 GB de pesos; ~14 GB de VRAM.
  - Q4_K_M: ~16,6 GB de pesos; ~18-20 GB de VRAM.
  - Q5_K_M: ~19,4 GB de pesos; ~21-23 GB de VRAM.
  - Q6_K: ~22,3 GB de pesos; ~24-26 GB de VRAM.
  - Q8_0: ~28,8 GB de pesos; ~30-32 GB de VRAM.
  - Añadir ~0,7-1,0 GB si se usa el componente multimodal mmproj.
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 (24 GB, suficiente para Q5_K_M/Q6_K), RTX 3090 (24 GB), RTX 4080 (16 GB, limitado a Q3/Q4).
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con cuantizaciones Q4-Q6; en GPUs de 12-16 GB solo con Q2_K o Q3_K_S.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), servidores compatibles con GGUF (llama-server, LM Studio), y entornos con endpoints compatibles con OpenAI. vLLM y TGI no están indicados explícitamente para GGUF en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/gemma3.paradox.v2.121-GGUF | ~27B | No disponible | Gemma | GGUF | Cuantizaciones de un ajuste fino de Gemma 3; multimodal vía mmproj |
| shisa-ai/gemma3.paradox.v2.121 | ~27B | No disponible | Gemma | safetensors | Modelo base sin cuantizar |
| mradermacher/gemma3.paradox.v2.121-i1-GGUF | ~27B | No disponible | Gemma | GGUF (imatrix) | Cuantizaciones ponderadas/imatrix del mismo modelo |
| Gemma 3 27B (Google) | ~27B | No disponible en esta ficha | Gemma | safetensors/GGUF | Modelo original de la familia; el ajuste fino deriva de él |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Idioma: el modelo está etiquetado únicamente como inglés (`en`); el rendimiento en castellano u otros idiomas no está garantizado.
- Licencia Gemma: el uso comercial está sujeto a los términos de la licencia Gemma de Google, que incluye restricciones y obligaciones específicas; es necesario revisarla antes de desplegar en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; como todo modelo generativo, puede producir contenido incorrecto, especialmente en dominios especializados.
- Contexto: la longitud de contexto no está documentada en la información disponible, por lo que no se puede asumir un valor concreto.
- Cuantizaciones agresivas: las variantes Q2_K y Q3_K pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso en producción.
- Modelo derivado: al tratarse de un ajuste fino sobre un dataset específico (`paradox_test_set_200k_sharegpt-v2`), su comportamiento puede diferir del Gemma 3 original y no está evaluado de forma independiente.
- Multimodalidad: los ficheros mmproj permiten visión, pero no se documenta el soporte completo de todas las capacidades multimodales de Gemma 3 en llama.cpp.
- Sin datos de benchmarks ni de latencia/throughput: no es posible estimar el rendimiento real sin pruebas propias.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/gemma3.paradox.v2.121-GGUF
- Modelo base: https://huggingface.co/shisa-ai/gemma3.paradox.v2.121
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/gemma3.paradox.v2.121-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#gemma3.paradox.v2.121-GGUF
- Dataset: https://huggingface.co/datasets/shisa-ai/paradox_test_set_200k_sharegpt-v2
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de comparación de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
