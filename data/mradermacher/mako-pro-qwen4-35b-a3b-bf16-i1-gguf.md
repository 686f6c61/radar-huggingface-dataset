# mradermacher/Mako-Pro-Qwen4-35B-A3B-BF16-i1-GGUF

## Resumen

Mako-Pro-Qwen4-35B-A3B-BF16-i1-GGUF es un repositorio de cuantizaciones en formato GGUF generadas por mradermacher a partir del modelo base SharkQuant/Mako-Pro-Qwen4-35B-A3B-BF16. Por la nomenclatura del nombre, el modelo subyacente parece ser una variante de la familia Qwen con arquitectura Mixture of Experts (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, aunque esta informacion no esta confirmada en la model card publicada.

El repositorio contiene unicamente pesos cuantizados (no el modelo original en BF16) y esta orientado a ejecucion local en hardware con memoria limitada mediante llama.cpp y derivados. El tamano del repositorio es de 0,4 GB, lo que sugiere que se trata de un conjunto parcial de ficheros o de cuantizaciones muy agresivas, y no del conjunto completo de todas las variantes listadas.

El modelo no presenta descargas ni likes en el momento de la consulta, y la model card no aporta informacion sobre licencia, idiomas, arquitectura detallada ni datos de entrenamiento, por lo que muchos campos de esta ficha deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (por nomenclatura, probablemente transformer MoE de la familia Qwen) |
| Parametros totales | 35B segun el nombre del modelo; 99.693.460 parametros de pesos completos segun metadatos del Hub (dato no coherente con el nombre) |
| Parametros activos | 3B segun el nombre del modelo (A3B); no confirmado en la model card |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones ponderadas con imatrix) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base. El nombre del repositorio indica "Qwen4-35B-A3B-BF16", lo que apunta a un modelo derivado de la familia Qwen con 35.000 millones de parametros totales y 3.000 millones activos (esquema MoE). No obstante, no hay confirmacion en la informacion proporcionada sobre el numero de expertos, la dimension de la atencion, la longitud de contexto nativa ni el esquema de entrenamiento (pretraining, SFT, RLHF o DPO).

El proceso de cuantizacion realizado por mradermacher utiliza cuantizacion ponderada con matriz de importancia (imatrix), segun la etiqueta `weighted/imatrix quants` de la model card. Se ofrecen variantes desde IQ1_S hasta Q6_K, lo que permite ajustar el equilibrio entre calidad y tamano en funcion del hardware disponible. No se especifica que metodo de imatrix ni que dataset de calibracion se ha empleado.

## Capacidades

- Generacion de texto autoregresiva (asumida por el formato GGUF y la familia Qwen; no confirmada en la model card).
- Razonamiento y codigo: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ejecucion local en CPU y GPU mediante llama.cpp y derivados (Ollama, LM Studio, KoboldCpp), por el formato GGUF.

## Casos de uso

- Ejecucion local en equipos de sobremesa: las cuantizaciones Q4_K_M o Q5_K_M permitirian, en teoria, ejecutar un modelo MoE de 35B con 3B activos en GPUs de consumo (por ejemplo, RTX 4090 de 24 GB) si el tamano real de pesos lo permite, aprovechando que solo se activan 3B parametros por token.
- Prototipado de asistentes conversacionales offline: el formato GGUF y las multiples cuantizaciones permiten desplegar el modelo en entornos sin conexion con llama.cpp, util para pruebas de concepto y evaluacion de calidad antes de pasar a un despliegue en servidor.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 24 variantes de cuantizacion (desde IQ1_S hasta Q6_K), lo que lo hace adecuado para estudios empiricos de degradacion de calidad frente a reduccion de tamano en modelos MoE.
- Inferencia en entornos con VRAM limitada: las variantes IQ2/IQ3 permiten cargar el modelo en GPUs de 8-12 GB, a costa de una perdida de calidad que debe validarse tarea por tarea.
- Integracion en pipelines de generacion de texto con llama.cpp server: el formato GGUF es compatible con el servidor HTTP de llama.cpp, lo que facilita su uso como backend en aplicaciones locales.
- Investigacion sobre modelos MoE cuantizados: util para analizar como afecta la cuantizacion agresiva a la seleccion de expertos y a la coherencia de la salida en arquitecturas de mezcla de expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta. Como referencia orientativa basada en el nombre (35B totales, 3B activos), las cuantizaciones Q4_K_M rondarian los 18-20 GB de pesos, las IQ3 alrededor de 14-16 GB y las IQ2 en torno a 10-12 GB; estas cifras son estimaciones y no estan confirmadas en la model card.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, un modelo de 35B en Q4 requeriria GPUs de 24 GB o superiores (RTX 4090, A6000, A100 40 GB, H100) o bien configuraciones multi-GPU.
- Cabe en GPU de consumo: previsiblemente si en cuantizaciones IQ2/IQ3 en GPUs de 12-16 GB, y en Q4 en RTX 4090 de 24 GB; no confirmado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mako-Pro-Qwen4-35B-A3B-BF16-i1-GGUF | 35B totales / 3B activos (segun nombre) | no disponible | no disponible | GGUF en Hugging Face |
| Qwen3-30B-A3B (referencia de familia) | 30B totales / 3B activos | no disponible en esta ficha | no disponible | disponible en Hugging Face |
| Mixtral 8x7B | 47B totales / 12B activos | no disponible en esta ficha | no disponible | disponible en Hugging Face |

La comparativa se ofrece solo a titulo orientativo por similitud de esquema MoE; no se dispone de datos de rendimiento del modelo Mako-Pro para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- La model card no especifica licencia, lo que impide determinar si el uso comercial esta permitido; debe consultarse el repositorio del modelo base SharkQuant/Mako-Pro-Qwen4-35B-A3B-BF16 antes de cualquier despliegue en produccion.
- No hay informacion sobre sesgos, datos de entrenamiento ni idiomas soportados.
- El riesgo de alucinacion no puede evaluarse sin benchmarks ni documentacion del modelo base.
- El repositorio tiene 0 descargas y 0 likes, y el tamano declarado (0,4 GB) es incoherente con un modelo de 35B en GGUF, lo que sugiere que el conjunto de ficheros puede estar incompleto o que los metadatos no reflejan el contenido real.
- Los metadatos del Hub indican 99.693.460 parametros de pesos completos, cifra incompatible con el nombre "35B-A3B"; debe verificarse el contenido real del repositorio antes de usarlo.
- Las cuantizaciones IQ1/IQ2 agresivas degradan notablemente la calidad en tareas de razonamiento y codigo; se recomienda validar con evaluaciones propias.
- El formato GGUF limita el despliegue en servidores de alto rendimiento como vLLM o TGI, que prefieren safetensors.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Mako-Pro-Qwen4-35B-A3B-BF16-i1-GGUF
- Modelo base: https://huggingface.co/SharkQuant/Mako-Pro-Qwen4-35B-A3B-BF16
- Perfil del autor: https://huggingface.co/mradermacher
