# mradermacher/aurelia-9b-GGUF

## Resumen

Aurelia-9b es un modelo de lenguaje de ~9.197 millones de parámetros (9.2B) desarrollado por MethosPi, especializado en italiano y latín con un enfoque temático en estoicismo, filosofía, humanidades y literatura. Esta ficha corresponde a la versión cuantizada en GGUF publicada por mradermacher, que facilita su despliegue en entornos con recursos limitados mediante formatos de cuantización que van desde Q2_K (4.1 GB) hasta f16 (18.5 GB).

El modelo se presenta como un fine-tuning de una base no especificada en la información disponible, entrenado sobre datasets como `anakin87/fine-instructions-ita-70k`, Wikipedia, Project Gutenberg y `italian-culture-midtrain-v2`. Su relevancia radica en cubrir un nicho poco atendido: modelos conversacionales de calidad para italiano y latín con especialización en contenido humanístico, publicados bajo licencia Apache 2.0.

La versión GGUF permite ejecutar el modelo con llama.cpp, Ollama y otros motores compatibles, con cuantizaciones que caben en GPUs de consumo desde 6 GB de VRAM en adelante (Q4_K_S ocupa 5.6 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, inferido de la librería transformers) |
| Parametros totales | 9.197.093.888 (~9.2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | italiano (it), latín (la) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la documentación proporcionada. Los metadatos indican que el modelo base es `MethosPi/aurelia-9b` y que fue procesado con Unsloth (etiqueta `unsloth`) y fusionado (`merged`). El número de parámetros (9.197.093.888) sugiere una arquitectura transformer densa de aproximadamente 9B, pero no se confirma el tipo exacto (Llama, Mistral, Qwen u otra familia).

El entrenamiento se realizó sobre cuatro datasets identificados: `anakin87/fine-instructions-ita-70k` (instrucciones en italiano), `wikimedia/wikipedia` (conocimiento enciclopédico), `manu/project_gutenberg` (literatura clásica) y `FinancialSupport/italian-culture-midtrain-v2` (cultura italiana). No se especifica el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La presencia de etiquetas como `stoicism`, `philosophy`, `humanities` y `literature` indica una especialización temática deliberada. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en italiano y latín.
- Razonamiento y respuesta a instrucciones en el dominio humanístico (filosofía, estoicismo, literatura clásica).
- Conocimiento enciclopédico en italiano gracias al entrenamiento con Wikipedia.
- Capacidad de generar y analizar texto literario clásico (Project Gutenberg).
- Soporte multimodal aparente: el repositorio incluye archivos `mmproj` (multi-modal supplement), lo que sugiere capacidad de procesamiento de imágenes, aunque no se detalla en la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a italiano y latín según los metadatos.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- **Tutor de filosofía y estoicismo en italiano**: el modelo puede mantener conversaciones multi-turno explicando conceptos estoicos, citando a Séneca, Epicteto o Marco Aurelio, y adaptando el nivel de profundidad al usuario. Su entrenamiento con Project Gutenberg y datasets de filosofía lo hace adecuado para este nicho.
- **Asistente de literatura clásica en latín**: generación y análisis de textos en latín, traducción comentada o explicación de pasajes clásicos, aprovechando el entrenamiento con Project Gutenberg y el soporte declarado de latín.
- **Chatbot cultural italiano**: atención al usuario en italiano sobre historia, cultura y humanidades, con conocimiento enciclopédico derivado de Wikipedia en italiano.
- **Generación de contenido editorial humanístico**: redacción de artículos, ensayos o material divulgativo en italiano sobre filosofía y literatura, con un tono y vocabulario especializados.
- **Despliegue en local con recursos limitados**: gracias a las cuantizaciones GGUF (desde Q2_K de 4.1 GB), puede ejecutarse en portátiles o GPUs de consumo para prototipos de asistentes conversacionales en italiano sin depender de APIs externas.
- **Investigación en modelos de nicho lingüístico**: como referencia para estudiar el rendimiento de modelos de ~9B especializados en lenguas minoritarias o clásicas (latín) y dominios humanísticos.
- **Integración en pipelines de generación aumentada (RAG)**: combinado con una base vectorial de textos filosóficos en italiano, el modelo puede responder preguntas con contexto recuperado, aprovechando su familiaridad con el dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia** (según cuantización GGUF):
  - Q2_K (4.1 GB): ~5-6 GB de VRAM.
  - Q3_K_S (4.5 GB) / Q3_K_M (4.9 GB) / Q3_K_L (5.3 GB): ~6-7 GB.
  - Q4_K_S (5.6 GB) / Q4_K_M (5.9 GB): ~7-8 GB.
  - Q5_K_S (6.6 GB) / Q5_K_M (6.8 GB): ~8-9 GB.
  - Q6_K (7.7 GB): ~9-10 GB.
  - Q8_0 (9.9 GB): ~11-12 GB.
  - f16 (18.5 GB): ~20 GB.
- **GPU recomendadas**: RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100. Para cuantizaciones Q4 o superiores, una RTX 4090 (24 GB) ofrece margen amplio; para Q8_0 o f16 se recomienda A100/H100 o GPUs de 24 GB o más.
- **Cabe en consumer GPU**: sí, desde una RTX 3060 12 GB (Q4_K_M o superior) o incluso GPUs de 8 GB con cuantizaciones Q3/Q4. En GPUs de 6 GB solo caben Q2_K o Q3_K_S con contexto reducido.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF. El modelo base también puede servirse con vLLM o TGI en formato safetensors si se dispone de los pesos originales.
- **Latencia y throughput estimados**: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la información proporcionada. Como referencia estructural, se puede comparar con otros modelos de ~9B en GGUF:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| aurelia-9b-GGUF | ~9.2B | no disponible | it, la | apache-2.0 | GGUF |
| Gemma 2 9B (referencia) | 9.2B | 8K | multilingüe | Gemma Terms | GGUF/safetensors |
| Llama 3.1 8B (referencia) | 8B | 128K | multilingüe | Llama 3.1 Community | GGUF/safetensors |

La comparativa de rendimiento no está disponible; los datos de Gemma 2 y Llama 3.1 se incluyen solo como referencia de categoría y no provienen de la información proporcionada sobre este modelo.

## Limitaciones y advertencias

- **Idiomas limitados**: solo italiano y latín; no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- **Sesgos conocidos**: no documentados en la información disponible; el entrenamiento con Wikipedia y Project Gutenberg puede introducir sesgos culturales y de época.
- **Riesgo de alucinación**: no evaluado; como modelo de ~9B sin benchmarks publicados, se recomienda validación en producción.
- **Contexto**: longitud de contexto no disponible, lo que impide planificar aplicaciones que requieran ventanas largas.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los datasets de entrenamiento (Wikipedia, Project Gutenberg, datasets de instrucciones) por si imponen restricciones adicionales.
- **Cuantizaciones de baja calidad**: Q2_K y Q3_K_M están marcadas por el autor como de menor calidad; para producción se recomienda Q4_K_M o superior.
- **Cuantizaciones ponderadas/imatrix**: el autor indica que no están disponibles en el momento de la publicación; solo hay cuantizaciones estáticas.
- **Soporte multimodal**: aunque se incluyen archivos `mmproj`, no se documenta su uso ni su calidad; debe tratarse como no verificado.
- **Fecha de creación**: el modelo figura como creado en 2026-12-17, lo que puede indicar metadatos atípicos; verificar la integridad del repositorio antes de usarlo en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/aurelia-9b-GGUF
- Modelo base: https://huggingface.co/MethosPi/aurelia-9b
- Página de descargas del autor: https://hf.tst.eu/model#aurelia-9b-GGUF
- Guía de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
