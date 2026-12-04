# mradermacher/Uzhi-OCR-Luma-3.1-GGUF

## Resumen

Uzhi-OCR-Luma-3.1 es un modelo de lenguaje y visión (VLM) especializado en OCR y parseo de documentos, desarrollado por Uzhi-AI. Su propósito es convertir imágenes de documentos (PDFs, escaneos, capturas) en Markdown estructurado en una sola pasada, incluyendo la reconstrucción de tablas complejas. El modelo original se distribuye bajo licencia Apache 2.0 y esta ficha documenta la versión cuantizada en GGUF publicada por mradermacher, que facilita su ejecución en hardware de consumo y en entornos con llama.cpp.

Con 752 millones de parámetros totales, es un modelo compacto diseñado específicamente para la tarea de document parsing, no para conversación general. Soporta inglés y chino, y su arquitectura es de tipo vision-language model con procesamiento single-pass, lo que evita pipelines multi-etapa propensos a errores acumulativos. La versión GGUF incluye tanto los pesos del modelo en múltiples cuantizaciones (desde Q2_K hasta f16) como el proyector multimodal (mmproj) en Q8_0 y f16.

La relevancia de esta ficha radica en que permite desplegar un modelo OCR especializado en GPUs de consumo con un footprint inferior a 1 GB en cuantización Q4, manteniendo la capacidad de extraer estructura de tablas y generar Markdown directamente. Es una alternativa práctica a pipelines tradicionales de OCR (Tesseract + post-procesado) y a VLMs generalistas más grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (transformer multimodal con proyector mmproj) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un vision-language model de 752 millones de parámetros que combina un codificador visual con un decoder de lenguaje, unidos mediante un proyector multimodal (mmproj) que se distribuye como fichero separado en la versión GGUF. La model card destaca el procesamiento single-pass: el modelo recibe la imagen del documento y genera directamente Markdown estructurado, incluyendo tablas, sin necesidad de etapas intermedias de detección de layout, segmentación o post-procesado. Esta característica reduce la latencia y los errores acumulativos típicos de pipelines multi-etapa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El tag `omnidocbench` sugiere que el modelo fue evaluado o entrenado con el benchmark OmniDocBench, orientado a document parsing. El tag `ascend` indica compatibilidad o entrenamiento en hardware Ascend (Huawei). La model card del cuantizador no aporta detalles adicionales sobre el entrenamiento.

## Capacidades

- OCR de documentos: extracción de texto de imágenes de documentos, escaneos y capturas.
- Parseo de documentos a Markdown: generación directa de Markdown estructurado con encabezados, listas y párrafos.
- Reconstrucción de tablas: detección y reconstrucción de estructura de tablas complejas en formato Markdown.
- Procesamiento single-pass: una sola pasada de inferencia para documento completo, sin pipelines multi-etapa.
- Soporte multimodal: entrada de imagen más texto (vision-language model).
- Idiomas: inglés y chino.
- Compatibilidad con vLLM y endpoints compatibles (según tags de la model card).
- No se documentan capacidades de tool calling, function calling, agentes o razonamiento multi-paso.
- No se documentan capacidades de audio ni thinking mode.

## Casos de uso

- Digitalización de archivos administrativos: convertir escaneos de facturas, formularios y expedientes en Markdown estructurado para su indexación en sistemas de gestión documental, aprovechando la reconstrucción de tablas para datos tabulares.
- Extracción de tablas financieras: procesar estados de cuenta, informes trimestrales y balances en PDF para obtener tablas Markdown que se puedan cargar directamente en hojas de cálculo o bases de datos.
- Pipeline de RAG sobre documentos: preprocesar PDFs corporativos a Markdown limpio antes de la fragmentación e indexación en un sistema de recuperación aumentada, evitando el ruido de OCR tradicional.
- Migración de documentación técnica: convertir manuales y especificaciones escaneadas a Markdown para su publicación en wikis o repositorios Git, manteniendo la estructura de secciones y tablas.
- Procesamiento de documentos en chino e inglés: digitalizar documentación bilingüe (contratos, patentes, informes) en entornos donde se requiere soporte de ambos idiomas.
- Despliegue en hardware de consumo: ejecutar el modelo en una GPU de gama media o incluso en CPU con llama.cpp gracias a los cuantizados de 0,5-0,9 GB, para procesamiento por lotes de documentos en estaciones de trabajo sin GPU dedicada.
- Automatización de ingesta documental en CI/CD: integrar el modelo en un pipeline que convierta documentos entrantes a Markdown como paso previo a validación automática o generación de informes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en Q2_K, 0,6 GB en Q4_K_M, 0,9 GB en Q8_0 y 1,6 GB en f16, más el proyector multimodal (0,2-0,3 GB).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM efectiva; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas, aunque el modelo es lo bastante pequeño para no requerir GPUs de datacenter.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (según tags), endpoints compatibles con la API de OpenAI. El tag `ascend` sugiere soporte en hardware Ascend.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Uzhi-OCR-Luma-3.1 (GGUF) | 752 M | no disponible | en, zh | apache-2.0 | GGUF |
| Modelos OCR especializados tipo Donut | ~200 M | limitado | multilingüe variable | MIT / otras | safetensors |
| VLMs generalistas pequeños (p. ej. Qwen2-VL-2B) | ~2 B | 32k típico | multilingüe | Apache 2.0 / otras | safetensors, GGUF |

No se dispone de datos de rendimiento comparativo en la información proporcionada para establecer una comparación cuantitativa con alternativas. La comparativa anterior es orientativa por categoría y tamaño, no por resultados medidos.

## Limitaciones y advertencias

- Idiomas limitados: solo inglés y chino; no se garantiza un rendimiento correcto en castellano u otros idiomas.
- Especialización estrecha: es un modelo OCR/document parsing, no un asistente conversacional general; su uso fuera de esa tarea probablemente dará resultados pobres.
- Riesgo de alucinación: como todo modelo generativo, puede inventar contenido en tablas o texto si la imagen es de baja calidad o el layout es atípico.
- Sin datos de benchmarks publicados: no hay evidencia cuantitativa de calidad en la información disponible, por lo que conviene validar con muestras propias antes de producción.
- Cuantizaciones agresivas: Q2_K y Q3_K pueden degradar la precisión del OCR y la reconstrucción de tablas; se recomienda Q4_K_M o superior para producción.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar la model card del modelo base por si hubiera condiciones adicionales no reflejadas en la versión cuantizada.
- Fecha de creación del repo (2026-12-04): verificar que la versión y los cuantizados sigan disponibles y actualizados.
- El proyector multimodal se distribuye como fichero separado; es necesario descargarlo junto con los pesos del modelo para que la inferencia multimodal funcione.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Uzhi-OCR-Luma-3.1-GGUF
- Modelo base: https://huggingface.co/Uzhi-AI/Uzhi-OCR-Luma-3.1
- Página de descargas del cuantizador: https://hf.tst.eu/model#Uzhi-OCR-Luma-3.1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
