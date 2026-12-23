# mradermacher/ferdowsi-4b-v1-i1-GGUF

## Resumen

`mradermacher/ferdowsi-4b-v1-i1-GGUF` es una coleccion de cuantizaciones en formato GGUF generadas por mradermacher a partir del modelo base `ClueyLabs/ferdowsi-4b-v1`. El sufijo `i1` indica que las cuantizaciones se han producido con pesos ponderados mediante matriz de importancia (imatrix), una tecnica que reduce el error de cuantizacion en niveles bajos de bits respecto a la cuantizacion uniforme.

El paquete ofrece un amplio abanico de niveles de cuantizacion (desde Q2_K hasta Q6_K, pasando por variantes IQ1, IQ2, IQ3, IQ4 y Q4_0/Q4_1), lo que permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo con poca VRAM hasta estaciones de trabajo. El objetivo practico es facilitar la inferencia local con llama.cpp y derivados (Ollama, LM Studio, etc.) sin depender de infraestructura en la nube.

La informacion publicada en el Hub es muy limitada: no se detallan la arquitectura del modelo base, el contexto, los idiomas ni la licencia. Los metadatos del Hub indican un total de 1.613.456 parametros de pesos (probablemente un recuento parcial o erroneo, ya que el nombre del modelo sugiere 4B), y el tamano del repositorio figura como 0.0 GB, lo que sugiere que los ficheros no estaban disponibles en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `ClueyLabs/ferdowsi-4b-v1`) |
| Parametros totales | 4B segun el nombre del modelo; metadatos del Hub indican 1.613.456 (dato inconsistente) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL (small) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones imatrix de pesos HF) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base `ClueyLabs/ferdowsi-4b-v1` en los datos proporcionados. El nombre sugiere un modelo de aproximadamente 4.000 millones de parametros, pero no se especifica si es un transformer denso, un MoE o una arquitectura hibrida. Tampoco se detallan los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

Lo unico documentado en la model card es el proceso de cuantizacion: se han generado cuantizaciones ponderadas con imatrix (`weighted/imatrix quants`) a partir de los pesos en formato Hugging Face del modelo base. Los metadatos internos de la model card indican `quantize_version: 2`, `convert_type: hf` y `output_tensor_quantised: 1`, lo que confirma que el proceso partio de pesos HF convertidos a GGUF. No se ha omitido el componente multimodal (`skip_mmproj` vacio), aunque no hay constancia de que el modelo base tenga vision.

## Capacidades

- Generacion de texto en formato GGUF, ejecutable con llama.cpp y derivados.
- No se documentan capacidades especificas de razonamiento, codigo, matematicas o vision en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Inferencia local en equipos de consumo: las cuantizaciones Q4_K_M o Q4_K_S permiten ejecutar un modelo de ~4B en GPUs con 4-6 GB de VRAM o en CPU con llama.cpp, util para prototipado sin conexion.
- Despliegue en portatiles sin GPU dedicada: las variantes IQ2/IQ3 y Q2_K reducen el peso a un rango manejable en RAM, permitiendo pruebas de concepto en entornos con recursos limitados.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece mas de 20 niveles, lo que facilita medir el impacto de la cuantizacion en calidad y velocidad sobre el mismo modelo base.
- Integracion en Ollama o LM Studio: al ser GGUF, los ficheros pueden importarse directamente en estas herramientas para flujos de chat local.
- Servidores de inferencia ligeros con llama.cpp server: util para exponer una API compatible con OpenAI en entornos internos sin GPU de datacenter.
- Experimentacion academica con modelos pequenos: permite estudiar el efecto de imatrix y de cuantizaciones agresivas (IQ1, IQ2) en tareas de generacion de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (modelo ~4B, aproximada segun cuantizacion):
  - Q2_K / IQ2: ~2-2,5 GB
  - Q3_K / IQ3: ~2,5-3,5 GB
  - Q4_K / IQ4: ~3-4 GB
  - Q5_K: ~4-5 GB
  - Q6_K: ~5-6 GB
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones altas; A100/H100 no son necesarias para un modelo de este tamano.
- Cabe en GPU de consumo: si, en la mayoria de GPUs con 6 GB o mas para cuantizaciones Q4; las variantes IQ2/IQ3 pueden caber en GPUs de 4 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ferdowsi-4b-v1-i1-GGUF | ~4B (segun nombre) | no disponible | no disponible | GGUF | Cuantizaciones imatrix de `ClueyLabs/ferdowsi-4b-v1` |
| Modelos GGUF de ~4B en el Hub (p. ej. familias Llama 3.2 3B, Qwen2.5 3B, Phi-3.5 mini) | 3-4B | 8K-128K segun familia | variable (Llama, Apache 2.0, MIT) | GGUF | Ecosistema maduro, benchmarks publicados y soporte amplio en llama.cpp |
| Modelos GGUF de ~7B (p. ej. Mistral 7B, Llama 3.1 8B) | 7-8B | 8K-128K | variable | GGUF | Mayor calidad pero requieren ~5-8 GB en Q4 |

La comparativa detallada con alternativas concretas no esta disponible porque no se han publicado especificaciones del modelo base ni benchmarks.

## Limitaciones y advertencias

- La licencia no esta especificada en el Hub; no se puede asumir uso comercial sin consultar el modelo base `ClueyLabs/ferdowsi-4b-v1`.
- No hay informacion sobre sesgos, idiomas soportados ni calidad de generacion.
- El riesgo de alucinacion es desconocido al no existir evaluaciones publicadas.
- Los metadatos del Hub (1.613.456 parametros, repo de 0.0 GB) son inconsistentes con el nombre del modelo (~4B) y con la existencia de cuantizaciones; conviene verificar los ficheros antes de usarlo.
- Las cuantizaciones muy agresivas (IQ1, IQ2, Q2_K) degradan notablemente la calidad; no se recomiendan para produccion.
- El modelo base no parece tener documentacion publica extensa; el soporte de la comunidad es practicamente nulo (0 descargas, 0 likes en el momento de la consulta).
- No hay garantia de soporte de tool calling, agentes ni capacidades multilingues.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ferdowsi-4b-v1-i1-GGUF
- Modelo base: https://huggingface.co/ClueyLabs/ferdowsi-4b-v1
