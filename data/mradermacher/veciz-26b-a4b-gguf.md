# mradermacher/Veciz-26B-A4B-GGUF

## Resumen

Veciz-26B-A4B es un modelo de lenguaje especializado en reescritura y edición de texto en turco, desarrollado por afsozer y distribuido en formato GGUF por mradermacher. Se construye sobre una arquitectura Mixture of Experts (MoE) de tipo gemma4, con 25.233.142.046 parámetros totales y aproximadamente 4.000 millones de parámetros activos por token (de ahí el sufijo A4B). El modelo se ha afinado mediante LoRA y posteriormente optimizado con DPO (Direct Preference Optimization) para tareas de reescritura y edición de texto.

La relevancia de este modelo radica en su especialización vertical: frente a modelos generalistas, Veciz-26B-A4B está diseñado específicamente para tareas de reescritura, corrección y edición de texto en turco, un idioma con relativamente pocos modelos especializados de calidad. La arquitectura MoE permite un equilibrio interesante entre capacidad (26B parámetros totales) y eficiencia computacional (solo ~4B activos por token), lo que reduce el coste de inferencia respecto a un modelo denso del mismo tamaño.

Esta ficha documenta la versión cuantizada en GGUF publicada por mradermacher, que ofrece 11 variantes de cuantización desde Q2_K (10,7 GB) hasta Q8_0 (27,0 GB), facilitando el despliegue en hardware de consumo. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en gemma4 |
| Parametros totales | 25.233.142.046 (25,2B) |
| Parametros activos | ~4B (sufijo A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts (MoE) etiquetada como gemma4, con 25,2B parámetros totales y aproximadamente 4B activos por token. Esta configuración permite que, aunque el modelo completo requiera almacenar todos los pesos, el coste computacional por token de inferencia sea comparable al de un modelo denso de ~4B, lo que mejora el throughput y reduce la latencia frente a un denso de 26B. El modelo base es afsozer/Veciz-26B-A4B.

El proceso de entrenamiento combina un ajuste fino mediante LoRA (Low-Rank Adaptation) seguido de una fase de DPO (Direct Preference Optimization), orientada a alinear las salidas del modelo con preferencias humanas en tareas de reescritura y edición de texto. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni detalles adicionales del pipeline de RLHF/DPO en la información proporcionada. La especialización declarada es la reescritura y edición de texto en turco.

## Capacidades

- Generación y reescritura de texto en turco, con especial énfasis en tareas de edición y mejora de redacción.
- Edición de texto: corrección, reformulación y ajuste de estilo.
- Modelo conversacional (etiqueta `conversational` en Hugging Face).
- Capacidad multilingüe limitada: el único idioma declarado es el turco (tr).
- No se documentan capacidades de tool calling, function calling ni razonamiento multi-paso en la información disponible.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Reescritura de artículos periodísticos en turco: el modelo puede reformular borradores manteniendo el significado pero mejorando la claridad y el estilo, aprovechando su entrenamiento específico con DPO para preferencias de redacción.
- Corrección y edición de documentos corporativos: adecuado para pulir informes, correos y comunicaciones internas en turco, reduciendo el trabajo editorial manual.
- Adaptación de tono y registro: útil para transformar textos formales en informales o viceversa según el público objetivo, una tarea típica de reescritura controlada.
- Preprocesamiento de datos textuales en turco: normalización y reescritura de corpus para pipelines de NLP, mejorando la consistencia lingüística antes de tareas posteriores.
- Asistencia editorial en medios digitales: integración en flujos de publicación para sugerir versiones mejoradas de titulares y párrafos, con revisión humana posterior.
- Localización de contenido hacia turco: aunque no es un modelo de traducción, su especialización en reescritura en turco permite pulir traducciones automáticas existentes para que suenen naturales.
- Despliegue en entornos con recursos limitados: gracias a las cuantizaciones GGUF y a los ~4B parámetros activos, puede ejecutarse en GPUs de consumo para tareas de edición de texto en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~10,7 GB; Q3_K_S ~12,3 GB; Q3_K_M ~13,4 GB; Q3_K_L ~13,9 GB; IQ4_XS ~14,2 GB; Q4_K_S ~15,6 GB; Q4_K_M ~16,9 GB; Q5_K_S ~18,1 GB; Q5_K_M ~19,2 GB; Q6_K ~22,7 GB; Q8_0 ~27,0 GB.
- GPU recomendadas: para Q4_K_M (~16,9 GB) se requiere una GPU con al menos 20-24 GB de VRAM, como RTX 3090, RTX 4090, A5000 o A6000. Para Q8_0 (~27,0 GB) se recomienda A100 40GB, H100 o configuraciones multi-GPU.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con cuantizaciones hasta Q5_K_M (~19,2 GB) o Q6_K (~22,7 GB) con margen ajustado. Las cuantizaciones Q2_K a IQ4_XS caben en GPUs de 16 GB como RTX 4060 Ti 16GB o RTX 4080.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El modelo base es compatible con transformers y endpoints_compatible.
- Latencia y throughput estimados: no disponibles. La arquitectura MoE con ~4B activos debería ofrecer un throughput notablemente superior a un denso de 26B, pero no se proporcionan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|---|
| Veciz-26B-A4B | 25,2B | ~4B | no disponible | tr | Apache 2.0 | GGUF, safetensors |
| Modelos densos de ~7B especializados en turco | ~7B | 7B | variable | tr | variable | variable |
| Modelos MoE generalistas de ~20-30B | ~20-30B | variable | variable | multilingüe | variable | variable |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas concretas. La comparativa se limita a características estructurales: Veciz-26B-A4B destaca por su especialización en turco y su arquitectura MoE eficiente, pero carece de documentación pública de rendimiento que permita situarlo frente a competidores.

## Limitaciones y advertencias

- Especialización monolingüe: solo se declara soporte para turco, por lo que su uso en otros idiomas probablemente degrade la calidad.
- Riesgo de alucinación: como todo modelo generativo, puede introducir contenido no presente en el texto original durante la reescritura; se recomienda revisión humana en contextos críticos.
- Sesgos: no se documentan sesgos específicos, pero al entrenarse con datos en turco puede reflejar sesgos culturales y lingüísticos de ese corpus.
- Longitud de contexto no documentada: se desconoce la ventana máxima, lo que dificulta planificar su uso en documentos largos.
- Ausencia de benchmarks: no hay datos públicos de rendimiento que permitan validar su calidad frente a alternativas.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución; no obstante, conviene verificar las condiciones del modelo base afsozer/Veciz-26B-A4B.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K) pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para producción.
- No se documentan capacidades de tool calling ni de agentes, por lo que no es adecuado para pipelines que requieran function calling.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Veciz-26B-A4B-GGUF
- Modelo base: https://huggingface.co/afsozer/Veciz-26B-A4B
- Página de descargas del cuantizador: https://hf.tst.eu/model#Veciz-26B-A4B-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
