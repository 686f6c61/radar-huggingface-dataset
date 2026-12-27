# Dpriyanka/cura-layoutlmv3-classifier

## Resumen

`Dpriyanka/cura-layoutlmv3-classifier` es un modelo de clasificación documental publicado en Hugging Face por el usuario Dpriyanka. Se basa en la arquitectura LayoutLMv3, un transformer multimodal disenado para documentos que combina texto, imagen y coordenadas de layout. Los metadatos del Hub indican 125.919.875 parámetros totales en pesos safetensors y un repositorio de 1,5 GB, consistente con un backbone LayoutLMv3-base (aproximadamente 126 M de parámetros).

El modelo resuelve tareas de clasificación sobre documentos escaneados o digitalizados, aprovechando las capacidades de LayoutLMv3 para razonar sobre la disposición de la página junto con el contenido textual. Sin embargo, la información disponible es muy escasa: no hay pipeline declarado, ni licencia, ni idiomas, ni descripción de la intención de clasificación (etiquetas o dominio). El modelo presenta cifras de uso muy bajas (5 descargas, 0 likes), lo que sugiere un proyecto personal o experimental en lugar de un modelo consolidado.

Su relevancia actual es limitada salvo que el usuario conozca el contexto de entrenamiento. Para cualquier evaluación de producción sería imprescindible inspeccionar el `config.json` y la model card original, ya que los metadatos públicos no aclaran qué tarea concreta (clasificación de tipos documentales, clasificación de imágenes, etc.) resuelve.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LayoutLMv3 (transformer multimodal para documentos: texto + imagen + layout) |
| Parámetros totales | 125.919.875 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (LayoutLMv3-base suele admitir hasta 512 tokens de texto, dato no confirmado en la información proporcionada) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura LayoutLMv3, un transformer multimodal de Microsoft Research (el backbone original, no este checkpoint). LayoutLMv3 integra embeddings de texto, embeddings de parches de imagen y bounding boxes 2D normalizadas, de modo que el modelo aprende simultáneamente representaciones visuales y textuales condicionadas por la posición espacial de cada elemento en la página. El tamaño de 125,9 M de parámetros coincide con la variante base de LayoutLMv3.

No se dispone de información sobre el proceso de entrenamiento de este checkpoint concreto: no se indica el número de tokens, la composición del dataset documental, el dominio de aplicación (facturas, formularios, contratos, documentos médicos, etc.), ni si se aplicaron técnicas de ajuste fino supervisado, DPO o RLHF. Tampoco se documenta si el checkpoint ha sido preentrenado desde cero, adaptado a partir de un LayoutLMv3-base preexistente o reentrenado sobre un corpus específico. Sin esa información, la única innovación técnica atribuible al modelo es la propia arquitectura LayoutLMv3, que destaca por un preentrenamiento multimodal sin OCR opcional y mecanismos de masking de texto e imagen.

## Capacidades

- Clasificación documental: el sufijo `classifier` indica que está adaptado a tareas de clasificación de documentos, presumiblemente mediante una cabeza de clasificación sobre el token especial CLS.
- Procesamiento multimodal de documentos: al ser LayoutLMv3, puede consumir texto, imagen y bounding boxes 2D.
- Comprensión de layout: la combinación de coordenadas y parches visuales permite razonar sobre tablas, formularios y estructura de página.
- Capacidad multilingüe: no disponible; la información pública no especifica los idiomas de entrenamiento.
- Tool calling / function calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponible (los modelos LayoutLM no están orientados a agentes).
- Capacidades especiales (modo thinking, visión, audio): visión sí, inherente a la arquitectura multimodal; el resto no disponible.

## Casos de uso

- Clasificación de tipos documentales: si el checkpoint está entrenado para categorizar documentos (facturas, contratos, recibos, identidades), puede desplegarse detrás de un preprocesador OCR + OCR-D y usarse para enrutar documentos en un gestor documental.
- Enrutamiento inteligente de correo empresarial con adjuntos: clasificar los PDF escaneados asociados a tickets o incidencias y asignarlos al departamento correspondiente.
- Extracción de metadatos previa a la indexación: usar las predicciones de clasificación para asignar etiquetas y habilitar búsquedas filtradas en un repositorio documental.
- Validación de formularios administrativos: detectar la tipología de un formulario escaneado antes de aplicar plantillas de extracción específicas.
- Automatización de procesos de cuentas por pagar: distinguir facturas de albaranes y otros justificantes para decidir el pipeline de extracción posterior.
- Prototipos de investigación en análisis de documentos: servir como base para experimentos de clasificación en corpus propios con LayoutLMv3, dado su tamaño contenido y su formato safetensors compatible con Hugging Face Transformers.
- Pipeline de triaje en digitalización masiva: por su tamaño (125 M de parámetros) puede ejecutarse en CPU o GPU de gama media para filtrar grandes lotes de documentos escaneados antes de etapas más costosas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5–1 GB en fp16/bf16 y 1–2 GB en fp32 para los 125,9 M de parámetros, más el preprocesador de visión (LayoutLMv3 genera embeddings de parches de imagen, lo que eleva ligeramente el consumo).
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090, T4, L4, A10, A100 y H100; el modelo es lo suficientemente pequeño para cualquiera de ellas.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con al menos 2 GB de VRAM; también en CPU con latencias mayores.
- Opciones de despliegue: Hugging Face Transformers (LayoutLMv3ForSequenceClassification), ONNX Runtime, TorchServe, TGI (si el modelo es compatible con la versión instalada), vLLM no aplica por ser encoder multimodal; llama.cpp no aplica por no haber pesos GGUF. Se podría exportar a ONNX para inferencia en CPU con mayor rendimiento.
- Latencia y throughput estimados: no disponible. En GPU tipo T4 cabría esperar latencias en el rango de decenas de milisegundos por página, pero no hay mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Dpriyanka/cura-layoutlmv3-classifier` | 125,9 M | no disponible | no disponible | no disponible | Hugging Face (5 descargas) |
| `microsoft/layoutlmv3-base` | ~126 M | 512 tokens | publicado en paper LayoutLMv3 | CC BY-NC-SA 4.0 | Hugging Face |
| `microsoft/layoutlmv3-large` | ~368 M | 512 tokens | publicado en paper LayoutLMv3 | CC BY-NC-SA 4.0 | Hugging Face |
| `microsoft/layoutlmv2-base-uncased` | ~133 M | 512 tokens | resultados en paper LayoutLMv2 | MIT | Hugging Face |

Nota: la licencia de `microsoft/layoutlmv3-base` es no comercial (CC BY-NC-SA 4.0), lo que conviene verificar en el checkpoint derivado, ya que la licencia propia no aparece especificada.

## Limitaciones y advertencias

- Ausencia total de información sobre el entrenamiento: no hay dataset, ni número de ejemplos, ni clases; no se puede garantizar que las predicciones sean fiables fuera del dominio original.
- Licencia desconocida: el repositorio no declara licencia. Aunque el backbone LayoutLMv3-base original es CC BY-NC-SA 4.0 (uso no comercial), este checkpoint no aclara si mantiene esa restricción o cambia de términos. Antes de usarlo en producción hay que contactar con el autor o revisar el repositorio.
- Idiomas no declarados: no se puede asumir soporte multilingüe.
- Riesgo de alucinación: los clasificadores no generan texto, pero pueden producir etiquetas incorrectas con alta confianza en documentos fuera de distribución.
- Uso muy limitado comprobado: 5 descargas y 0 likes indican que no ha habido validación comunitaria ni uso real documentado.
- Compatibilidad de versión: es necesario verificar la versión de `transformers` y el preprocesador (`LayoutLMv3Processor`) con la que se entrenó; un fallo de compatibilidad puede degradar las predicciones silenciosamente.
- Repositorio de 1,5 GB para un modelo de 126 M: el tamaño sugiere que puede incluir optimizadores, checkpoints intermedios o artefactos adicionales; conviene inspeccionar la lista de archivos antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/Dpriyanka/cura-layoutlmv3-classifier
- Paper LayoutLMv3 (Microsoft Research): no enlazado en la información proporcionada; buscar "LayoutLMv3: Pre-training for Document AI with Unified Text and Image Masking" en arXiv si se necesita la referencia arquitectónica.
- Repositorio de LayoutLMv3 en GitHub (Microsoft): https://github.com/microsoft/unilm/tree/master/layoutlmv3
