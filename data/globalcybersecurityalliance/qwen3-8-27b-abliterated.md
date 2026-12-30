# GlobalCybersecurityAlliance/Qwen3.8-27B-Abliterated

## Resumen

Qwen3.8-27B-Abliterated es una version modificada (abliterated) del modelo Qwen3.8-27B, publicado por el colectivo GlobalCybersecurityAlliance (GCSA-AiLab). Se trata de un derivado de la familia Qwen con arquitectura densa de 27.000 millones de parametros y 64 capas, capaz de procesar texto, imagenes y video para generar texto, codigo o peticiones de llamada a herramientas. El proceso de "abliteration" reduce o elimina los mecanismos de rechazo del modelo original, lo que es relevante para investigadores que necesitan estudiar el comportamiento de los modelos sin filtros de seguridad o evaluar riesgos de alineacion.

El repositorio actua como archivo publico con varias cuantizaciones del mismo modelo: BF16, INT8, INT4, FP8 y FP4, distribuidas en subdirectorios y repositorios independientes. El tamano total del repositorio es de 139,1 GB, por lo que la model card recomienda descargar solo la variante necesaria. El contexto nativo es de 262.144 tokens, ampliable hasta 1.000.000 con YaRN, e incorpora soporte opcional de multi-token prediction (MTP) para decodificacion especulativa. La licencia declarada es Apache 2.0, heredada del modelo base.

Debido a la reduccion de los filtros de seguridad, el propio autor advierte de que el modelo puede generar contenido sensible, controvertido o inapropiado, y recomienda su uso en entornos de investigacion y controlados, no en produccion ni en aplicaciones de cara al publico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido con 64 capas; por cada grupo, 3 capas Gated DeltaNet y 1 capa de atencion con compuerta; soporte opcional de multi-token prediction (MTP) |
| Parametros totales | 27.000 millones (27B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | BF16, INT8, INT4, FP8, FP4 (formato compressed-tensors) |
| Idiomas soportados | Multilingue (lista concreta no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura densa del Qwen3.8-27B, que evoluciona la de Qwen3.5. Consta de 64 capas organizadas en grupos que combinan tres capas Gated DeltaNet con una capa de atencion con compuerta, un diseno hibrido que mezcla mecanismos de atencion lineal eficiente con atencion clasica. Incluye soporte de multi-token prediction (MTP), util para decodificacion especulativa y aceleracion de inferencia. El modelo es nativamente multimodal: acepta texto, imagenes y video como entrada y produce texto, codigo o peticiones de llamada a herramientas.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original o en este derivado. La modificacion principal respecto al base es el proceso de abliteration, que altera experimentos relacionados con el comportamiento de rechazo y puede modificar las salvaguardas del modelo. La model card no documenta la metodologia concreta de abliteracion ni los datos de calibracion utilizados. El repositorio incluye variantes cuantizadas con compressed-tensors, compatibles con vLLM y transformers.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo de razonamiento ajustable por peticion (nivel de profundidad de razonamiento configurable).
- Comprension de imagenes y video: lectura de diagramas tecnicos, documentos y respuesta a preguntas sobre contenido de video.
- Generacion de codigo y soporte de peticiones de llamada a herramientas (tool calling / function calling).
- Planificacion de tareas en multiples pasos y revision de pasos siguientes a partir de resultados de herramientas.
- Capacidades multilingues (idiomas concretos no detallados).
- Decodificacion especulativa mediante MTP (multi-token prediction) opcional.
- Modo de razonamiento con etiquetas think (heredado de la familia Qwen) y control de esfuerzo de razonamiento.
- Entrada multimodal texto/imagen/video, salida de texto, codigo o peticiones de herramientas.

## Casos de uso

- Investigacion sobre alineacion y seguridad: evaluar el comportamiento de un modelo sin filtros de rechazo para estudiar sesgos, jailbreaks y mecanismos de seguridad en entornos controlados.
- Analisis de documentos tecnicos y diagramas: el modelo puede leer esquemas, planos y documentacion tecnica gracias a su capacidad multimodal de vision-lenguaje.
- Comprension de video para analisis de contenido: transcripcion de eventos, resumenes de videos y respuesta a preguntas sobre secuencias visuales.
- Generacion de codigo asistida: soporta tool calling y puede integrarse en entornos de desarrollo para generacion y revision de codigo.
- Agentes multi-paso con herramientas: la planificacion iterativa y la revision de pasos a partir de resultados de herramientas permite construir agentes que ejecutan tareas encadenadas.
- Procesamiento de contextos extensos: su ventana de 262.144 tokens (o 1.000.000 con YaRN) permite analizar repositorios de codigo completos, libros o conversaciones muy largas.
- Pruebas de robustez y red-teaming: util para equipos de seguridad que necesitan modelos que puedan producir contenido ofensivo o controvertido de forma controlada para pruebas defensivas.
- Evaluacion de cuantizaciones: las variantes BF16/INT8/INT4/FP8/FP4 permiten estudiar el impacto de la cuantizacion en calidad y rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (modelo denso de 27B, estimaciones orientativas): BF16 ~54-60 GB; INT8/FP8 ~27-30 GB; INT4/FP4 ~14-16 GB (sin contar el coste de la ventana de contexto, que crece con la longitud de la secuencia).
- GPU recomendadas: A100 80 GB o H100 80 GB para BF16 y contextos largos; A100/H100 40-80 GB o L40S 48 GB para INT8/FP8; GPUs de 24 GB para INT4/FP4 en contextos moderados.
- Compatibilidad con GPU de consumo: las variantes INT4 y FP4 pueden caber en RTX 4090 (24 GB) o RTX 3090 (24 GB) con contexto limitado; BF16 no cabe en GPU de consumo de 24 GB.
- Opciones de despliegue: transformers, vLLM (el repositorio incluye la etiqueta vllm y formato compressed-tensors), endpoints compatibles; no se mencionan explícitamente llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Capacidad multimodal | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Abliterated | 27B denso | 262K nativos, 1M con YaRN | Apache 2.0 | Si (texto, imagen, video) | Derivado con filtros de seguridad reducidos |
| Qwen3.8-27B (original) | 27B denso | 262K nativos, 1M con YaRN | Apache 2.0 | Si (texto, imagen, video) | Modelo oficial con salvaguardas completas |
| Qwen3.5-27B | 27B denso | No disponible | Apache 2.0 (segun upstream) | No consta | Generacion anterior de Qwen |
| Otros modelos abliterados de ~27B | ~27B | No disponible | Variable | Variable | Rendimiento y calidad no comparables sin benchmark |

No se dispone de datos de benchmarks que permitan una comparativa de rendimiento numerica con modelos de la misma categoria.

## Limitaciones y advertencias

- Reduccion de filtros de seguridad: el proceso de abliteration altera el comportamiento de rechazo, por lo que el modelo puede generar contenido sensible, controvertido o inapropiado.
- Riesgo de alucinacion: no existe informacion de evaluacion de fidelidad; como en todo LLM, puede inventar contenido, especialmente en tareas de razonamiento complejo o contextos largos.
- Sesgos conocidos: no disponibles. La abliteration puede amplificar sesgos presentes en el modelo original.
- Idiomas: la etiqueta indica multilingue pero no se detalla la lista de idiomas ni su calidad por idioma.
- Licencia: Apache 2.0 permite uso comercial, pero el autor recomienda no usarlo en produccion ni en aplicaciones de cara al publico y reservarlo para investigacion y entornos controlados.
- Limites de contexto: los 262.144 tokens nativos pueden requerir memoria adicional; la extension a 1.000.000 con YaRN degrada la calidad y los requisitos de hardware.
- El repositorio tiene 139,1 GB: conviene descargar solo la variante cuantizada necesaria para evitar consumos de almacenamiento y memoria innecesarios.
- La model card declara que el modelo no ha recibido optimizacion de seguridad estandar; se recomienda monitorizacion y revision humana de las salidas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GlobalCybersecurityAlliance/Qwen3.8-27B-Abliterated
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-27B
- Configuracion del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Variante INT4: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-INT4
- Variante INT8: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-INT8
- Variante FP4: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-FP4
- Variante FP8: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-FP8
- Variante BF16: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-BF16
- Guia de uso en ingles: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive/blob/main/docs/en.md
- Guia de uso en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive/blob/main/docs/zh-CN.md
- Detalles tecnicos (ingles): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive/blob/main/docs/technical-en.md
- Detalles tecnicos (chino simplificado): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive/blob/main/docs/technical-zh-CN.md
