# mradermacher/Liax-Kryos-1.1-35B-A3B-i1-GGUF

## Resumen

Liax-Kryos-1.1-35B-A3B-i1-GGUF es la coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base ReXyleria/Liax-Kryos-1.1-35B-A3B, un modelo de lenguaje de tipo Mixture of Experts (MoE) con arquitectura Qwen4 (segun las etiquetas del repositorio) orientado a roleplay, companion, escritura creativa y razonamiento. El repositorio recoge variantes cuantizadas con imatrix (metodo i1) en el rango que va desde IQ1_S (20,1 GB) hasta Q6_K (51,8 GB), ademas del fichero imatrix para generar cuantizaciones propias.

El modelo base ha sido sometido a un proceso de *abliteration* (eliminacion de la capa de rechazo) segun las etiquetas declaradas, y esta pensado para conversacion multi-turno con enfasis en personajes y narrativa. Su interes practico radica en que las cuantizaciones i1 permiten ejecutar un modelo de 56,4 mil millones de parametros totales con unos 3 mil millones activos en GPU de consumo, algo que a precision completa (unos 112 GB en BF16) resulta inviable fuera de servidores de alta gama.

El repositorio suma 7.048 descargas y ocupa 687,6 GB en total, lo que incluye todos los ficheros cuantizados. La licencia declarada es Apache 2.0. No se han publicado resultados de benchmarks ni especificaciones detalladas de la model card en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (etiquetas qwen4, qwen4_moe) |
| Parametros totales | 56.376.690.560 |
| Parametros activos | 3B (segun la denominacion 35B-A3B del nombre del modelo; no confirmado en la documentacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (todas i1) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado con imatrix); el modelo base en formato Transformers/HuggingFace |

## Arquitectura y entrenamiento

El modelo base utiliza una arquitectura MoE de la familia Qwen4, con 56,4 mil millones de parametros totales y una denominacion que sugiere 3 mil millones de parametros activos por token. No se dispone de detalles oficiales sobre el numero de expertos, la distribucion de capas, la longitud de contexto ni el proceso de entrenamiento (numero de tokens, composicion del dataset, si hubo RLHF o DPO). Las etiquetas del repositorio indican finetuning para roleplay, companion, creative-writing y reasoning, y un proceso de abliteration que elimina la capa de rechazo del modelo.

La contribucion concreta de este repositorio es la cuantizacion con imatrix (metodo i1) sobre el modelo base, que permite generar cuantizaciones de 1 a 6 bits con menor perdida de calidad que las cuantizaciones estaticas equivalentes. El fichero imatrix (0,5 GB) se incluye para permitir al usuario crear cuantizaciones propias. La model card senala que se trata de un modelo con capacidad de vision y que los ficheros mmproj, si existen, se encuentran en el repositorio estatico (`mradermacher/Liax-Kryos-1.1-35B-A3B-GGUF`).

## Capacidades

- Generacion de texto en chino e ingles, con enfasis en roleplay y companion (conversacion con personajes).
- Escritura creativa: narrativa, dialogo y generacion de ficcion.
- Razonamiento segun la etiqueta *reasoning* del repositorio y el proceso de abliteration, aunque no se documentan modos de pensamiento explicitos.
- Conversacion multi-turno con roleplay y sesgo hacia interacciones sin restricciones de rechazo (comportamiento derivado de la abliteration).
- No se documenta soporte de tool calling, function calling, agentes ni capacidades multilingues mas alla de chino e ingles.
- Capacidad de vision anunciada en la model card del cuantizador (ficheros mmproj en el repositorio estatico), sin confirmacion de detalles.

## Casos de uso

- Aplicaciones de companion y chat de personajes: el modelo esta afinado para roleplay y companion, de modo que se puede desplegar en aplicaciones de conversacion con personajes persistentes, con la cautela de la abliteration que se detalla mas adelante.
- Escritura creativa asistida: generacion de dialogos, tramas y narrativa en chino e ingles, aprovechando el finetuning orientado a creative-writing.
- Prototipado local en GPU de consumo: las cuantizaciones de 4 a 5 bits (35 a 42 GB) permiten ejecutar un MoE de 56B totales en equipos con 48 GB de VRAM, o de 3 a 4 bits en configuraciones con descarga parcial a RAM.
- Servicios de chat desplegados con llama.cpp o Ollama: el formato GGUF esta pensado para estos motores; los ficheros Q4_K_M (36,7 GB) y Q5_K_M (41,6 GB) ofrecen el equilibrio recomendado por el cuantizador.
- Investigacion sobre abliteration: el modelo permite estudiar el impacto de la eliminacion de la capa de rechazo en un MoE y comparar cuantizaciones en distintas precisiones.
- Generacion de contenido narrativo volumétrico: con 36-42 GB de pesos y carga parcial en GPU, se pueden generar textos largos por lotes sin necesidad de infraestructura de servidor.
- Bases para finetuning ligero o LoRA en entornos con recursos limitados, partiendo de cuantizaciones de menor tamano o del modelo base en Transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia (aproximada segun tamano del fichero): IQ1_S ~20,1 GB; IQ2_M ~24,4 GB; IQ3_M ~28,2 GB; IQ4_XS ~31,6 GB; Q4_K_M ~36,7 GB; Q4_K_S ~35,3 GB; Q5_K_M ~41,6 GB; Q6_K ~51,8 GB. Hay que sumar el espacio de contexto KV cache.
- Modelo completo en BF16: unos 112 GB, fuera del alcance de GPU de consumo.
- GPU recomendadas: A100 80GB y H100 80GB para todas las cuantizaciones; RTX 4090 (24 GB) o RTX 5090 (32 GB) solo para cuantizaciones de 1 a 3 bits con solapamiento a RAM, de calidad reducida; RTX A6000 / L40S (48 GB) permiten Q4_K_S o Q4_K_M.
- Despliegue: llama.cpp y Ollama son los motores naturales para GGUF; tambien es posible usar multiples ficheros partidos concatenados (ver README de TheBloke citado en la model card). vLLM y TGI estan orientados al modelo base en Transformers, no a GGUF.
- Latencia y throughput: no disponibles; dependen del motor, la cuantizacion y el numero de capas descargadas a RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Liax-Kryos-1.1-35B-A3B-i1-GGUF (este) | 56,4B totales (3B activos) | no disponible | apache-2.0 | GGUF i1 | Cuantizaciones imatrix de 1 a 6 bits |
| Liax-Kryos-1.1-35B-A3B (base) | 56,4B totales | no disponible | apache-2.0 | Transformers/HF | Modelo original de ReXyleria, sin cuantizar |
| Liax-Kryos-1.1-35B-A3B-GGUF (estaticas) | 56,4B totales | no disponible | apache-2.0 | GGUF estatico | Cuantizaciones sin imatrix del mismo cuantizador |
| Modelos Qwen4 MoE comparables | no disponible | no disponible | no disponible | no disponible | No hay datos de comparacion en la informacion proporcionada |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion disponible para la categoria roleplay/companion con abliteration.

## Limitaciones y advertencias

- La abliteration elimina la capa de rechazo: el modelo puede generar contenido inapropiado, danino o no seguro sin filtros. Requiere moderacion externa obligatoria en produccion.
- Idioma limitado a chino e ingles; el rendimiento en castellano no esta documentado y es probable que sea deficiente sin finetuning.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados que midan fiabilidad factual.
- Las cuantizaciones de 1 a 2 bits tienen calidad muy baja (el propio autor advierte "for the desperate" y "very low quality" en IQ1_S e IQ2_K_S), con perdida notable de coherencia.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y sus datos de entrenamiento no estan documentados, lo que dificulta evaluar riesgos derivados de los datos.
- Tamano de contexto no disponible; no se puede garantizar el comportamiento en conversaciones largas.
- La etiqueta *vision* en la model card del cuantizador no esta confirmada para el modelo base; los ficheros mmproj deben buscarse en el repositorio estatico.
- El repositorio ocupa 687,6 GB en total; descargar solo los ficheros necesarios.

## Enlaces

- Hugging Face (cuantizaciones i1): https://huggingface.co/mradermacher/Liax-Kryos-1.1-35B-A3B-i1-GGUF
- Modelo base: https://huggingface.co/ReXyleria/Liax-Kryos-1.1-35B-A3B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Liax-Kryos-1.1-35B-A3B-GGUF
- Vista de descargas: https://hf.tst.eu/model#Liax-Kryos-1.1-35B-A3B-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
