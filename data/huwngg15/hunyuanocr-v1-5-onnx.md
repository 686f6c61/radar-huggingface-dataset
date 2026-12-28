# Huwngg15/HunyuanOCR-v1.5-ONNX

## Resumen

HunyuanOCR-v1.5-ONNX es una conversión al formato ONNX del modelo Tencent HunyuanOCR, una variante especializada en reconocimiento óptico de caracteres (OCR) y análisis de documentos de la familia Hunyuan-VL. El modelo original lo desarrolla Tencent, mientras que la conversión a ONNX y las variantes cuantizadas las publica el usuario Huwngg15 en Hugging Face. Resuelve el problema de desplegar un OCR multimodal basado en visión-lenguaje en entornos donde ONNX Runtime es preferible a PyTorch (inferencia en CPU, edge, servicios con requisitos de portabilidad o latencia predecible).

La ficha corresponde a un repositorio gated que ofrece pesos en precisión fp32 e int8 (6,7 GB en total), con pipeline image-text-to-text y arquitectura heredada Hunyuan-VL. Es relevante ahora porque permite ejecutar un modelo OCR conversacional de nivel documental sin depender de stack CUDA y con opciones de cuantización para reducir huella de memoria.

Debe tenerse en cuenta que se trata de una conversión de terceros, no del repositorio oficial de Tencent, y que los detalles exactos de parámetros, contexto y dataset no están documentados en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hunyuan-VL (vision-lenguaje, basada en transformer; detalles finos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, int8 |
| Idiomas soportados | no disponible |
| Licencia | tencent-hunyuan-community (licencia "other", acceso restringido/gated) |
| Formato de pesos | ONNX (onnxruntime) |

## Arquitectura y entrenamiento

El checkpoint deriva de tencent/HunyuanOCR, un modelo de la familia Hunyuan-VL con arquitectura de visión-lenguaje orientada a tareas de OCR y parsing de documentos. La conversión mantiene el grafo en ONNX y ofrece dos precisiones: fp32 e int8, esta última mediante cuantización, lo que reduce el tamaño y los requisitos de memoria a costa de cierta pérdida de precisión.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas del checkpoint ONNX más allá de la propia conversión y la cuantización. Las etiquetas de la model card incluyen "conversational" e "image-text-to-text", lo que sugiere uso conversacional multimodal, aunque no se detallan formatos de prompt ni plantillas de chat.

## Capacidades

- Reconocimiento de texto en imágenes (OCR) orientado a documentos.
- Parsing de documentos: extracción de texto y estructura a partir de capturas y páginas.
- Pipeline image-text-to-text: generación de texto condicionada a imagen.
- Capacidad conversacional declarada en las etiquetas del repositorio.
- Ejecución mediante ONNX Runtime, con variantes fp32 e int8.
- No se documentan capacidades de tool calling, agentes, audio ni vídeo en la información disponible.
- Multilingüismo: no disponible (los idiomas no están listados en la model card).

## Casos de uso

- Digitalización de facturas y recibos: usar el modelo para extraer texto y campos a partir de imágenes en un pipeline de contabilidad, ejecutando en ONNX Runtime sin GPU dedicada.
- Procesamiento de formularios escaneados: clasificar y extraer contenido de formularios administrativos en lotes, aprovechando la variante int8 para reducir memoria.
- Extracción de texto en dispositivos edge: desplegar la versión int8 en entornos con recursos limitados para OCR en tiempo casi real.
- Indexado de archivos digitalizados: generar transcripciones de páginas escaneadas para alimentar motores de búsqueda o RAG documental.
- Automatización de back-office con CPU: incorporar el modelo a servicios internos que no pueden asumir dependencias CUDA, usando ONNX Runtime como backend.
- Asistencia a la accesibilidad: convertir documentos en imagen a texto legible para lectores de pantalla en flujos conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 6,7 GB, por lo que la variante fp32 completa rondaría ese orden de magnitud y la int8 sería sensiblemente menor.
- GPU recomendadas: no especificadas en la información disponible.
- Compatibilidad con GPU de consumo: no confirmada; la cuantización int8 está pensada para reducir requisitos, pero no hay cifras publicadas.
- Despliegue: ONNX Runtime (librería declarada en el repositorio); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Huwngg15/HunyuanOCR-v1.5-ONNX | no disponible | no disponible | tencent-hunyuan-community | Gated, ONNX |
| tencent/HunyuanOCR (base) | no disponible | no disponible | tencent-hunyuan-community | Oficial en Hugging Face |
| Alternativas OCR/VLM | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar parámetros ni rendimiento con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Es una conversión de terceros (usuario Huwngg15), no el repositorio oficial; no hay garantía de paridad funcional con el modelo base.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- Licencia "tencent-hunyuan-community" con cláusulas específicas; revisar las restricciones para uso comercial antes de producción.
- La cuantización int8 puede degradar la precisión en documentos con tipografía compleja o baja resolución.
- No hay datos publicados de benchmarks, sesgos ni evaluación multilingüe.
- Riesgo de alucinación inherente a modelos visión-lenguaje en tareas de OCR: conviene validar campos críticos en producción.
- Idiomas soportados no documentados: no asumir cobertura multilingüe amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Huwngg15/HunyuanOCR-v1.5-ONNX
- Modelo base: https://huggingface.co/tencent/HunyuanOCR
