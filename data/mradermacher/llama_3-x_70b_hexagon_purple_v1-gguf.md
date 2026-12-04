# mradermacher/Llama_3.x_70b_Hexagon_Purple_V1-GGUF

## Resumen

Llama_3.x_70b_Hexagon_Purple_V1-GGUF es la version cuantizada en formato GGUF del modelo fusionado Nexesenex/Llama_3.x_70b_Hexagon_Purple_V1, publicado por el usuario mradermacher, especializado en la conversion de modelos a GGUF para su uso en entornos de inferencia local. Se trata de un modelo de 70.554.411.072 parametros (aproximadamente 70,5 mil millones) construido mediante mergekit, una herramienta de fusion de modelos que combina pesos de distintos checkpoints de la familia Llama 3.x para obtener un modelo resultante con caracteristicas hibridas.

El modelo hereda la licencia llama3.3 del ecosistema Llama y esta orientado a conversacion en ingles. No se dispone de informacion detallada sobre la composicion exacta de la fusion, los datasets de entrenamiento originales ni el contexto maximo soportado, ya que la model card del repositorio cuantizado se limita a describir el proceso de cuantizacion y las variantes disponibles.

La relevancia de esta publicacion radica en que ofrece el modelo fusionado en multiples niveles de cuantizacion (desde Q2_K hasta Q8_0), lo que permite desplegarlo en hardware con distintas capacidades de VRAM. El repositorio ocupa 481,3 GB e incluye tanto cuantizaciones estaticas como, en un repositorio separado, variantes con imatrix para mayor calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.x, fusionada con mergekit) |
| Parametros totales | 70.554.411.072 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.3 |
| Formato de pesos | GGUF (cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de la familia Llama 3.x con aproximadamente 70,5 mil millones de parametros. El modelo no ha sido entrenado desde cero, sino que es el resultado de una fusion (merge) realizada con mergekit a partir de checkpoints de Llama 3.x, segun indican las etiquetas del repositorio. No se dispone de informacion sobre la receta exacta de la fusion (metodo de merge, pesos por capa, modelos de origen concretos) ni sobre el numero de tokens de entrenamiento, la composicion del dataset o si hubo fases de RLHF o DPO.

La contribucion tecnica de este repositorio concreto es la cuantizacion a GGUF mediante el pipeline de mradermacher, con version estatica (este repositorio) y version con imatrix (repositorio i1-GGUF). Las cuantizaciones Q6_K y Q8_0 se distribuyen en dos partes para facilitar la descarga. No se documentan innovaciones arquitectonicas adicionales como atencion lineal, decodificacion especulativa o modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de los checkpoints Llama 3.x fusionados.
- Razonamiento general y respuesta a instrucciones, segun el comportamiento esperado de un modelo de 70B de la familia Llama 3.x.
- Capacidad potencial de generacion de codigo y matematicas, aunque no se documenta de forma especifica en la model card.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun el campo `language` del repositorio.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Inferencia local en ingles con llama.cpp u Ollama: las cuantizaciones Q4_K_M (42,6 GB) y Q5_K_M (50,1 GB) permiten ejecutar un modelo de 70B en estaciones de trabajo con 48-64 GB de VRAM o en configuraciones con offload a RAM.
- Experimentacion con modelos fusionados: util para investigadores que quieran evaluar el comportamiento de merges de Llama 3.x sin necesidad de convertir pesos manualmente a GGUF.
- Generacion de texto creativo y conversacional en ingles: el modelo esta etiquetado como `conversational` y puede emplearse en tareas de redaccion y dialogo.
- Despliegue en servidores con multiples GPU: la variante Q8_0 (75,1 GB) o Q6_K (58,0 GB) permiten mantener alta fidelidad respecto al modelo original en nodos con 2x A100 40GB o 1x H100 80GB.
- Prototipado de asistentes en ingles sobre hardware consumer de gama alta: con Q2_K (26,5 GB) o Q3_K_M (34,4 GB) cabe en GPUs como RTX 4090 (24 GB) solo con offload parcial, o en configuraciones de 2x RTX 3090/4090.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece un espectro completo de cuantizaciones para medir el impacto de la compresion en la perplejidad y la calidad de respuesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~26,5 GB; Q3_K_M ~34,4 GB; Q4_K_M ~42,6 GB; Q5_K_M ~50,1 GB; Q6_K ~58,0 GB; Q8_0 ~75,1 GB. A estas cifras hay que sumar el espacio para el contexto KV cache.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU (2x A100 40GB, 2x RTX 3090/4090) para cuantizaciones medias y altas.
- GPU consumer: una RTX 4090 (24 GB) no puede alojar el modelo completo ni siquiera en Q2_K; requiere offload a RAM del sistema o uso de configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. El repositorio esta etiquetado como `endpoints_compatible`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Llama_3.x_70b_Hexagon_Purple_V1-GGUF (este) | 70,5B | no disponible | llama3.3 | GGUF | Hugging Face (mradermacher) |
| Llama 3.3 70B Instruct (Meta) | 70B | 128K (segun model card oficial) | llama3.3 | safetensors, GGUF | Hugging Face (meta-llama) |
| Llama 3.1 70B Instruct (Meta) | 70B | 128K (segun model card oficial) | llama3.1 | safetensors, GGUF | Hugging Face (meta-llama) |

No se dispone de datos de rendimiento comparativo del modelo fusionado frente a los checkpoints oficiales de Meta, por lo que la comparacion se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Modelo fusionado sin documentacion de la receta de merge: el comportamiento puede diferir del de los checkpoints oficiales de Llama 3.x y no hay garantias de calidad equivalente.
- Idiomas: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de esta familia; no se documentan mitigaciones especificas.
- Sesgos: no se documentan evaluaciones de sesgo para esta fusion concreta.
- Licencia llama3.3: el uso comercial esta sujeto a los terminos de la licencia Llama 3.3 de Meta, que incluyen restricciones de escala (clausula de 700 millones de usuarios mensuales) y obligaciones de atribucion.
- Longitud de contexto no documentada: no debe asumirse el contexto de 128K de los modelos oficiales sin verificacion.
- Repositorio con muy poca traccion (40 descargas, 0 likes): no hay evidencia de comunidad que valide su calidad.
- Cuantizaciones bajas (Q2_K, Q3_K_M) pueden degradar notablemente la calidad; la propia model card advierte que Q3_K_M es de "lower quality".

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Llama_3.x_70b_Hexagon_Purple_V1-GGUF
- Modelo base: https://huggingface.co/Nexesenex/Llama_3.x_70b_Hexagon_Purple_V1
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Llama_3.x_70b_Hexagon_Purple_V1-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Llama_3.x_70b_Hexagon_Purple_V1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
