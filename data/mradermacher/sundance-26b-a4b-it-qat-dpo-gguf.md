# mradermacher/Sundance-26B-A4B-it-qat-DPO-GGUF

## Resumen

Sundance-26B-A4B-it-qat-DPO-GGUF es una coleccion de cuantizaciones estáticas en formato GGUF generadas por mradermacher a partir del modelo base alphawolfdev/Sundance-26B-A4B-it-qat-DPO. El nombre del repositorio indica que se trata de un modelo de arquitectura Mixture of Experts (MoE) con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token (notacion A4B), afinado con QAT (Quantization-Aware Training) y posteriormente con DPO (Direct Preference Optimization), en su variante instruct (it).

La relevancia de esta publicacion radica en que facilita la ejecucion local del modelo en hardware de consumo mediante cuantizaciones de 2 a 4 bits (Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M e IQ4_XS), lo que reduce drasticamente los requisitos de memoria respecto al modelo original en precision completa. Al ser una conversion derivada, no aporta informacion propia sobre arquitectura interna, datos de entrenamiento o evaluaciones: toda la documentacion disponible se limita a los metadatos de la cuantizacion.

No se dispone de datos verificados sobre licencia, idiomas soportados, longitud de contexto ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida de la notacion A4B del nombre); detalles no disponibles |
| Parametros totales | 26B (segun el nombre del repositorio) |
| Parametros activos | ~4B (segun la notacion A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible solo permite inferir que el modelo emplea una arquitectura Mixture of Experts con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token, a partir de la nomenclatura "26B-A4B". El sufijo "qat" indica que el modelo base fue entrenado con Quantization-Aware Training, y "DPO" que se aplico Direct Preference Optimization para alinear las respuestas con preferencias humanas. El sufijo "it" sugiere una variante instruida.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la profundidad o el numero de expertos, ni sobre innovaciones tecnicas adicionales. Esta ficha corresponde exclusivamente a la conversion a GGUF realizada por mradermacher mediante su pipeline de cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf), sin modificaciones del modelo subyacente.

## Capacidades

Las capacidades concretas no estan documentadas en la informacion disponible. A partir del nombre y del tipo de modelo, cabe esperar de forma generica:

- Generacion de texto y respuestas a instrucciones (sufijo "it").
- Razonamiento y resolucion de tareas multi-paso, propio de un modelo afinado con DPO.
- Ejecucion local en CPU/GPU mediante llama.cpp y derivados al estar en formato GGUF.
- Cuantizacion agresiva (hasta 2 bits) para entornos con memoria limitada.

No hay confirmacion sobre soporte de tool calling, agentes, capacidades multilingues, vision, audio ni modos de razonamiento extendido. Cualquier afirmacion al respecto seria especulativa.

## Casos de uso

- Inferencia local en estaciones de trabajo sin GPU de datacenter: las variantes Q4_K_M o Q4_K_S permiten ejecutar un modelo de 26B totales con ~4B activos en GPUs de consumo de 16-24 GB de VRAM, algo inviable con el modelo en precision completa.
- Prototipado de aplicaciones de chat en entornos offline: al estar en GGUF, puede integrarse en llama.cpp, Ollama o servidores compatibles sin dependencias de nube, util para desarrollo con requisitos de privacidad.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece siete niveles de cuantizacion (de Q2_K a Q4_K_M e IQ4_XS), lo que permite medir el compromiso entre calidad y memoria en un mismo modelo.
- Despliegue en equipos con VRAM reducida (8-12 GB): las variantes Q2_K y Q3_K_S reducen el peso a aproximadamente 10-14 GB, aunque con perdida de calidad esperable.
- Experimentacion con modelos MoE de bajo coste por token: el ratio 4B activos sobre 26B totales reduce el coste computacional por token frente a un modelo denso de 26B, adecuado para pruebas de throughput en hardware modesto.
- Base para fine-tuning ligero o adaptadores: al ser GGUF, no es el formato ideal para entrenamiento, pero puede servir como referencia de evaluacion frente a versiones afinadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos en GGUF, aproximada segun el tamano nominal de 26B):
  - Q2_K: ~10-11 GB
  - Q3_K_S: ~12-13 GB
  - Q3_K_M: ~13-14 GB
  - Q3_K_L: ~14-15 GB
  - Q4_K_S: ~15-16 GB
  - Q4_K_M: ~16-17 GB
  - IQ4_XS: ~14-15 GB
  - A estas cifras hay que sumar el espacio de contexto (KV cache), que depende de la longitud de contexto no documentada.
- GPU recomendadas: no disponibles en la informacion. Por tamano, cabria en RTX 4090 (24 GB) en Q4, y en GPUs de 16 GB en Q3/Q2; en A100/H100 sin problema.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con Q4_K_M y en GPUs de 12-16 GB con cuantizaciones Q2/Q3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con GGUF (vLLM con soporte GGUF es limitado; TGI no soporta GGUF de forma nativa).
- Latencia y throughput: no disponibles. Al ser MoE con ~4B activos, el throughput por token deberia ser superior al de un denso de 26B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No disponible. No se dispone de datos de rendimiento ni de especificaciones completas del modelo base que permitan una comparacion rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La licencia no esta indicada en la informacion proporcionada; antes de cualquier uso comercial es imprescindible consultar la licencia del modelo base alphawolfdev/Sundance-26B-A4B-it-qat-DPO.
- Al ser una conversion GGUF de terceros, pueden existir diferencias de calidad respecto al modelo original en safetensors, especialmente en las cuantizaciones de 2 y 3 bits.
- La cuantizacion Q2_K y Q3_K_S implican perdida notable de precision; no se recomiendan para tareas sensibles sin evaluacion previa.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto efectiva.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validacion comunitaria.
- No se han publicado benchmarks que respalden las capacidades del modelo.
- El pipeline no esta definido en los metadatos de Hugging Face, lo que puede afectar a la integracion automatica con algunas herramientas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Sundance-26B-A4B-it-qat-DPO-GGUF
- Modelo base: https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat-DPO
