# mradermacher/simi-i1-GGUF

## Resumen

simi-i1-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo Stanley03/simi, un modelo de lenguaje de aproximadamente 8.950 millones de parametros (8,95B) publicado bajo licencia Apache 2.0. Las cuantizaciones han sido generadas por mradermacher, un conocido creador de quants de la comunidad, empleando el metodo imatrix (importance matrix) para preservar mejor la calidad en tasas de compresion bajas. El modelo base deriva, segun la propia model card, de Qwen3.5-9B, y esta marcado con las etiquetas heretic, uncensored, decensored y abliterated, lo que indica que ha sido modificado para eliminar los mecanismos de rechazo y censura del modelo original.

El modelo se distribuye exclusivamente en formato GGUF, pensado para su uso con llama.cpp y herramientas compatibles como Ollama o LM Studio, y esta orientado a inferencia local en hardware de consumo. La model card menciona que se trata de un modelo de vision, aunque los ficheros mmproj (proyector multimodal) se alojan en el repositorio estatico separado, no en este. El idioma declarado es unicamente ingles.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo de ~9B en GPUs de consumo con cuantizaciones que van desde ~3,1 GB (IQ1_M) hasta ~7,5 GB (Q6_K), con la advertencia de que las variantes mas agresivas degradan notablemente la calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B, segun license_link de la model card) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_M, IQ2_XXS, IQ2_XS, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, IQ4_NL, Q4_K_M, Q6_K (mas fichero imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Stanley03/simi mas alla de su vinculacion con Qwen3.5-9B, indicada en el enlace de licencia de la model card. Se trata, por tanto, de un transformer decoder-only de aproximadamente 8,95B parametros. Las etiquetas heretic, decensored y abliterated sugieren que el modelo ha pasado por un proceso de abliteracion (eliminacion de direcciones de activacion asociadas al rechazo) y ajuste orientado a eliminar la censura, aunque no se documentan los detalles del dataset ni del procedimiento.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.). Lo unico verificable es el proceso de cuantizacion: mradermacher ha generado quants con imatrix (importance matrix) a partir de un fichero imatrix propio, lo que mejora la preservacion de calidad frente a cuantizaciones estaticas equivalentes en tamano.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte multi-turno.
- Razonamiento y respuesta a instrucciones (el sufijo "i1" en los quants hace referencia al formato de cuantizacion imatrix, no a un modo de razonamiento especifico).
- Capacidad multimodal de vision declarada por el autor de los quants, con ficheros mmproj alojados en el repositorio estatico (mradermacher/simi-GGUF), no en este.
- Comportamiento sin censura (uncensored/abliterated): no aplica rechazos por contenido, lo que permite respuestas directas en dominios que el modelo original filtraria.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Inferencia local en GPU de consumo: con la cuantizacion Q4_K_M (~5,8 GB) el modelo cabe en GPUs de 8 GB VRAM, permitiendo ejecutar un modelo de ~9B en equipos de gama media mediante llama.cpp u Ollama.
- Prototipado de chatbots sin restricciones de contenido: el caracter abliterated lo hace adecuado para entornos de investigacion donde se necesita estudiar el comportamiento del modelo sin capas de rechazo, por ejemplo en analisis de sesgos o red teaming controlado.
- Generacion de texto creativo y narrativa: la ausencia de censura permite explorar generos y tematicas que los modelos alineados rechazan, util en escritura de ficcion y guiones.
- Despliegue en entornos con recursos limitados: las variantes IQ2/IQ3 (3-5 GB) permiten ejecucion en CPU o GPUs con poca VRAM, a costa de menor calidad, para tareas de generacion sencilla.
- Experimentacion academica con cuantizacion: el fichero imatrix incluido permite a investigadores generar sus propias cuantizaciones y estudiar el impacto de la compresion en la calidad.
- Procesamiento de imagenes (si se descargan los mmproj del repo estatico): tareas basicas de descripcion de imagenes o VQA en ingles, aunque la documentacion al respecto es minima.
- Fine-tuning o evaluacion comparativa de modelos abliterated: como punto de referencia para medir diferencias de comportamiento frente al Qwen3.5-9B original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: IQ1_M ~3,1 GB; IQ2_M ~3,8 GB; IQ3_M ~4,6 GB; IQ4_XS ~5,4 GB; Q4_K_M ~5,8 GB; Q6_K ~7,5 GB (mas overhead de contexto y KV cache).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090 para las variantes de mayor calidad; A100/H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, desde GPUs de 6-8 GB con cuantizaciones IQ3/IQ4; las variantes Q6_K requieren ~8-10 GB efectivos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp y cualquier runtime compatible con GGUF. No se indica soporte para vLLM o TGI en formato GGUF nativo.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependeran del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| simi-i1-GGUF (este) | ~8,95B | no disponible | Apache 2.0 | GGUF (i1/imatrix) | Abliterated, vision declarada, solo ingles |
| Stanley03/simi (base) | ~8,95B | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar |
| mradermacher/simi-GGUF | ~8,95B | no disponible | Apache 2.0 | GGUF estatico | Quants estaticos y mmproj del mismo modelo |
| Qwen3.5-9B (referencia) | ~9B | no disponible | Apache 2.0 | safetensors | Modelo original alineado, del que deriva la licencia |

## Limitaciones y advertencias

- Modelo abliterated/uncensored: no aplica rechazos de seguridad, lo que lo hace inadecuado para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo elevado de alucinacion y de generar contenido danino, sesgado o inexacto, especialmente en las cuantizaciones mas agresivas (IQ1, IQ2, Q2_K).
- Idioma limitado al ingles; no se garantiza un rendimiento correcto en castellano u otros idiomas.
- La longitud de contexto no esta documentada; no debe asumirse la del Qwen3.5-9B original sin verificacion.
- La capacidad de vision requiere descargar los ficheros mmproj del repositorio estatico, no incluidos aqui; la documentacion sobre su uso es escasa.
- La licencia Apache 2.0 permite uso comercial, pero el caracter abliterated puede incumplir politicas de plataformas o normativas sectoriales; conviene revisar el caso de uso.
- Cuantizaciones por debajo de Q4 presentan degradacion notable de calidad segun las propias notas del autor ("mostly desperate", "very low quality").
- No hay benchmarks publicados que permitan validar el rendimiento real frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/simi-i1-GGUF
- Modelo base: https://huggingface.co/Stanley03/simi
- Quants estaticos y mmproj: https://huggingface.co/mradermacher/simi-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#simi-i1-GGUF
- Licencia de referencia (Qwen3.5-9B): https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
