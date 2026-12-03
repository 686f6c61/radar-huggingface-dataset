# mradermacher/OFL-12B-Uncensored-GGUF

## Resumen

OFL-12B-Uncensored-GGUF es la versión cuantizada en formato GGUF del modelo OpenferenceLabs/OFL-12B-Uncensored, un modelo de lenguaje de aproximadamente 11.900 millones de parámetros desarrollado por Openference Labs y publicado bajo licencia Apache 2.0. La cuantización la realiza mradermacher, un conocido distribuidor de pesos GGUF para la comunidad de inferencia local, y está pensada para su uso con llama.cpp y herramientas compatibles.

El modelo base pertenece a la familia de modelos "abliterated" o "refusal-removed": se ha modificado para eliminar los mecanismos de rechazo (refusals) típicos de los modelos alineados, de modo que responda a solicitudes que un modelo convencional rechazaría. Según las etiquetas de la model card, el modelo base deriva de la familia Gemma 4, aunque esta información no se detalla en la documentación disponible.

Este repositorio es relevante para quienes necesitan ejecutar localmente un modelo de ~12B sin restricciones de contenido, con opciones de cuantización que van desde Q2_K (4,9 GB) hasta Q8_0 (12,8 GB), lo que permite desplegarlo en hardware de consumo. La información técnica disponible es limitada: la model card del cuantizador se centra en los ficheros GGUF y no documenta arquitectura, entrenamiento ni benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (la model card indica la etiqueta "gemma-4", sin detalle arquitectónico) |
| Parámetros totales | 11.907.350.576 (~11,9B) |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; además mmproj-f16 y mmproj-Q8_0 (suplemento multimodal) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura en la documentación proporcionada. Las etiquetas de la model card incluyen "gemma-4", lo que sugiere que el modelo base deriva de la familia Gemma 4, pero no se especifica si es un transformer denso, el número de capas, la dimensión de los embeddings ni el mecanismo de atención. El recuento de parámetros (11,9B) apunta a un modelo denso de tamaño medio.

Respecto al entrenamiento, la model card solo indica que se trata de un modelo "uncensored", "refusal-removed" y "abliterated", es decir, que se ha aplicado alguna técnica de modificación de pesos o fine-tuning para suprimir el comportamiento de rechazo. No se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El repositorio incluye ficheros mmproj (multi-modal supplement), lo que sugiere capacidades de visión en el modelo base, aunque no se detalla su funcionamiento.

## Capacidades

- Generación de texto conversacional en inglés (pipeline text-generation, tag "conversational").
- Comportamiento sin rechazos (refusal-removed): responde a solicitudes que un modelo alineado rechazaría.
- Posible soporte multimodal: el repositorio incluye ficheros mmproj-f16 y mmproj-Q8_0, suplementos multimodales para llama.cpp, lo que indica capacidades de visión en el modelo base (no documentadas en detalle).
- Compatibilidad con endpoints (tag "endpoints_compatible").
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explícito.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de modelos con los rechazos eliminados y comparar respuestas frente a versiones alineadas, útil para analizar sesgos y mecanismos de refusal.
- Generación creativa sin restricciones: escritura de ficción, guiones o contenido narrativo que aborde temas sensibles y que los modelos alineados suelen declinar.
- Inferencia local en hardware de consumo: las cuantizaciones Q4_K_S (7,1 GB) y Q4_K_M (7,5 GB) permiten ejecutar el modelo en GPUs con 8-12 GB de VRAM mediante llama.cpp u Ollama.
- Procesamiento de imágenes con el suplemento multimodal: usando los ficheros mmproj en llama.cpp se puede hacer descripción de imágenes o extracción de información visual, si el modelo base lo soporta.
- Prototipado de asistentes conversacionales en inglés: gracias a su tamaño moderado y a la licencia Apache 2.0, sirve para experimentar con chatbots multi-turno en entornos de desarrollo.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 11 niveles de cuantización, lo que facilita medir el impacto de la compresión en la perplejidad y la calidad de las respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~4,9 GB; Q4_K_S ~7,1 GB; Q4_K_M ~7,5 GB; Q6_K ~9,9 GB; Q8_0 ~12,8 GB (tamaños de fichero; la VRAM real requiere margen adicional para el contexto KV).
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para Q4/Q5; RTX 4090 o A100/H100 para Q8_0 y contextos largos.
- Cabe en GPU de consumo: sí, con Q4_K_S/Q4_K_M en GPUs de 8-12 GB; Q8_0 requiere 16 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el tag "endpoints_compatible" sugiere compatibilidad con endpoints tipo TGI/vLLM (no confirmado para GGUF).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OFL-12B-Uncensored-GGUF | ~11,9B | no disponible | Apache 2.0 | GGUF | Refusal-removed, inglés |
| Modelos abliterated de ~12B (p. ej. variantes de Gemma/Mistral) | ~7-12B | variable | variable | GGUF/safetensors | Misma categoría de refusal-removed |
| Modelos alineados de ~12B (p. ej. Gemma 2/3 12B) | ~12B | variable | licencia propia | safetensors/GGUF | Rechazan contenido sensible |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Modelo sin rechazos: puede generar contenido ofensivo, peligroso o ilegal; no es apto para aplicaciones de cara al público sin filtros adicionales.
- Riesgo elevado de alucinación y de respuestas incorrectas, agravado por la falta de documentación sobre entrenamiento y alineación.
- Idiomas: solo inglés según la model card; el rendimiento en castellano no está garantizado.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo sin verificación empírica.
- Licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad legal y ética del contenido generado.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K) degradan la calidad; para producción se recomienda Q4_K_M o superior.
- El soporte multimodal depende de los ficheros mmproj y de la implementación del runtime; no está documentado el comportamiento real.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/OFL-12B-Uncensored-GGUF
- Modelo base: https://huggingface.co/OpenferenceLabs/OFL-12B-Uncensored
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/OFL-12B-Uncensored-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#OFL-12B-Uncensored-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
