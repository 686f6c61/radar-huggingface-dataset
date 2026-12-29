# dakeldani/qwen4-35b-a3b-filibustero-FP8

## Resumen

dakeldani/qwen4-35b-a3b-filibustero-FP8 es una cuantizacion en FP8 del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario dakeldani en Hugging Face. Se distribuye como un repositorio de 93,2 GB con pesos en formato safetensors, etiquetado para transformers y con soporte de pipeline image-text-to-text, lo que indica que el modelo base es multimodal. El sufijo A3B y la arquitectura qwen4_moe apuntan a un diseno de mezcla de expertos con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, aunque estos datos no estan verificados en la informacion disponible.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: el repositorio tiene 0 descargas y 0 likes, fue creado y actualizado el 2026-12-28 con apenas 17 segundos de diferencia, y el acceso es restringido (gated), por lo que requiere aceptar condiciones en Hugging Face antes de descargarlo. Ademas, el recuento de parametros no esta verificado y no se deben inferir tamanos de pesos ni requisitos de VRAM a partir de el.

La licencia declarada es Apache 2.0, lo que en principio permite uso comercial, pero al tratarse de una cuantizacion de terceros sin model card detallada ni datos de evaluacion, no hay evidencia publicada de que la cuantizacion FP8 preserve las capacidades del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (mezcla de expertos, segun tag del repositorio); no disponible en detalle |
| Parametros totales | no disponible (el nombre sugiere ~35B, sin verificar) |
| Parametros activos | no disponible (el nombre sugiere ~3B, sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible solo indica que el modelo pertenece a la familia qwen4_moe y que el modelo base es Qwen/Qwen4-35B-A3B. El tag image-text-to-text sugiere que el modelo base procesa imagenes y texto, aunque no se detalla el codificador visual ni el mecanismo de fusion multimodal. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal.

Respecto a la cuantizacion, el repositorio aplica FP8 a un modelo MoE de aproximadamente 93,2 GB de peso en disco. No se especifica si la cuantizacion es peso-solo o peso-y-activacion, ni que capas se han dejado en mayor precision. Tampoco hay informacion sobre el proceso de calibracion ni sobre la perdida de calidad respecto al modelo base.

## Capacidades

- Generacion de texto conversacional, segun el tag conversational y el pipeline text-generation.
- Procesamiento de imagen y texto (image-text-to-text), segun los tags del repositorio; no se detallan tareas concretas como VQA, OCR o grounding.
- Mezcla de expertos (MoE), lo que en principio reduce el coste computacional por token frente a un modelo denso del mismo tamano total.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas no esta informado).
- Modo de razonamiento explicito con etiquetas think: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Evaluacion interna de cuantizaciones FP8 en modelos MoE: comparar la salida de esta version con Qwen/Qwen4-35B-A3B en un conjunto de prompts propio para medir la degradacion introducida por la cuantizacion antes de adoptarla.
- Prototipado multimodal en laboratorio: usar el pipeline image-text-to-text para probar descripciones de imagenes o preguntas sobre capturas en entornos de investigacion donde no se requiere SLA de produccion.
- Experimentos de inferencia con transformers: al estar etiquetado para la libreria transformers, sirve como banco de pruebas para medir consumo de VRAM y latencia de un MoE de ~35B en FP8 con la version concreta de la libreria.
- Generacion de texto conversacional en entornos controlados: sesiones de chat internas para validar la calidad del modelo antes de decidir si se despliega una version no cuantizada.
- Comparativa de formatos de pesos: integrar este checkpoint en un estudio que compare FP8 frente a GGUF o safetensors en BF16 sobre el mismo modelo base, midiendo perplejidad y throughput.
- Base para ajuste fino o destilacion experimental: partir de los pesos FP8 como punto de partida en pipelines de investigacion que estudian el efecto de la cuantizacion en el ajuste posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales, ni comparaciones con el modelo base en BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 93,2 GB en disco en FP8; como referencia orientativa, un checkpoint de ese tamano no cabe en GPU de consumo de 24 GB sin tecnicas de offload o cuantizacion adicional, pero esta estimacion no debe tomarse como dato verificado.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del repositorio, el despliegue en FP8 requeriria GPUs de centro de datos con memoria agregada suficiente (varias A100/H100 o equivalentes), extremo no confirmado.
- Cabe en GPU de consumo: no confirmado; con 93,2 GB de pesos en disco, no es esperable que quepa en una RTX 4090 de 24 GB sin cuantizacion adicional.
- Opciones de despliegue: transformers (etiqueta oficial del repositorio). vLLM, llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dakeldani/qwen4-35b-a3b-filibustero-FP8 | no verificado (~35B totales / ~3B activos segun nombre) | no disponible | sin benchmarks publicados | apache-2.0 | gated, 0 descargas, 0 likes |
| Qwen/Qwen4-35B-A3B (modelo base) | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | referenciado como base_model |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion posible con los datos aportados es frente al modelo base, del que no se incluyen especificaciones ni resultados. No hay informacion suficiente para comparar con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Repositorio sin traccion: 0 descargas y 0 likes, creado y actualizado el mismo dia, lo que impide considerarlo validado por la comunidad.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face para descargar los pesos, lo que anade friccion a cualquier pipeline automatizado.
- Recuento de parametros sin verificar: el autor de la informacion advierte explicitamente de que no se infieran tamanos de pesos ni VRAM a partir del recuento; las cifras 35B y 3B provienen solo del nombre del repositorio.
- Sin model card tecnica: no hay datos de entrenamiento, calibracion de la cuantizacion, capas cuantizadas ni evaluacion de la perdida de calidad frente al modelo base.
- Riesgo de alucinacion: no evaluado; al ser una cuantizacion FP8 de terceros sin benchmarks, no hay evidencia de que el comportamiento del modelo base se mantenga.
- Idiomas no informados: no se puede garantizar el soporte de castellano ni de otros idiomas.
- Licencia: se declara apache-2.0, pero conviene verificar que la licencia del modelo base Qwen/Qwen4-35B-A3B sea compatible y que la cuantizacion cumpla sus terminos antes de uso comercial.
- Uso en produccion: no recomendado sin una evaluacion propia de calidad, latencia y consumo de memoria, dado que no existen datos publicados de rendimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dakeldani/qwen4-35b-a3b-filibustero-FP8
- Modelo base referenciado: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repositorios de codigo o demos) en la informacion proporcionada.
