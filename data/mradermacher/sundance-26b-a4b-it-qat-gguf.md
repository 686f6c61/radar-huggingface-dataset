# mradermacher/Sundance-26B-A4B-it-qat-GGUF

## Resumen

Sundance-26B-A4B-it-qat-GGUF es una coleccion de cuantizaciones en formato GGUF generadas por mradermacher a partir del modelo base `alphawolfdev/Sundance-26B-A4B-it-qat`. Se trata, por tanto, de un reempaquetado para inferencia local y no de un modelo entrenado por el autor del repositorio. El identificador sugiere un modelo de tipo Mixture-of-Experts con aproximadamente 26.000 millones de parametros totales y unos 4.000 millones activos por token (patron "A4B"), ademas de un proceso de cuantizacion consciente de la cuantizacion (QAT) aplicado por el autor original.

La relevancia de este repositorio radica en que facilita el despliegue del modelo en entornos con recursos limitados mediante llama.cpp y derivados (Ollama, LM Studio, etc.), ofreciendo un abanico amplio de niveles de cuantizacion que van desde Q2_K hasta Q8_0, ademas de formatos intermedios como IQ4_XS. No obstante, la informacion disponible sobre el modelo original es muy escasa: no se publican detalles sobre arquitectura exacta, datos de entrenamiento, licencia ni idiomas soportados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el identificador sugiere Mixture-of-Experts) |
| Parametros totales | ~26B (segun el identificador; no verificado en la informacion proporcionada) |
| Parametros activos | ~4B (segun el identificador "A4B"; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo original en la informacion proporcionada. El identificador "26B-A4B" apunta a un diseno Mixture-of-Experts con aproximadamente 26.000 millones de parametros totales y unos 4.000 millones activos por token, lo que reduciria el coste computacional por token respecto a un modelo denso del mismo tamano. El sufijo "qat" indica que el modelo base fue sometido a un proceso de cuantizacion consciente del entrenamiento (Quantization-Aware Training), orientado a preservar la calidad tras comprimir los pesos a precision reducida.

El repositorio en si no contiene entrenamiento: es una conversion de los pesos del modelo `alphawolfdev/Sundance-26B-A4B-it-qat` a formato GGUF mediante herramientas tipo `llama.cpp`. Los metadatos de la model card indican `convert_type: hf`, `quantize_version: 2` y `output_tensor_quantised: 1`, lo que confirma que se parte de pesos en formato Hugging Face y se aplica cuantizacion por tensor. No se especifican datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF, DPO, etc.).

## Capacidades

- Generacion de texto en formato conversacional (sufijo "it" en el identificador, indicativo de ajuste para instrucciones).
- Razonamiento y generacion de codigo: no confirmado en la informacion proporcionada, pero esperable en un modelo de esta categoria.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo "thinking" o vision/audio: no disponible.
- Inferencia local mediante llama.cpp y derivados gracias al formato GGUF.

## Casos de uso

- Inferencia local en estaciones de trabajo: el modelo puede ejecutarse con llama.cpp u Ollama en equipos con GPU consumer de gama alta o incluso en CPU con cuantizaciones bajas (Q3_K_M, Q2_K), permitiendo experimentar con un MoE de ~26B sin infraestructura de servidor.
- Prototipado de asistentes conversacionales: las cuantizaciones Q4_K_M y Q5_K_M ofrecen un equilibrio razonable entre calidad y huella de memoria, adecuadas para desarrollar y validar prototipos de chat antes de pasar a un despliegue en produccion con pesos sin cuantizar.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye 12 variantes de cuantizacion, lo que permite medir empiricamente la degradacion de calidad entre Q2_K y Q8_0 sobre tareas concretas del dominio del usuario.
- Despliegue en entornos con VRAM limitada: al tratarse de un MoE con ~4B parametros activos, el coste por token es menor que el de un denso de 26B, lo que puede resultar ventajoso en escenarios de generacion interactiva con presupuesto de computo ajustado.
- Integracion en pipelines de CI/CD para pruebas de regresion de modelos: el formato GGUF y las herramientas estandar permiten automatizar la carga y ejecucion del modelo en runners con GPU o CPU.
- Investigacion sobre QAT: al derivar de un modelo entrenado con cuantizacion consciente, puede servir como objeto de estudio para analizar la robustez de QAT frente a cuantizaciones posteriores (por ejemplo, comparar QAT + Q4_K_M frente a un modelo no QAT cuantizado al mismo nivel).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. Como referencia orientativa basada en el identificador (~26B parametros totales), las cuantizaciones Q4_K_M rondarian los 14-16 GB de pesos, Q8_0 alrededor de 26-28 GB y Q2_K en torno a 9-10 GB; estas cifras son estimaciones no confirmadas por la informacion proporcionada.
- GPU recomendadas: no disponible. Por tamano, un MoE de ~26B en Q4_K_M encajaria en GPUs con 16-24 GB (RTX 4090, RTX 3090, A5000); en Q8_0 requeriria A100 40GB o H100.
- Cabe en GPU consumer: probablemente si en cuantizaciones Q4_K_M o inferiores en RTX 4090/3090, aunque no confirmado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no consumen GGUF de forma nativa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables ni resultados que permitan establecer una comparativa fundamentada.

## Limitaciones y advertencias

- La licencia no esta indicada en la informacion proporcionada; antes de cualquier uso comercial es imprescindible consultar la licencia del modelo original `alphawolfdev/Sundance-26B-A4B-it-qat`.
- El repositorio es una cuantizacion de terceros (mradermacher); la calidad final depende tanto del modelo base como del proceso de cuantizacion, y las cuantizaciones bajas (Q2_K, Q3_K_S) pueden degradar notablemente el rendimiento.
- No hay informacion sobre sesgos, idiomas soportados ni datos de entrenamiento, por lo que no es posible evaluar riesgos de alucinacion o sesgo con rigor.
- El identificador sugiere un modelo MoE, pero no se confirma la arquitectura exacta; el comportamiento real (contexto, capacidades de tool calling, etc.) no esta verificado.
- El recuento de descargas y likes es cero en el momento de la consulta, lo que indica un repositorio sin validacion comunitaria.
- El alcance del recuento de parametros no esta verificado; no deben inferirse tamanos de pesos ni requisitos de VRAM a partir del identificador sin comprobacion adicional.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Sundance-26B-A4B-it-qat-GGUF
- Modelo base: https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat
