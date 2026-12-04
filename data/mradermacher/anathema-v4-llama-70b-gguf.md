# mradermacher/Anathema-V4-LLaMA-70B-GGUF

## Resumen

Anathema-V4-LLaMA-70B-GGUF es una coleccion de cuantizaciones estaticas en formato GGUF del modelo Anathema-V4-LLaMA-70B, un merge de modelos LLaMA de 70.000 millones de parametros alojado en el perfil TareksGraveyard. El trabajo de cuantizacion lo firma mradermacher, un publicador habitual de versiones GGUF de modelos de la comunidad, que en este caso distribuye 11 variantes de cuantizacion entre Q2_K y Q8_0.

El modelo base se ha construido mediante mergekit, la herramienta de fusion de pesos, y esta etiquetado como un merge de tipo conversacional en ingles. Con 70.553.706.560 parametros reales en safetensors, se trata de un transformer denso de escala 70B, no de una arquitectura MoE, y la model card no documenta detalles sobre la receta de fusion, los datos de entrenamiento ni el contexto maximo.

La relevancia de esta ficha es practica: permite ejecutar un modelo de 70B en hardware local o en servidores con GPU de gama alta mediante llama.cpp y sus derivados, algo imposible con los pesos originales en precision completa. Ahora bien, la ausencia de benchmarks, de licencia explicita y de documentacion tecnica del merge obliga a tratar el modelo como experimental hasta validarlo en el caso de uso concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (merge de modelos LLaMA de 70B mediante mergekit) |
| Parametros totales | 70.553.706.560 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |
| Tamano del repo | 481,3 GB |

## Arquitectura y entrenamiento

El modelo base Anathema-V4-LLaMA-70B es un merge construido con mergekit, segun las etiquetas de la model card. Esto implica que sus pesos proceden de la combinacion de dos o mas modelos derivados de LLaMA de 70B, probablemente mediante tecnicas de interpolacion de pesos (lineal, SLERP o TIES, entre otras), aunque la informacion disponible no especifica la receta exacta, los modelos de origen ni los hiperparametros de la fusion. Al tratarse de un merge, no hay un entrenamiento adicional documentado: no se indica numero de tokens, composicion del dataset ni fases de RLHF o DPO.

La arquitectura subyacente es la de un transformer decoder-only denso de la familia LLaMA, con 70.000 millones de parametros. No se ha publicado informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o modos de razonamiento explicito. Las cuantizaciones de mradermacher son estaticas, es decir, generadas sin calibracion con imatrix, tal como el propio autor indica en la model card al senalar que las versiones ponderadas con imatrix no estan disponibles por el momento.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos multi-turno.
- Razonamiento general y respuesta a instrucciones, heredado de los modelos LLaMA que componen el merge.
- Generacion de codigo y matematicas basicas, aunque sin benchmarks que lo confirmen.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del modelo.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en este modelo.

## Casos de uso

- Despliegue local de un modelo de 70B en estaciones de trabajo con una o dos GPU de 48 GB: las cuantizaciones Q4_K_M (42,6 GB) permiten cargar el modelo completo en una A6000 o en dos RTX 4090, algo inviable con los pesos en fp16.
- Prototipado de asistentes conversacionales en ingles: el modelo esta etiquetado como conversacional y puede usarse para validar flujos de chat multi-turno antes de migrar a un modelo con licencia clara y benchmarks publicados.
- Experimentacion con merges de modelos: util para investigadores que quieran estudiar el comportamiento de fusiones de LLaMA 70B en tareas de generacion abierta y comparar con los modelos de origen.
- Generacion de texto creativo y redaccion asistida en ingles: la escala de 70B suele ofrecer coherencia superior a modelos de 7B-13B en textos largos, aunque sin garantias de calidad medible al no haber evaluaciones.
- Evaluacion comparativa de tecnicas de cuantizacion: al ofrecerse 11 variantes desde Q2_K hasta Q8_0, el repo sirve para medir la degradacion de perplejidad segun el nivel de cuantizacion en un mismo modelo.
- Servicio de inferencia autoalojado con llama.cpp u Ollama: el formato GGUF y la compatibilidad con endpoints permiten montar una API interna sin depender de proveedores externos, siempre que se asuma la falta de licencia documentada.
- Fine-tuning ligero sobre la version Q8_0 o sobre el modelo base en safetensors: util para adaptar el modelo a dominios concretos en ingles, con la cautela de verificar antes los terminos de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Ni la model card del GGUF ni los metadatos del modelo base incluyen puntuaciones de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion estandar.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, solo pesos, sin cache KV): Q2_K unos 26,5 GB; Q3_K_M unos 34,4 GB; IQ4_XS unos 38,4 GB; Q4_K_M unos 42,6 GB; Q5_K_M unos 50 GB; Q6_K unos 58 GB; Q8_0 unos 75,1 GB.
- La cache KV para contexto largo anade varios GB adicionales segun la ventana configurada y el numero de capas, por lo que conviene reservar margen.
- GPU recomendadas: A100 80 GB o H100 para Q8_0 y Q6_K; A100 40 GB, A6000 48 GB o L40S 48 GB para Q4_K_M y Q5; dos RTX 4090 de 24 GB en paralelo para Q4 y Q5.
- En consumer GPU: Q2_K y Q3_K_S pueden intentarse en una RTX 4090 de 24 GB solo con offloading parcial a CPU, con penalizacion de velocidad; no cabe completo en ninguna GPU de consumo individual.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF; el repo esta marcado como compatible con endpoints.
- Latencia y throughput: no disponibles; dependeran del hardware, del nivel de cuantizacion y del reparto entre GPU y CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Anathema-V4-LLaMA-70B-GGUF | 70,5B | no disponible | GGUF | no disponible | Merge comunitario sin benchmarks |
| Llama 3.3 70B Instruct | 70,6B | 128K | safetensors, GGUF | Llama 3.3 Community License | Modelo oficial con evaluaciones publicadas |
| Qwen2.5 72B Instruct | 72,7B | 128K | safetensors, GGUF | Apache 2.0 (salvo excepciones) | Multilingue, benchmarks publicados |
| Mistral Large / Mixtral 8x7B | 123B / 46,7B | 128K / 32K | varios | licencias comerciales | Alternativas de escala similar en despliegue |

La comparacion es desfavorable en transparencia para Anathema-V4: frente a Llama 3.3 70B o Qwen2.5 72B, carece de benchmarks, de contexto documentado y de licencia explicita, por lo que su eleccion solo se justifica por experimentacion o por curiosidad tecnica sobre merges.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial sin verificar los terminos del modelo base TareksGraveyard/Anathema-V4-LLaMA-70B y de los modelos LLaMA que lo componen.
- Sin benchmarks publicados: no hay evidencia objetiva de calidad frente a los modelos de origen ni frente a alternativas oficiales.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 70B, sin mitigaciones documentadas.
- Idioma limitado al ingles; el rendimiento en castellano no esta evaluado y probablemente sea inferior.
- Al ser un merge sin receta documentada, el comportamiento puede ser erratico en tareas de instrucciones complejas o tool calling.
- Las cuantizaciones son estaticas, sin imatrix; el autor advierte que las versiones ponderadas no estan previstas por ahora, lo que puede reducir la calidad en niveles bajos (Q2_K, Q3).
- Repo de 481,3 GB: requiere planificar el almacenamiento y descargar solo la variante necesaria.
- Modelo con muy poca adopcion (94 descargas, 0 likes): sin comunidad que reporte fallos ni mejoras.
- Los archivos Q6_K y Q8_0 estan partidos en dos partes y requieren concatenacion antes de su uso.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Anathema-V4-LLaMA-70B-GGUF
- Modelo base: https://huggingface.co/TareksGraveyard/Anathema-V4-LLaMA-70B
- Pagina de descargas del autor: https://hf.tst.eu/model#Anathema-V4-LLaMA-70B-GGUF
- Guia de uso de GGUF (README de referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- mergekit (herramienta de fusion): https://github.com/arcee-ai/mergekit
