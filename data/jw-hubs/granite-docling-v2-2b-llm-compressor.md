# JW-Hubs/granite-docling-v2-2b-LLM-Compressor

## Resumen

Granite Docling V2 2B LLM-Compressor es una versión cuantizada a 4 bits del modelo multimodal ibm-granite/granite-docling-v2-2b, publicada por el usuario JW-Hubs. El modelo original lo desarrolla IBM dentro del proyecto Docling, orientado a la conversión y el análisis de documentos: reconocimiento óptico de caracteres (OCR), análisis de maquetación, reconocimiento de tablas y de fórmulas, y conversión de páginas a un formato estructurado denominado DocLang. Esta variante mantiene intactas las partes sensibles a la precisión (torre de visión, conector, embeddings y cabecera de salida) y cuantiza únicamente los 24 bloques del decodificador de lenguaje.

La relevancia de esta ficha radica en que reduce el peso del modelo a unos 2,67 GiB en tiempo de ejecución con vLLM, lo que permite desplegar un VLM de 2,2 mil millones de parámetros en GPUs de consumo con una pérdida de precisión controlada. Además, conserva las capas de borrador de decodificación especulativa Multi-Token Prediction (MTP) en bfloat16, de modo que la aceleración por decodificación especulativa funciona sin configuración adicional en vLLM.

El modelo cubre doce idiomas (inglés, chino, japonés, coreano, árabe, alemán, español, francés, italiano, neerlandés, polaco y portugués), se distribuye con licencia Apache 2.0 y está pensado para pipelines de digitalización documental, extracción estructurada y procesamiento por lotes de PDF e imágenes de páginas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (encoder de visión + decodificador de lenguaje) con decodificación especulativa MTP |
| Parametros totales | 2.201.851.376 (2,2 B) |
| Parametros activos | No aplica (no es MoE); las capas MTP de borrador suman 208 M de parámetros |
| Longitud de contexto | Hasta 16.384 tokens en el ejemplo de despliegue con vLLM (valor recomendado, no confirmado como máximo absoluto del modelo base) |
| Tipos de cuantizacion | W4A16 (pesos INT4, activaciones BF16), group_size=32, simétrica; exportación en compressed-tensors (wint-a16) |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors); incluye model_extra_tensors.safetensors con 39 tensores MTP en BF16 |

## Arquitectura y entrenamiento

El modelo base es un VLM compuesto por una torre de visión de 27 capas con un conector GraniteDocling y un decodificador de lenguaje de 24 bloques transformer con vocabulario de 133.800 tokens y embeddings atados. La cuantización se realizó con Intel AutoRound mediante el optimizador SignRound (W4A16, group_size=32, simétrica, 1.200 iteraciones, 512 muestras, secuencia de 4.096 tokens) sobre una NVIDIA RTX PRO 6000 Blackwell con CUDA 13.2 y PyTorch 2.14. Solo se cuantizaron las 96 capas lineales del decodificador; la visión, el conector, los embeddings, la cabecera lm_head y las tres capas MTP se mantuvieron en BF16 para preservar la fidelidad espacial, las coordenadas de bounding box de 512 × 512 y la precisión del OCR.

La innovación destacable es la conservación de las capas de borrador MTP en precisión completa, lo que permite activar decodificación especulativa de 3 tokens en vLLM sin pérdida de exactitud. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de páginas y documentos escaneados.
- Análisis de maquetación con salida de bounding boxes en resolución 512 × 512.
- Reconocimiento y reconstrucción de estructuras de tabla.
- Reconocimiento de fórmulas matemáticas.
- Conversión de documentos a DocLang, un formato estructurado deserializable con docling-core y exportable a Markdown.
- Procesamiento multimodal imagen-texto (pipeline image-text-to-text).
- Soporte multilingüe en doce idiomas, incluido el español.
- Decodificación especulativa MTP de 3 tokens en vLLM para acelerar la generación.
- Integración con vLLM mediante kernel compressed-tensors y con Transformers (AutoModelForImageTextToText).
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso en la información disponible.

## Casos de uso

- Digitalización masiva de archivos PDF: el modelo convierte cada página en DocLang estructurado y permite exportar a Markdown, conservando tablas, fórmulas y disposición original. Adecuado por su bajo consumo de VRAM y su capacidad de procesar lotes con vLLM.
- Extracción de tablas financieras: gracias al reconocimiento de estructura de tabla y a las coordenadas de bounding box, se pueden reconstruir tablas de balances e informes anuales para su carga en bases de datos.
- Procesamiento de documentación técnica con fórmulas: el reconocimiento de fórmulas permite digitalizar papers y manuales científicos manteniendo la notación matemática.
- Pipelines de enriquecimiento documental en producción: con decodificación especulativa MTP y un footprint de ~3 GiB, se puede desplegar en una sola GPU de consumo para servir conversiones a través de una API compatible con OpenAI.
- Atención al cliente sobre documentos adjuntos: el modelo puede convertir facturas o contratos enviados como imagen a texto estructurado, facilitando su indexación y consulta posterior.
- Archivística y cumplimiento normativo multilingüe: al cubrir doce idiomas, permite digitalizar fondos documentales heterogéneos (español, francés, alemán, árabe, etc.) con un único modelo.
- Investigación en recuperación aumentada (RAG) sobre PDF: la salida DocLang exportable a Markdown facilita el troceado y la indexación semántica de documentos científicos y legales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,67 GiB para el modelo más los pesos MTP; alrededor de 3,04 GiB en total incluyendo gráficos CUDA en vLLM.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (usada para la cuantización), A100, H100 y RTX 4090 para despliegues de producción.
- Cabe en GPU de consumo: sí, con un footprint de ~3 GiB es viable en tarjetas con 8 GB o más de VRAM.
- Opciones de despliegue: vLLM (runtime compressed-tensors, con `--speculative-config '{"method": "mtp", "num_speculative_tokens": 3}'`) y Transformers con `AutoModelForImageTextToText`.
- Latencia y throughput: no disponibles; la decodificación especulativa MTP de 3 tokens está pensada para reducir la latencia de generación, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JW-Hubs/granite-docling-v2-2b-LLM-Compressor | 2,2 B | hasta 16.384 tokens (config. vLLM) | W4A16 compressed-tensors | Apache 2.0 | Hugging Face |
| ibm-granite/granite-docling-v2-2b (base) | 2,2 B | no disponible | BF16 sin cuantizar | Apache 2.0 | Hugging Face |
| JW-Hubs/granite-docling-v2-2b-AutoRound | 2,2 B | hasta 16.384 tokens (config. vLLM) | W4A16 AutoRound/GPTQ | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento relativo entre estas variantes ni con modelos de otras familias.

## Limitaciones y advertencias

- Al ser una cuantización a 4 bits, puede existir una degradación sutil en OCR, tablas o fórmulas respecto al modelo base en BF16, aunque el diseño preserva visión, conector y cabecera en precisión completa.
- Riesgo de alucinación inherente a los modelos generativos: puede inventar texto o estructuras en documentos de baja calidad o con ruido.
- Es imprescindible pasar `skip_special_tokens: False` en las llamadas a la API; de lo contrario se pierden las etiquetas estructurales de DocLang y los tokens de bounding box.
- La longitud de contexto de 16.384 tokens es la configuración recomendada en el ejemplo de vLLM, no un máximo confirmado del modelo; documentos muy extensos pueden requerir segmentación por páginas.
- El soporte de doce idiomas no garantiza el mismo rendimiento en todos ellos; no se publican métricas por idioma.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de IBM y de las dependencias (docling-core, AutoRound).
- El repositorio tiene muy pocas descargas y likes, lo que sugiere una validación comunitaria limitada; conviene evaluar en el dominio propio antes de producción.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse para flujos agénticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JW-Hubs/granite-docling-v2-2b-LLM-Compressor
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Variante AutoRound: https://huggingface.co/JW-Hubs/granite-docling-v2-2b-AutoRound
- Informe técnico: https://arxiv.org/abs/2611.37727
- Explorador de benchmarks: https://docling.ai/benchmarks
- Repositorio Docling: https://github.com/docling-project/docling
- Intel AutoRound: https://github.com/intel/auto-round
