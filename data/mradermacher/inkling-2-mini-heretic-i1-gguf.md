# mradermacher/Inkling-2-Mini-Heretic-i1-GGUF

## Resumen

Inkling-2-Mini-Heretic-i1-GGUF es una recuantización en formato GGUF del modelo JoaoZaokk/Inkling-2-Mini-Heretic, publicada por mradermacher. El modelo subyacente pertenece a la familia Inkling 2 de Thinking Machines y se distribuye como un transformer con mezcla de expertos (MoE), arquitectura "looped-transformer" y capacidades multimodales (visión), según las etiquetas de la model card. Esta versión concreta está optimizada para inferencia local en GPUs de consumo, con cuantizaciones que van desde ~8,7 GB (IQ1_S) hasta ~23,6 GB (Q6_K).

El modelo ha sido sometido a un proceso de "abliteration" (etiquetado como heretic/abliterated/uncensored), lo que implica la eliminación de las capas de rechazo del modelo original, dando como resultado un modelo sin los filtros de seguridad habituales. Está pensado para usuarios que necesitan ejecutar un modelo de ~26 000 millones de parámetros en hardware local, incluyendo GPUs como la RTX 3090 (mencionada explícitamente en las etiquetas), con soporte para decodificación especulativa y arquitecturas MTP (multi-token prediction).

La relevancia de esta ficha radica en que combina varias técnicas avanzadas (MoE, looped-transformer, contexto de 1M de tokens, decodificación especulativa, visión) en un paquete cuantizado para consumo, aunque con importantes advertencias sobre seguridad y sesgos derivadas del proceso de abliteration.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), looped-transformer, con soporte MTP y decodificación especulativa (según etiquetas) |
| Parametros totales | 26.070.385.152 (~26,1 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (según etiqueta "1m-context") |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (cuantizaciones ponderadas/imatrix) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con fichero imatrix incluido); el modelo base en safetensors |

## Arquitectura y entrenamiento

La información disponible indica que el modelo subyacente emplea una arquitectura de transformer con mezcla de expertos (MoE) combinada con un diseño "looped-transformer", es decir, con capas que se reutilizan en múltiples pasadas. Las etiquetas también mencionan MTP (multi-token prediction), decodificación especulativa y "dspark", lo que sugiere optimizaciones para acelerar la generación. El modelo es multimodal (visión), según la nota de la model card sobre ficheros mmproj.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. El proceso de "abliteration" aplicado para generar la variante Heretic elimina los mecanismos de rechazo, lo que constituye una modificación sustancial respecto al modelo base original de Thinking Machines. Esta recuantización concreta ha sido generada con cuantizaciones ponderadas mediante fichero imatrix, lo que mejora la calidad respecto a cuantizaciones estáticas equivalentes.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento y respuesta multi-turno con ventanas de contexto de hasta 1M de tokens.
- Capacidades de visión (modelo multimodal; los ficheros mmproj se distribuyen en el repositorio estático).
- Soporte de decodificación especulativa y MTP para acelerar la inferencia.
- Ejecución local en GPUs de consumo, incluyendo RTX 3090 según las etiquetas.
- Modelo "uncensored": no aplica filtros de rechazo, lo que permite generar contenido que el modelo original rechazaría.
- No se especifica soporte explícito de tool calling ni de function calling en la información disponible.
- Capacidades multilingües limitadas al inglés según el campo `language`.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un modelo sin capas de rechazo, comparándolo con su versión original para analizar qué tipos de contenido se ven afectados por la abliteration.
- Generación de texto creativo sin restricciones: escritura de ficción, guiones o narrativa que requiera temáticas sensibles que los modelos alineados suelen rechazar, ejecutándose localmente en una RTX 3090 con cuantización Q4_K_M (~17,6 GB).
- Procesamiento de documentos largos: gracias al contexto de 1M de tokens, puede analizar corpus extensos, contratos o bases de código completas en una sola pasada, aunque con las limitaciones de calidad de las cuantizaciones bajas.
- Experimentación con arquitecturas MoE y looped-transformer: sirve como banco de pruebas para investigadores que quieran estudiar el comportamiento de estas arquitecturas en inferencia local con llama.cpp.
- Análisis de imágenes en local: al ser un modelo con visión, puede emplearse para tareas de descripción o extracción de información de imágenes en entornos sin conexión, usando los ficheros mmproj del repositorio estático.
- Despliegue en estaciones de trabajo con una sola GPU: con cuantizaciones IQ4_XS (~14,5 GB) o Q4_K_S (~16,2 GB) cabe en GPUs de 16-24 GB de VRAM, permitiendo prototipado rápido sin infraestructura en la nube.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 23 variantes de cuantización, lo que permite medir el impacto de la compresión en la calidad para un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~8,7 GB (IQ1_S, calidad muy degradada) hasta ~23,6 GB (Q6_K). La cuantización recomendada Q4_K_M ocupa ~17,6 GB.
- GPU recomendadas: RTX 3090 (24 GB) o superior para cuantizaciones Q4_K_M y Q5; GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16GB) para IQ4_XS o Q4_K_S; GPUs de 12 GB solo con cuantizaciones de 1-3 bits, con pérdida notable de calidad.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090 y GPUs con 16 GB o más para cuantizaciones medias.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, koboldcpp) al ser formato GGUF; también compatible con endpoints según la etiqueta `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Heretic-i1-GGUF | ~26,1 B (MoE) | 1M | Apache 2.0 | GGUF | Abliterated, visión, cuantizaciones imatrix |
| Inkling-2-Mini-Heretic (base) | ~26,1 B (MoE) | 1M | Apache 2.0 | Safetensors | Modelo original sin cuantizar del que deriva esta versión |
| Inkling-2-Mini-Heretic-GGUF (estático) | ~26,1 B (MoE) | 1M | Apache 2.0 | GGUF | Cuantizaciones estáticas del mismo autor, sin imatrix |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: no aplica filtros de rechazo, por lo que puede generar contenido dañino, ilegal o éticamente problemático. No apto para aplicaciones de cara al público sin moderación externa.
- Riesgo elevado de alucinación, especialmente en cuantizaciones de 1-3 bits (IQ1_S, IQ2_XXS, Q2_K), donde la calidad se degrada de forma severa.
- Idiomas: solo inglés según el campo `language`; el rendimiento en castellano no está garantizado.
- Contexto de 1M de tokens: aunque la ventana es amplia, no hay datos sobre la calidad de la recuperación de información en contextos largos, y el coste computacional crece con la longitud.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de filtros de seguridad traslada toda la responsabilidad legal y ética al desplegador.
- El proceso de abliteration puede degradar capacidades generales (razonamiento, instrucciones) respecto al modelo original; no hay benchmarks publicados que lo cuantifiquen.
- Tamaño del repositorio (311,6 GB) implica que descargar todas las cuantizaciones es inviable para la mayoría de usuarios; conviene descargar solo la variante necesaria.
- No se especifica soporte de tool calling ni function calling, lo que limita su uso en pipelines de agentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Inkling-2-Mini-Heretic-i1-GGUF
- Modelo base: https://huggingface.co/JoaoZaokk/Inkling-2-Mini-Heretic
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Inkling-2-Mini-Heretic-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Inkling-2-Mini-Heretic-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
