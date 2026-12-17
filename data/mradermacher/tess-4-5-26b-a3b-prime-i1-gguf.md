# mradermacher/Tess-4.5-26B-A3B-Prime-i1-GGUF

## Resumen

Tess-4.5-26B-A3B-Prime-i1-GGUF es una cuantización en formato GGUF realizada por mradermacher del modelo base Duckets/Tess-4.5-26B-A3B-Prime, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 26.070.385.152 parámetros totales y aproximadamente 3.000 millones de parámetros activos (la nomenclatura "A3B" indica 3B activos). El modelo está orientado a conversación en inglés y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que se trata de cuantizaciones con imatrix (calibración basada en importancia de pesos) pensadas para ejecutar un modelo MoE de 26B en hardware con recursos limitados, manteniendo un equilibrio entre calidad y tamaño. La model card menciona además las etiquetas "inkling2", "inkling2-loop", "nvfp4" y "anti-overthinking", que sugieren innovaciones en el bucle de razonamiento y una mitigación del exceso de pensamiento en tareas de razonamiento.

Advertencia importante: la model card indica que el modelo es de visión ("This is a vision model"), pero los archivos mmproj (proyección multimodal) no están incluidos en este repositorio, sino en el repositorio estático. Los datos de contexto, entrenamiento y benchmarks no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), tags: tess, inkling2, inkling2-loop, nvfp4 |
| Parametros totales | 26.070.385.152 |
| Parametros activos | ~3.000 millones (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | imatrix (i1): Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado), safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base Tess-4.5-26B-A3B-Prime emplea una arquitectura Mixture of Experts con 26.070 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que permite un coste computacional de inferencia similar a un modelo denso de 3B manteniendo la capacidad representacional de uno de 26B. Los tags "inkling2" e "inkling2-loop" apuntan a un mecanismo de bucle iterativo de razonamiento, y "anti-overthinking" sugiere un entrenamiento orientado a evitar cadenas de pensamiento excesivamente largas en modelos con modo de razonamiento. El tag "nvfp4" indica que el modelo base fue entrenado o cuantizado en formato NVFP4 (FP4 de NVIDIA).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detalla la longitud de contexto nativa. La cuantización de este repositorio se realizó con imatrix (fichero imatrix.gguf de 0,2 GB incluido para generar cuantizaciones propias), lo que mejora la calidad respecto a cuantizaciones estáticas a igual tamaño.

## Capacidades

- Generación de texto conversacional en inglés (tag "conversational").
- Razonamiento con modo de pensamiento iterativo ("inkling2-loop"), presumiblemente con etiquetas think.
- Mitigación del exceso de razonamiento ("anti-overthinking").
- Capacidad multimodal de visión declarada en la model card, aunque los archivos mmproj no están en este repositorio (deben descargarse del repositorio estático).
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Soporte de cuantización NVFP4 en el modelo base.
- No hay información disponible sobre tool calling, function calling, agentes o capacidades multilingües más allá del inglés.

## Casos de uso

- Asistentes conversacionales en inglés: el modelo está etiquetado como conversacional y puede gestionar diálogos multi-turno, con un coste de inferencia reducido gracias a sus ~3B parámetros activos.
- Despliegue en hardware de consumo: las cuantizaciones IQ2/IQ3 permiten ejecutar un MoE de 26B en GPUs con 8-16 GB de VRAM mediante llama.cpp u Ollama, algo inviable con un modelo denso de 26B.
- Razonamiento con presupuesto controlado: el tag "anti-overthinking" lo hace adecuado para tareas donde se requiere razonamiento sin cadenas excesivamente largas, reduciendo latencia y tokens generados.
- Prototipado de pipelines de visión: si se descarga el mmproj del repositorio estático, puede emplearse para descripción de imágenes o preguntas visuales en inglés.
- Evaluación de cuantizaciones: el fichero imatrix permite a desarrolladores generar sus propias cuantizaciones y comparar calidad frente a las estáticas del repositorio mradermacher/Tess-4.5-26B-A3B-Prime-GGUF.
- Integración en endpoints compatibles: el tag "endpoints_compatible" facilita su despliegue en plataformas de inferencia que aceptan GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantización. Con IQ1/IQ2 (2-3 bits) podría caber en torno a 8-10 GB; con Q4_K_M (4 bits) en torno a 15-17 GB; con Q6_K en torno a 22-24 GB. Estimaciones basadas en 26B parámetros totales, no confirmadas por el autor.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M o Q5_K_M; A100/H100 para cuantizaciones altas o contexto largo; GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4070) solo con cuantizaciones IQ2/IQ3.
- Cabe en GPU de consumo: sí, con cuantizaciones bajas (IQ2/IQ3) en GPUs de 8-12 GB, y con Q4 en GPUs de 16-24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base usa transformers.
- Latencia y throughput estimados: no disponible. Al ser MoE con ~3B activos, el throughput debería ser notablemente superior al de un denso de 26B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tess-4.5-26B-A3B-Prime-i1-GGUF | 26B / ~3B | no disponible | Apache 2.0 | GGUF (imatrix) | MoE, inglés, visión declarada |
| mradermacher/Tess-4.5-26B-A3B-Prime-GGUF | 26B / ~3B | no disponible | Apache 2.0 | GGUF (estático) | Misma base, cuantizaciones estáticas y mmproj |
| Duckets/Tess-4.5-26B-A3B-Prime | 26B / ~3B | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar |

No se dispone de información sobre otros modelos comparables de la misma categoría en la búsqueda proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- No se han publicado benchmarks, por lo que el rendimiento real frente a otros modelos es desconocido.
- Riesgo de alucinación no evaluado; al ser un modelo conversacional sin datos de evaluación, debe validarse en producción.
- Las cuantizaciones de baja precisión (IQ1/IQ2) degradan la calidad; se recomienda Q4_K_M o superior para uso serio.
- La capacidad de visión requiere descargar el mmproj del repositorio estático; este repositorio no lo incluye.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de atribución.
- El modelo fue creado en diciembre de 2026 según metadatos del Hub; verificar la vigencia y el soporte de la comunidad.
- No hay información sobre sesgos, datos de entrenamiento ni seguridad, lo que dificulta evaluar riesgos en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Tess-4.5-26B-A3B-Prime-i1-GGUF
- Modelo base: https://huggingface.co/Duckets/Tess-4.5-26B-A3B-Prime
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Tess-4.5-26B-A3B-Prime-GGUF
- Página de descarga del cuantizador: https://hf.tst.eu/model#Tess-4.5-26B-A3B-Prime-i1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
