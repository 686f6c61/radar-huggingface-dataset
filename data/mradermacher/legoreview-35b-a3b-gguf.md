# mradermacher/LegoReview-35B-A3B-GGUF

## Resumen

LegoReview-35B-A3B-GGUF es una coleccion de cuantizaciones GGUF estaticas generadas por mradermacher a partir del modelo original Lego-X/LegoReview-35B-A3B. No se trata de un modelo entrenado por el autor del repositorio, sino de una conversion a formato GGUF pensada para su uso con llama.cpp y herramientas compatibles (Ollama, LM Studio, etc.). El nombre sugiere una arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, aunque esta informacion no se confirma en los metadatos disponibles.

El repositorio incluye un conjunto amplio de cuantizaciones que van desde Q2_K hasta F16, pasando por Q3_K_S/M/L, Q4_K_S/M, Q5_K_S/M, Q6_K, Q8_0 e IQ4_XS. Esta variedad permite ajustar el equilibrio entre calidad y consumo de memoria segun el hardware disponible.

La relevancia de esta ficha radica en facilitar la evaluacion rapida del modelo para despliegues locales: conocer las cuantizaciones disponibles, el tamano del repositorio (1,5 GB) y las limitaciones de informacion (sin model card detallada, sin benchmarks, sin licencia declarada) es esencial antes de integrarlo en un pipeline. El dato de parametros totales en safetensors (446.571.248) no coincide con el nombre del modelo y debe interpretarse con cautela, probablemente corresponda a un subconjunto o a los tensores convertidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (segun nombre del modelo, no confirmado en metadatos) |
| Parametros totales | 35B segun nombre; 446.571.248 segun safetensors (dato inconsistente) |
| Parametros activos | ~3B segun nombre (A3B), no confirmado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, los datos de entrenamiento, el numero de tokens procesados ni si se aplicaron tecnicas de RLHF, DPO o similar. El nombre "35B-A3B" es el unico indicio de una arquitectura Mixture of Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos, patron habitual en modelos tipo Qwen3-MoE o similares. El repositorio es una conversion estatica a GGUF (convert_type: hf, quantize_version: 2), sin innovaciones tecnicas adicionales documentadas por el autor de la conversion.

## Capacidades

- Generacion de texto: capacidad base esperada en cualquier modelo de lenguaje, aunque no verificada.
- Razonamiento y codigo: no confirmado por falta de model card.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking o vision: no disponible.
- Uso con llama.cpp y derivados: confirmado por el formato GGUF.

## Casos de uso

- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar un modelo de ~35B en GPUs consumer con 24 GB de VRAM, aprovechando la arquitectura MoE para reducir el coste por token.
- Prototipado rapido con Ollama o LM Studio: al estar en GGUF, se puede cargar directamente sin conversion adicional, ideal para pruebas de concepto.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes que permiten medir la degradacion de calidad frente al ahorro de memoria en un mismo modelo.
- Inferencia en CPU o sistemas mixtos: las versiones Q3_K_S y Q2_K reducen el peso lo suficiente para entornos con poca VRAM o solo RAM.
- Fine-tuning posterior sobre base cuantizada: no recomendado directamente, pero util como referencia para decidir si el modelo original merece un ajuste.
- Pipelines de generacion de texto por lotes en servidores sin GPU dedicada: usando llama.cpp con cuantizaciones Q4 o Q5 en CPU multinucleo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantizacion. F16 ~70 GB; Q8_0 ~37 GB; Q6_K ~28 GB; Q5_K_M ~24 GB; Q4_K_M ~20 GB; Q3_K_M ~16 GB; Q2_K ~12 GB. Estas cifras son estimaciones basadas en el tamano nominal de 35B y deben validarse con el repo real.
- GPU recomendadas: A100 80 GB o H100 para F16/Q8; RTX 4090 (24 GB) para Q5_K_M o Q4_K_M; RTX 3090/4080 para Q4_K_S; GPUs de 16 GB para Q3_K_M.
- Cabe en consumer GPU: si, en RTX 4090, 3090, 4080 y similares con cuantizaciones Q4 o Q5.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, llama-cpp-python. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| LegoReview-35B-A3B-GGUF | 35B (A3B, segun nombre) | no disponible | no disponible | GGUF | Hugging Face |
| Qwen3-30B-A3B (referencia MoE similar) | 30B (A3B) | 32K+ | Apache 2.0 | safetensors, GGUF | Hugging Face |
| Mixtral-8x7B | 47B (A12B) | 32K | Apache 2.0 | safetensors, GGUF | Hugging Face |
| DeepSeek-V2-Lite | 16B (A2.4B) | 32K | MIT | safetensors | Hugging Face |

La comparativa es orientativa: no hay datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia total de model card detallada: no se conocen datos de entrenamiento, sesgos ni idiomas soportados.
- Licencia no declarada: no se puede garantizar uso comercial; es imprescindible contactar con el autor original Lego-X antes de produccion.
- Inconsistencia en el numero de parametros: el safetensors reporta 446M frente a los 35B del nombre, lo que sugiere que el dato de safetensors puede referirse a un subconjunto o ser erroneo.
- Riesgo de alucinacion: inherente a cualquier LLM, agravado por la falta de informacion sobre el entrenamiento.
- Sin benchmarks publicados: no hay evidencia objetiva de calidad frente a alternativas.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad.
- Cuantizaciones muy agresivas (Q2_K, Q3_K_S) pueden degradar notablemente la calidad, especialmente en tareas de razonamiento y codigo.
- No se garantiza compatibilidad con tool calling ni con plantillas de chat especificas, al no documentarse.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/LegoReview-35B-A3B-GGUF
- Modelo original: https://huggingface.co/Lego-X/LegoReview-35B-A3B
- Perfil del autor de la conversion: https://huggingface.co/mradermacher
