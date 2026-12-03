# mradermacher/Laguna-S-2.1-Uncensored-Heretic-i1-GGUF

## Resumen

Laguna-S-2.1-Uncensored-Heretic-i1-GGUF es una cuantizacion en formato GGUF del modelo Laguna-S-2.1-Uncensored-Heretic, publicada por el usuario mradermacher, especializado en generar versiones cuantizadas de modelos abiertos para su uso en llama.cpp y entornos de inferencia local. El modelo base, alojado en llmfan46/Laguna-S-2.1-Uncensored-Heretic, es una variante "abliterated" o "decensored" de Laguna-S-2.1, es decir, con las capas de rechazo afinadas mediante tecnicas de abliteracion y heretic para eliminar la censura del modelo original.

El modelo cuenta con aproximadamente 117.560 millones de parametros segun los tensores safetensors del modelo base, lo que lo situa en la categoria de modelos de gran tamano (comparable a un 120B denso o a un MoE de activacion parcial, aunque la informacion disponible no confirma la arquitectura exacta). Esta pensado para conversacion en ingles y se distribuye bajo licencia OpenMDW-1.1.

La relevancia de esta ficha radica en que combina un modelo de gran escala con un proceso de cuantizacion imatrix que permite reducir el peso desde cientos de GB hasta rangos manejables (43-67 GB en las cuantizaciones principales), facilitando su despliegue en hardware de gama alta de consumo o en servidores con varias GPU. El repo ocupa 334,6 GB e incluye numerosas variantes de cuantizacion (Q2_K, IQ3_M, Q4_K_S, entre otras).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer; detalles no publicados en la informacion disponible) |
| Parametros totales | 117.561.977.600 (~117,6 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-IQ3_M, i1-Q4_K_S (principales documentadas); el autor lista tambien Q3_K_M, IQ3_XXS, IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | en (ingles) |
| Licencia | openmdw-1.1 |
| Formato de pesos | GGUF (cuantizaciones imatrix/weighted); el modelo base en safetensors |
| Tamano del repo | 334,6 GB |
| Cuantizaciones principales (tamano) | i1-Q2_K: 43,0 GB; i1-IQ3_M: 51,6 GB; i1-Q4_K_S: 67,0 GB |
| Fichero imatrix | 0,8 GB |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Por el numero de parametros (~117,6 B) y la referencia a transformers y vLLM, se trata de un modelo transformer de gran escala, pero no se confirma si emplea mezcla de expertos (MoE), atencion lineal u otras innovaciones. Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

El aspecto tecnico mas relevante documentado es el proceso de cuantizacion: mradermacher genera cuantizaciones "weighted/imatrix" a partir del modelo base, utilizando un fichero imatrix (0,8 GB) que mejora la calidad de las cuantizaciones de baja precision. El sufijo "i1" indica cuantizacion imatrix de primera generacion. Ademas, el modelo base incorpora tecnicas de abliteracion y "heretic" (etiquetas heretic, uncensored, decensored, abliterated) orientadas a eliminar los comportamientos de rechazo del modelo original.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos multi-turno.
- Modelo "uncensored/abliterated": no aplica los filtros de rechazo tipicos de los modelos alineados, lo que permite respuestas sobre temas que otros modelos rechazan.
- Compatible con vLLM y con el ecosistema transformers, segun las etiquetas del repo.
- Compatible con endpoints (tag endpoints_compatible), lo que facilita su despliegue como servicio.
- Soporte de cuantizacion GGUF para inferencia en CPU/GPU con llama.cpp.
- Capacidades de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteracion comparando sus respuestas con las del modelo original alineado, util para analizar que comportamientos se eliminan y cuales emergen.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que requiera tematicas adultas o controvertidas, donde los modelos alineados suelen rechazar la peticion.
- Despliegue local en servidores con multiples GPU: las cuantizaciones i1-Q4_K_S (67 GB) permiten ejecutar un modelo de ~117 B en configuraciones de 4x24 GB o 2x48 GB, usando llama.cpp.
- Prototipado de asistentes conversacionales en ingles: su naturaleza conversacional y el soporte de endpoints lo hacen adecuado para entornos de prueba donde se prioriza la libertad de respuesta sobre la seguridad.
- Analisis de contenido sensible en entornos controlados: clasificacion o resumen de textos que tratan violencia, contenidos para adultos u otros temas que disparan rechazos en modelos censurados.
- Benchmarking de cuantizaciones: el fichero imatrix y las multiples variantes permiten evaluar la degradacion de perplejidad entre Q2_K, IQ3_M y Q4_K_S en un modelo de gran tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: i1-Q2_K ~43 GB; i1-IQ3_M ~51,6 GB; i1-Q4_K_S ~67 GB (mas overhead de contexto y KV cache).
- Para Q4_K_S se recomienda un minimo de 72-80 GB de VRAM total; valido en 2x A100 40 GB, 2x H100, 4x RTX 4090 (24 GB) o 1x H100 80 GB.
- Para IQ3_M cabe en 2x RTX 4090 (48 GB) con margen ajustado, o en 1x A100 80 GB.
- Para Q2_K puede ejecutarse en 2x RTX 3090/4090 (48 GB) con contexto reducido.
- No cabe en una unica GPU de consumo (RTX 4090 24 GB, RTX 3090 24 GB) en ninguna de las cuantizaciones documentadas.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y servidores compatibles con GGUF; el modelo base admite vLLM y transformers.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Laguna-S-2.1-Uncensored-Heretic-i1-GGUF (este) | ~117,6 B | no disponible | openmdw-1.1 | GGUF | Cuantizacion imatrix de un modelo abliterated |
| Laguna-S-2.1-Uncensored-Heretic (base) | ~117,6 B | no disponible | openmdw-1.1 | safetensors | Modelo original sin cuantizar |
| Laguna-S-2.1 (original, no confirmado) | no disponible | no disponible | no disponible | no disponible | Modelo de referencia antes de abliteracion; datos no disponibles |

No se dispone de informacion suficiente para comparar con alternativas de otros autores de la misma categoria (modelos abliterated de ~100 B). Los datos de rendimiento comparativo no estan publicados en la informacion disponible.

## Limitaciones y advertencias

- Modelo "uncensored/abliterated": no aplica filtros de seguridad, por lo que puede generar contenido danino, ilegal o eticamente problematico. No apto para produccion orientada al publico general sin capas de moderacion externas.
- Riesgo elevado de alucinacion: no se han publicado evaluaciones de fidelidad; al ser una modificacion por abliteracion, la calidad puede degradarse respecto al modelo original.
- Solo soporta ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Licencia OpenMDW-1.1: es necesario revisar sus terminos para uso comercial, ya que no es una licencia permisiva estandar tipo Apache 2.0 o MIT.
- El proceso de abliteracion puede degradar capacidades de razonamiento, codigo o matematicas; no hay benchmarks que lo confirmen o desmientan.
- Las cuantizaciones de baja precision (Q2_K, IQ2) pueden introducir perdida notable de calidad en un modelo de este tamano; se recomienda Q4_K_S o superior para uso serio.
- El repo ocupa 334,6 GB; la descarga y el almacenamiento requieren planificacion.
- Modelo con 0 descargas y 1 like en el momento de la ficha: ecosistema de validacion practicamente inexistente.

## Enlaces

- Repositorio Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/Laguna-S-2.1-Uncensored-Heretic-i1-GGUF
- Modelo base: https://huggingface.co/llmfan46/Laguna-S-2.1-Uncensored-Heretic
- Cuantizaciones estaticas del mismo autor: https://huggingface.co/mradermacher/Laguna-S-2.1-Uncensored-Heretic-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Laguna-S-2.1-Uncensored-Heretic-i1-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
