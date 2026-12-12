# Me-Daniel/Bienenelfe-Mini-5.4GB-GGUF

## Resumen

Bienenelfe-Mini-5.4GB-GGUF es una cuantización GGUF del modelo Aleph-Alpha/Bienenelfe-Mini, un transformer de mezcla de expertos (MoE) desarrollado por Aleph Alpha para alemán e inglés. El modelo original cuenta con 11.924.513.024 parámetros totales y aproximadamente 0.650 millones de parámetros activos por token, lo que lo sitúa en la categoría de modelos MoE de activación dispersa orientados a eficiencia en inferencia. Esta ficha concreta, publicada por el usuario Me-Daniel, reduce el peso a 5.36 GB mediante una receta de cuantización mixta calibrada con importance matrix en ambos idiomas.

La relevancia de esta versión radica en su estrategia de asignación de bits: mantiene atención, experto compartido y embeddings en Q8_0, mientras que los expertos enrutados usan IQ2_S, IQ3_XXS e IQ3_S según la capa, y las proyecciones down de los expertos se codifican en MXFP4. Según el autor, esto produce una divergencia KL un 63% menor que un IQ3_XXS estándar del mismo tamano (5.37 GB) y un 16% menor que un IQ4_XS de 6.57 GB, medido sobre texto reservado en inglés, alemán, código, prosa y conversaciones con tool calling.

El objetivo declarado es ejecutar el modelo en Macs con memoria limitada (8 GB y 16 GB), aprovechando que el modelo original usa solo 2 cabezas KV y atención de ventana deslizante en 40 de sus 50 capas, lo que abarata mucho el coste de contexto. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), arquitectura `bienenelfe1` en llama.cpp |
| Parametros totales | 11.924.513.024 |
| Parametros activos | Aproximadamente 0.65B por token |
| Longitud de contexto | No disponible en la informacion proporcionada (el autor reporta consumo de memoria a 8K y 32K, y margen para mas de 128K en 16 GB) |
| Tipos de cuantizacion | GGUF IQ3_M (mezcla: Q8_0 en atencion, experto compartido y embeddings; IQ2_S, IQ3_XXS e IQ3_S en gate/up de expertos; MXFP4 en down de expertos; routers y norms sin cuantizar) |
| Idiomas soportados | Aleman (de), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (un unico archivo `Bienenelfe-Mini-5.4GB-IQ3_M.gguf`, 5.36 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 11.9B parametros totales y unos 0.65B activos por token. La arquitectura `bienenelfe1` incorpora atencion de ventana deslizante en 40 de las 50 capas y solo 2 cabezas KV, lo que reduce el crecimiento de la cache KV a aproximadamente 0.33 GB por cada 32K tokens. El modelo admite un parametro `reasoning_effort` en la plantilla de chat con valores `none`, `low`, `medium` y `high` (por defecto `high`), lo que sugiere un entrenamiento orientado a razonamiento con niveles de esfuerzo configurables. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

Esta cuantizacion concreta se construyo en tres pasos. Primero, se convirtio el checkpoint FP8 original a BF16 con llama.cpp estándar, verificando coincidencia bit a bit con una decodificacion FP8 independiente. Segundo, se diseno una asignacion de bits por grupos de cinco capas a partir de una lista de precios medida: gate y up en IQ2_S para capas 0-24, IQ3_XXS para 25-44 e IQ3_S para 45-49, mientras atencion, experto compartido y embeddings permanecen en Q8_0. Tercero, las proyecciones down de los expertos se codificaron en MXFP4 con un encoder propio que selecciona la escala de cada bloque para minimizar el error ponderado por importancia, ya que llama.cpp estandar no aplica importance matrix a MXFP4; los bloques resultantes son MXFP4 estandar y se cargan sin modificaciones. La importance matrix se calibro con texto en ingles y aleman, codigo, tool calls y conversaciones renderizadas con la plantilla del propio modelo.

## Capacidades

- Generacion de texto conversacional en aleman e ingles.
- Razonamiento con nivel de esfuerzo configurable mediante `reasoning_effort` en la plantilla de chat.
- Tool calling y function calling, con soporte de plantilla Jinja (`--jinja` en llama-server).
- Generacion de codigo, incluyendo calibracion especifica sobre corpus de codigo.
- Capacidades multilingues limitadas a aleman e ingles.
- Ejecucion local en Apple Silicon mediante llama.cpp, con soporte de la arquitectura `bienenelfe1`.
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Asistente conversacional local en aleman e ingles: el modelo puede mantener conversaciones multi-turno en un Mac de 8 GB o 16 GB gracias a su ventana de contexto barata (0.33 GB de cache KV por 32K tokens), lo que lo hace adecuado para prototipos de asistencia personal sin conexion.
- Experimentacion en investigacion de cuantizacion: el archivo sirve como referencia practica de asignacion de bits por capa y de calibracion con importance matrix bilingue, util para estudiar el impacto de la cuantizacion en la divergencia KL.
- Pruebas de tool calling en local: con `--jinja` y la plantilla del modelo, se pueden validar flujos de llamadas a funciones en un entorno de escritorio sin GPU dedicada, aunque el autor advierte que la medicion de tool calls usa tokens especiales como texto plano.
- Desarrollo de agentes con razonamiento graduado: el parametro `reasoning_effort` permite ajustar el coste computacional por consulta, de `none` a `high`, en pipelines de agentes de varios pasos ejecutados en hardware de consumo.
- Evaluacion comparativa de cuantizaciones: investigadores pueden reproducir las mediciones de KL del autor sobre los mismos conjuntos de texto (Wikipedia en ingles y aleman, codigo, prosa y tool-call chats) para validar la metodologia.
- Despliegue educativo y demos offline: al caber en 5.6 GB de memoria GPU a 8K de contexto, es viable para talleres, demos en portatiles y entornos con presupuesto de memoria ajustado.
- Generacion de codigo asistida en local para tareas ligeras, aprovechando la calibracion sobre corpus de codigo, aunque sin garantias de calidad de produccion.

## Benchmarks y rendimiento

El autor no publica benchmarks de tareas (MMLU, HumanEval, GSM8K u otros). En su lugar, reporta divergencia KL frente a los pesos BF16 originales, medida con llama.cpp b13186 el 12 de diciembre de 2026, sobre 16 fragmentos de 2.048 tokens por conjunto de texto:

| Conjunto de texto | Este archivo (5.36 GB) | IQ3_XXS (5.37 GB) | IQ4_XS (6.57 GB) |
|---|---|---|---|
| Wikipedia en ingles | 0.059 | 0.171 | 0.070 |
| Wikipedia en aleman | 0.063 | 0.156 | 0.074 |
| Codigo | 0.067 | 0.153 | 0.072 |
| Prosa (libros) | 0.056 | 0.159 | 0.066 |
| Tool-call chats | 0.197 | 0.329 | 0.211 |

Resultados adicionales reportados por el autor:

| Metrica | Valor |
|---|---|
| Ratio de KL por fragmento frente a IQ3_XXS (ingles y aleman) | 0.37 (intervalo del 95%: 0.35-0.39) |
| Fragmentos con menor KL que IQ3_XXS | 79 de 80 en los cinco conjuntos |
| Ratio de KL frente a IQ4_XS | 0.84 (0.81-0.88) |
| Pantalla de 24 prompts (respuesta final identica al original) | 21 de 24 |
| Pantalla de 24 prompts (IQ3_XXS) | 15 de 24 |
| Tool calls malformadas | 0 en ambos archivos |
| Generacion en M5 Pro (48 GB) | 103 tokens/s |
| Procesamiento de prompt en M5 Pro (48 GB) | 2.700 tokens/s |
| Generacion de IQ3_XXS en la misma maquina | 114 tokens/s (aproximadamente 10% mas rapido) |

El autor advierte que la divergencia KL mide cercania al modelo original, no precision en tareas, y que la pantalla de 24 prompts es una comprobacion de no regresion, no un benchmark.

## Requisitos de hardware

- Memoria GPU: 5.6 GB a 8K de contexto y 5.9 GB a 32K, segun las sumas de buffers de llama.cpp con flash attention y cache KV en F16.
- Crecimiento de cache KV: aproximadamente 0.33 GB por cada 32K tokens, gracias a las 2 cabezas KV y la ventana deslizante en 40 de 50 capas.
- Mac de 8 GB: macOS asigna por defecto unos 5.7 GB a la GPU, lo que cubre 8K de contexto segun los calculos del autor.
- Mac de 16 GB: los 11.4 GB disponibles dejan margen para mas de 128K de contexto.
- GPU dedicadas: no se proporcionan estimaciones para A100, H100 o RTX 4090 en la informacion disponible; el autor orienta el archivo a Apple Silicon.
- Despliegue: llama.cpp b13186 o superior, con `llama-server -hf Me-Daniel/Bienenelfe-Mini-5.4GB-GGUF --jinja --temp 1.0 --top-p 0.99 --top-k 128`.
- Muestreo recomendado por Aleph Alpha: temperatura 1.0, top-p 0.99, top-k 128.
- Rendimiento medido: 103 tokens/s de generacion y 2.700 tokens/s de procesamiento de prompt en un M5 Pro de 48 GB.
- No se documentan opciones de despliegue con vLLM, TGI u Ollama en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano del archivo | KL (Wikipedia EN) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este archivo (IQ3_M) | 11.9B totales, 0.65B activos | No disponible | 5.36 GB | 0.059 | Apache-2.0 | Hugging Face (Me-Daniel) |
| Aleph-Alpha IQ3_XXS | 11.9B totales, 0.65B activos | No disponible | 5.37 GB | 0.171 | Apache-2.0 | Hugging Face (Aleph-Alpha) |
| Aleph-Alpha IQ4_XS | 11.9B totales, 0.65B activos | No disponible | 6.57 GB | 0.070 | Apache-2.0 | Hugging Face (Aleph-Alpha) |
| Modelo base BF16/FP8 | 11.9B totales, 0.65B activos | No disponible | No disponible | Referencia (0) | Apache-2.0 | Hugging Face (Aleph-Alpha) |

La comparativa se limita a las cuantizaciones del mismo modelo base publicadas por Aleph Alpha, ya que no se dispone de datos de benchmarks de tareas que permitan contrastar con modelos de otros desarrolladores. El autor no proporciona comparaciones con alternativas como otros MoE bilingues de tamano similar.

## Limitaciones y advertencias

- Aleph Alpha declara que Bienenelfe-Mini esta pensado para investigacion y experimentacion, no para despliegue ni uso en produccion; esta restriccion se aplica tambien a esta cuantizacion.
- La divergencia KL mide cercania al modelo original, no precision en tareas; la pantalla de 24 prompts es una comprobacion de no regresion, no un benchmark.
- La medicion de tool-call chats puntua los tokens especiales de la plantilla como texto plano por una limitacion de llama-perplexity, lo que eleva los valores absolutos aunque la comparacion entre archivos se mantiene.
- El idioma esta limitado a aleman e ingles; no se documenta soporte de castellano ni de otros idiomas.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos en la informacion proporcionada, mas alla de los inherentes al modelo base.
- Las cifras de memoria para Macs de 8 GB y 16 GB provienen de sumas de buffers y de los presupuestos por defecto de macOS para la GPU, no de mediciones directas en esos equipos.
- Requiere llama.cpp b13186 o superior por la arquitectura `bienenelfe1`; versiones anteriores no cargaran el archivo.
- El archivo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente.
- La licencia Apache-2.0 permite uso comercial, pero la recomendacion del autor del modelo base de no usar en produccion debe tenerse en cuenta como advertencia operativa.

## Enlaces

- Repositorio de esta cuantizacion: https://huggingface.co/Me-Daniel/Bienenelfe-Mini-5.4GB-GGUF
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini
- Cuantizaciones oficiales de Aleph Alpha: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini-GGUF
- SHA-256 del archivo: `7564d2ba49b6c6147fb4f44092cce8b5207d9a23fc12286272eb3169df087b81`
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
