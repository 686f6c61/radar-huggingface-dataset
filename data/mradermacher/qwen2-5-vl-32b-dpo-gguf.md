# mradermacher/Qwen2.5-VL-32B-DPO-GGUF

## Resumen

Qwen2.5-VL-32B-DPO-GGUF es una recuantización en formato GGUF del modelo GregTarr/Qwen2.5-VL-32B-DPO, que a su vez deriva del Qwen2.5-VL-32B de Alibaba Qwen. Se trata de un modelo multimodal de visión y lenguaje de 32.763.876.352 parámetros (aproximadamente 32,7 mil millones), ajustado mediante DPO (Direct Preference Optimization) y convertido a GGUF por el usuario mradermacher para su uso en entornos de inferencia local.

El modelo resuelve tareas de comprensión visual y generación de texto: descripción de imágenes, razonamiento visual, extracción de información de documentos y conversación multimodal. Su relevancia radica en que ofrece una alternativa cuantizada y ejecutable en hardware de consumo mediante llama.cpp y motores compatibles con GGUF, algo poco habitual en modelos de 32B con capacidades de visión.

El repositorio incluye 13 cuantizaciones estáticas (desde Q2_K de 12,4 GB hasta Q8_0 de 34,9 GB) más dos ficheros mmproj (proyector multimodal) en Q8_0 y f16, lo que permite desplegar el modelo completo con visión en GPUs de gama alta de consumo o en servidores con VRAM moderada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen2.5-VL-32B, transformer multimodal con proyector de visión) |
| Parametros totales | 32.763.876.352 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (según metadatos del Hub) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna en la documentación proporcionada. Por el nombre y el modelo base (Qwen2.5-VL-32B), se trata de un transformer multimodal de la familia Qwen2.5-VL con un proyector de visión separado (mmproj) que se distribuye como fichero adicional en GGUF. El ajuste DPO indica una fase de optimización de preferencias sobre el modelo base, orientada a alinear las respuestas con preferencias humanas.

La cuantización ha sido realizada por mradermacher con `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, según los metadatos de la model card. No se indica el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF adicional más allá del DPO. Tampoco se especifican innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional y razonamiento multimodal.
- Comprensión de imágenes mediante el proyector multimodal (mmproj), incluyendo descripción, análisis y respuesta a preguntas sobre contenido visual.
- Procesamiento de documentos e imágenes con texto (OCR implícito en modelos VL).
- Conversación multi-turno (etiqueta `conversational` en el Hub).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: únicamente inglés declarado en los metadatos.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Análisis de documentos escaneados: el modelo puede recibir una imagen de factura, contrato o formulario y extraer campos estructurados, aprovechando su naturaleza multimodal y el proyector de visión incluido en el repositorio.
- Asistencia visual en escritorio: integrado con llama.cpp u Ollama, permite describir capturas de pantalla o imágenes locales en un flujo de trabajo de escritorio sin enviar datos a la nube.
- Moderación de contenido visual: clasificación y descripción de imágenes en pipelines de revisión, con cuantizaciones Q4_K_M (20 GB) que caben en GPUs de 24 GB.
- Generación de descripciones accesibles: creación automática de texto alternativo para imágenes en CMS o aplicaciones, usando el modelo en modo batch con cuantización Q5_K_M o Q6_K.
- Preguntas y respuestas sobre gráficos y diagramas: interpretación de gráficas, tablas e infografías en entornos de investigación o business intelligence.
- Prototipado de agentes multimodales: el formato GGUF y la compatibilidad con endpoints permiten desplegar el modelo en servidores locales para experimentar con flujos de visión y lenguaje sin depender de APIs externas.
- Evaluación de cuantizaciones: el repositorio ofrece 13 variantes que permiten comparar calidad frente a tamaño en un mismo modelo, útil para seleccionar el equilibrio adecuado en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~12,4 GB; Q3_K_M ~16 GB; IQ4_XS ~18 GB; Q4_K_M ~20 GB; Q5_K_M ~23,4 GB; Q6_K ~27 GB; Q8_0 ~34,9 GB. Añadir ~0,8-1,5 GB para el fichero mmproj si se usa visión.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M o Q5_K_S; A100 40 GB o H100 para Q6_K y Q8_0; GPUs de 16 GB solo con Q2_K o Q3_K_S y contexto reducido.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con cuantizaciones Q4_K_M o Q5_K_S; en GPUs de 16 GB únicamente con cuantizaciones bajas (Q2_K, Q3_K_S) y posibles descargas a RAM.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el repositorio cita la guía de TheBloke para uso de GGUF y concatenación de ficheros multiparte.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-VL-32B-DPO-GGUF (este) | 32,7 B | no disponible | no disponible | GGUF | Cuantizaciones estáticas, visión vía mmproj |
| GregTarr/Qwen2.5-VL-32B-DPO | 32,7 B | no disponible | no disponible | safetensors | Modelo base del que deriva esta cuantización |
| Qwen2.5-VL-32B (original) | ~32 B | no disponible | no disponible | safetensors | Modelo original de Alibaba Qwen; referencia de calidad sin DPO |

No se dispone de datos de benchmarks ni de licencias para establecer una comparación cuantitativa fiable con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al ser un modelo ajustado con DPO sobre un base de Qwen, hereda los sesgos del modelo original, no documentados aquí.
- Riesgo de alucinación: no cuantificado; los modelos de visión y lenguaje pueden inventar contenido en descripciones de imágenes o documentos poco legibles.
- Limitaciones de contexto o idioma: solo se declara inglés en los metadatos; el contexto máximo no está especificado y debe consultarse en la documentación del modelo base Qwen2.5-VL-32B.
- Restricciones de licencia: la licencia no está indicada en el repositorio; es imprescindible verificar la licencia del modelo base (GregTarr/Qwen2.5-VL-32B-DPO y Qwen2.5-VL-32B) antes de cualquier uso comercial.
- Caveats para producción: las cuantizaciones Q2_K y Q3_K_S degradan notablemente la calidad; se recomienda Q4_K_M o superior. El repositorio no incluye cuantizaciones ponderadas/imatrix (el autor indica que pueden no estar disponibles). El tamaño total del repo (226,1 GB) implica descargas grandes si se quieren todas las variantes. La fecha de actualización (2026-12-15) es posterior a la de creación, lo que sugiere mantenimiento, pero no hay garantía de soporte continuado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen2.5-VL-32B-DPO-GGUF
- Modelo base: https://huggingface.co/GregTarr/Qwen2.5-VL-32B-DPO
- Página de descarga del autor: https://hf.tst.eu/model#Qwen2.5-VL-32B-DPO-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
