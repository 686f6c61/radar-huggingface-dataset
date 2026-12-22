# Huwngg15/HunyuanOCR-v1.5-ONNX

## Resumen

HunyuanOCR v1.5 ONNX es una conversión independiente a formato ONNX del checkpoint preentrenado Tencent HunyuanOCR v1.5, publicada por el usuario Huwngg15. El paquete ofrece dos variantes (FP32 e INT8 con cuantización dinámica) diseñadas para ejecutar OCR sobre CPU mediante onnxruntime, sin depender de GPU. La conversión incluye tres grafos ONNX: Vision con su proyector, Prefill y Decode de un token, con una caché KV de 4.096 posiciones.

El modelo resuelve tareas de reconocimiento óptico de caracteres y parsing de documentos dentro de un pipeline image-text-to-text de carácter conversacional. Su relevancia radica en que permite desplegar OCR de un modelo de la familia Hunyuan en entornos sin acelerador gráfico, con una huella de disco reducida (1,60 GB en INT8 frente a 6,15 GB en FP32). Esta ficha cubre la conversión ONNX; los detalles de arquitectura, entrenamiento y benchmarks del modelo original no se detallan en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (familia HunyuanVL, según tag hunyuan_vl) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | 4.096 posiciones de caché KV |
| Tipos de cuantización | FP32 e INT8 (cuantización dinámica) |
| Idiomas soportados | No disponible |
| Licencia | Tencent Hunyuan Community License (license_name: tencent-hunyuan-community; license: other) |
| Formato de pesos | ONNX (grafos .onnx y ficheros .onnx.data; INT8 con pesos embebidos) |
| Tamaño repo | 7,8 GB |
| Variante FP32 | 6,15 GB (tres grafos ONNX + tres .onnx.data) |
| Variante INT8 | 1,60 GB (tres grafos ONNX con pesos embebidos) |
| Librería | onnxruntime |
| Pipeline | image-text-to-text |
| Modelo base | tencent/HunyuanOCR |

## Arquitectura y entrenamiento

La conversión se basa en el checkpoint preentrenado Tencent HunyuanOCR v1.5 (revisión 01b3ec869d704307645d2d8667f01c5bec6fef6d). El paquete ONNX descompone el modelo en tres grafos: Vision con su proyector, Prefill y Decode de un token. El runner admite una imagen por petición y utiliza una caché KV de 4.096 posiciones. No se dispone de información sobre el número de parámetros, la composición del dataset de entrenamiento, el uso de RLHF o DPO, ni innovaciones técnicas del modelo original, más allá de la etiqueta hunyuan_vl que indica su pertenencia a la familia multimodal Hunyuan.

La cuantización INT8 es dinámica, con pesos embebidos en los propios grafos ONNX, lo que reduce el tamaño de 6,15 GB a 1,60 GB. El autor indica que tanto la exportación FP32 de referencia como la exportación INT8 cuantizada ejecutan OCR en CPU. Los detalles completos de la conversión y la revisión de origen se documentan en el fichero CHANGES.md del repositorio.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes, con una imagen por petición.
- Parsing de documentos (tag document-parsing).
- Interacción image-text-to-text de carácter conversacional.
- Ejecución en CPU mediante onnxruntime, sin requerir GPU.
- Dos variantes de precisión: FP32 (referencia) e INT8 (cuantizada).
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües específicas, visión adicional, audio o modo thinking.

## Casos de uso

- Digitalización de documentos en servidores sin GPU: la variante INT8 (1,60 GB) permite ejecutar OCR sobre CPU en entornos de bajo coste, útil para pipelines de extracción de texto en lotes.
- Procesamiento de facturas y formularios: el tag document-parsing y el pipeline image-text-to-text permiten extraer texto estructurado de documentos escaneados en flujos administrativos.
- OCR en entornos edge o contenedores ligeros: la huella reducida de la variante INT8 facilita el despliegue en máquinas con recursos limitados donde no hay acelerador gráfico.
- Validación de calidad de digitalización: la variante FP32 de referencia sirve para comparar resultados frente a la INT8 y medir la degradación introducida por la cuantización.
- Integración en aplicaciones de escritorio o locales: al usar onnxruntime y ejecutarse en CPU, el modelo puede incrustarse en herramientas de escritorio que procesan imágenes del usuario sin enviarlas a la nube.
- Prototipado de pipelines OCR conversacionales: el carácter conversacional del pipeline permite construir asistentes que respondan preguntas sobre el contenido de una imagen o documento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en CPU mediante onnxruntime (el autor indica explícitamente ejecución en CPU para ambas variantes).
- Variante FP32: 6,15 GB de grafos y pesos; requiere espacio en disco y memoria RAM acorde.
- Variante INT8: 1,60 GB con pesos embebidos; menor huella de disco y memoria.
- No se especifican GPU recomendadas ni si el modelo cabe en GPU de consumo; el paquete está orientado a CPU.
- Despliegue: onnxruntime en Python 3.12 con build de CPU de PyTorch; el runner se invoca con `python -m src.run_inference`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia, el modelo base es tencent/HunyuanOCR, del que esta conversión deriva; no se han facilitado datos de parámetros, contexto ni rendimiento de ese checkpoint para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Licencia Tencent Hunyuan Community License: el territorio licenciado excluye la Unión Europea, el Reino Unido y Corea del Sur; el acceso está restringido por IP y requiere aprobación manual.
- La sección 5(b) restringe el uso del modelo, sus salidas o resultados para mejorar otros modelos de IA, salvo modelos Tencent Hunyuan y derivados del modelo.
- El repositorio no está afiliado, asociado, patrocinado ni respaldado por Tencent.
- El runner admite una sola imagen por petición y una caché KV de 4.096 posiciones, lo que limita el tamaño de las entradas.
- No se dispone de información sobre sesgos, riesgo de alucinación ni idiomas soportados.
- La cuantización INT8 puede introducir degradación de precisión frente a FP32; no se han publicado métricas que la cuantifiquen.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta, lo que indica un uso muy limitado y poca validación comunitaria.
- Es una conversión de terceros; para producción conviene verificar la integridad con el fichero SHA256SUMS incluido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Huwngg15/HunyuanOCR-v1.5-ONNX
- Modelo base: https://huggingface.co/tencent/HunyuanOCR
- Revisión del checkpoint base: https://huggingface.co/tencent/HunyuanOCR/tree/01b3ec869d704307645d2d8667f01c5bec6fef6d
- Perfil del autor: https://huggingface.co/Huwngg15
