# mradermacher/cloudmini-3.0-base-GGUF

## Resumen

cloudmini-3.0-base es un modelo de lenguaje de aproximadamente 7.460 millones de parámetros desarrollado originalmente por el usuario waddie bajo el identificador waddie/cloudmini-3.0-base. La versión que nos ocupa es una cuantización estática en formato GGUF producida por mradermacher, un conocido creador de cuantizaciones del ecosistema Hugging Face. El modelo se distribuye como una variante "abliterated" o "uncensored", lo que indica que ha sido modificado para eliminar los mecanismos de rechazo de contenido, y se publica bajo licencia Apache 2.0, aunque la model card enlaza a la licencia de Gemma 4, lo que introduce cierta ambigüedad legal.

El interés de esta ficha reside en que combina varias características poco habituales: es un modelo multimodal (incluye archivos mmproj para procesamiento de visión), está cuantizado en una amplia gama de tipos (desde Q2_K hasta f16), y su licencia Apache 2.0 lo hace atractivo para uso comercial, siempre que se resuelva la discrepancia con la licencia de Gemma. El repositorio ocupa 76,4 GB e incluye tanto los pesos cuantizados como los suplementos multimodales.

La relevancia actual del modelo radica en su orientación a despliegues locales y a la experimentación con modelos sin censura, un nicho muy activo en la comunidad open source. No obstante, la información disponible es limitada: no se publican benchmarks, no se detalla la arquitectura interna ni el proceso de entrenamiento, y la model card se limita a listar los cuantizados disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 en la model card) |
| Formato de pesos | GGUF (safetensors para el modelo base original) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la documentación proporcionada. Por el número de parámetros (7.460 millones) y la presencia de archivos mmproj (suplementos multimodales), se puede inferir que se trata de un transformer multimodal con capacidad de procesamiento de visión, pero no se especifica si emplea atención estándar, atención lineal, arquitectura híbrida o mecanismos de decodificación especulativa.

Respecto al entrenamiento, la model card indica que el modelo ha sido sometido a un proceso de "abliteration" (eliminación de mecanismos de rechazo) y que se han utilizado los datasets mlabonne/harmful_behaviors y mlabonne/harmless_alpaca, habituales en el ecosistema de modelos sin censura. No se detalla el número de tokens de entrenamiento, la composición del dataset original ni si hubo fases de RLHF o DPO. La etiqueta "reproducible" sugiere que el proceso de abliteración está documentado y puede replicarse, pero no se aportan más detalles.

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogos multi-turno.
- Procesamiento multimodal: los archivos mmproj (Q8_0 y f16) permiten el procesamiento de imágenes, lo que habilita tareas de visión por computador combinadas con texto.
- Modelo "abliterated" o "uncensored": no aplica rechazo automático a solicitudes de contenido sensible, lo que puede ser útil para investigación en seguridad y alineación.
- Capacidad de razonamiento y generación de código: no confirmada explícitamente en la documentación, pero esperable en un modelo de 7B de última generación.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Modo "thinking": no disponible en la información proporcionada.

## Casos de uso

- Investigación en seguridad y alineación: el modelo, al estar "abliterated", permite estudiar el comportamiento de modelos sin mecanismos de rechazo, lo que resulta útil para analizar sesgos, riesgos y estrategias de mitigación en entornos controlados.
- Despliegue local en estaciones de trabajo: gracias a las cuantizaciones Q4_K_M (5,4 GB) y Q5_K_M (5,8 GB), el modelo puede ejecutarse en GPUs de consumo como la RTX 3060 de 12 GB o la RTX 4070, facilitando prototipado rápido sin depender de la nube.
- Procesamiento de documentos con imágenes: la inclusión de mmproj permite extraer información de capturas, diagramas o formularios escaneados combinándolos con consultas en lenguaje natural, útil en tareas de digitalización y accesibilidad.
- Generación de contenido creativo sin restricciones: para proyectos de escritura, guiones o narrativa que requieran explorar temáticas sensibles sin filtros automáticos, siempre con supervisión humana y cumplimiento legal.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 12 variantes de cuantización, lo que permite a investigadores medir el impacto de la compresión en la calidad de salida (perplejidad, coherencia) y elegir el equilibrio óptimo para su hardware.
- Chatbot de atención al cliente en inglés: con 7B parámetros y contexto no especificado, puede gestionar conversaciones multi-turno en inglés para soporte técnico básico, aunque la falta de datos sobre tool calling limita su integración con sistemas externos.
- Fine-tuning posterior: al estar bajo licencia Apache 2.0 (sujeta a verificación), el modelo puede servir como base para ajuste fino en dominios específicos, como clasificación de textos o generación de respuestas especializadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - Q2_K (4,5 GB): ~5 GB de VRAM, cabe en GPUs de 6 GB como la GTX 1660 Super.
  - Q4_K_M (5,4 GB): ~6 GB de VRAM, recomendado para RTX 3060 12 GB, RTX 4060 Ti 8 GB.
  - Q5_K_M (5,8 GB): ~6,5 GB de VRAM, adecuado para RTX 4070 12 GB.
  - Q8_0 (8,1 GB): ~9 GB de VRAM, requiere RTX 3080 10 GB o superior.
  - f16 (15,0 GB): ~16 GB de VRAM, necesita RTX 4090 24 GB o A100 40 GB.
- GPU recomendadas: RTX 3060 12 GB (Q4_K_M), RTX 4070 12 GB (Q5_K_M), RTX 4090 24 GB (Q8_0 o f16), A100 40 GB (f16 con margen para contexto largo).
- Cabe en GPU de consumo: sí, desde la GTX 1660 Super (Q2_K) hasta la RTX 4090 (f16).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF. Para los archivos mmproj, se requiere un runtime que soporte multimodalidad GGUF (por ejemplo, llama.cpp con soporte de visión).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| cloudmini-3.0-base (este) | 7,46B | no disponible | Apache 2.0 (con enlace a Gemma 4) | GGUF | Multimodal, abliterated, 12 cuantizaciones |
| Mistral-7B-Instruct | 7,24B | 32k | Apache 2.0 | safetensors, GGUF | Referencia en 7B, sin multimodalidad nativa |
| Llama-3.1-8B-Instruct | 8,03B | 128k | Llama 3.1 Community License | safetensors, GGUF | Contexto largo, licencia restrictiva para >700M usuarios |
| Gemma-2-9B | 9,24B | 8k | Gemma License | safetensors, GGUF | Buen rendimiento en benchmarks, licencia con restricciones |

La comparativa es aproximada, ya que no se dispone de benchmarks del modelo evaluado. Los modelos alternativos se incluyen por similitud de tamaño y categoría, pero la falta de datos de rendimiento impide una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se ha entrenado principalmente en inglés y con datasets de comportamiento dañino, lo que puede amplificar sesgos de género, raza o religión. La abliteración puede eliminar filtros que mitigaban estos sesgos.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar información falsa o inventada, especialmente en dominios especializados. La falta de benchmarks impide cuantificar este riesgo.
- Limitaciones de contexto e idioma: solo soporta inglés según la etiqueta de idioma, y se desconoce la longitud máxima de contexto, lo que limita su uso en tareas que requieran ventanas largas.
- Restricciones de licencia: aunque la licencia declarada es Apache 2.0, la model card enlaza a la licencia de Gemma 4, que impone restricciones adicionales (por ejemplo, uso comercial condicionado). Es imprescindible verificar la licencia del modelo base original antes de un despliegue comercial.
- Caveat para producción: la naturaleza "uncensored" del modelo implica que puede generar contenido ofensivo, ilegal o peligroso sin advertencia. No se recomienda su uso en aplicaciones orientadas al público sin una capa de moderación externa.
- Falta de documentación técnica: no se especifican arquitectura, contexto, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su calidad frente a alternativas consolidadas.
- Compatibilidad multimodal limitada: los archivos mmproj requieren runtimes específicos y no todos los entornos de despliegue los soportan.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/cloudmini-3.0-base-GGUF
- Modelo base original: https://huggingface.co/waddie/cloudmini-3.0-base
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/cloudmini-3.0-base-i1-GGUF
- Página de descarga del autor: https://hf.tst.eu/model#cloudmini-3.0-base-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de perplejidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Reflexiones sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
