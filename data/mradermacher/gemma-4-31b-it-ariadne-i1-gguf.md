# mradermacher/gemma-4-31B-it-ariadne-i1-GGUF

## Resumen

`mradermacher/gemma-4-31B-it-ariadne-i1-GGUF` es una coleccion de cuantizaciones GGUF (estaticas e imatrix) del modelo `slashreboot/gemma-4-31B-it-ariadne`, un checkpoint derivado de Gemma 4 de 31B en version instruct, editado a nivel de pesos para mitigar el bucle de repeticion (repetition loop). El trabajo de cuantizacion lo firma mradermacher, autor habitual de repositorios GGUF en Hugging Face, y los pesos completos del modelo base suman 30.697.345.596 parametros.

La relevancia de esta ficha es practica: permite ejecutar un modelo de 31B con capacidades multimodales (el autor lo etiqueta como vision model) en hardware de consumo o en servidores modestos mediante llama.cpp y derivados, eligiendo entre 26 variantes de cuantizacion que van de 7,3 GB (IQ1_S) a 25,3 GB (Q6_K). El repositorio ocupa 334,8 GB en total, lo que refleja la suma de todas las variantes mas los ficheros intermedios.

El modelo base esta publicado bajo licencia Apache 2.0 segun los metadatos del Hub, con enlace a la licencia de Gemma 4 de Google, y esta orientado a investigacion sobre edicion de pesos y comportamiento conversacional. No se dispone de informacion sobre arquitectura interna, longitud de contexto ni datos de entrenamiento en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como `gemma4`; transformer, detalles no publicados en la informacion disponible) |
| Parametros totales | 30.697.345.596 (aprox. 31B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix) |
| Idiomas soportados | en (ingles, segun la model card) |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |
| Tamano del repositorio | 334,8 GB (todas las variantes) |
| Descargas / likes | 5.128 descargas, 1 like |
| Fecha de creacion | 2026-12-16 |

## Arquitectura y entrenamiento

No se han publicado detalles de arquitectura en la informacion disponible. Los metadatos identifican el modelo como `gemma4` y la model card lo describe como un modelo de vision, lo que implica un codificador visual acoplado, pero no se especifica el tipo de bloque, el mecanismo de atencion, la dimension del estado oculto ni el numero de capas.

Tampoco hay informacion sobre el proceso de entrenamiento del modelo base: numero de tokens, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineacion. Lo unico documentado es la naturaleza de la edicion: el checkpoint `slashreboot/gemma-4-31B-it-ariadne` se presenta como un `weight-edit` / `model-editing` dirigido a corregir el `repetition-loop`, es decir, la tendencia del modelo a entrar en bucles de repeticion en generacion. Las cuantizaciones i1 de mradermacher se generan con fichero imatrix (importancia de pesos calculada sobre un corpus de calibracion), lo que mejora la calidad frente a cuantizaciones estaticas del mismo tamano, especialmente en rangos bajos (IQ2, IQ3).

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat (`conversational`).
- Capacidades multimodales de vision: el autor indica explicitamente que es un modelo de vision; los ficheros `mmproj` necesarios para el proyector visual se alojan en el repositorio estatico `mradermacher/gemma-4-31B-it-ariadne-GGUF`.
- Comportamiento corregido frente a bucles de repeticion gracias a la edicion de pesos del modelo base.
- Soporte de cuantizacion agresiva hasta IQ1/IQ2, lo que permite ejecucion en equipos con poca VRAM o RAM.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags), lo que sugiere uso con servidores de inferencia tipo TGI o vLLM en formato original, y con llama.cpp en formato GGUF.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento en la informacion disponible.
- No se documentan capacidades multilingues mas alla del ingles.

## Casos de uso

- Ejecucion local en estacion de trabajo con GPU de consumo: usar la variante `i1-Q4_K_M` (18,8 GB) o `i1-IQ4_XS` (16,8 GB) en una RTX 4090 de 24 GB o en una RTX 3090, aprovechando que el modelo cabe completo en VRAM con contexto moderado.
- Despliegue en portatil o equipo con 16 GB de RAM/VRAM: emplear `i1-IQ3_S` (13,9 GB) o `i1-Q3_K_M` (15,4 GB) para tareas de chat y analisis de documentos en ingles, aceptando cierta perdida de calidad.
- Investigacion sobre edicion de pesos y bucles de repeticion: comparar la salida del modelo editado (`ariadne`) frente al Gemma 4 base en prompts propensos a repeticion, usando las variantes Q4_K_M y Q6_K para aislar el efecto de la cuantizacion.
- Analisis de imagenes con modelo local: cargar el `mmproj` del repositorio estatico junto con una cuantizacion Q4 o Q5 para hacer descripcion de imagenes, extraccion de texto o preguntas visuales sin enviar datos a la nube.
- Servidor de inferencia interno con llama.cpp (`llama-server`): exponer una API compatible con OpenAI para un equipo pequeno, eligiendo Q4_K_M por su equilibrio tamano/velocidad/calidad segun la propia model card.
- Evaluacion comparativa de cuantizaciones: usar el fichero `imatrix` (0,1 GB) para generar cuantizaciones propias adaptadas a un dominio concreto y medir perplejidad frente a las variantes publicadas.
- Prototipado de asistentes conversacionales en ingles: aprovechar el ajuste instruct y la correccion de bucles para dialogos multi-turno en entornos de desarrollo, con la advertencia de que no hay datos de contexto maximo publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (segun tamano de fichero GGUF, mas overhead de contexto y KV cache):
  - IQ1_S: 7,3 GB
  - IQ2_M: 11,0 GB
  - IQ3_S: 13,9 GB
  - Q3_K_M: 15,4 GB
  - IQ4_XS: 16,8 GB
  - Q4_K_M: 18,8 GB
  - Q5_K_M: 21,9 GB
  - Q6_K: 25,3 GB
- GPU recomendadas: no hay recomendaciones oficiales en la informacion disponible. Por tamano, Q4_K_M (18,8 GB) encaja en RTX 4090, RTX 3090, RTX 4080 Super (16 GB no alcanza para Q4_K_M completo; si para IQ3_S o IQ4_XS con offload parcial). Para Q6_K (25,3 GB) se necesita A100 40 GB, H100 o dos GPU de 24 GB.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones Q4 o inferiores; en GPU de 16 GB con IQ3_S o IQ4_XS y contexto reducido; en GPU de 12 GB solo con IQ2 o IQ1, con calidad degradada.
- Opciones de despliegue: llama.cpp, llama-server, Ollama (importando el GGUF), LM Studio, y cualquier runtime compatible con GGUF. Para el modelo sin cuantizar en safetensors, transformers con aceleracion adecuada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `mradermacher/gemma-4-31B-it-ariadne-i1-GGUF` | 30,7B | no disponible | GGUF (i1, imatrix) | apache-2.0 | Cuantizaciones i1 con imatrix; modelo editado contra repetition loop; vision |
| `mradermacher/gemma-4-31B-it-ariadne-GGUF` | 30,7B | no disponible | GGUF (estaticas) | apache-2.0 | Mismo modelo base, cuantizaciones estaticas; aloja los `mmproj` |
| `slashreboot/gemma-4-31B-it-ariadne` | 30,7B | no disponible | safetensors | apache-2.0 | Modelo base sin cuantizar |
| Gemma 4 31B-it (original) | ~31B | no disponible | safetensors / GGUF | licencia Gemma 4 | Referencia sin edicion de pesos; no se dispone de datos comparativos en la informacion |

No se dispone de datos de benchmarks que permitan comparar rendimiento numerico con alternativas.

## Limitaciones y advertencias

- Idioma: la model card declara unicamente ingles (`en`); el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto desconocida: no hay dato publicado, por lo que no se puede planificar el uso en tareas de contexto largo sin pruebas previas.
- Cuantizaciones muy bajas (IQ1_S, IQ1_M, IQ2_XXS, Q2_K_S) degradan notablemente la calidad; la propia model card las etiqueta como "for the desperate" o "very low quality". No son aptas para produccion.
- Modelo editado a nivel de pesos: la edicion contra bucles de repeticion puede introducir efectos secundarios no medidos en otras capacidades; no hay evaluaciones publicadas que lo descarten.
- Riesgo de alucinacion: no hay datos de evaluacion de fidelidad; como cualquier modelo generativo instruct, puede inventar hechos.
- Licencia: los metadatos indican Apache 2.0, pero el enlace apunta a la licencia de Gemma 4 de Google. Conviene verificar los terminos aplicables antes de uso comercial, ya que la combinacion de ambas referencias puede generar ambiguedad.
- Vision: para usar la parte multimodal hay que descargar el `mmproj` desde el repositorio estatico; el repositorio i1 no lo incluye.
- Repositorio muy grande (334,8 GB): descargar solo los ficheros necesarios, no el repo completo.
- Sin datos de tool calling ni agentes: no asumir soporte de function calling sin validarlo empiricamente.
- Fecha de creacion futura en los metadatos (2026-12-16): tratar las fechas del Hub con cautela.

## Enlaces

- Repositorio principal: https://huggingface.co/mradermacher/gemma-4-31B-it-ariadne-i1-GGUF
- Repositorio de cuantizaciones estaticas (incluye `mmproj`): https://huggingface.co/mradermacher/gemma-4-31B-it-ariadne-GGUF
- Modelo base: https://huggingface.co/slashreboot/gemma-4-31B-it-ariadne
- Pagina de descargas del autor: https://hf.tst.eu/model#gemma-4-31B-it-ariadne-i1-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplejidad por cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
