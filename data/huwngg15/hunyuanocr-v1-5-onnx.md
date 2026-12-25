# Huwngg15/HunyuanOCR-v1.5-ONNX

## Resumen

HunyuanOCR-v1.5-ONNX es una conversión a formato ONNX del modelo Tencent HunyuanOCR, una arquitectura multimodal de tipo image-text-to-text especializada en reconocimiento óptico de caracteres y análisis de documentos. La conversión la publica el usuario Huwngg15, no Tencent, y redistribuye el modelo base `tencent/HunyuanOCR` en dos precisiones: FP32 sin cuantizar e INT8 cuantizado.

El repositorio usa la librería `onnxruntime` y está orientado a despliegues en entornos donde no hay soporte nativo de PyTorch o donde se necesita inferencia con ONNX Runtime. Está marcado como conversacional y de parsing de documentos en los tags, lo que indica intención de uso como sistema OCR integrable en pipelines de extracción de texto e información.

La relevancia es limitada pero práctica: ofrece una alternativa de despliegue para el HunyuanOCR original con cuantización INT8 para reducir el requisito de memoria. La descarga está restringida y requiere aceptar la licencia `tencent-hunyuan-community` en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | hunyuan_vl (modelo multimodal image-text-to-text) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 e INT8 |
| Idiomas soportados | no disponible |
| Licencia | tencent-hunyuan-community (other) |
| Formato de pesos | ONNX (repo de 6.7 GB) |

## Arquitectura y entrenamiento

La información disponible únicamente indica que la arquitectura es `hunyuan_vl`, una familia multimodal de Tencent que procesa imagen y texto. No se detallan el número de capas, la composición del entrenamiento, si hubo RLHF o DPO, ni los datasets empleados.

Se trata de una conversión comunitaria (autor Huwngg15) del modelo base `tencent/HunyuanOCR`: el proceso de conversión exporta los pesos a ONNX y genera dos variantes de precisión (FP32 e INT8). No se ha publicado información sobre entrenamiento propio, fine-tuning ni ajustes adicionales por parte del autor del repo.

## Capacidades

- Reconocimiento óptico de caracteres sobre imágenes y documentos.
- Parsing de documentos (extracción de estructura y texto) según los tags del repo.
- Conversación multimodal de tipo image-text-to-text.
- Inferencia mediante ONNX Runtime con soporte de cuantización INT8.
- Procesamiento de entradas de imagen combinadas con texto.

No hay información en la ficha sobre tool calling, agentes, capacidades multilingües específicas, modo de razonamiento ni soporte de audio.

## Casos de uso

- Digitalización de documentos escaneados: usar inferencia ONNX con la variante INT8 para extraer texto de facturas, formularios y contratos en entornos con recursos limitados.
- Procesamiento de documentos en servidores sin PyTorch: ONNX Runtime es más ligero de desplegar, lo que facilita la integración en contenedores ligeros o entornos embebidos.
- Pipeline OCR de alto volumen: la cuantización INT8 reduce la huella de memoria y puede mejorar el rendimiento frente a la variante FP32 en hardware que soporta kernels INT8.
- Extracción de texto en aplicaciones de banca o seguros: el modelo convierte facturas y documentos a texto estructurado como paso previo a validación automática.
- Procesos de archivo histórico: OCR en lote sobre fondos documentales digitalizados para generar índices de búsqueda textual.
- Sistemas de atención en punto de venta: lectura de recibos o formularios en dispositivos con GPU de gama media donde ONNX Runtime ofrece mejor compatibilidad.
- Evaluación y comparación de OCR: base para comparar calidad de extracción INT8 frente a FP32 en tareas de documentos reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible exactamente; el repo pesa 6.7 GB, lo que sugiere que la variante FP32 requiere del orden de varios GB de VRAM y la INT8 aproximadamente la mitad, aunque no se confirma con cifras oficiales.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la ficha; la variante INT8 podría ser viable en GPUs de consumo con VRAM suficiente, pero no hay datos de latencia ni throughput.
- Opciones de despliegue: ONNX Runtime es el runtime nativo; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|
| HunyuanOCR-v1.5-ONNX (este) | ONNX | FP32 / INT8 | tencent-hunyuan-community | gated en HF, 25 descargas |
| tencent/HunyuanOCR (base) | no disponible en la ficha | no disponible | tencent-hunyuan-community | modelo original de Tencent |

No hay datos de benchmarks ni de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar la licencia en Hugging Face antes de descargar.
- Repositorio comunitario: no es una publicación oficial de Tencent, por lo que la calidad de la conversión ONNX no está validada por el autor original.
- Licencia `tencent-hunyuan-community`: impone condiciones de uso comercial que deben revisarse antes de producción.
- Sin benchmarks publicados: no se puede verificar la pérdida de calidad de la variante INT8 frente a FP32.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingüe de esta conversión.
- Contexto máximo no disponible: limita la planificación de documentos extensos.
- Riesgo de alucinación inherente a modelos generativos multimodales: el texto extraído debe validarse en aplicaciones críticas.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Huwngg15/HunyuanOCR-v1.5-ONNX
- Modelo base: https://huggingface.co/tencent/HunyuanOCR
