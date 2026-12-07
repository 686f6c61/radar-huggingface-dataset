# mradermacher/FrankenGemma-26B-A4B-v1-i1-GGUF

## Resumen

FrankenGemma-26B-A4B-v1-i1-GGUF es una compilacion de cuantizaciones en formato GGUF del modelo FrankenGemma-26B-A4B-v1, desarrollado por EldritchLabs y cuantizado por mradermacher. Se trata de una variante del modelo Gemma de Google con 25.971.339.550 parametros totales, lo que confirma una arquitectura de mezcla de expertos (MoE) con aproximadamente 4.000 millones de parametros activos por token, tal como indica el sufijo A4B. Esta version esta pensada para inferencia local eficiente mediante llama.cpp y herramientas compatibles con GGUF.

El modelo base emplea la arquitectura Gemma de Google, adaptada por EldritchLabs bajo el nombre FrankenGemma. La cuantizacion i1 indica el uso de cuantizacion con matriz de importancia (imatrix), una tecnica que preserva mejor la calidad al reducir la precision de los pesos, especialmente en modelos MoE donde algunos expertos reciben menos activaciones. El repositorio incluye un amplio abanico de niveles de cuantizacion, desde IQ1_S hasta Q6_K, lo que permite ajustar el equilibrio entre calidad y consumo de memoria.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo MoE de casi 26.000 millones de parametros en hardware de consumo, gracias a que solo se activan unos 4.000 millones de parametros por token y a las cuantizaciones agresivas disponibles. No obstante, la informacion publicada en el repositorio es muy limitada: no se detallan licencia, idiomas, datos de entrenamiento ni resultados de benchmarks, por lo que muchas especificaciones deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), basada en Gemma |
| Parametros totales | 25.971.339.550 |
| Parametros activos | Aproximadamente 4.000 millones (segun el sufijo A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado con imatrix) |

## Arquitectura y entrenamiento

El modelo base FrankenGemma-26B-A4B-v1 sigue la arquitectura Gemma de Google, configurada como mezcla de expertos con 25.971.339.550 parametros totales y aproximadamente 4.000 millones de parametros activos por token, segun se deduce del nombre del modelo. La cuantizacion ha sido realizada por mradermacher empleando matrices de importancia (imatrix) ponderadas, una tecnica que estima la relevancia de cada peso a partir de activaciones de calibracion para minimizar la perdida de calidad en cuantizaciones de baja precision. El repositorio incluye metadatos que indican el uso de quantize_version 2 y output_tensor_quantised 1, asi como la etiqueta nicoboss asociada al proceso de cuantizacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas del modelo base. La model card del repositorio cuantizado se limita a indicar que se trata de cuantizaciones ponderadas con imatrix del modelo original de EldritchLabs, sin aportar detalles adicionales sobre el entrenamiento o la arquitectura interna mas alla de lo inferible del nombre y del recuento de parametros.

## Capacidades

- Generacion de texto conversacional: la etiqueta conversational del repositorio sugiere un ajuste orientado a dialogos multi-turno.
- Razonamiento y generacion de codigo: capacidades esperables en un modelo Gemma de esta escala, aunque no se documentan explicitamente.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en estaciones de trabajo: gracias a las cuantizaciones IQ2/IQ3 y Q4, el modelo puede ejecutarse en equipos con 16-24 GB de VRAM o incluso en configuraciones con RAM del sistema, permitiendo experimentar con un MoE de 26.000 millones de parametros sin infraestructura de datacenter.
- Asistentes conversacionales autoalojados: la etiqueta conversational y el formato GGUF facilitan su integracion en aplicaciones de chat privadas mediante llama.cpp u Ollama, manteniendo los datos en local.
- Prototipado rapido de aplicaciones de IA: al estar disponible en multiples niveles de cuantizacion, los desarrolladores pueden empezar con Q2_K o IQ2 para pruebas funcionales y escalar a Q5_K_M o Q6_K cuando la calidad sea prioritaria.
- Despliegue en entornos con restricciones de memoria: las variantes IQ1_S e IQ2_XXS permiten ejecutar el modelo en hardware muy limitado, util para demos o validacion de pipelines antes de invertir en GPU.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 24 variantes, lo que lo convierte en un banco de pruebas ideal para medir el impacto de la cuantizacion con imatrix en la calidad de un modelo MoE.
- Investigacion sobre arquitecturas MoE eficientes: al activar solo unos 4.000 millones de parametros por token, el modelo permite estudiar el comportamiento de modelos dispersos en tareas de razonamiento y generacion con coste computacional reducido.
- Fine-tuning y adaptacion posterior: aunque el formato GGUF no es el ideal para entrenamiento, el modelo base en safetensors puede servir como punto de partida para adaptaciones con LoRA en tareas especificas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Las variantes IQ1_S e IQ2_XXS pueden ocupar del orden de 6-8 GB; las Q4_K_M en torno a 15-17 GB; las Q6_K alrededor de 21-23 GB. Estas cifras son estimaciones basadas en el tamano del repositorio (10,9 GB) y el numero de parametros, no datos oficiales.
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones Q4_K_M o Q5_K_M; RTX 3090 o RTX 4080 para Q4; A100 40/80 GB o H100 para cuantizaciones altas y mayor contexto.
- Cabe en GPU de consumo: si, en tarjetas con 16-24 GB para cuantizaciones medias; las variantes IQ2/IQ3 pueden caber en 12 GB con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa para este tipo de modelos sin conversion.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con unos 4.000 millones de parametros activos, el throughput por token deberia ser considerablemente mayor que el de un modelo denso de 26.000 millones, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| FrankenGemma-26B-A4B-v1-i1-GGUF | 25.971.339.550 | ~4.000 millones | no disponible | no disponible | GGUF |
| Mixtral 8x7B | 46.700 millones | ~12.900 millones | 32.768 tokens | Apache 2.0 | safetensors, GGUF |
| Qwen1.5-MoE-A2.7B | 14.300 millones | ~2.700 millones | 32.768 tokens | Apache 2.0 | safetensors, GGUF |
| Gemma 2 27B | 27.000 millones | denso | 8.192 tokens | Gemma Terms of Use | safetensors, GGUF |

La comparativa se ofrece como referencia de categoria, ya que no se dispone de datos de rendimiento del modelo evaluado. Frente a Mixtral 8x7B, FrankenGemma tiene menos parametros totales y activos, lo que reduce los requisitos de memoria. Frente a Qwen1.5-MoE-A2.7B, es mas grande pero con mas parametros activos. Frente a Gemma 2 27B, la principal ventaja es la eficiencia de inferencia al ser MoE, aunque se desconoce su calidad relativa.

## Limitaciones y advertencias

- La licencia no esta especificada en el repositorio, por lo que no se puede confirmar si el uso comercial esta permitido. Es imprescindible consultar la licencia del modelo base de EldritchLabs antes de cualquier despliegue en produccion.
- No se documentan los idiomas soportados; el rendimiento en castellano es incierto y requeriria evaluacion empirica.
- No hay informacion sobre sesgos conocidos, datos de entrenamiento ni procesos de alineacion (RLHF/DPO), lo que dificulta evaluar riesgos de toxicidad o alucinacion.
- Las cuantizaciones de baja precision (IQ1_S, IQ2_XXS, Q2_K) pueden degradar notablemente la calidad, especialmente en tareas de razonamiento y codigo; se recomienda Q4_K_M o superior para uso serio.
- El formato GGUF limita el fine-tuning directo; para adaptaciones se deberia recurrir al modelo base en safetensors.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que es muy reciente y carece de validacion comunitaria.
- No se dispone de informacion sobre la longitud de contexto real del modelo, lo que impide garantizar conversaciones largas o procesamiento de documentos extensos.
- Al ser una cuantizacion de un modelo de terceros, los errores de cuantizacion o de conversion no pueden descartarse sin pruebas adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/FrankenGemma-26B-A4B-v1-i1-GGUF
- Modelo base: https://huggingface.co/EldritchLabs/FrankenGemma-26B-A4B-v1
- Herramienta de cuantizacion de mradermacher: no disponible en la informacion proporcionada
- Paper o blog del modelo: no disponible en la informacion proporcionada
- Demo o espacio interactivo: no disponible en la informacion proporcionada
