# mradermacher/Llama_3.3_70b_Evalseuses_v1.0-GGUF

## Resumen

Llama_3.3_70b_Evalseuses_v1.0-GGUF es la version cuantizada en formato GGUF del modelo fusionado Nexesenex/Llama_3.3_70b_Evalseuses_v1.0, un merge construido sobre la arquitectura Llama 3.3 de 70.000 millones de parametros. La cuantizacion la firma mradermacher, un publicador habitual de versiones GGUF de modelos de la comunidad, que en este caso ofrece el catalogo completo de cuantizaciones estaticas (desde Q2_K hasta Q8_0) para facilitar la inferencia en hardware de consumo mediante llama.cpp y derivados.

El modelo subyacente es un merge realizado con mergekit, lo que implica que combina los pesos de varios modelos base de la familia Llama 3.3 para obtener un comportamiento hibrido. No se trata de un modelo entrenado desde cero ni de un fine-tuning documentado, sino de una fusion de pesos cuyo proposito concreto no esta detallado en la informacion disponible. El nombre "Evalseuses" no aporta pistas verificables sobre su especializacion.

La relevancia de esta ficha es practica: permite ejecutar localmente un modelo de 70B en equipos con VRAM limitada gracias a las cuantizaciones de 4 bits (Q4_K_M, 42,6 GB) y de 2-3 bits (Q2_K, 26,5 GB). No obstante, la ausencia de benchmarks, de licencia explicita y de documentacion sobre el proceso de merge obliga a tratar el modelo como experimental y a validar su comportamiento antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.3), pesos fusionados con mergekit |
| Parametros totales | 70.553.706.560 (aproximadamente 70,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no especificada en la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (segun metadatos del Hub) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base se distribuye en formato transformers/safetensors |
| Tamano del repo | 481,3 GB (incluye todas las cuantizaciones) |
| Modelo base | Nexesenex/Llama_3.3_70b_Evalseuses_v1.0 |
| Metodo de creacion | mergekit (merge de pesos) + cuantizacion GGUF |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer decoder-only de la familia Llama 3.3 con 70.553.706.560 parametros. Al tratarse de un merge generado con mergekit, los pesos resultan de la combinacion de los tensores de varios modelos de partida, no de un entrenamiento adicional. La model card del repositorio cuantizado no documenta que modelos se fusionaron, con que metodo (linear, SLERP, TIES, DARE, etc.) ni con que pesos relativos, por lo que no es posible reconstruir el proceso.

Tampoco se detalla el dataset de entrenamiento original, la cantidad de tokens, ni si hubo fases de RLHF o DPO. La unica informacion tecnica fiable que aporta la model card es el proceso de cuantizacion: cuantizaciones estaticas (quantize_version 2, output_tensor_quantised activado, convert_type hf) generadas por mradermacher. Existe ademas una version con cuantizaciones ponderadas/imatrix en el repositorio mradermacher/Llama_3.3_70b_Evalseuses_v1.0-i1-GGUF, que suele ofrecer mejor calidad por tamano que las estaticas equivalentes.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de la familia Llama 3.3.
- Razonamiento general y respuesta a instrucciones, segun el comportamiento del merge (no verificado con benchmarks).
- Generacion de codigo y matematicas: capacidad esperable por la base Llama 3.3, pero no documentada ni medida para este merge concreto.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos del Hub.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Inferencia local en estaciones de trabajo con una sola GPU de 48 GB: la cuantizacion Q4_K_M (42,6 GB) permite cargar el modelo completo en una A6000 o RTX 6000 Ada, manteniendo calidad cercana al original para tareas de chat y redaccion en ingles.
- Despliegue en equipos con 24 GB de VRAM: la cuantizacion Q2_K (26,5 GB) o Q3_K_S (31,0 GB) con offloading parcial a CPU permite ejecutar el modelo en una RTX 4090 o 3090, a costa de latencia y degradacion de calidad.
- Experimentacion con merges de la comunidad: util para investigadores que quieran comparar el comportamiento de un merge de Llama 3.3 frente al modelo original en tareas controladas, usando llama.cpp como runtime ligero.
- Generacion de texto en ingles para prototipos: suitable para demos y pruebas de concepto donde no se requiera una licencia comercial clara ni garantias de calidad, al no haber benchmarks publicados.
- Fine-tuning ligero posterior (LoRA/QLoRA) sobre la version safetensors: la disponibilidad del modelo base en formato transformers permite adaptar el merge a dominios concretos antes de cuantizar de nuevo.
- Evaluacion comparativa de tecnicas de cuantizacion: el catalogo completo de Q2 a Q8 permite medir la degradacion de perplejidad entre niveles y elegir el punto de equilibrio calidad/tamano para un hardware dado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (modelo completo en GPU):
  - Q2_K: aproximadamente 26,5 GB de pesos; con overhead de contexto, alrededor de 28-30 GB.
  - Q3_K_M: aproximadamente 34,4 GB; entorno a 36-38 GB con contexto.
  - Q4_K_M: aproximadamente 42,6 GB; entorno a 45-47 GB con contexto.
  - Q5_K_M: aproximadamente 50,0 GB; requiere GPU de 80 GB o reparto multi-GPU.
  - Q6_K: aproximadamente 58,0 GB (dos partes); requiere A100/H100 80 GB.
  - Q8_0: aproximadamente 75,1 GB (dos partes); requiere 80 GB o multi-GPU.
- GPU recomendadas: A100 80 GB o H100 80 GB para Q5-Q8; A6000 48 GB o RTX 6000 Ada para Q4; RTX 4090/3090 24 GB solo con cuantizaciones Q2-Q3 y offloading parcial.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q2_K o Q3_K_S y offloading a RAM; en equipos con 64 GB de RAM y CPU se puede ejecutar Q4_K_M a velocidades bajas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no consumen GGUF de forma nativa, por lo que requeririan el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles; dependen fuertemente del hardware y del grado de offloading. Como referencia cualitativa, las cuantizaciones Q4_K_S y Q4_K_M estan marcadas como "fast, recommended" por el autor de la cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama_3.3_70b_Evalseuses_v1.0-GGUF (este) | 70,5B | no disponible | GGUF | no disponible | Hugging Face, 5 descargas |
| Llama 3.3 70B Instruct (Meta) | 70,6B | 128K (segun Meta) | safetensors, GGUF | Llama 3.3 Community License | Amplia, con versiones oficiales y comunitarias |
| Qwen2.5 72B Instruct | 72,7B | 128K (segun Qwen) | safetensors, GGUF | Apache 2.0 (segun Qwen) | Amplia |
| DeepSeek-R1-Distill-Llama-70B | 70,6B | 128K (segun DeepSeek) | safetensors, GGUF | MIT (segun DeepSeek) | Amplia |

La comparacion se limita a parametros y disponibilidad porque no hay benchmarks publicados de este merge. Frente a las alternativas oficiales, la ventaja de este repositorio es la disponibilidad inmediata de cuantizaciones GGUF estaticas; la desventaja es la falta de licencia explicita, de documentacion del merge y de evaluaciones reproducibles.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que verificar la licencia del modelo base Nexesenex/Llama_3.3_70b_Evalseuses_v1.0 y, en ultima instancia, la de Llama 3.3 de Meta antes de cualquier despliegue productivo.
- Ausencia total de benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni perplejidad, por lo que el rendimiento real del merge es desconocido.
- Proceso de merge no documentado: se desconoce que modelos se combinaron y con que metodo, lo que impide anticipar sesgos o comportamientos anomalos.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de esta familia y no mitigado de forma documentada.
- Idioma: solo ingles segun los metadatos; el rendimiento en castellano no esta garantizado y probablemente sea deficiente.
- Contexto no especificado: no se puede asumir la ventana de 128K de Llama 3.3 sin verificacion empirica.
- Cuantizaciones de baja calidad: Q2_K y Q3_K_M degradan notablemente la perplejidad; el propio autor marca Q3_K_M como "lower quality".
- Repositorio con muy poca traccion (5 descargas, 0 likes): no hay retroalimentacion de la comunidad que valide su calidad.
- Fecha de actualizacion futura (2026-12-14) en los metadatos: conviene tratar las fechas del Hub con cautela.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Llama_3.3_70b_Evalseuses_v1.0-GGUF
- Modelo base: https://huggingface.co/Nexesenex/Llama_3.3_70b_Evalseuses_v1.0
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Llama_3.3_70b_Evalseuses_v1.0-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Llama_3.3_70b_Evalseuses_v1.0-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Web de nethype GmbH: https://www.nethype.de/
