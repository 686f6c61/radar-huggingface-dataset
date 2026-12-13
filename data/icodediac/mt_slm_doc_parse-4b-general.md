# icodediac/mt_slm_doc_parse-4b-general

## Resumen

`icodediac/mt_slm_doc_parse-4b-general` es un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-4B, fusionado limpiamente a bf16 y publicado en Hugging Face bajo licencia Apache 2.0. Lo desarrolla el usuario `icodediac` en el contexto de la tarea SN129 `doc_parse-4b-general`, orientada al procesamiento y extracción de información de documentos. La model card es extremadamente escueta: se limita a identificar el modelo base (con su hash de commit) y a declarar que se trata de un fine-tune LoRA fusionado a bf16, etiquetado con `microtensor` y `vision`.

El modelo hereda la arquitectura del Qwen3.5-4B, un transformer de aproximadamente 4.660 millones de parámetros según los metadatos del Hub (4.659.865.088 pesos). El repositorio ocupa 9,3 GB en safetensors, lo que es coherente con pesos en bf16. La etiqueta `vision` sugiere capacidades multimodales heredadas del modelo base, aunque la model card no aporta detalles al respecto.

La relevancia de esta ficha es limitada pero concreta: se trata de un modelo recién publicado (diciembre de 2026), sin descargas ni likes, con documentación mínima. Resulta útil para quien necesite un modelo especializado en parsing de documentos de tamaño contenido (4B) y licencia permisiva, pero debe evaluarse con cautela por la ausencia de benchmarks, idiomas declarados y detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-4B; detalles no disponibles) |
| Parametros totales | 4.659.865.088 (~4,66B) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo es un fine-tune LoRA de Qwen/Qwen3.5-4B, fusionado a bf16. La model card indica explícitamente que la fusión fue "limpia" (merged cleanly), lo que implica que no se mantienen adaptadores separados y que los pesos publicados son los del modelo completo tras la fusión. No se especifica el rango del LoRA, el número de pasos, el dataset de entrenamiento, la composición del corpus ni si hubo etapas de RLHF o DPO.

La etiqueta `microtensor` sugiere el uso de alguna herramienta o framework de entrenamiento con ese nombre, y la etiqueta `vision` apunta a que el modelo conserva o explota capacidades multimodales del base. No hay información sobre innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) ni sobre el volumen de tokens de entrenamiento.

## Capacidades

- Procesamiento de documentos (doc_parse): la denominación de la tarea sugiere extracción y estructuración de información a partir de documentos.
- Capacidades de visión: la etiqueta `vision` indica soporte multimodal heredado del modelo base, aunque no se detalla su alcance.
- Generación de texto: capacidades generales de un modelo de 4B de la familia Qwen3.5.
- Razonamiento y código: presumiblemente heredadas del base, sin confirmación documental.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Modo thinking: no disponible.

## Casos de uso

- Extracción de datos de facturas y albaranes: el modelo puede recibir imágenes o texto de documentos comerciales y devolver campos estructurados (importes, fechas, emisores), aprovechando su especialización en parsing documental y su tamaño contenido para despliegue económico.
- Digitalización de formularios escaneados: integrado en un pipeline OCR + modelo, permitiría normalizar campos manuscritos o impresos a JSON, con la ventaja de una licencia Apache 2.0 que facilita su incorporación a productos comerciales.
- Procesamiento de contratos y documentación legal: con contexto suficiente (no confirmado), podría resumir cláusulas y extraer obligaciones, aunque requeriría validación humana por el riesgo de alucinación.
- Enriquecimiento de bases documentales: clasificación y etiquetado automático de documentos entrantes en un gestor documental, usando la capacidad de visión para documentos con formato mixto.
- Asistencia a la revisión de informes técnicos: extracción de tablas y métricas de PDFs convertidos a imagen, con salida estructurada para su volcado a hojas de cálculo.
- Prototipado rápido en entornos con GPU de consumo: al ser un modelo de ~4,66B en bf16, puede ejecutarse en GPUs de 24 GB con cuantización, lo que lo hace adecuado para pruebas de concepto de parsing documental sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los pesos ocupan aproximadamente 9,3 GB, por lo que se necesitan al menos 10-12 GB de VRAM contando caché KV y overhead. En cuantización de 8 bits, alrededor de 5-6 GB; en 4 bits, alrededor de 3-4 GB (estimaciones, no confirmadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100 para despliegues de alta concurrencia; RTX 4090 (24 GB) para bf16 con margen; RTX 3090/4080 para cuantización.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 en bf16 y en GPUs de 8-12 GB con cuantización 4/8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp/Ollama (previa conversión a GGUF), transformers con bitsandbytes. Para la parte de visión, se requeriría un servidor multimodal compatible (no confirmado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| icodediac/mt_slm_doc_parse-4b-general | ~4,66B | No disponible | Apache 2.0 | Hugging Face | Fine-tune LoRA de Qwen3.5-4B para parsing documental; sin benchmarks |
| Qwen/Qwen3.5-4B (base) | ~4B | No disponible en esta ficha | Según el modelo base (no confirmado) | Hugging Face | Modelo generalista del que deriva; capacidades más amplias pero no especializadas |
| Alternativas de parsing documental de ~3-7B | Variable | Variable | Variable | Variable | No disponible en la información proporcionada |

No se dispone de datos de rendimiento comparativo, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Documentación mínima: la model card no detalla dataset, hiperparámetros, idiomas ni evaluación, lo que dificulta reproducir o validar el ajuste.
- Riesgo de alucinación: al ser un modelo de 4B especializado en extracción, puede inventar campos o valores en documentos ambiguos; se recomienda validación y confianza por campo.
- Sesgos: no documentados; hereda los del modelo base Qwen3.5-4B, que tampoco se detallan aquí.
- Idiomas: no se declaran idiomas soportados; no debe asumirse un rendimiento multilingüe sin pruebas.
- Contexto: longitud de contexto no disponible; documentos largos pueden truncarse sin aviso.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B por si impusieran restricciones adicionales.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; sin evidencia de uso en producción.
- Capacidades de visión: la etiqueta `vision` no va acompañada de especificaciones; el pipeline multimodal no está confirmado.

## Enlaces

- Hugging Face: https://huggingface.co/icodediac/mt_slm_doc_parse-4b-general
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Commit del modelo base referenciado: 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
