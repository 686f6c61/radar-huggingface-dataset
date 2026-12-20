# mradermacher/Tess-4.5-26B-A3B-Prime-i1-GGUF

## Resumen

Tess-4.5-26B-A3B-Prime-i1-GGUF es la cuantización en formato GGUF realizada por mradermacher del modelo base Duckets/Tess-4.5-26B-A3B-Prime, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 26.070.385.152 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (denominación A3B). El modelo está orientado a conversación y etiquetado como "anti-overthinking", lo que sugiere un diseño enfocado a reducir la verbosidad y los razonamientos innecesariamente largos en tareas de chat.

Esta variante i1-GGUF emplea cuantizaciones ponderadas con imatrix (importance matrix) generadas a partir del modelo en safetensors, ofreciendo un rango de 23 niveles de cuantización desde IQ1_S (8,7 GB) hasta Q6_K (23,6 GB). El repositorio ocupa 311,6 GB en total y acumula 4.342 descargas. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales. El modelo está etiquetado como modelo de visión, con ficheros mmproj en el repositorio estático asociado.

Su relevancia radica en que permite ejecutar un MoE de 26B parámetros totales en hardware de consumo mediante cuantizaciones de 4 bits (Q4_K_M, 17,6 GB), manteniendo solo ~3B parámetros activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer |
| Parametros totales | 26.070.385.152 (~26B) |
| Parametros activos | ~3B (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado), safetensors (modelo base) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts con 26.070.385.152 parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura A3B. Los tags del repositorio incluyen "moe", "nvfp4", "inkling2", "inkling2-loop" y "anti-overthinking". El tag "nvfp4" sugiere que el modelo base pudo ser entrenado o convertido con precisión FP4 (formato de 4 bits de NVIDIA), aunque no se dispone de detalles sobre el pipeline de entrenamiento. El tag "inkling2-loop" apunta a algún mecanismo de bucle o iteración recurrente en la arquitectura, pero no se han publicado especificaciones técnicas al respecto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras formas de alineación. El modelo está etiquetado como "conversational" y "anti-overthinking", lo que indica un ajuste orientado a conversación con supresión de razonamientos excesivos, pero no se documenta el método empleado. Esta cuantización concreta ha sido generada por mradermacher usando cuantizaciones ponderadas con imatrix, un método que calibra la importancia de cada tensor para preservar la calidad en cuantizaciones agresivas.

## Capacidades

- Generación de texto conversacional en inglés, con orientación a respuestas concisas ("anti-overthinking").
- Capacidades multimodales de visión, según la model card ("This is a vision model"), con ficheros mmproj disponibles en el repositorio estático.
- Razonamiento y respuesta a instrucciones en formato chat.
- Soporte de cuantización GGUF para ejecución en llama.cpp y derivados.
- Capacidades de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés según el campo language.
- Modo de pensamiento explícito: no disponible; el tag "anti-overthinking" sugiere supresión del razonamiento extendido más que su fomento.

## Casos de uso

- Asistente conversacional local en inglés: el modelo puede ejecutarse en un equipo de sobremesa con GPU de 24 GB usando la cuantización Q4_K_M (17,6 GB), ofreciendo respuestas concisas gracias a su orientación anti-overthinking, adecuado para chat interactivo de baja latencia.
- Despliegue en servidores con VRAM limitada: al activar solo ~3B parámetros por token, el modelo permite servir múltiples peticiones concurrentes en una única GPU A100 o H100 con throughput superior a un modelo denso de 26B, usando vLLM o llama.cpp con backend CUDA.
- Análisis de imágenes con descripción textual: al ser un modelo de visión, puede emplearse para tareas de image captioning o respuesta a preguntas sobre imágenes, cargando el fichero mmproj junto con el GGUF en llama.cpp.
- Prototipado rápido en portátiles con GPU consumer: las cuantizaciones IQ3_M (13,0 GB) o IQ4_XS (14,5 GB) permiten ejecutar el modelo en GPUs de 16 GB como la RTX 4080 o RTX 4060 Ti de 16 GB, facilitando pruebas de concepto sin infraestructura de servidor.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 23 niveles de cuantización con imatrix, lo que permite a investigadores medir el impacto de la compresión en calidad (perplejidad) frente a tamaño, usando el fichero imatrix.gguf (0,2 GB) para generar cuantizaciones propias.
- Integración en pipelines de generación aumentada (RAG) en inglés: el modelo puede actuar como generador final en un sistema RAG con documentos en inglés, aprovechando la licencia Apache 2.0 para uso comercial sin restricciones y el formato GGUF para despliegue con Ollama o llama-server.
- Fine-tuning posterior sobre el modelo base: aunque esta variante es GGUF (no apta para entrenamiento), el modelo base Duckets/Tess-4.5-26B-A3B-Prime en safetensors puede usarse como punto de partida para ajuste fino con LoRA en tareas específicas en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: desde ~9 GB (IQ1_S, 8,7 GB) hasta ~24 GB (Q6_K, 23,6 GB). La cuantización recomendada Q4_K_M ocupa 17,6 GB en disco y requiere aproximadamente 18-20 GB de VRAM para caber completamente en GPU.
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) o RTX 3090 (24 GB) permiten carga completa; para cuantizaciones IQ3_M (13,0 GB) o IQ4_XS (14,5 GB), una RTX 4080 (16 GB) o RTX 4060 Ti (16 GB) son suficientes. En entornos de servidor, A100 (40/80 GB) o H100 permiten ejecutar Q6_K con margen para contexto largo y batching.
- Cabe en GPU consumer: sí, en GPUs de 16 GB o superiores con cuantizaciones de 3-4 bits; en GPUs de 12 GB solo caben cuantizaciones IQ2 (10-11 GB) con calidad reducida.
- Opciones de despliegue: llama.cpp, Ollama, llama-server, y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, vLLM o TGI serían opciones, pero esta variante GGUF está pensada para llama.cpp y derivados.
- Latencia y throughput estimados: no disponible en la información proporcionada. Al ser un MoE con ~3B parámetros activos, se espera un throughput notablemente superior a un modelo denso de 26B en el mismo hardware, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tess-4.5-26B-A3B-Prime (esta ficha) | 26B totales / ~3B activos | no disponible | Apache 2.0 | GGUF, safetensors | MoE, vision, anti-overthinking, solo inglés |
| Modelos MoE comparables de ~26B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la información proporcionada |

No se dispone de información suficiente sobre modelos comparables de la misma categoría (MoE de ~26B con ~3B activos) en la documentación proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Idioma: el modelo solo soporta inglés según el campo language; no se garantiza calidad en castellano u otros idiomas.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; como todo modelo generativo, puede producir contenido incorrecto con apariencia plausible.
- Sesgos: no se documentan análisis de sesgos; el dataset de entrenamiento y su composición son desconocidos.
- Cuantizaciones agresivas: las variantes IQ1 e IQ2 (8,7-11,2 GB) degradan notablemente la calidad; la propia model card advierte "for the desperate" en IQ1_S e IQ1_M. Para producción se recomienda Q4_K_M o superior.
- Contexto: la longitud de contexto no está documentada, lo que impide planificar aplicaciones que requieran ventanas largas sin validación previa.
- Visión: los ficheros mmproj necesarios para las capacidades de visión están en el repositorio estático (Tess-4.5-26B-A3B-Prime-GGUF), no en este repositorio i1; hay que descargarlos por separado.
- Licencia: Apache 2.0 permite uso comercial sin restricciones, pero el modelo base y sus datos de entrenamiento podrían tener condiciones adicionales no documentadas.
- Producción: al ser una cuantización de terceros (mradermacher), no existe garantía de soporte ni de que el comportamiento sea idéntico al modelo base en safetensors; se recomienda validar con casos propios antes de desplegar.
- Etiquetas think: la model card no menciona etiquetas think explícitamente, pero el tag "anti-overthinking" sugiere que el modelo puede suprimir razonamiento extendido; conviene verificar el comportamiento en tareas que requieran cadenas de razonamiento largas.

## Enlaces

- Repositorio Hugging Face (esta cuantización): https://huggingface.co/mradermacher/Tess-4.5-26B-A3B-Prime-i1-GGUF
- Modelo base: https://huggingface.co/Duckets/Tess-4.5-26B-A3B-Prime
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/Tess-4.5-26B-A3B-Prime-GGUF
- Página de resumen del modelo en mradermacher: https://hf.tst.eu/model#Tess-4.5-26B-A3B-Prime-i1-GGUF
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
