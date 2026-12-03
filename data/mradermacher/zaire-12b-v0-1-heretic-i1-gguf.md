# mradermacher/Zaire-12B-v0.1-heretic-i1-GGUF

## Resumen

Zaire-12B-v0.1-heretic-i1-GGUF es una cuantizacion en formato GGUF del modelo Zaire-12B-v0.1-heretic, desarrollada por mradermacher. El modelo base, obra de sh0ck0r, es un modelo de lenguaje de aproximadamente 11.900 millones de parametros, afinado para conversacion, roleplay y narrativa adulta, con las capas de alineamiento y rechazo eliminadas mediante tecnicas de abliteration o decensoring. La version i1 emplea cuantizacion con fichero imatrix para preservar mejor la calidad en tamanos reducidos.

El repositorio ofrece un conjunto amplio de cuantizaciones (desde IQ1_S de 3,1 GB hasta Q6_K de 9,9 GB) pensadas para ejecucion local con llama.cpp y derivados. La licencia declarada es Apache 2.0 y el idioma principal es el ingles. El modelo esta etiquetado explicitamente como no apto para todas las audiencias (NSFW, violencia, horror, contenido adulto), por lo que su uso en produccion exige controles de contenido y consideraciones legales en funcion de la jurisdiccion.

Esta ficha se centra en la cuantizacion GGUF publicada por mradermacher; los detalles de arquitectura y entrenamiento del modelo base no estan documentados en la informacion disponible y se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base tipo transformer, no confirmado en la informacion) |
| Parametros totales | 11.907.350.576 (segun safetensors del modelo base) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; tambien disponibles cuantizaciones estaticas en repositorio aparte |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); pesos originales del modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de atencion, numero de capas, dimensiones ocultas) ni el proceso de entrenamiento (volumen de tokens, composicion del dataset, uso de RLHF/DPO). El modelo base se distribuye con la libreria transformers y pesos en safetensors de 11.907.350.576 parametros. La variante "heretic" implica la eliminacion de capas de rechazo y alineamiento de seguridad (abliteration/decensoring), lo que altera el comportamiento del modelo respecto a su version original alineada.

La cuantizacion i1 de mradermacher emplea un fichero imatrix (importance matrix) generado a partir de datos de calibracion, lo que permite asignar bits de forma mas eficiente a los tensores mas sensibles y mejorar la calidad frente a cuantizaciones estaticas del mismo tamano. El repositorio incluye ademas el fichero imatrix (0,1 GB) para que terceros puedan generar sus propias cuantizaciones. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional e instructivo en ingles.
- Roleplay y narrativa de ficcion, incluidos generos adultos, eroticos, de terror y violencia explicita.
- Escritura creativa de formato largo con coherencia conversacional multi-turno.
- Comportamiento "unaligned": no aplica rechazos de seguridad por defecto, lo que permite contenido que modelos alineados bloquearian.
- Soporte de plantilla de chat instruct (etiqueta "instruct" y "conversational").
- Capacidades de vision: la model card menciona que es un modelo de vision y que los ficheros mmproj, si existen, estarian en el repositorio estatico; no se confirma disponibilidad de mmproj en la informacion proporcionada.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking.
- Multilingue: solo ingles declarado.

## Casos de uso

- Roleplay conversacional local: el modelo mantiene personajes y contexto a lo largo de sesiones multi-turno, ejecutable en equipos de consumo con cuantizaciones Q4_K_M (7,5 GB) o IQ4_XS (6,7 GB) en GPUs de 8-12 GB de VRAM.
- Escritura creativa de ficcion adulta: generacion de narrativa explicita sin filtros de rechazo, adecuada para autores que necesitan contenido no censurado en ingles.
- Generacion de guiones de terror y violencia: util en prototipado de videojuegos o narrativa interactiva que requieren tono explicito, con la cuantizacion Q5_K_M (8,6 GB) para mayor fidelidad.
- Investigacion sobre alineamiento y seguridad: estudio del comportamiento de modelos abliterated frente a sus versiones alineadas, comparando respuestas y tasas de rechazo.
- Despliegue en entornos aislados (air-gapped): al ser GGUF y ejecutable con llama.cpp, puede correr sin conexion en estaciones de trabajo con GPU consumer, util para pruebas de contenido sensible en laboratorio.
- Prototipado de chatbots de personaje sin restricciones: integracion en frontends de rol (SillyTavern y similares) mediante API compatible con OpenAI a traves de llama.cpp server o Ollama, usando cuantizaciones IQ3_M (5,8 GB) para latencia baja.
- Evaluacion de cuantizaciones: el fichero imatrix incluido permite generar y comparar cuantizaciones propias para estudiar el impacto de la compresion en la calidad del texto generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto): IQ2_M ~4,5 GB; IQ3_M ~5,8 GB; IQ4_XS ~6,7 GB; Q4_K_M ~7,5 GB; Q5_K_M ~8,6 GB; Q6_K ~9,9 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090 (24 GB) para cuantizaciones altas con contexto largo; A100/H100 solo si se requiere concurrencia o contexto muy extendido.
- Cabe en GPU consumer: si, desde 6 GB de VRAM con IQ2/IQ3 y desde 8-12 GB con Q4/IQ4.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama.cpp server (endpoint compatible con API de OpenAI), text-generation-webui; vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Zaire-12B-v0.1-heretic-i1-GGUF (este) | ~11,9 B | no disponible | GGUF i1 | Apache 2.0 | Cuantizado por mradermacher, orientado a contenido adulto sin alineamiento |
| Zaire-12B-v0.1-heretic (base) | ~11,9 B | no disponible | safetensors | Apache 2.0 | Pesos originales de sh0ck0r |
| Zaire-12B-v0.1-heretic-GGUF (estatico) | ~11,9 B | no disponible | GGUF estatico | Apache 2.0 | Mismo autor, cuantizaciones sin imatrix |
| Otros modelos abliterated de ~12 B | no disponible | no disponible | GGUF | variable | No se dispone de datos comparativos verificables en la informacion |

## Limitaciones y advertencias

- Contenido explicito: el modelo esta disenado para generar material NSFW, violento y adulto; no es apto para menores ni para entornos sin moderacion.
- Alineamiento eliminado: la variante "heretic" no aplica rechazos de seguridad, lo que aumenta el riesgo de contenido danino, ilegal o sensible si se usa sin filtros externos.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad; como todo modelo generativo, puede producir afirmaciones falsas con aparente seguridad.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta verificado y probablemente sea degradado.
- Contexto: la longitud de contexto no esta documentada, lo que impide garantizar ventanas largas en produccion.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales (por ejemplo, legislacion sobre material explicito o violencia); la responsabilidad recae en el desplegador.
- Cuantizaciones de baja calidad: IQ1 e IQ2 degradan notablemente la coherencia; se recomienda IQ4_XS o superior para uso real.
- Vision: la model card sugiere posible soporte de vision via mmproj, pero no se confirma su disponibilidad; no asumir capacidades multimodales sin verificar el repositorio estatico.
- Sin benchmarks: no hay datos publicos de rendimiento que permitan comparar con alternativas de forma objetiva.

## Enlaces

- Repositorio Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/Zaire-12B-v0.1-heretic-i1-GGUF
- Modelo base: https://huggingface.co/sh0ck0r/Zaire-12B-v0.1-heretic
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Zaire-12B-v0.1-heretic-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Zaire-12B-v0.1-heretic-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f
