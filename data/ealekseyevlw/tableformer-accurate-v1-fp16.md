# ealekseyevlw/tableformer-accurate-v1-fp16

## Resumen

TableFormer Accurate V1 FP16 ONNX es una exportación a formato ONNX en precisión FP16 del modelo TableFormer V1 (variante "accurate") para reconocimiento de estructura de tablas, publicada por el usuario ealekseyevlw a partir del modelo base efwfe/tableformer. No es un modelo de lenguaje generativo, sino un modelo de visión y decodificación estructurada especializado en extraer la estructura de tablas a partir de imágenes de documentos.

El repositorio contiene únicamente los grafos ONNX (encoder de imagen, decoder autorregresivo de estructura y decoder de bounding boxes de celdas) junto con el archivo de configuración `tm_config.json`; no incluye código de inferencia ni pipeline de preprocesado. Su relevancia radica en que permite desplegar el modelo en ONNX Runtime con aceleración FP16, con mejoras de rendimiento documentadas por el autor: aproximadamente un 30 % más de throughput en el encoder frente a la versión FP32 y hasta 4× más throughput de decodificación en una RTX 5090 al enlazar los tensores de KV-cache con el dispositivo de inferencia.

El tamaño del repositorio es de 0,1 GB, la licencia es CDLA-Permissive-2.0 y el modelo está etiquetado como cuantizado respecto a su modelo base. No se proporcionan datos sobre parámetros, longitud de contexto ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TableFormer V1 (encoder de imagen + decoder autorregresivo de estructura + decoder de bounding boxes de celdas); grafos ONNX separados |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (exportación ONNX cuantizada desde FP32) |
| Idiomas soportados | no disponible (modelo de visión, no de lenguaje) |
| Licencia | cdla-permissive-2.0 |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder.onnx`, `bbox_decoder.onnx`) + `tm_config.json` |

## Arquitectura y entrenamiento

TableFormer es un modelo de reconocimiento de estructura de tablas que combina un encoder de imagen con un decoder autorregresivo que genera la estructura de la tabla (filas, columnas, celdas y sus relaciones) y un decoder adicional de bounding boxes para las celdas. Esta exportación separa esos componentes en tres grafos ONNX independientes: `encoder.onnx` para la imagen, `decoder.onnx` para la estructura y `bbox_decoder.onnx` para las cajas de las celdas, configurados mediante `tm_config.json`.

No se dispone de información sobre el entrenamiento del modelo base: no se indica el número de tokens, la composición del dataset, ni si hubo fases de ajuste fino con RLHF o DPO. La única información técnica de entrenamiento/optimización aportada por el autor es la cuantización a FP16 del encoder (con aproximadamente un 30 % más de throughput que el encoder FP32) y la recomendación de usar I/O Binding de ONNX Runtime para el KV-cache del decoder, lo que reportó un aumento de aproximadamente 4× en el throughput de decodificación en una RTX 5090.

## Capacidades

- Reconocimiento de estructura de tablas en imágenes de documentos: detección de filas, columnas y celdas.
- Generación autorregresiva de la estructura de la tabla mediante el decoder.
- Predicción de bounding boxes de celdas mediante el decoder dedicado.
- Inferencia en FP16 sobre hardware con soporte CUDA/FP16 vía ONNX Runtime.
- No es un modelo de lenguaje: no genera texto libre, no soporta tool calling, ni razonamiento multi-paso, ni capacidades multilingües en el sentido de un LLM.
- No se documentan capacidades de visión general (clasificación, detección de objetos fuera de tablas) más allá de la tarea específica de estructura de tablas.

## Casos de uso

- Digitalización de facturas y albaranes: el modelo extrae la estructura de las tablas presentes en documentos escaneados, permitiendo reconstruir filas y columnas para su posterior volcado a bases de datos o ERP.
- Procesamiento de estados financieros y balances: al detectar la estructura de tablas complejas con celdas combinadas, facilita la extracción de cifras y su validación contable.
- Extracción de tablas en informes técnicos y papers: permite convertir tablas de PDFs escaneados en estructuras tabulares manipulables para análisis posterior.
- Pipeline de OCR documental: se integra como etapa de estructura de tablas dentro de un pipeline mayor de OCR (detección de layout + OCR de texto + TableFormer para estructura), usando ONNX Runtime para despliegue en producción.
- Procesamiento por lotes en servidores con GPU: gracias a la exportación FP16 y al uso de I/O Binding del KV-cache, es adecuado para procesar grandes volúmenes de documentos con mayor throughput que la versión FP32.
- Despliegue en entornos con ONNX Runtime: al no requerir frameworks de deep learning pesados, encaja en arquitecturas de microservicios o aplicaciones de escritorio que ya usan ONNX Runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor únicamente reporta métricas relativas de rendimiento de la exportación: aproximadamente un 30 % más de throughput en el encoder FP16 frente al FP32, y aproximadamente 4× más throughput de decodificación en una RTX 5090 al enlazar los tensores de KV-cache con el dispositivo de inferencia mediante ONNX Runtime I/O Binding.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,1 GB, por lo que el modelo es pequeño y cabe holgadamente en GPUs consumer.
- GPU recomendadas: el autor recomienda hardware con soporte CUDA y FP16; menciona específicamente una RTX 5090 en sus pruebas de rendimiento.
- Cabe en GPU consumer: sí, dado el tamaño del repositorio (0,1 GB) y la naturaleza del modelo.
- Opciones de despliegue: ONNX Runtime (con CUDA Execution Provider para FP16); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no se proporcionan cifras absolutas; solo las mejoras relativas mencionadas (30 % en encoder, 4× en decoder con I/O Binding en RTX 5090).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base efwfe/tableformer sería la referencia natural, pero no se han aportado datos de parámetros, contexto ni rendimiento de ninguno de los dos que permitan una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ealekseyevlw/tableformer-accurate-v1-fp16 | no disponible | no disponible | cdla-permissive-2.0 | ONNX FP16 | Hugging Face (0 descargas) |
| efwfe/tableformer (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El repositorio no incluye código de inferencia ni pipeline de preprocesado; el usuario debe aportar la implementación compatible de TableFormer y respetar el formato definido en `tm_config.json`.
- No se dispone de información sobre sesgos del modelo, ya que no se documentan datos de entrenamiento ni evaluación.
- Riesgo de alucinación estructural: al ser un decoder autorregresivo, puede generar estructuras de tabla incorrectas en documentos de baja calidad o con layouts atípicos; no se aportan métricas de precisión.
- No se especifican idiomas soportados; al ser un modelo de visión, la dependencia del idioma vendría del OCR previo, no del propio modelo.
- La licencia CDLA-Permissive-2.0 permite uso comercial con condiciones de atribución; conviene revisar los términos exactos antes de integrarlo en producción.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria ni evidencia de uso en producción.
- La fecha de creación indicada (2026-11-23) es posterior a la fecha actual en el momento de redactar esta ficha; conviene verificar la procedencia y autenticidad del repositorio antes de usarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ealekseyevlw/tableformer-accurate-v1-fp16
- Modelo base: https://huggingface.co/efwfe/tableformer
