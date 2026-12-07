# mradermacher/Cydonian-Gutenberg-22B-bf16-GGUF

## Resumen

Cydonian-Gutenberg-22B-bf16-GGUF es una cuantizacion estatica en formato GGUF del modelo Yrkelia/Cydonian-Gutenberg-22B-bf16, un merge de modelos de 22.247.282.688 parametros (aproximadamente 22,2 mil millones) construido con mergekit. El trabajo de cuantizacion lo firma mradermacher, un conocido publicador de versiones GGUF de modelos abiertos, que ofrece el modelo en once variantes de cuantizacion distintas, desde Q2_K hasta Q8_0.

El modelo base es un merge, es decir, una combinacion de pesos de otros modelos, y esta etiquetado como conversacional y en ingles. La model card original no aporta informacion sobre arquitectura, datos de entrenamiento, contexto o licencia, por lo que la mayor parte de las especificaciones tecnicas de esta ficha quedan como no disponibles.

La relevancia de esta publicacion es practica: permite ejecutar un modelo de 22B en hardware de consumo mediante cuantizaciones de 8,4 a 23,7 GB, algo inviable con los pesos bf16 originales. El repositorio acumula 417 descargas y ningun like en el momento de la consulta, lo que sugiere un uso incipiente y poca validacion por parte de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base etiquetado como merge con mergekit) |
| Parametros totales | 22.247.282.688 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors/bf16 |
| Tamano del repositorio | 151,4 GB |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base. La unica pista tecnica es la etiqueta mergekit y merge, que indica que Yrkelia/Cydonian-Gutenberg-22B-bf16 se genero combinando los pesos de dos o mas modelos mediante mergekit, una herramienta de fusion de modelos. Este tipo de merges no entrena desde cero: hereda la arquitectura y el conocimiento de los modelos de origen, pero la model card no identifica cuales son.

Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. No se documenta ninguna innovacion tecnica especifica (atencion lineal, decodificacion especulativa, etc.). La cuantizacion la realizo mradermacher con su pipeline habitual, que genera versiones estaticas (no imatrix) y versiones con imatrix en un repositorio separado.

## Capacidades

- Generacion de texto conversacional: el modelo esta etiquetado como conversational y orientado a dialogos multi-turno.
- Generacion de texto general en ingles: el unico idioma declarado es en.
- Capacidades de razonamiento, codigo o matematicas: no documentadas en la informacion disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; solo se declara ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Despliegue local de un modelo de 22B en hardware de consumo: con la cuantizacion Q4_K_M (13,4 GB) el modelo cabe en GPUs de 16 GB o en configuraciones con RAM del sistema, lo que permite experimentar con un modelo de este tamano sin infraestructura de servidor.
- Prototipado de chatbots conversacionales en ingles: al estar etiquetado como conversational, sirve para validar flujos de dialogo multi-turno antes de invertir en modelos mayores o con licencia comercial.
- Evaluacion comparativa de merges: util para investigadores que quieran medir como se comporta un merge de 22B frente a sus modelos de origen en tareas de generacion de texto.
- Generacion de texto asistida en entornos sin conexion: el formato GGUF permite ejecutarlo con llama.cpp u Ollama en equipos aislados, sin dependencia de APIs externas.
- Pruebas de cuantizacion: las once variantes permiten estudiar la degradacion de calidad entre Q2_K (8,4 GB) y Q8_0 (23,7 GB) sobre un mismo modelo base.
- Base para fine-tuning o merges posteriores: al estar disponible en bf16 en el repositorio original, puede servir como punto de partida para nuevos merges con mergekit.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K 8,4 GB; Q3_K_S 9,7 GB; Q3_K_M 10,9 GB; Q3_K_L 11,8 GB; IQ4_XS 12,1 GB; Q4_K_S 12,8 GB; Q4_K_M 13,4 GB; Q5_K_S 15,4 GB; Q5_K_M 15,8 GB; Q6_K 18,4 GB; Q8_0 23,7 GB.
- GPU recomendadas: no hay datos del autor. Por tamano, Q4_K_M encaja en GPUs de 16 GB (RTX 4080, RTX 4090 con margen) y Q8_0 requiere 24 GB o mas (RTX 3090, RTX 4090, A100).
- Cabe en GPU de consumo: si, al menos desde Q2_K hasta Q4_K_M en GPUs de 12-16 GB; las variantes Q5 y superiores requieren 16-24 GB.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF. El modelo base usa transformers, pero las cuantizaciones estan pensadas para llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Cydonian-Gutenberg-22B (este) | 22,2B | no disponible | no disponible | GGUF, safetensors | Hugging Face, 417 descargas |
| Modelos comparables de ~22B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada, por lo que no es posible establecer una comparativa rigurosa de rendimiento.

## Limitaciones y advertencias

- La licencia no esta especificada: no se puede confirmar el uso comercial y conviene contactar con el autor del modelo base antes de usarlo en produccion.
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- La model card no documenta sesgos, riesgo de alucinacion ni limitaciones de contexto.
- Al ser un merge sin datos de evaluacion, no hay garantia de calidad frente a los modelos de origen.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad; el propio autor recomienda Q4_K_S o Q4_K_M como opciones rapidas y Q6_K o Q8_0 para maxima calidad.
- El repositorio tiene 0 likes y 417 descargas, lo que indica poca validacion por parte de la comunidad.
- El modelo base es bf16 y ocupa 151,4 GB en el repositorio; solo las versiones GGUF son practicas para inferencia local.
- No hay informacion sobre tool calling ni soporte de agentes, por lo que no debe asumirse su disponibilidad en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Cydonian-Gutenberg-22B-bf16-GGUF
- Modelo base: https://huggingface.co/Yrkelia/Cydonian-Gutenberg-22B-bf16
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Cydonian-Gutenberg-22B-bf16-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Cydonian-Gutenberg-22B-bf16-GGUF
- Preguntas frecuentes y peticiones: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
