# mradermacher/Sundance-26B-A4B-it-qat-DPO-i1-GGUF

## Resumen

Sundance-26B-A4B-it-qat-DPO-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base alphawolfdev/Sundance-26B-A4B-it-qat-DPO. El sufijo A4B indica una arquitectura de mezcla de expertos (MoE) con aproximadamente 26.000 millones de parametros totales y unos 4.000 millones activos por token, lo que permite un coste de inferencia propio de un modelo de 4B manteniendo la capacidad de representacion de uno de 26B.

El modelo base incorpora en su nombre las siglas it (instruction-tuned), qat (quantization-aware training) y DPO (Direct Preference Optimization), lo que sugiere un pipeline de ajuste supervisado seguido de optimizacion de preferencias y un entrenamiento consciente de cuantizacion. Esta version i1-GGUF aplica cuantizacion con pesos ponderados mediante imatrix, un metodo que reduce la perdida de calidad en cuantizaciones agresivas de baja precision.

La relevancia actual de esta ficha radica en que ofrece variantes GGUF de un modelo MoE de 26B en un rango amplio de precisiones (desde IQ1_S hasta Q4_K_M y Q4_1), lo que permite ejecutar el modelo en hardware consumer mediante llama.cpp, Ollama o LM Studio. No obstante, la informacion publicada en el Hub es muy escasa: no se declaran licencia, idiomas, benchmarks ni pipeline, por lo que muchos campos de esta ficha deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun el sufijo A4B del nombre; detalles internos no disponibles |
| Parametros totales | 25.233.142.046 (aproximadamente 26B, segun metadatos del Hub) |
| Parametros activos | Aproximadamente 4B (inferido del sufijo A4B; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, IQ2_S, IQ1_S, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones con imatrix/weighted) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es Sundance-26B-A4B-it-qat-DPO, un modelo de mezcla de expertos con aproximadamente 26B de parametros totales y unos 4B activos por token. El sufijo qat sugiere que el entrenamiento incorporo quantization-aware training, y DPO indica un ajuste posterior mediante Direct Preference Optimization sobre un modelo previamente instruction-tuned. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, la arquitectura exacta de los expertos ni si se emplearon tecnicas adicionales como decodificacion especulativa o atencion lineal.

Esta version concreta, publicada por mradermacher, es una conversion a GGUF con cuantizacion ponderada mediante imatrix (importancia de matrices), un metodo que asigna mas bits a los pesos con mayor impacto en la salida y comprime mas agresivamente los menos relevantes. El repositorio incluye 21 variantes de cuantizacion que cubren desde IQ1_S (extremo de baja precision) hasta Q4_1, lo que permite elegir el equilibrio entre calidad y huella de memoria. El tamano total del repositorio es de 80,0 GB, coherente con la suma de todas las variantes.

## Capacidades

- Generacion de texto conversacional: el tag conversational y el sufijo it indican ajuste para dialogos multi-turno.
- Razonamiento y resolucion de problemas: esperable en un modelo instruction-tuned con DPO, aunque no hay benchmarks publicados que lo confirmen.
- Generacion de codigo y matematicas: no confirmado en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; no se declaran idiomas en el Hub.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.
- Compatibilidad con endpoints: el tag endpoints_compatible indica que puede servirse mediante infraestructura compatible con la API de Hugging Face.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo: gracias a su naturaleza MoE con aproximadamente 4B de parametros activos, las variantes Q4_K_M o Q4_K_S pueden ejecutarse en GPUs consumer de 16-24 GB con latencia propia de un modelo 4B, manteniendo la calidad de un 26B en tareas conversacionales.
- Despliegue en portatiles con GPU de gama media mediante cuantizaciones IQ3 o Q3_K: las variantes de 3 bits reducen la huella a un rango manejable para GPUs de 8-12 GB, adecuadas para prototipado y uso personal.
- Evaluacion de modelos en pipelines de investigacion: la disponibilidad de 21 cuantizaciones permite estudiar la degradacion de calidad por nivel de compresion en un mismo modelo, util para estudiar tecnicas de cuantizacion QAT frente a post-entrenamiento.
- Integracion en aplicaciones de chat con llama.cpp u Ollama: el formato GGUF y el tag conversational facilitan el despliegue en herramientas estandar de inferencia local sin necesidad de infraestructura cloud.
- Servicio de API compatible con endpoints: el tag endpoints_compatible sugiere que puede exponerse mediante servidores compatibles con la API de Hugging Face, util para integrar en aplicaciones existentes.
- Experimentacion con modelos MoE de bajo coste activo: investigadores que quieran comparar el comportamiento de un MoE 26B-A4B frente a modelos densos de 7-8B pueden usar estas cuantizaciones como referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Las variantes IQ1_S e IQ2_XXS pueden ocupar aproximadamente 6-8 GB; las Q3_K_M en torno a 12-13 GB; las Q4_K_M y Q4_1 en torno a 15-17 GB. Estas cifras son estimaciones basadas en el tamano del modelo (25,2B parametros) y no estan confirmadas en la model card.
- GPU recomendadas: para las cuantizaciones de 4 bits, una RTX 4090 (24 GB) o RTX 3090 (24 GB) permite cargar el modelo completo en VRAM. Para cuantizaciones de 3 bits, GPUs de 12-16 GB como RTX 4070 Ti o RTX 4080 son suficientes. En entornos de servidor, A100 40/80 GB y H100 permiten ejecutar las variantes de mayor precision con margen.
- Cabe en GPU consumer: si, en funcion de la cuantizacion elegida. Las variantes IQ2/IQ3 caben en GPUs de 8-12 GB; las Q4 requieren 16-24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con la API de Hugging Face (segun el tag endpoints_compatible). vLLM y TGI no estan confirmados para este formato GGUF concreto.
- Latencia y throughput estimados: no disponibles. Al tratarse de un MoE con aproximadamente 4B activos, el throughput esperado es comparable al de un modelo denso de 4B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sundance-26B-A4B-it-qat-DPO-i1-GGUF | 25,2B totales, ~4B activos | No disponible | No disponible | GGUF (21 cuantizaciones) | MoE con QAT y DPO; publicado por mradermacher |
| Mixtral 8x7B (referencia MoE) | 46,7B totales, ~12,9B activos | 32K | Apache 2.0 | safetensors, GGUF | MoE mas grande y con licencia permisiva; benchmarks publicados |
| Qwen2.5-7B-Instruct (referencia densa) | 7,6B | 128K | Apache 2.0 | safetensors, GGUF | Modelo denso con contexto largo y benchmarks publicados |
| DeepSeek-V2-Lite (referencia MoE) | 15,7B totales, ~2,4B activos | 32K | MIT | safetensors, GGUF | MoE de menor tamano con licencia permisiva |

La comparativa es aproximada: no hay datos de rendimiento del modelo Sundance que permitan una comparacion cuantitativa. La principal ventaja diferencial de esta ficha es la disponibilidad de 21 cuantizaciones GGUF con imatrix, mientras que su principal desventaja es la ausencia de licencia, idiomas y benchmarks declarados.

## Limitaciones y advertencias

- Licencia no disponible: no se declara licencia en el Hub, lo que impide confirmar si el uso comercial esta permitido. Es un riesgo relevante para produccion.
- Idiomas no declarados: no se especifica que idiomas soporta el modelo, por lo que no se puede garantizar un rendimiento adecuado en castellano u otros idiomas distintos del ingles.
- Ausencia de benchmarks: no hay datos publicados de MMLU, HumanEval, GSM8K ni similares, lo que impide evaluar su calidad frente a alternativas.
- Riesgo de alucinacion: como cualquier modelo generativo, puede producir informacion incorrecta; la ausencia de evaluaciones publicadas agrava este riesgo en aplicaciones criticas.
- Cuantizaciones de muy baja precision (IQ1_S, IQ2_XXS): pueden degradar notablemente la calidad respecto al modelo original; se recomienda validar cada variante en la tarea concreta.
- Tamano del repositorio: 80 GB en total; descargar solo la cuantizacion necesaria para evitar consumo innecesario de disco y ancho de banda.
- Procedencia del modelo base: el modelo original (alphawolfdev/Sundance-26B-A4B-it-qat-DPO) no cuenta con documentacion detallada en la informacion proporcionada, lo que limita la trazabilidad del entrenamiento y de los datos utilizados.
- Contexto no disponible: se desconoce la longitud maxima de contexto, lo que impide planificar casos de uso que requieran ventanas largas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Sundance-26B-A4B-it-qat-DPO-i1-GGUF
- Modelo base: https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat-DPO
