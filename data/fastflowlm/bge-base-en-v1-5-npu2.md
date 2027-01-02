# FastFlowLM/BGE-Base-EN-v1.5-NPU2

## Resumen

BGE-Base-EN-v1.5-NPU2 es un paquete de embeddings preconvertido a INT8 del modelo BAAI/bge-base-en-v1.5, publicado por FastFlowLM el 1 de enero de 2027. Se trata de un encoder BERT de 12 capas con embeddings de 768 dimensiones, empaquetado específicamente para ejecutarse en la NPU2 de AMD Ryzen AI (arquitectura aie2p) mediante el runtime FastFlowLM (FLM).

El problema que resuelve es la falta de soporte nativo para modelos de embeddings en las NPU de AMD: en lugar de ejecutar el encoder en GPU o CPU, este paquete permite obtener representaciones vectoriales directamente en la NPU, liberando CPU y GPU y reduciendo el consumo energético en portátiles y equipos con Ryzen AI. La cuantización row-wise INT8 con escalas BF16 mantiene una similitud coseno de al menos 0,9998 frente a la referencia FP32 de Hugging Face.

Es relevante ahora porque los pipelines RAG y de búsqueda semántica en local necesitan ejecutar embeddings de forma continua; mover esa carga a la NPU permite mantener el modelo residente en memoria con un tamaño de repositorio de apenas 0,2 GB. Requiere FastFlowLM v1.0.19 o superior y expone una API compatible con el endpoint `/v1/embeddings` de estilo OpenAI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT encoder de 12 capas (encoder transformer, sin decodificador) |
| Parámetros totales | No disponible en la información proporcionada (modelo base BAAI/bge-base-en-v1.5, aproximadamente 109 millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Máximo 512 tokens |
| Tipos de cuantización | INT8 row-wise con escalas BF16 y LayerNorm/sesgos en FP32; kernels fusionados `bert_768_128` y `bert_768_512` |
| Idiomas soportados | Inglés (modelo base -EN-; la información de idiomas del repositorio figura como no disponible) |
| Licencia | MIT |
| Formato de pesos | Paquete preconvertido para NPU AMD aie2p (FastFlowLM); no se indica GGUF ni safetensors en la información disponible |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de 12 capas derivado directamente de BAAI/bge-base-en-v1.5, con dimensión de embedding de 768, pooling sobre el token CLS y normalización L2 de la salida. La longitud máxima de entrada es de 512 tokens. No se ha reentrenado: el paquete consiste en una conversión del modelo base al formato de ejecución de FastFlowLM para NPU2 de AMD, con cuantización INT8 por filas, escalas en BF16 y capas LayerNorm y sesgos en FP32.

La innovación técnica principal está en el despliegue: el encoder completo se ejecuta como un único kernel fusionado de despacho en la arquitectura AIE2P de la NPU de Ryzen AI, con dos variantes según la longitud de secuencia (`bert_768_128` y `bert_768_512`). Según la model card, la fidelidad numérica frente a la referencia FP32 de Hugging Face es de al menos 0,9998 de similitud coseno en entradas cortas, medias y largas. No se detallan en la información disponible datos de entrenamiento adicionales, ni procesos de RLHF o DPO, ni la composición del dataset original.

## Capacidades

- Extracción de características y generación de embeddings de texto en inglés (pipeline `feature-extraction`).
- Embeddings de 768 dimensiones, con pooling CLS y normalización L2, listos para similitud coseno.
- Entrada de hasta 512 tokens por secuencia.
- Ejecución en NPU AMD Ryzen AI (aie2p) mediante FastFlowLM v1.0.19 o posterior.
- Servicio local con endpoint HTTP compatible con `/v1/embeddings` de estilo OpenAI, apto para integrarse en clientes existentes.
- Comandos de despliegue (`flm pull`, `flm serve`) para gestión del modelo.
- No dispone de generación de texto, razonamiento, tool calling, agentes, visión ni audio: es exclusivamente un encoder de embeddings.

## Casos de uso

- Búsqueda semántica local en portátiles Ryzen AI: indexar y consultar documentos en inglés ejecutando el encoder en la NPU, con CPU y GPU libres para el resto de la aplicación, gracias al empaquetado de 0,2 GB y la ventana de 512 tokens.
- RAG en el borde: generar embeddings de fragmentos de documentos (hasta 512 tokens) y consultas de usuario en un pipeline de recuperación aumentada, sin depender de la nube y con bajo consumo energético.
- Clasificación y clustering de textos: obtener vectores L2-normalizados para clasificadores lineales, agrupamiento k-means o detección de duplicados sobre corpus en inglés.
- Deduplicación de contenidos en ingesta de datos: comparar embeddings de títulos o párrafos para eliminar registros redundantes en pipelines ETL ejecutados en el propio equipo.
- Filtrado y enrutado de correos o tickets: representar mensajes cortos en inglés y calcular similitud frente a plantillas o etiquetas predefinidas para dirigirlos al flujo adecuado.
- Re-ranking y recuperación híbrida: complementar BM25 con embeddings BGE para reordenar resultados de búsqueda en aplicaciones de escritorio con NPU AMD.
- Integración vía API compatible con OpenAI: sustituir un servicio remoto de embeddings por `flm serve bge-base:en-v1.5` sin cambiar el código cliente que llama a `/v1/embeddings`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo de calidad recogido en la model card es la fidelidad frente a la referencia FP32 de Hugging Face: similitud coseno ≥ 0,9998 en entradas cortas, medias y largas.

| Métrica | Valor | Referencia |
|---|---|---|
| Similitud coseno vs FP32 HF | ≥ 0,9998 | Entradas cortas, medias y largas |
| Latencia / throughput | No disponible | — |
| MMLU, HumanEval, GSM8K, etc. | No aplicable (modelo de embeddings) | — |

## Requisitos de hardware

- Hardware objetivo: NPU2 de AMD Ryzen AI (arquitectura aie2p). Es un requisito obligatorio; no es un paquete para GPU CUDA ni para CPU genérica.
- Memoria: el repositorio ocupa 0,2 GB; el modelo base tiene 12 capas con dimensión 768, por lo que la huella en INT8 es mínima y cabe holgadamente en la memoria de las NPU de Ryzen AI.
- GPU recomendadas: no aplica; el despliegue se realiza en NPU. No se indican modelos de GPU compatibles en la información disponible.
- Cabe en hardware de consumo: sí, en equipos con AMD Ryzen AI (NPU2); no se especifican modelos de procesador concretos.
- Software: FastFlowLM v1.0.19 o superior (`flm pull bge-base:en-v1.5`, `flm serve bge-base:en-v1.5`).
- Opciones de despliegue: runtime FastFlowLM con servidor HTTP local en el puerto 52625 y endpoint `/v1/embeddings`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| BGE-Base-EN-v1.5-NPU2 (este) | Base bge-base-en-v1.5 (no detallado en la ficha) | 512 tokens | Paquete INT8 para NPU AMD aie2p (FastFlowLM) | MIT | Ejecución en NPU; similitud coseno ≥ 0,9998 vs FP32 |
| BAAI/bge-base-en-v1.5 | Modelo base original | 512 tokens | Pesos HF estándar (no detallado en la información) | MIT | Referencia FP32; se ejecuta en CPU/GPU, no en NPU |
| Otros modelos de embeddings BERT de ~110M | No disponible | No disponible | No disponible | No disponible | No se dispone de datos en la información proporcionada |

## Limitaciones y advertencias

- Modelo exclusivamente en inglés: no se declara soporte multilingüe; el propio nombre indica -EN-. Los textos en castellano u otros idiomas degradarán la calidad de los embeddings.
- Límite estricto de 512 tokens por entrada: los documentos más largos deben trocearse antes de la vectorización.
- Es un encoder de embeddings, no un modelo generativo: no produce texto ni responde preguntas directamente.
- Dependencia de hardware muy específica: requiere NPU AMD Ryzen AI de arquitectura aie2p y FastFlowLM v1.0.19 o superior; no funciona en GPU NVIDIA ni en entornos sin NPU.
- Licencia MIT heredada del modelo base: permite uso comercial, pero conviene verificar las condiciones del runtime FastFlowLM por separado, ya que la ficha no las detalla.
- Riesgo de alucinación: no aplica en sentido generativo, pero los embeddings pueden reflejar sesgos presentes en el corpus de entrenamiento original del modelo base; no se documentan sesgos específicos en la información disponible.
- Paquete con 0 descargas y 0 likes en el momento de la consulta y creado el 1 de enero de 2027: validación comunitaria inexistente y soporte limitado.
- No se documentan métricas de latencia, throughput ni consumo energético en la NPU, por lo que las estimaciones de rendimiento en producción deben medirse in situ.

## Enlaces

- Hugging Face: https://huggingface.co/FastFlowLM/BGE-Base-EN-v1.5-NPU2
- Modelo base: https://huggingface.co/BAAI/bge-base-en-v1.5
- Repositorio FastFlowLM: https://github.com/ROCm/FastFlowLM
