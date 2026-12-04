# mradermacher/Qwen3.8-27B-MindMeld-i1-GGUF

## Resumen

Qwen3.8-27B-MindMeld-i1-GGUF es una cuantización en formato GGUF del modelo nightmedia/Qwen3.8-27B-MindMeld, publicada por el usuario mradermacher. Se trata de un modelo de lenguaje de 27.320.697.856 parámetros (aproximadamente 27,3 mil millones) derivado de la familia Qwen, orientado a generación de texto, razonamiento con cadena de pensamiento larga, programación, matemáticas y escritura creativa. La model card lo etiqueta como un modelo de visión, aunque los ficheros mmproj se alojan en el repositorio estático complementario.

El modelo base es un merge (mediante mergekit) con ajuste fino supervisado (SFT) y LoRA, con etiquetas que aluden a destilación de Claude 4.6 y a las variantes Qwen3.5 y Qwen3.6. La model card declara ventanas de contexto de 256k y 1M de tokens, aunque no se especifica formalmente qué configuración aplica a esta versión. El repositorio ocupa 218,6 GB e incluye múltiples cuantizaciones ponderadas con imatrix, lo que permite desplegar el modelo en hardware muy diverso.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo de 27B con contexto muy largo en entornos locales mediante llama.cpp y formatos GGUF, con licencia Apache 2.0 y soporte declarado de inglés, chino, japonés y español.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen; detalles exactos no disponibles) |
| Parámetros totales | 27.320.697.856 (27,3B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256k y 1M tokens declarados en los tags de la model card; configuración efectiva no disponible |
| Tipos de cuantización | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; además, cuantizaciones estáticas en el repositorio complementario |
| Idiomas soportados | en, zh, ja, es |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado con imatrix); el modelo base en bf16/safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de su pertenencia a la familia Qwen (transformers) y de la presencia de etiquetas que apuntan a un proceso de merge con mergekit, ajuste fino supervisado (SFT) y LoRA. Los tags mencionan destilación de Claude 4.6 (claude-distillation) y las variantes Qwen3.5 y Qwen3.6, lo que sugiere una combinación de modelos base y datos de destilación, pero no se especifica el número de tokens de entrenamiento ni la composición del dataset.

El modelo se presenta como instruction-tuned y orientado a chain-of-thought largo (long-cot), con soporte declarado para razonamiento multi-paso. Esta versión concreta es una cuantización i1 (imatrix) realizada por mradermacher, que aplica matrices de importancia para mejorar la calidad de las cuantizaciones de baja precisión. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional e instruction-following.
- Razonamiento con cadena de pensamiento larga (long-cot) y etiquetas think.
- Programación y tareas de coding.
- Matemáticas y STEM.
- Escritura creativa: ficción, generación de tramas, subtramas, escenas y ciencia ficción.
- Roleplaying.
- Capacidades multilingües en inglés, chino, japonés y español.
- Visión: la model card indica que es un modelo de visión, con ficheros mmproj en el repositorio estático.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: implícito por las etiquetas de reasoning y long-cot, sin detalles técnicos.

## Casos de uso

- Asistente de programación local: el modelo puede integrarse en editores o pipelines de CI/CD para generar y revisar código, aprovechando sus capacidades de coding y su contexto largo para analizar repositorios completos.
- Razonamiento matemático y STEM: útil para resolver problemas paso a paso con cadena de pensamiento, en entornos educativos o de investigación donde se requiera trazabilidad del razonamiento.
- Escritura creativa y generación de ficción: adecuado para generar tramas, subtramas y escenas coherentes en distintos géneros, gracias a su ajuste específico para escritura vívida y storytelling.
- Roleplaying y narrativa interactiva: puede sostener conversaciones multi-turno con personajes y contextos extensos, beneficiándose de la ventana de contexto declarada.
- Análisis de documentos largos: con contexto de 256k o 1M tokens, puede resumir o extraer información de informes, contratos o bases de código extensas en una sola pasada.
- Atención al cliente multilingüe: soporta inglés, chino, japonés y español, lo que permite desplegar un asistente conversacional en varios mercados con un único modelo.
- Investigación y experimentación: al ser un modelo abierto con licencia Apache 2.0, sirve como base para experimentos de destilación, merging o ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: i1-Q2_K ~11 GB; i1-IQ3_S ~12,7 GB; i1-Q4_K_M ~16,9 GB; i1-Q5_K_M ~19,6 GB; i1-Q6_K ~22,5 GB (tamaños de fichero; la VRAM necesaria es algo superior por el contexto y los buffers).
- GPU recomendadas: para cuantizaciones Q4-Q6, una RTX 4090 (24 GB) o RTX 3090 (24 GB) puede alojar el modelo completo; para Q2-Q3, GPUs de 12-16 GB como RTX 4070 Ti o RTX 4080.
- Cabe en GPU de consumo: sí, en cuantizaciones Q4_K_M o inferiores con 16-24 GB de VRAM; las cuantizaciones Q5/Q6 requieren 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runners compatibles con GGUF; para el modelo base en bf16, vLLM o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-MindMeld-i1-GGUF | 27,3B | 256k/1M declarados | Apache 2.0 | GGUF | Cuantización imatrix de un merge con SFT/LoRA |
| Qwen3.8-27B-MindMeld (base) | 27,3B | 256k/1M declarados | Apache 2.0 | safetensors/bf16 | Modelo original sin cuantizar |
| Qwen3.8-27B-MindMeld-GGUF (estático) | 27,3B | 256k/1M declarados | Apache 2.0 | GGUF | Cuantizaciones estáticas del mismo modelo |

No se dispone de datos de benchmarks para comparar el rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen y de datos de destilación, puede heredar sesgos de esos corpus.
- Riesgo de alucinación: presente como en cualquier modelo de lenguaje; el modo de razonamiento largo no elimina este riesgo.
- Limitaciones de contexto o idioma: el contexto efectivo de 256k/1M no está verificado en esta cuantización; los idiomas soportados son solo en, zh, ja y es.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y de los datos de destilación.
- Caveats para producción: es una cuantización de un merge experimental; la calidad puede degradarse en cuantizaciones bajas (Q2/Q3). La model card no documenta tool calling ni agentes de forma explícita. El repositorio ocupa 218,6 GB, lo que exige planificación de almacenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3.8-27B-MindMeld-i1-GGUF
- Modelo base: https://huggingface.co/nightmedia/Qwen3.8-27B-MindMeld
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Qwen3.8-27B-MindMeld-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Qwen3.8-27B-MindMeld-i1-GGUF
- README de referencia para GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de comparación de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos del autor: https://huggingface.co/mradermacher/model_requests
