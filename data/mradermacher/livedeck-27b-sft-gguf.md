# mradermacher/LiveDeck-27B-SFT-GGUF

## Resumen

LiveDeck-27B-SFT-GGUF es la versión cuantizada en formato GGUF del modelo LiveDeck-27B-SFT, desarrollado por NJURuizeMa y cuantizado por mradermacher. Se trata de un modelo de aproximadamente 27.320 millones de parámetros, afinado mediante SFT (supervised fine-tuning) sobre una base identificada con la etiqueta qwen3_5, y orientado específicamente a tareas de agente, uso de herramientas (tool-use) y generación de presentaciones.

El modelo resuelve el problema de automatizar la creación y manipulación de presentaciones dentro de flujos agénticos, combinando capacidades de razonamiento multi-paso con invocación de funciones. La relevancia de esta publicación radica en que ofrece los pesos en cuantizaciones GGUF listas para desplegar en hardware de consumo, algo que el modelo base en safetensors no facilita directamente.

La ficha se centra en la versión GGUF publicada por mradermacher, que incluye tanto cuantizaciones de texto (de Q2_K a Q8_0) como suplementos multimodales (mmproj) en Q8_0 y f16, lo que indica soporte de entrada visual. La licencia es Apache 2.0 y los idiomas declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base etiquetada como qwen3_5; detalles no disponibles) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con suplemento multimodal mmproj) |

## Arquitectura y entrenamiento

El modelo base es LiveDeck-27B-SFT, un transformer de 27.320 millones de parámetros afinado con SFT. La etiqueta qwen3_5 sugiere que deriva de la familia Qwen 3.5, aunque la model card no detalla la arquitectura interna (número de capas, dimensión oculta, mecanismo de atención, uso de MoE o atención lineal). Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO más allá del SFT.

La versión publicada por mradermacher es una cuantización estática (quantize_version 2, convert_type hf) generada con llama.cpp. La presencia de archivos mmproj confirma que el modelo incorpora un proyector multimodal para entrada de imágenes. No se han publicado cuantizaciones ponderadas/imatrix por parte de este autor en el momento de la publicación.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento multi-paso orientado a agentes.
- Uso de herramientas y function calling (etiquetas agent y tool-use).
- Generación y manipulación de presentaciones (etiqueta presentations).
- Procesamiento de entrada multimodal (imágenes) mediante el proyector mmproj.
- Soporte multilingüe limitado a inglés y chino.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).

## Casos de uso

- Generación automatizada de presentaciones: el modelo puede recibir un esquema o documento y producir el contenido estructurado de las diapositivas, aprovechando su especialización en presentations.
- Agentes de oficina multi-paso: integrado en un orquestador, puede encadenar llamadas a herramientas (crear archivo, insertar texto, aplicar formato) para construir una presentación completa.
- Asistente conversacional especializado: gestión de diálogos multi-turno con contexto de proyecto, útil en herramientas de productividad.
- Automatización de documentación visual: a partir de capturas o diagramas (entrada vía mmproj), generar descripciones y contenido para diapositivas.
- Integración en pipelines de CI/CD para generación de informes: el modelo puede producir resúmenes estructurados y exportables en formato de presentación como artefacto de un pipeline.
- Despliegue local en estaciones de trabajo: gracias a las cuantizaciones Q4_K_S y Q4_K_M (16-17 GB), puede ejecutarse en GPUs de consumo para prototipado de agentes sin depender de la nube.
- Evaluación de flujos agénticos en investigación: su naturaleza SFT y su enfoque en tool-use lo hacen adecuado como banco de pruebas para comparar estrategias de planificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin caché KV): Q2_K ~11,4 GB; Q3_K_M ~13,8 GB; Q4_K_S ~16,0 GB; Q4_K_M ~17,1 GB; Q5_K_M ~19,8 GB; Q6_K ~22,6 GB; Q8_0 ~29,2 GB. Añadir 0,7-1,0 GB si se usa el proyector multimodal.
- La caché KV para contexto largo incrementará el uso de VRAM por encima de estas cifras; el contexto máximo no está documentado.
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente; para Q8_0 se recomienda A100 40 GB, H100 o RTX 6000 Ada.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB con Q3_K_M o Q4_K_S ajustando contexto, y en 24 GB con Q5_K_M o Q6_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el modelo base en safetensors requiere transformers y, para alto throughput, vLLM o TGI (no confirmado para esta arquitectura).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LiveDeck-27B-SFT-GGUF | 27,3 B | no disponible | Apache 2.0 | GGUF | Especializado en agentes y presentaciones; multimodal vía mmproj |
| Qwen2.5-32B-Instruct (referencia de familia) | 32,5 B | 32k (tipico) | Apache 2.0 | safetensors, GGUF | Modelo generalista comparable en tamaño; no especializado en presentaciones |
| Gemma-2-27B-it | 27 B | 8k | Gemma license | safetensors, GGUF | Tamaño casi idéntico; licencia más restrictiva y sin enfoque agéntico |

La comparación es orientativa: no se dispone de benchmarks del modelo LiveDeck que permitan una comparación cuantitativa con estas alternativas.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Riesgo de alucinación inherente a modelos SFT de este tamaño, especialmente en la generación de contenido factual dentro de presentaciones.
- No se documentan sesgos específicos; al derivar de Qwen 3.5, puede heredar sesgos de sus datos de preentrenamiento.
- La longitud de contexto no está publicada, lo que dificulta planificar despliegues con documentos largos.
- El modelo está especializado en un dominio concreto (presentaciones y agentes); su rendimiento en tareas generales puede ser inferior al de modelos generalistas del mismo tamaño.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene verificar las condiciones del modelo base NJURuizeMa/LiveDeck-27B-SFT y de la familia Qwen subyacente.
- Las cuantizaciones Q2_K y Q3_K_S degradan la calidad de forma notable; para producción se recomienda Q4_K_M o superior.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta: es una publicación muy reciente y poco validada por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/LiveDeck-27B-SFT-GGUF
- Modelo base: https://huggingface.co/NJURuizeMa/LiveDeck-27B-SFT
- Página de descargas del autor: https://hf.tst.eu/model#LiveDeck-27B-SFT-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de perplejidad por cuantización: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
