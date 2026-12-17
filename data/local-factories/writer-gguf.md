# local-factories/writer-gguf

## Resumen

`local-factories/writer-gguf` es un repositorio de cuantizaciones en formato GGUF del modelo `black-forest-labs/flux-3-image-klein-pup`, publicado por Black Forest Labs bajo licencia Apache 2.0. Segun la model card, ese modelo base es a su vez un fine-tune de `Qwen/Qwen3.5-9B`, por lo que la arquitectura subyacente es un transformer denso de aproximadamente 8.953.803.264 parametros (unos 8,95 mil millones). El repositorio incluye una conversion GGUF completa, dos cuantizaciones de 4 y 3 bits del modelo principal y un proyector multimodal (`mmproj`) cuantizado a Q8_0.

El paquete esta pensado para ejecutar el modelo en entornos con llama.cpp (la conversion se hizo con la etiqueta b11215) sin necesidad de GPU de gran capacidad, reduciendo el peso en disco de los 10,9 GB del repositorio a ficheros de 5,6 GB (Q4_K_M) y 4,6 GB (Q3_K_M). La relevancia practica es la de un artefacto de despliegue: no aporta pesos nuevos ni reentrenamiento, sino una via de inferencia local y cuantizada de un modelo multimodal de ~9B con licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (fine-tune de `Qwen/Qwen3.5-9B`); no se detalla en la model card |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q3_K_M (modelo principal); Q8_0 (proyector multimodal `mmproj`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, tag b11215) |

Ficheros incluidos en el repositorio:

| Fichero | Tamano (bytes) | SHA-256 |
|---|---|---|
| `flux3-writer-Q4_K_M.gguf` | 5.629.109.280 | `2343a3a4300162c1afd3778947601b8f6815b4e57efb827a42164e1ae6cd25a2` |
| `flux3-writer-Q3_K_M.gguf` | 4.623.524.864 | `f22455683f195346e6588f4f582acb23702ad3ed1cce73063f9f57efdb277975` |
| `flux3-writer-mmproj-Q8_0.gguf` | 624.229.696 | `54a993598db2b06fcbd139c50f0d7739d04f82e38d22940c82591a43015ca1fc` |

## Arquitectura y entrenamiento

La model card indica que el modelo base es `black-forest-labs/flux-3-image-klein-pup` (commit `a57899549f8f6f64c6c4d88db30827d496ff76d0`), descrito como un fine-tune de `Qwen/Qwen3.5-9B`. Esto implica una arquitectura transformer densa de ~9B parametros, con un componente multimodal adicional evidenciado por la presencia del fichero `mmproj` (proyector de vision) en el repositorio. No se documentan en la informacion disponible la longitud de contexto nativa, el numero de capas, las dimensiones de atencion ni el vocabulario.

El repositorio no contiene entrenamiento nuevo: la model card afirma explicitamente que "no weights were retrained or merged". El proceso consistio en convertir los pesos originales a GGUF con llama.cpp (tag b11215) y aplicar cuantizaciones de 4 y 3 bits. No se especifican datos de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO u otra fase de alineamiento en el modelo original.

## Capacidades

- Generacion de texto y conversacion multi-turno (el repositorio esta etiquetado como `conversational` y `endpoints_compatible`).
- Capacidad multimodal: la presencia del proyector `mmproj-Q8_0.gguf` indica soporte de entrada de imagenes junto con texto, aunque la model card no detalla las modalidades exactas.
- Ejecucion local en llama.cpp con cuantizaciones de 4 y 3 bits.
- Compatibilidad declarada con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling, agentes, razonamiento multi-paso, modo thinking, audio o idiomas: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en equipos de desarrollo: usar `flux3-writer-Q4_K_M.gguf` con llama.cpp para ejecutar un modelo de ~9B con calidad cercana a la version original en un portatil o estacion de trabajo con GPU consumer, evitando depender de APIs externas.
- Despliegue en entornos con VRAM limitada: la variante Q3_K_M (4,6 GB) permite cargar el modelo en GPUs de 8 GB o incluso en CPU con RAM suficiente, a cambio de una perdida de calidad frente a Q4_K_M.
- Aplicaciones con entrada de imagen: cargando conjuntamente `mmproj-Q8_0.gguf` y el GGUF principal en llama.cpp se habilita el flujo multimodal para tareas de descripcion, analisis o preguntas sobre imagenes.
- Prototipado de asistentes conversacionales: el tag `conversational` y el formato GGUF permiten integrar el modelo en stacks de chat locales (llama.cpp server, bindings de Python) para pruebas de concepto sin coste de API.
- Distribucion reproducible de pesos: los hashes SHA-256 publicados permiten verificar la integridad de los ficheros en pipelines de descarga automatizada o en entornos aislados con control de artefactos.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece Q4_K_M y Q3_K_M del mismo modelo, lo que facilita medir el impacto de la cuantizacion en calidad y velocidad sobre una tarea concreta antes de elegir una variante para produccion.
- Uso comercial bajo licencia permisiva: al ser Apache 2.0, el modelo cuantizado puede incorporarse a productos propietarios siempre que se respeten las obligaciones de atribucion y aviso de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB con Q4_K_M (fichero de 5,6 GB mas overhead de contexto y KV cache) y aproximadamente 5-6 GB con Q3_K_M (fichero de 4,6 GB). El proyector `mmproj` anade unos 0,6 GB si se usa el modo multimodal.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 4080/4070 Ti para Q4_K_M con contexto amplio; RTX 3060/4060 de 8 GB o superiores para Q3_K_M.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o mas con Q3_K_M y en tarjetas de 12 GB o mas con Q4_K_M; tambien es viable en CPU con 8-12 GB de RAM libre usando llama.cpp.
- Opciones de despliegue: llama.cpp (formato nativo, tag b11215), llama.cpp server, bindings de llama-cpp-python y frontends basados en llama.cpp (por ejemplo Ollama, si se importa el GGUF). vLLM y TGI no soportan GGUF de forma nativa en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `local-factories/writer-gguf` | ~8,95B | No disponible | GGUF (Q4_K_M, Q3_K_M) | Apache 2.0 | Cuantizacion de `flux-3-image-klein-pup`, fine-tune de Qwen3.5-9B |
| `Qwen/Qwen3.5-9B` | ~9B | No disponible | Safetensors (original) | Apache 2.0 | Modelo base del fine-tune; sin cuantizar |
| `black-forest-labs/flux-3-image-klein-pup` | ~8,95B | No disponible | Safetensors (original) | Apache 2.0 | Modelo base directo de esta conversion; incluye componente multimodal |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad; deben asumirse los riesgos habituales de un modelo de ~9B sin datos publicados de alineamiento.
- La longitud de contexto y los idiomas soportados no estan disponibles, por lo que no se puede garantizar el comportamiento en contextos largos ni en castellano sin pruebas propias.
- La cuantizacion a 3 y 4 bits introduce degradacion de calidad respecto al modelo original en safetensors; Q3_K_M es especialmente agresiva y puede afectar a tareas de razonamiento o generacion precisa.
- El modelo esta etiquetado como `base_model` de un modelo con componente de imagen (`flux-3-image-klein-pup`); sin el fichero `mmproj` cargado, las capacidades multimodales no estaran disponibles.
- Aunque la licencia es Apache 2.0, la model card aclara que FLUX y Black Forest Labs son marcas registradas y que esta conversion no esta respaldada ni patrocinada por Black Forest Labs ni por el equipo de Qwen; deben respetarse las obligaciones de atribucion y los avisos de LICENSE y NOTICE.
- El repositorio tiene 0 likes y 661 descargas en el momento de la consulta, lo que indica una validacion comunitaria muy limitada; conviene verificar los hashes SHA-256 antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/local-factories/writer-gguf
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-image-klein-pup
- Modelo Qwen subyacente: https://huggingface.co/Qwen/Qwen3.5-9B
- Commit del modelo base citado en la model card: `a57899549f8f6f64c6c4d88db30827d496ff76d0`
- llama.cpp (herramienta de conversion, tag b11215): no se proporciona URL en la informacion disponible
