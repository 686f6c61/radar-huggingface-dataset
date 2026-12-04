# farbodtavakkoli/OTel-2.5-LLM-SFT-Checkpoint

## Resumen

OTel-2.5-LLM-SFT-Checkpoint es un ajuste fino supervisado (SFT) de parámetros completos del modelo base meta-models/Muse-Glimmer-30B, desarrollado por el usuario farbodtavakkoli. El modelo está especializado en el dominio de las telecomunicaciones: cubre terminología y procedimientos de GSMA, 3GPP, O-RAN y TM Forum, y está orientado a tareas de generación aumentada por recuperación (RAG) y tool calling dentro de ese ámbito. Se distribuye bajo licencia Apache 2.0 con acceso restringido en Hugging Face.

Técnicamente es un transformer multimodal de tipo image-text-to-text con 29.776.626.688 parámetros (unos 29,8 mil millones), pesos en safetensors y un repositorio de 59,6 GB. El entrenamiento usó el dataset propio farbodtavakkoli/OTel-2.5-LLM y se documenta con el identificador arXiv 2610.07766. Está pensado para inferencia con vLLM y para despliegues compatibles con endpoints conversacionales.

Su relevancia radica en la escasez de modelos abiertos afinados específicamente para el dominio telco (normativa 3GPP, arquitecturas O-RAN, APIs de TM Forum), lo que lo convierte en un candidato para asistentes técnicos internos de operadores y fabricantes de red. No obstante, la información pública disponible es muy limitada: apenas 4 descargas, ningún "like" y sin resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (muse_glimmer, según tags) |
| Parametros totales | 29.776.626.688 (~29,8 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-models/Muse-Glimmer-30B, un transformer multimodal que procesa entradas de imagen y texto (pipeline image-text-to-text), y sobre él se aplicó un ajuste fino supervisado de parámetros completos (full-parameter fine-tuning), no un método parametrizado eficiente como LoRA. Los tags indican integración con Scalarlm y compatibilidad con vLLM, así como capacidades de tool calling y RAG.

El corpus de entrenamiento es el dataset farbodtavakkoli/OTel-2.5-LLM, orientado a telecomunicaciones y referenciado con el paper arXiv 2610.07766. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo etapas posteriores de RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales más allá del propio ajuste SFT.

## Capacidades

- Generación de texto conversacional en inglés con terminología específica de telecomunicaciones.
- Procesamiento de entradas de imagen y texto (image-text-to-text), según el pipeline declarado.
- Tool calling / function calling, útil para orquestar consultas a APIs y sistemas externos.
- Soporte para flujos de RAG (generación aumentada por recuperación) sobre documentación técnica.
- Conocimiento de dominio: GSMA, 3GPP, O-RAN y TM Forum.
- Compatibilidad con despliegue en vLLM y endpoints conversacionales.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Asistente técnico para ingenieros de red: responder consultas sobre especificaciones 3GPP y arquitecturas O-RAN usando RAG sobre la documentación normativa, aprovechando el ajuste de dominio.
- Automatización de soporte interno de operador: gestionar conversaciones multi-turno sobre configuración de red y procedimientos, con tool calling para consultar inventarios o sistemas de tickets.
- Generación de documentación técnica: redactar resúmenes y guías a partir de especificaciones de TM Forum y GSMA.
- Extracción y clasificación de información normativa: procesar documentos técnicos y responder preguntas estructuradas sobre ellos.
- Integración en pipelines de agentes: encadenar pasos de razonamiento y llamadas a herramientas para tareas de diagnóstico de red.
- Análisis de capturas o diagramas de red: al ser multimodal, puede recibir imágenes junto con texto para interpretar topologías o capturas de paneles de gestión.
- Prototipado de asistentes verticales telco: servir de base para productos internos que requieran vocabulario y procedimientos del sector.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16/FP16): en torno a 60 GB solo para pesos, más overhead de activaciones y KV cache; requiere GPUs de 80 GB (A100, H100) o multi-GPU.
- Cuantización a 8 bits: aproximadamente 30 GB de VRAM, viable en una A100 40 GB o en configuraciones multi-GPU consumer.
- Cuantización a 4 bits: en torno a 15-16 GB, podría caber en GPUs consumer de gama alta (RTX 4090 de 24 GB), aunque con posibles degradaciones de calidad no documentadas.
- Despliegue recomendado: vLLM (según tags) y endpoints compatibles; no se confirma soporte de llama.cpp u Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OTel-2.5-LLM-SFT-Checkpoint | ~29,8 B | no disponible | Telco (3GPP, O-RAN, GSMA, TM Forum) | Apache 2.0 | Gated en HF |
| Modelo base Muse-Glimmer-30B | ~30 B (no confirmado) | no disponible | General multimodal | no disponible | no disponible |
| Alternativas telco abiertas | no disponible | no disponible | Telco | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo ni de modelos competidores claramente equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- Idiomas: solo inglés declarado; el uso en castellano no está garantizado.
- Longitud de contexto no documentada, lo que dificulta planificar despliegues con documentos largos.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.
- Riesgo de alucinación en contenido normativo técnico; conviene validar las respuestas contra las especificaciones oficiales.
- Posibles sesgos del dataset de entrenamiento no documentados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el acceso gated pueden imponer condiciones adicionales que deben revisarse.
- Comunidad mínima (4 descargas, 0 likes): escaso soporte y validación externa.
- No se confirma soporte de cuantizaciones GGUF ni de runtimes ligeros.

## Enlaces

- Hugging Face: https://huggingface.co/farbodtavakkoli/OTel-2.5-LLM-SFT-Checkpoint
- Dataset: https://huggingface.co/datasets/farbodtavakkoli/OTel-2.5-LLM
- Paper: https://arxiv.org/abs/2610.07766
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
