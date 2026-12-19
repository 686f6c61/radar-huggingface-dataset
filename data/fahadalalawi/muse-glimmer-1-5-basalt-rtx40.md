# FahadAlAlawi/Muse-Glimmer-1.5-Basalt-RTX40

## Resumen

Muse Glimmer 1.5 30B Basalt RTX40 es un empaquetado en un unico fichero del modelo Muse Glimmer 1.5 30B de Meta, ya cuantizado en NVFP4, preparado para el motor de inferencia Basalt sobre GPU NVIDIA Blackwell (sm_120). No es un modelo nuevo: el autor, FahadAlAlawi, repackea byte a byte los pesos publicados por Meta en `meta-models/Muse-Glimmer-1.5-30B-NVFP4` junto con el tokenizador, el formato de chat, la torre de vision y el drafter DFlash 2 de la misma release, verificando los 2.931 tensores contra los ficheros originales.

El modelo subyacente es un transformer denso de 30.000 millones de parametros y 52 capas, con capacidad de vision (imagenes y video), uso de herramientas y decodificacion especulativa mediante DFlash 2. Su relevancia practica es que reduce el despliegue a un unico fichero de 19,3 GB (17,98 GiB) con API compatible con OpenAI y Anthropic, lo que simplifica la puesta en marcha en estaciones locales con GPU Blackwell.

El repo tiene 0 descargas y 0 likes en el momento de la consulta, y no incluye model card detallada con datos de entrenamiento ni benchmarks propios; la unica evaluacion publicada es una comparativa de calidad frente al modelo BF16 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas, con torre de vision y drafter DFlash 2 |
| Parametros totales | 30.000 millones (30B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (texto, atencion, embeddings, cabeza de salida, drafter); MXFP8 y NVFP4 en torre de vision; BF16 en adaptador y proyeccion de vision y en convoluciones, embedding y cabeza del drafter |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (sujeta ademas a la Usage Policy de Muse Glimmer 1.5 de Meta) |
| Formato de pesos | Fichero unico `.basalt` de 19,3 GB (17,98 GiB); SHA-256 `81e22de281e86879333edc91f5a0b1c9e0bbd98c58f9a6da013921260cab385e` |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas y 30B de parametros, con torre de vision integrada que procesa imagenes y video. El empaquetado conserva exactamente los bits de la cuantizacion NVFP4 de Meta, incluidas sus escalas estaticas de entrada, y anade el drafter DFlash 2 en NVFP4 (convoluciones, embedding y cabeza en BF16) para decodificacion especulativa. La torre de vision usa MXFP8 en la atencion y el segundo MLP y NVFP4 en el primer MLP; el adaptador y la proyeccion de vision permanecen en BF16 tal como se publicaron.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones de atencion mas alla de la decodificacion especulativa con el drafter DFlash 2.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional.
- Comprension de imagenes y video mediante la torre de vision integrada.
- Soporte de uso de herramientas (tools) y function calling.
- Razonamiento multi-paso y flujos de agente (soportado por el motor Basalt con API compatible con OpenAI y Anthropic).
- Capacidades multilingues (presentes en la suite de calidad, aunque sin listado de idiomas).
- Decodificacion especulativa con el drafter DFlash 2 incluido en el mismo fichero.
- Compatibilidad con KV cache en int8 (`--kv int8`) en el motor Basalt.

## Casos de uso

- Despliegue local en estaciones Blackwell: un unico fichero de 19,3 GB cargado por Basalt 0.10.0 o superior expone una API compatible con OpenAI y Anthropic, lo que permite sustituir llamadas a la nube por inferencia local sin reescribir clientes.
- Asistentes multimodales con imagen y video: la torre de vision en MXFP8/NVFP4 permite analizar capturas, documentos escaneados o fotogramas de video dentro de la misma conversacion.
- Automatizacion con herramientas: el soporte de tools y el buen comportamiento en la categoria "Tools" (KLD 0.0106, top-1 97,62% frente a BF16) lo hacen adecuado para agentes que invocan APIs y ejecutan acciones encadenadas.
- Generacion de codigo asistida: la categoria "Code" obtiene KLD 0.0267 y top-1 96,15% frente al BF16, por lo que es viable en asistentes de programacion y revision de codigo.
- Razonamiento de varios pasos: la categoria "Reasoning" alcanza KLD 0.0116 y top-1 97,57%, adecuada para tareas de planificacion y resolucion de problemas con trazas largas.
- Atencion al cliente multilingue: la categoria "Multilingual" mantiene KLD 0.0607 y top-1 91,98%, suficiente para conversaciones multi-turno en varios idiomas.
- Procesamiento de contexto largo: la categoria "Long context" obtiene KLD 0.0456 y top-1 94,38%, util para resumen y analisis de documentos extensos (longitud exacta de contexto no disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica evaluacion publicada es la comparativa de calidad del empaquetado NVFP4 frente al modelo BF16 de Meta sobre Basalt quality suite v2 (417 conversaciones generadas por el propio modelo BF16, 322.164 tokens de asistente puntuados, con `--kv int8`):

| Categoria | KLD | Top-1 agreement |
|---|---:|---:|
| Todas | 0,0493 ± 0,0012 | 93,09% |
| Chat | 0,0587 | 91,74% |
| Code | 0,0267 | 96,15% |
| Long context | 0,0456 | 94,38% |
| Multilingual | 0,0607 | 91,98% |
| Reasoning | 0,0116 | 97,57% |
| Tools | 0,0106 | 97,62% |

El ratio de perplejidad global frente a BF16 es 1,0707. El autor atribuye la distancia al redondeo NVFP4 propio de Meta, ya que el fichero conserva sus bits sin recuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 19,3 GB (17,98 GiB); hay que sumar la KV cache (en int8 segun la evaluacion publicada) y los buffers del drafter DFlash 2. No se publica una cifra cerrada de VRAM total.
- GPU recomendadas: NVIDIA Blackwell con compute capability sm_120 (serie RTX 40 en la nomenclatura del repo y del motor Basalt). No hay soporte documentado para A100, H100 ni otras arquitecturas.
- Cabe en GPU consumer: si, en GPU Blackwell de gama alta con al menos ~24 GB de VRAM, aunque el margen depende de la longitud de contexto y del KV cache.
- Opciones de despliegue: Basalt 0.10.0 o superior (unico motor soportado para el formato `.basalt`), con API compatible con OpenAI y Anthropic. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B Basalt RTX40 (este) | 30B denso | No disponible | NVFP4 + MXFP8 en vision | Apache-2.0 + Usage Policy | Fichero unico `.basalt`, solo Basalt |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B denso | No disponible | NVFP4 | Apache-2.0 + Usage Policy | Pesos de Meta, formato original |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | 30B denso | No disponible | BF16 | Apache-2.0 + Usage Policy | Pesos de Meta en BF16 |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant | Drafter | No aplica | NVFP4 + BF16 | Apache-2.0 | Drafter DFlash 2 de Meta |

Las tres primeras filas son el mismo modelo en distintos formatos; la comparativa relevante es de empaquetado y motor, no de capacidades. No se dispone de comparacion con modelos de otros fabricantes.

## Limitaciones y advertencias

- Dependencia exclusiva de GPU NVIDIA Blackwell (sm_120) y del motor Basalt 0.10.0 o superior; no es portable a otros backends ni a generaciones anteriores de GPU.
- La licencia Apache-2.0 de Meta va acompanada de la Muse Glimmer 1.5 Usage Policy (`USAGE_POLICY.md` en el checkpoint de Meta), que anade restricciones de uso mas alla de Apache-2.0; hay que revisarla antes de uso comercial.
- La cuantizacion NVFP4 introduce una degradacion medible frente a BF16 (KLD global 0,0493; ratio de perplejidad 1,0707), mas acusada en chat y multilingue (KLD 0,0587 y 0,0607) que en razonamiento y tools.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto; estos datos deben verificarse en la documentacion de Meta antes de produccion.
- Repo sin descargas ni likes en el momento de la consulta y sin model card propia mas alla del README del empaquetado; el mantenimiento y soporte dependen de un autor individual.
- El drafter DFlash 2 va incluido en el fichero, pero su uso requiere el soporte correspondiente en Basalt; no se documenta su comportamiento fuera de ese motor.

## Enlaces

- Repo de Hugging Face: https://huggingface.co/FahadAlAlawi/Muse-Glimmer-1.5-Basalt-RTX40
- Modelo base NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Drafter DFlash 2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Modelo BF16 de referencia: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Motor Basalt: https://github.com/jesdga95/basalt
- Web de Basalt: https://basaltllm.com
- Dataset de evaluacion: https://huggingface.co/datasets/jesdga/basalt-quality-v2
