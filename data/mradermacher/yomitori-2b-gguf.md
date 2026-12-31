# mradermacher/yomitori-2b-GGUF

## Resumen

Yomitori-2b es un modelo de lenguaje de aproximadamente 2.000 millones de parámetros, afinado con LoRA sobre una base no especificada, orientado a la extracción de información estructurada en japonés. Lo publica el usuario `naveed92` y esta ficha corresponde a la conversión a formato GGUF realizada por `mradermacher`, que facilita su ejecución local en CPU y GPU con llama.cpp, Ollama o servidores compatibles.

El modelo está especializado en generar salidas estructuradas en JSON y HTML, con casos de uso claramente orientados al procesamiento de documentos en japonés. Es relevante ahora porque permite automatizar pipelines de extracción de datos sobre corpus japoneses con requisitos de cómputo muy bajos (entre 1,1 y 3,9 GB de fichero de pesos según cuantización) y con licencia Apache 2.0, apta para uso comercial.

La información disponible procede únicamente de la model card de la conversión GGUF y de los metadatos de Hugging Face. No se detalla la arquitectura interna, la longitud de contexto ni los datos de entrenamiento del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `transformers`; presumiblemente transformer decoder-only, sin confirmar) |
| Parámetros totales | ~2.000 millones (según el nombre del modelo; dato no verificado en la model card) |
| Parámetros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | japonés (`ja`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base `naveed92/yomitori-2b` está en formato Hugging Face |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base. Los metadatos indican que la librería es `transformers` y que el modelo ha sido afinado con LoRA sobre `naveed92/yomitori-2b`, que a su vez constituye el modelo base. El tag `base_model:adapter:naveed92/yomitori-2b` sugiere que el artefacto original se distribuye como adaptador LoRA o como modelo derivado de un adaptador.

El conjunto de datos de evaluación o entrenamiento asociado es `naveed92/yomitori-bench`, orientado a tareas de extracción de información en japonés con salidas JSON y HTML. No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas como decodificación especulativa o atención lineal.

Esta versión GGUF ha sido generada por `mradermacher` mediante cuantización estática (`quantize_version: 2`, `output_tensor_quantised: 1`). No se ofrecen cuantizaciones ponderadas con imatrix; la model card indica que podrían solicitarse mediante una discusión comunitaria.

## Capacidades

- Generación de texto en japonés con salidas controladas y estructuradas.
- Extracción de información estructurada: entidades, relaciones y campos a partir de texto japonés.
- Generación de salidas en formato JSON y HTML, según los tags del repositorio.
- Conversación multi-turno (etiqueta `conversational` en los metadatos).
- Integración con endpoints compatibles (`endpoints_compatible`).
- Uso con adaptadores LoRA en el modelo origen (tag `lora`).
- No se ha documentado soporte de tool calling, function calling, agentes, visión, audio ni modo razonamiento.

## Casos de uso

- Extracción de entidades nombradas de documentos japoneses: el modelo puede recibir texto japonés (noticias, informes, formularios) y devolver un JSON con personas, organizaciones, fechas y ubicaciones, gracias a su especialización en salidas estructuradas.
- Automatización de formularios y facturas japonesas: conversión de campos relevantes a JSON o HTML para ingestión en bases de datos o ERP, aprovechando la cuantización Q4_K_M de 1,4 GB para ejecución en servidores modestos.
- Generación de tablas HTML a partir de texto japonés: útil para sistemas de publicación de contenidos que necesitan convertir párrafos en tablas estructuradas sin procesamiento posterior.
- Clasificación y etiquetado de corpus japoneses en pipelines ETL: el modelo produce etiquetas JSON consistentes que se pueden validar con esquemas (por ejemplo, JSON Schema) antes de la inserción.
- Scraping y normalización de datos: tras descargar páginas en japonés, el modelo extrae bloques relevantes en JSON para su posterior carga en un almacén de datos.
- Evaluación rápida de modelos en entornos con recursos limitados: las cuantizaciones Q2_K y Q3_K_S (~1,1 GB) permiten probar el modelo en portátiles con 8 GB de RAM, lo cual sirve para validar pipelines de investigación.
- Preprocesamiento para sistemas RAG en japonés: extracción previa de metadatos estructurados de los documentos antes de trocearlos e indexarlos en una base vectorial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio referencia el dataset `naveed92/yomitori-bench`, pero la model card de esta conversión no incluye métricas.

## Requisitos de hardware

- VRAM estimada para inferencia (f16, 3,9 GB de pesos): aproximadamente 4,5-5 GB, más KV cache según contexto.
- Q8_0 (2,1 GB): aproximadamente 2,5-3 GB de VRAM.
- Q4_K_M (1,4 GB) y Q4_K_S (1,3 GB): aproximadamente 1,7-2,2 GB de VRAM; recomendados por el autor de la cuantización.
- Q2_K y Q3_K_S (1,1 GB): aproximadamente 1,4-1,8 GB de VRAM; útiles en equipos muy limitados.
- GPU recomendadas: cualquier GPU con ≥4 GB de VRAM para Q4_K_M; una RTX 3060, RTX 4060 o superior ejecuta con holgura las cuantizaciones recomendadas. A100/H100 no son necesarias para este tamaño, pero permiten alto throughput en producción.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna con ≥4 GB, y también en CPU con llama.cpp aprovechando 4-8 núcleos.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con GGUF (por ejemplo, LM Studio, text-generation-webui) y endpoints compatibles anunciados en los metadatos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han identificado comparativas directas en la información disponible. A continuación se indican alternativas plausibles de tamaño similar, con las reservas de disponibilidad de datos:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Especialización |
|---|---|---|---|---|---|
| Yomitori-2b (GGUF) | ~2B | no disponible | Apache 2.0 | Hugging Face | Extracción JSON/HTML en japonés |
| Modelos Qwen 2.5 en GGUF | 1,5B-3B | según variante | Apache 2.0 / según variante | Hugging Face | Generalista multilingüe |
| Modelos Gemma 2 en GGUF | 2B | según variante | según licencia Gemma | Hugging Face | Generalista multilingüe |
| Modelos Llama 3.2 en GGUF | 1B-3B | según variante | según licencia Llama | Hugging Face | Generalista multilingüe |

No se dispone de cifras de rendimiento comparadas para incluir en esta tabla. Las alternativas citadas son generalistas y no están afinadas específicamente para extracción estructurada en japonés, por lo que la comparación de calidad en esa tarea concreta requeriría evaluación adicional.

## Limitaciones y advertencias

- Sesgos no documentados: no se publicado análisis de sesgos en la información disponible.
- Riesgo de alucinación: como todo LLM de 2B, existe riesgo de generar campos o valores inventados en las salidas; se recomienda validar con esquemas JSON.
- Idiomas: los metadatos solo declaran japonés; el rendimiento en otras lenguas, incluido el castellano, no está garantizado.
- Longitud de contexto: no disponible, por lo que la planificación de documentos largos debe hacerse con cautela.
- Licencia: Apache 2.0 permite uso comercial sin obligación de redistribución, aunque se recomienda mantener la atribución.
- Producción: el modelo base está afinado con LoRA; conviene verificar la compatibilidad de la conversión GGUF con las tareas filo-estructuradas para las que fue creado.
- Cuantizaciones: Q2_K y Q3_K_M tienen degradación de calidad documentada; Q4_K_M o Q8_0 son la opción recomendada para robustez de las salidas JSON.
- No se ha publicado pipeline (`pipeline: no disponible`); las integraciones deben probarse explícitamente en cada entorno.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/yomitori-2b-GGUF
- Modelo base: https://huggingface.co/naveed92/yomitori-2b
- Dataset de evaluación: https://huggingface.co/datasets/naveed92/yomitori-bench
- Vista de cuantizaciones y descargas: https://hf.tst.eu/model#yomitori-2b-GGUF
- Guía sobre GGUFs del autor de referencia: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes sobre cuantizaciones: https://huggingface.co/mradermacher/model_requests
