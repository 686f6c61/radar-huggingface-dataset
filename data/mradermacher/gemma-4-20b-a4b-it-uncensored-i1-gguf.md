# mradermacher/Gemma-4-20B-A4B-it-Uncensored-i1-GGUF

## Resumen

Gemma-4-20B-A4B-it-Uncensored-i1-GGUF es una cuantizacion GGUF del modelo Nitral-AI/Gemma-4-20B-A4B-it-Uncensored, publicada por mradermacher. Se trata de una variante de la familia Gemma 4 con arquitectura de mezcla de expertos (MoE), en la que se ha aplicado poda de expertos (REAP) y un proceso de "abliteration" mediante Heretic para eliminar los mecanismos de rechazo del modelo original. El resultado es un modelo conversacional sin censura, con capacidad de vision y aproximadamente 19.500 millones de parametros totales.

El modelo base parte de Gemma 4 20B-A4B, una arquitectura MoE con unos 4.000 millones de parametros activos por token (de ahi el sufijo A4B), lo que permite un rendimiento cercano a modelos densos de mayor tamano con un coste de inferencia notablemente inferior. La variante de Nitral-AI incorpora ademas poda de expertos para reducir el numero total de parametros y un tratamiento Heretic para eliminar respuestas de rechazo, orientando el modelo a usos donde el filtrado estandar resulta limitante.

Esta publicacion concreta es relevante porque ofrece el modelo en formato GGUF con cuantizaciones ponderadas mediante imatrix, lo que permite ejecutarlo en hardware de consumo con llama.cpp y derivados. El repositorio incluye un rango amplio de cuantizaciones desde IQ1_S (6,6 GB) hasta Q6_K (17,6 GB), ademas del fichero imatrix para generar cuantizaciones propias. La licencia Apache 2.0 facilita el uso comercial, aunque la naturaleza "uncensored" exige evaluacion cuidadosa antes de desplegarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), poda de expertos (REAP) |
| Parametros totales | 19.520.941.406 (aprox. 19,5 B) |
| Parametros activos | no disponible (el sufijo A4B sugiere ~4 B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (todas i1/imatrix) |
| Idiomas soportados | en (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 20B-A4B, un transformer con mezcla de expertos que activa aproximadamente 4.000 millones de parametros por token sobre un total cercano a 20.000 millones. Sobre esta base, Nitral-AI aplico poda de expertos mediante la tecnica REAP (Router-weighted Expert Activation Pruning), que elimina expertos poco utilizados para reducir el tamano total manteniendo el comportamiento del modelo. Posteriormente se aplico un proceso Heretic de "abliteration", una tecnica de modificacion de pesos orientada a suprimir las respuestas de rechazo del modelo alineado original.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base. Tampoco se especifican innovaciones de decodificacion o atencion mas alla de lo implicito en la arquitectura Gemma 4. La cuantizacion de mradermacher utiliza calibracion imatrix (importancia matricial) para mejorar la calidad de las cuantizaciones de baja precision, especialmente en los rangos IQ.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Capacidad de vision (etiqueta "vision" en la model card), lo que permite procesar imagenes ademas de texto.
- Razonamiento y respuesta a instrucciones en modo chat ("it" en el nombre).
- Comportamiento sin censura: el proceso Heretic elimina los rechazos del modelo alineado, permitiendo respuestas sobre temas que el modelo original declinaria.
- Soporte de tool calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion disponible.
- Multilingue: la model card solo declara ingles ("en"); el soporte de otros idiomas no esta confirmado.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como varia el comportamiento al eliminar los mecanismos de rechazo, comparando respuestas con el modelo base alineado en experimentos controlados.
- Generacion creativa sin restricciones tematicas: util para escritura de ficcion, guiones o narrativa que aborde temas sensibles que los modelos alineados suelen evitar, con revision humana posterior.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_M (13,1 GB) o IQ4_XS (10,9 GB) permiten ejecutar el modelo en GPUs de consumo con 16-24 GB de VRAM mediante llama.cpp u Ollama.
- Procesamiento de documentos con imagenes: gracias a su capacidad de vision, puede extraer y resumir informacion de capturas, diagramas o documentos escaneados en flujos locales.
- Prototipado rapido de asistentes conversacionales: la licencia Apache 2.0 y el formato GGUF facilitan integrar el modelo en entornos de desarrollo sin dependencias de API externas.
- Analisis de contenido sensible en entornos de investigacion: permite procesar y clasificar texto potencialmente conflictivo sin que el modelo rechace la tarea, siempre con las salvaguardas adecuadas.
- Generacion de datos sinteticos para entrenamiento: puede producir corpus diversos sobre tematicas amplias para experimentos de destilacion o aumento de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: IQ1_S ~6,6 GB; IQ2_M ~8,2 GB; IQ3_S ~9,6 GB; IQ4_XS ~10,9 GB; Q4_K_M ~13,1 GB; Q5_K_M ~14,9 GB; Q6_K ~17,6 GB (tamanos de fichero; la VRAM necesaria es algo superior por el contexto y el overhead).
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones Q4-Q6 con contexto amplio; RTX 4080/4070 Ti (16 GB) para IQ4_XS o Q4_K_S; A100/H100 para despliegues de mayor concurrencia o precision superior.
- Cabe en GPU de consumo: si, en tarjetas de 12-24 GB con cuantizaciones IQ3 a Q5; las cuantizaciones IQ1-IQ2 caben en 8 GB con perdida notable de calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y otros frontends compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa para este modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-4-20B-A4B-it-Uncensored-i1-GGUF (este) | ~19,5 B (MoE, ~4 B activos) | no disponible | Apache 2.0 | GGUF | Sin censura, vision, cuantizado con imatrix |
| Nitral-AI/Gemma-4-20B-A4B-it-Uncensored | ~19,5 B (MoE) | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar del que deriva este |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | ~30 B (MoE, ~3 B activos) | no disponible | no disponible | GGUF | Alternativa abliterated de otra familia, mayor tamano total |
| Gemma 4 20B-A4B-it (original) | ~19,5 B (MoE) | no disponible | Gemma license | safetensors | Version alineada con rechazos, sin poda Heretic |

## Limitaciones y advertencias

- Modelo sin censura: el proceso Heretic elimina los rechazos, por lo que puede generar contenido ofensivo, peligroso o ilegal. Requiere filtros y supervision propios antes de cualquier despliegue publico.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede inventar hechos, citas o referencias; la ausencia de alineacion puede agravar la confianza en respuestas incorrectas.
- Idiomas: la model card solo declara ingles; el rendimiento en castellano u otros idiomas no esta verificado y probablemente sea inferior.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible; conviene verificarla antes de disenar flujos con ventanas largas.
- La poda de expertos (REAP) puede degradar capacidades especificas respecto al modelo original; no hay evaluaciones publicadas que cuantifiquen esta perdida.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal sobre el contenido generado recae en el desplegador.
- Cuantizaciones por debajo de IQ3 sufren perdida de calidad significativa segun las propias notas del autor.
- No se confirma soporte de tool calling ni de razonamiento multi-paso; verificar empiricamente antes de integrarlo en pipelines de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mradermacher/Gemma-4-20B-A4B-it-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/Nitral-AI/Gemma-4-20B-A4B-it-Uncensored
- Cuantizaciones estaticas del mismo autor: https://huggingface.co/mradermacher/Gemma-4-20B-A4B-it-Uncensored-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Gemma-4-20B-A4B-it-Uncensored-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Perfil del autor en GitHub: https://github.com/mradermacher
