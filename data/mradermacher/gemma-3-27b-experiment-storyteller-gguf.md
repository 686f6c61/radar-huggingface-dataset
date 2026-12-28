# mradermacher/gemma-3-27b-experiment-storyteller-GGUF

## Resumen

`mradermacher/gemma-3-27b-experiment-storyteller-GGUF` es la coleccion de cuantizaciones estaticas en formato GGUF de un ajuste fino experimental del modelo Gemma 3 de 27.000 millones de parametros, publicado por el usuario ToastyPigeon bajo el nombre `gemma-3-27b-experiment-storyteller`. El autor de las cuantizaciones es mradermacher, que redistribuye el modelo en diez variantes de precision (desde Q2_K hasta Q8_0) para su uso con llama.cpp y entornos compatibles con GGUF.

El modelo esta orientado a la generacion de narrativa y conversacion en ingles, segun indican el identificador "storyteller" y la etiqueta `conversational` del repositorio. El repositorio de cuantizaciones tiene un tamano de 186,7 GB y acumula 303 descargas y 0 "likes" en el momento de la consulta, lo que indica un uso muy limitado dentro del ecosistema.

Su relevancia practica es acotada: se trata de un derivado experimental sin ficha tecnica propia del modelo base, sin licencia declarada en el repositorio de cuantizaciones y sin datos publicados de evaluacion. Resulta util unicamente para quien quiera experimentar con un ajuste fino de Gemma 3 27B en local mediante GGUF, no como modelo de proposito general ni para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (derivado de Gemma 3 27B) |
| Parametros totales | 27.009.346.304 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas; el autor publica aparte variantes weighted/imatrix) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | GGUF (los pesos originales del modelo base estan en formato Hugging Face/transformers) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura concreta del modelo base mas alla de su origen en la familia Gemma 3 y su tamano de 27.009.346.304 parametros. El identificador del modelo base (`ToastyPigeon/gemma-3-27b-experiment-storyteller`) sugiere un ajuste fino experimental sobre Gemma 3 27B, pero no se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

El proceso documentado en la model card corresponde exclusivamente a la cuantizacion: mradermacher ha generado cuantizaciones estaticas a partir de la version en formato Hugging Face del modelo, con `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`. El README indica que las cuantizaciones ponderadas o con imatrix se publican en un repositorio separado (`gemma-3-27b-experiment-storyteller-i1-GGUF`). No se describen innovaciones tecnicas propias ni cambios estructurales respecto al modelo base.

## Capacidades

- Generacion de texto en ingles, con orientacion declarada a la narrativa ("storyteller") y a la conversacion, segun las etiquetas del repositorio.
- Dialogo multimodal de turnos, segun la etiqueta `conversational`.
- Compatibilidad con endpoints y API de tipo OpenAI, segun la etiqueta `endpoints_compatible`.
- Soporte de function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el idioma declarado es unicamente ingles).
- Modo de razonamiento (etiquetas think), vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de relatos y ficcion en ingles: el modelo se presenta explicitamente como "storyteller", por lo que su escenario natural es la produccion de cuentos, dialogos y narraciones en ingles ejecutadas en local con llama.cpp o herramientas equivalentes sobre GGUF.
- Asistentes conversacionales en local para entornos sin acceso a red: las cuantizaciones Q4_K_M (16,6 GB) permiten desplegar un modelo de 27B en una estacion de trabajo con una GPU de 24 GB, con fines de prototipado.
- Evaluacion comparativa de cuantizaciones: dado que el repositorio ofrece diez variantes desde Q2_K (10,6 GB) hasta Q8_0 (28,8 GB), sirve como banco de pruebas interno para medir el impacto de la cuantizacion en la calidad narrativa.
- Investigacion sobre ajustes finos experimentales: permite comprobar en local, mediante GGUF, el efecto de un ajuste fino comunitario sobre Gemma 3 27B frente al modelo original.
- Desarrollo de aplicaciones de escritura creativa offline en Mac o estaciones sin GPU dedicada, usando los quants de menor tamano (Q3_K_S, 12,3 GB) aunque con menor calidad.
- Integracion como backend compatible con OpenAI en pruebas de herramientas cliente que consumen la API de chat, aprovechando la etiqueta `endpoints_compatible` del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM aproximada segun la cuantizacion: Q2_K 10,6 GB; Q3_K_S 12,3 GB; Q3_K_M 13,5 GB; Q3_K_L 14,6 GB; IQ4_XS 15,0 GB; Q4_K_S 15,8 GB; Q4_K_M 16,6 GB; Q5_K_S 18,9 GB; Q5_K_M 19,4 GB; Q6_K 22,3 GB; Q8_0 28,8 GB. A estos valores hay que anadir la memoria del contexto y los overheads de ejecucion.
- GPU recomendadas por tamano: las variantes Q4 y superiores requieren en la practica una GPU de 24 GB o mas (RTX 3090/4090, A6000); para el modelo en precision FP16 son necesarias GPUs de datacenter como A100 80 GB u H100 80 GB.
- Cabida en GPU de consumo: las variantes Q3 y Q4 caben parcialmente en GPUs de 16-24 GB si se limita la longitud de contexto; las variantes Q8_0 (28,8 GB) no caben en GPUs de consumo de 24 GB sin offloading a RAM.
- Opciones de despliegue: llama.cpp y sus interfaces derivadas (Ollama, llama-cpp-python, LM Studio y similares), al tratarse de pesos GGUF. No se documenta soporte en vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mradermacher/gemma-3-27b-experiment-storyteller-GGUF | 27,0 B | no disponible | GGUF | no disponible | Hub de Hugging Face (303 descargas) |
| ToastyPigeon/gemma-3-27b-experiment-storyteller | 27,0 B | no disponible | Hugging Face/transformers | no disponible | Hub (modelo base del anterior) |
| Gemma 3 27B (modelo original de Google) | 27,0 B | no disponible en la informacion proporcionada | Hugging Face/transformers y GGUF comunitario | terminos de uso de Gemma | Hub de Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia: el repositorio de cuantizaciones no declara licencia, por lo que no se puede confirmar la legalidad de su uso comercial; el modelo base procede de Gemma 3, sujeto a los terminos de uso de Gemma.
- El repositorio corresponde a un ajuste fino comunitario experimental sin documentacion de entrenamiento, por lo que su comportamiento puede desviarse del Gemma 3 oficial de forma no documentada.
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion propia de los modelos generativos: no se ha publicado ninguna evaluacion que cuantifique ese riesgo en este ajuste fino.
- Sesgos: no disponibles, pero al derivar de Gemma 3 hereda los sesgos del modelo base, no analizados en este repositorio.
- Rendimiento y contexto: no se documentan la longitud de contexto ni la calidad por cuantizacion; las variantes Q2_K y Q3_K_M se marcan como de menor calidad en la propia model card.
- Uso en produccion: desaconsejado sin evaluacion previa, por la ausencia de licencia declarada, de benchmarks y de soporte tecnico del autor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/gemma-3-27b-experiment-storyteller-GGUF
- Modelo base: https://huggingface.co/ToastyPigeon/gemma-3-27b-experiment-storyteller
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/gemma-3-27b-experiment-storyteller-i1-GGUF
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#gemma-3-27b-experiment-storyteller-GGUF
- Guia de uso de GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Repositorio de peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de perplejidad por tipo de cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Sitio del patrocinador: https://www.nethype.de/
