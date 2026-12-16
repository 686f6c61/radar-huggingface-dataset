# cortex-ai-nova/NOVA-Tendo-5.5-i1-GGUF

## Resumen

NOVA-Tendo-5.5-i1-GGUF es una colección de cuantizaciones GGUF del modelo base NOVA-Tendo-5.5, publicada por el usuario cortex-ai-nova y generada por mradermacher mediante cuantización con matriz de importancia (imatrix). El modelo base cuenta con 31.221.488.576 parámetros (aproximadamente 31,2 mil millones) y está orientado a uso conversacional en inglés y chino, según los metadatos del repositorio.

La relevancia de esta publicación radica en que ofrece versiones cuantizadas del modelo en un rango muy amplio de tamaños, desde 7,7 GB (IQ1_S) hasta 26,1 GB (Q6_K), lo que permite ejecutar un modelo de 31B en hardware de consumo mediante llama.cpp u otros motores compatibles con GGUF. La licencia MIT facilita su uso comercial y su integración en aplicaciones de producción.

No obstante, la información disponible es limitada: no se documentan la arquitectura interna, la longitud de contexto, los datos de entrenamiento ni resultados de benchmarks, por lo que esta ficha refleja únicamente los datos verificables de los metadatos y la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 31.221.488.576 (aprox. 31,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_M, IQ3_S, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_0, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas con imatrix, prefijo i1-) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizado con imatrix); el modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo base NOVA-Tendo-5.5 en los datos disponibles. Los metadatos indican que el modelo se distribuye originalmente con la librería transformers, lo que sugiere una arquitectura de tipo transformer, pero no se confirma el tipo exacto (densa, MoE, híbrida u otra), ni el número de capas, dimensiones ocultas o mecanismo de atención.

Tampoco se dispone de datos sobre el entrenamiento: número de tokens, composición del dataset, uso de RLHF, DPO u otras técnicas de alineación, ni innovaciones técnicas destacables. La única información técnica relevante es el proceso de cuantización: las versiones GGUF se generaron con cuantización ponderada mediante matriz de importancia (imatrix), una técnica que reduce el error de cuantización en capas sensibles y suele ofrecer mejor calidad que la cuantización estática a tamaños equivalentes.

## Capacidades

- Generación de texto conversacional en inglés y chino, según los idiomas declarados en los metadatos.
- Etiqueta "conversational" en el repositorio, lo que indica que el modelo está ajustado o diseñado para diálogo multi-turno.
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que sugiere que puede desplegarse en infraestructuras de inferencia estándar.
- No se documentan capacidades de razonamiento avanzado, generación de código, matemáticas, visión, tool calling, function calling ni uso de agentes.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- Capacidades multilingües limitadas a inglés y chino; no se declara soporte para español ni otros idiomas.

## Casos de uso

- Chat conversacional bilingüe inglés-chino: el modelo puede gestionar diálogos multi-turno en ambos idiomas gracias a su ajuste conversacional declarado, siendo adecuado para asistentes virtuales dirigidos a mercados anglófonos y sinófonos.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (19,6 GB) e IQ4_XS (17,5 GB) permiten ejecutar un modelo de 31B en GPUs con 24 GB de VRAM, como una RTX 4090, mediante llama.cpp u Ollama, algo inviable con los pesos completos en fp16.
- Inferencia en servidores con VRAM limitada: las variantes IQ3_M (13,9 GB) o Q3_K_M (15,9 GB) permiten servir el modelo en GPUs de 16 GB, como una RTX 4080 o A4000, con una pérdida de calidad controlada gracias a la cuantización imatrix.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 24 variantes de cuantización, lo que permite a investigadores medir el impacto de la cuantización en la perplejidad y la calidad conversacional del modelo base.
- Prototipado de aplicaciones de chat en entornos sin GPU de datacenter: las variantes IQ2_M (11,4 GB) o Q2_K (11,6 GB) permiten ejecutar el modelo en equipos con 12-16 GB de RAM/VRAM, útil para desarrollo y pruebas locales.
- Integración en pipelines de generación de texto en producción con licencia permisiva: la licencia MIT permite incorporar el modelo en productos comerciales sin restricciones de uso, siempre que se respete la atribución.
- Ajuste fino posterior sobre el modelo base: al estar disponible el modelo base NOVA-Tendo-5.5 en transformers, los equipos pueden hacer fine-tuning y luego cuantizar a GGUF para despliegue en edge.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño de cuantización, más overhead de contexto y KV cache):
  - IQ1_S (7,7 GB): ~9-10 GB de VRAM.
  - IQ2_M (11,4 GB): ~13-14 GB de VRAM.
  - IQ3_M (13,9 GB): ~16 GB de VRAM.
  - IQ4_XS (17,5 GB) y Q4_K_S (17,9 GB): ~19-20 GB de VRAM.
  - Q4_K_M (19,6 GB): ~21-22 GB de VRAM.
  - Q5_K_M (22,7 GB): ~24-25 GB de VRAM.
  - Q6_K (26,1 GB): ~28 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M o IQ4_XS; RTX 4080/A4000 (16 GB) para IQ3_M; A100 40 GB o H100 80 GB para cuantizaciones Q5/Q6 con contexto largo; GPUs de 12 GB (RTX 3060 12 GB) solo para cuantizaciones IQ2.
- Cabe en GPU de consumo: sí, en RTX 4090 (Q4_K_M), RTX 4080 (IQ3_M) y RTX 3060 12 GB (IQ2_M), siempre que la longitud de contexto no sea excesiva.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier motor compatible con GGUF; el modelo base puede servirse con vLLM o TGI en formato transformers.
- Latencia y throughput estimados: no disponibles; dependen de la GPU, la cuantización y la longitud de contexto.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, el modelo se sitúa en el rango de 31B parámetros con cuantizaciones GGUF, comparable en tamaño a modelos como Qwen2.5-32B o Gemma-2-27B, pero no hay datos de rendimiento que permitan establecer una comparación rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Datos de rendimiento |
|---|---|---|---|---|---|
| NOVA-Tendo-5.5-i1-GGUF | 31,2 B | no disponible | MIT | Sí (24 cuantizaciones) | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo; al estar entrenado en inglés y chino, es previsible un sesgo hacia esos idiomas y culturas.
- Riesgo de alucinación: no evaluado; no hay benchmarks que permitan estimar la fiabilidad factual.
- Limitaciones de idioma: solo se declaran inglés y chino; no hay soporte documentado para español, lo que limita su uso en aplicaciones en castellano.
- Longitud de contexto desconocida: no se puede garantizar el rendimiento en conversaciones largas ni en tareas de recuperación de información extensa.
- Las cuantizaciones de baja precisión (IQ1_S, IQ1_M, IQ2_XXS, Q2_K_S) degradan notablemente la calidad; la propia model card las etiqueta como "for the desperate" o "very low quality".
- Restricciones de licencia: la licencia MIT permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales, pero conviene verificar la licencia del modelo base NOVA-Tendo-5.5.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de validación comunitaria ni de mantenimiento activo.
- No se dispone de información sobre el proceso de alineación (RLHF/DPO) ni sobre filtros de seguridad, por lo que el modelo podría generar contenido inapropiado sin salvaguardas.
- El tamaño del repositorio (346,2 GB) implica que la descarga completa de todas las cuantizaciones es inviable para la mayoría de usuarios; se recomienda descargar solo la variante necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cortex-ai-nova/NOVA-Tendo-5.5-i1-GGUF
- Modelo base: https://huggingface.co/cortex-ai-nova/NOVA-Tendo-5.5
- Página de descarga de cuantizaciones (mradermacher): https://hf.tst.eu/model#NOVA-Tendo-5.5-i1-GGUF
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/NOVA-Tendo-5.5-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
