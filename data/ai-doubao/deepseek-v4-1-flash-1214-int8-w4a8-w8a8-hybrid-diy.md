# ai-doubao/DeepSeek-V4.1-Flash-1214-INT8-W4A8-W8A8-Hybrid-DIY

## Resumen

DeepSeek-V4.1-Flash-1214-INT8-W4A8-W8A8-Hybrid-DIY es una cuantificación de precisión mixta publicada por el usuario ai-doubao sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. Se distribuye en formato compressed-tensors con un esquema híbrido que combina W4A8 en los expertos enrutados de tipo MoE y W8A8 en atención, expertos compartidos, proyecciones Engram WKV y MTP. El objetivo es reducir la huella de memoria del modelo para que pueda servirse en 4 GPUs de 96 GB con descarga de las tablas Engram a memoria DDR5 del host.

El modelo hereda las capacidades del base DeepSeek-V4.1-Flash-1214, una versión mejorada de DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017 que, según su model card, alcanza un rendimiento global comparable a modelos open source varias veces mayores, aunque por detrás de los principales modelos propietarios. La cuantificación se calibró con 524.288 tokens repartidos en cuatro dominios (inglés WikiText-103, Wikipedia en chino, código y matemáticas GSM8K) usando SmoothQuant junto con GPTQ con recorte MSE ponderado por Hessiano.

La ficha es relevante ahora porque permite evaluar una alternativa de despliegue de bajo coste para un modelo de gran tamaño, con pesos cuantizados a INT4/INT8 y preservación en BF16/FP32 de componentes sensibles como embeddings, cabezas de salida, indexadores, compresores de atención, visión y aligners.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) según los módulos citados (expertos enrutados, expertos compartidos, MTP, atención con indexador y compresor, Engram) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | W4A8 (pack-quantized, INT4 simétrico, group_size=128, activaciones INT8 dinámicas por token) en expertos enrutados; W8A8 (int-quantized, INT8 simétrico por canal, activaciones INT8 dinámicas por token) en atención, expertos compartidos, Engram WKV y MTP; BF16/FP32 preservado en embed, head, attn.wo_a, indexer, compressor, ffn.gate, hc_*, normas, visión, aligner y cabezas DSpark; tablas Engram en FP8 + E8M0 en host-DDR5 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | compressed-tensors (mixed-precision), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos que incluye expertos enrutados y expertos compartidos, además de módulos específicos denominados Engram (tablas de embedding WKV en capas 1 y 14), MTP (multi-token prediction), atención con indexador y compresor, y cabezas DSpark. La cuantificación respeta esa estructura: los expertos enrutados se cuantizan a W4A8 con group_size=128 y activaciones INT8 dinámicas por token, mientras que atención, expertos compartidos, Engram WKV y MTP usan W8A8 por canal. Los componentes críticos para la precisión (embeddings, cabeza de salida, attn.wo_a con einsum block-diagonal de 8 grupos, indexador, compresor, ffn.gate, hc_*, normas, visión, aligner y cabezas DSpark) se mantienen en BF16/FP32.

Las tablas Engram de las capas 1 y 14 se conservan sin pérdida en FP8 + E8M0 y se descargan a memoria DDR5 del host, con un tamaño aproximado de 202 GB. La calibración se realizó sobre 524.288 tokens (512 × 1024) equilibrados entre WikiText-103 en inglés, Wikipedia en chino, código y matemáticas GSM8K, aplicando SmoothQuant y GPTQ con recorte MSE ponderado por Hessiano. La huella total es de aproximadamente 503 GB, de los cuales unos 300 GB residen en GPU y unos 202 GB en RAM del host. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base DeepSeek-V4.1-Flash-1214.
- Capacidad multimodal: la preservación de módulos vision y aligner en BF16/FP32 indica soporte de visión.
- Predicción multi-token (MTP) como mecanismo de decodificación.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: el conjunto de calibración incluye inglés y chino, pero no se especifica la lista de idiomas soportados.
- Capacidades especiales: módulos Engram con tablas WKV descargadas a host, cabezas DSpark y atención con indexador y compresor.

## Casos de uso

- Despliegue en clústeres de 4 GPUs de 96 GB (H100, H20 o Kunlunxin P800): el esquema W4A8 + W8A8 con descarga de Engram a DDR5 permite servir el modelo en hardware de 96 GB por GPU, algo inviable con los pesos originales en FP4/FP8.
- Inferencia de código y matemáticas: la calibración incluye dominios de código y GSM8K, por lo que el modelo mantiene precisión en tareas de programación y razonamiento matemático con menor huella de memoria.
- Atención multilingüe inglés-chino: el conjunto de calibración cubre WikiText-103 y Wikipedia en chino, lo que respalda su uso en aplicaciones bilingües.
- Evaluación de cuantizaciones en producción: sirve como referencia para comparar el impacto de W4A8 + W8A8 frente al modelo original en perplejidad, divergencia KL y acuerdo de tokens top-1 y top-5.
- Servicio con vLLM: el formato compressed-tensors es compatible con vLLM, lo que facilita integrarlo en pipelines de inferencia existentes.
- Investigación sobre descarga de tablas de embedding a memoria del host: el diseño Engram con tablas FP8 + E8M0 en DDR5 es un caso práctico para estudiar el equilibrio entre VRAM y RAM en modelos MoE grandes.
- Prototipado multimodal: la preservación de visión y aligner en BF16/FP32 permite mantener capacidades de visión sin recuantizar esos módulos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tabla de evaluación de precisión de la cuantización (WikiText-2 PPL, Code PPL, Chinese PPL, Math PPL, Overall PPL, KL Divergence, Top-1 Token Agreement y Top-5 Token Overlap) aparece como pendiente en la model card, con la verificación en curso sobre 4× RTX 5090.

## Requisitos de hardware

- VRAM estimada: aproximadamente 300 GB de pesos residentes en GPU, más unos 202 GB de tablas Engram en RAM del host (DDR5), para un total de unos 503 GB.
- GPU recomendadas: 4× 96 GB, por ejemplo 4× H100, 4× H20 o 4× Kunlunxin P800.
- Consumer GPU: no cabe en una GPU de consumo individual; la model card menciona verificación en curso sobre 4× RTX 5090.
- Opciones de despliegue: vLLM con formato compressed-tensors; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-INT8-W4A8-W8A8-Hybrid-DIY | no disponible | no disponible | Pendiente de evaluación | MIT | Hugging Face (0 descargas, 0 likes) |
| DeepSeek-V4.1-Flash-1214 (original) | no disponible | no disponible | Referencia FP4/FP8 | no disponible | Hugging Face |
| DeepSeek-V4.1-Flash | no disponible | no disponible | Versión anterior | no disponible | Hugging Face |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | Versión anterior | no disponible | Hugging Face |

No se dispone de datos de parámetros, contexto ni benchmarks para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La evaluación de precisión de la cuantización está pendiente; no hay datos publicados de perplejidad, divergencia KL ni acuerdo de tokens.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el 14 de diciembre de 2026, lo que indica que es una publicación reciente y sin validación comunitaria.
- Requiere hardware específico: 4 GPUs de 96 GB más memoria DDR5 del host para las tablas Engram; no es desplegable en configuraciones de consumo.
- La licencia MIT se aplica al repositorio de cuantización, pero no se especifica la licencia del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, por lo que conviene verificar las restricciones de uso comercial del original.
- No se especifican los idiomas soportados ni la longitud de contexto.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- La cuantización W4A8 en expertos enrutados puede degradar la precisión en dominios no cubiertos por el conjunto de calibración (inglés, chino, código y matemáticas).
- El esquema depende de módulos propietarios del base (Engram, MTP, DSpark, indexador, compresor); su compatibilidad con versiones de vLLM distintas de la esperada no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/ai-doubao/DeepSeek-V4.1-Flash-1214-INT8-W4A8-W8A8-Hybrid-DIY
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- DeepSeek-V4.1-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- DeepSeek-V4.1-Flash-1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Logo de DeepSeek-V4.1: https://github.com/deepseek-ai/DeepSeek-V2/blob/main/figures/logo.svg
