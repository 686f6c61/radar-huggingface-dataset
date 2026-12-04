# mradermacher/MMed-Llama3.1-70B-MCQA-GGUF

## Resumen

MMed-Llama3.1-70B-MCQA-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Henrychur/MMed-Llama3.1-70B-MCQA, publicadas por el usuario mradermacher. Se trata de un modelo derivado de Llama 3.1 de 70.000 millones de parametros, afinado por Henrychur para tareas de respuesta a preguntas de opcion multiple en el ambito medico (MCQA, multiple-choice question answering). La version GGUF permite ejecutar el modelo en hardware mas modesto y con herramientas de inferencia local como llama.cpp u Ollama.

El modelo mantiene la arquitectura transformer densa de Llama 3.1, con 70.553.706.560 parametros totales confirmados en los pesos safetensors del modelo base. El contexto nativo de Llama 3.1 es de 128.000 tokens, aunque la model card de esta cuantizacion no lo explicita. El idioma declarado es unicamente el ingles.

La relevancia de esta ficha radica en que ofrece una via practica para desplegar un modelo medico de gran tamano en entornos con GPU de consumo o servidores de gama media, gracias a las cuantizaciones que van desde 26,5 GB (Q2_K) hasta 75,1 GB (Q8_0). No obstante, la informacion disponible sobre el afinado concreto, los datos de entrenamiento y los resultados de benchmarks es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama 3.1) |
| Parametros totales | 70.553.706.560 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Llama 3.1 soporta 128.000 tokens) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso basado en Llama 3.1 de 70.000 millones de parametros. Llama 3.1 emplea atencion con RoPE, normalizacion RMSNorm y una funcion de activacion SwiGLU, con un contexto nativo de 128.000 tokens. Henrychur realizo un afinado sobre esta base para tareas de MCQA medica, aunque la model card no detalla el volumen de datos, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La contribucion de mradermacher consiste exclusivamente en la conversion a formato GGUF y la generacion de cuantizaciones estaticas. La model card indica que las cuantizaciones ponderadas con imatrix no estaban disponibles en el momento de la publicacion, y que podrian no planificarse. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y respuesta a preguntas de opcion multiple en el dominio medico (proposito principal del afinado).
- Razonamiento basico y respuesta conversacional heredados de Llama 3.1.
- Capacidad de generacion de codigo y matematicas heredada del modelo base, aunque no es el foco del afinado.
- Soporte de tool calling y function calling heredado de Llama 3.1 (no confirmado explicitamente para este afinado).
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Evaluacion academica de MCQA medica: el modelo puede emplearse para responder preguntas de examenes tipo USMLE o similares, comparando su precision con la de otros modelos afinados en el mismo dominio.
- Investigacion en NLP clinico: util para estudiar como los modelos de gran tamano se comportan en tareas de comprension lectora medica con opciones multiples.
- Despliegue local en entornos con recursos limitados: las cuantizaciones Q4_K_S (40,4 GB) y Q4_K_M (42,6 GB) permiten ejecutar un modelo de 70B en una sola GPU de 48 GB o en configuraciones multi-GPU de consumo.
- Prototipado de asistentes de formacion medica: el modelo puede generar explicaciones a preguntas de opcion multiple, util en plataformas de e-learning.
- Benchmarking de cuantizaciones: el repositorio ofrece una escalera completa de cuantizaciones (de Q2_K a Q8_0) que permite medir la degradacion de calidad en tareas medicas segun el nivel de compresion.
- Filtrado y clasificacion de preguntas medicas: el modelo puede usarse para validar o categorizar bancos de preguntas de opcion multiple en pipelines de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - Q2_K: ~26,5 GB
  - Q3_K_S: ~31,0 GB
  - Q3_K_M: ~34,4 GB
  - Q3_K_L: ~37,2 GB
  - IQ4_XS: ~38,4 GB
  - Q4_K_S: ~40,4 GB
  - Q4_K_M: ~42,6 GB
  - Q5_K_S: ~48,8 GB
  - Q5_K_M: ~50,0 GB
  - Q6_K: ~58,0 GB (dividido en 2 partes)
  - Q8_0: ~75,1 GB (dividido en 2 partes)
- GPU recomendadas: A100 80 GB, H100 80 GB para las cuantizaciones altas; RTX 4090 (24 GB) no es suficiente para ninguna cuantizacion en una sola GPU; configuraciones multi-GPU (2x RTX 3090/4090 de 24 GB) pueden alojar cuantizaciones Q2_K a Q4_K_M con offloading parcial.
- Cabe en GPU de consumo: solo en configuraciones multi-GPU o con offloading a CPU/RAM. Una unica RTX 4090 no es suficiente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Para el modelo base en safetensors: vLLM, TGI, transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MMed-Llama3.1-70B-MCQA-GGUF | 70,5B | no disponible | no disponible | GGUF | Afinado medico MCQA, solo ingles |
| Llama 3.1 70B Instruct | 70,5B | 128.000 | Llama 3.1 Community License | safetensors, GGUF | Modelo base generalista, multilingue |
| Meditron-70B | 70B | 4.096 | Llama 2 License | safetensors | Afinado medico sobre Llama 2, orientado a razonamiento clinico |
| BioMistral-7B | 7B | 8.192 | Apache 2.0 | safetensors, GGUF | Mucho mas pequeno, dominio biomedico |

La comparativa con Meditron-70B y BioMistral-7B es orientativa: no se dispone de datos de benchmarks de MMed-Llama3.1-70B-MCQA para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- La licencia no esta declarada en la model card, lo que impide confirmar si se permite uso comercial. Es imprescindible verificar la licencia del modelo base (Llama 3.1 Community License) y del afinado original antes de cualquier despliegue productivo.
- El modelo esta declarado unicamente en ingles; su rendimiento en castellano u otros idiomas no esta documentado y probablemente sea degradado.
- Riesgo de alucinacion en contenido medico: como cualquier modelo de lenguaje, puede generar afirmaciones clinicamente incorrectas con apariencia de verosimilitud. No debe usarse como sustituto de criterio medico profesional.
- Las cuantizaciones de baja precision (Q2_K, Q3_K) degradan la calidad de forma notable; la propia model card marca Q3_K_M como "lower quality".
- No se documentan sesgos especificos del afinado, pero hereda los sesgos de Llama 3.1 y de los datos medicos empleados.
- No hay informacion sobre el dataset de afinado, lo que dificulta evaluar la cobertura y los sesgos del dominio.
- El repositorio tiene un tamano de 481,3 GB, lo que requiere planificacion de almacenamiento y ancho de banda para la descarga.
- No se ofrecen cuantizaciones imatrix, que suelen preservar mejor la calidad en tareas sensibles como las medicas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/MMed-Llama3.1-70B-MCQA-GGUF
- Modelo base (afinado): https://huggingface.co/Henrychur/MMed-Llama3.1-70B-MCQA
- Pagina de descargas del autor: https://hf.tst.eu/model#MMed-Llama3.1-70B-MCQA-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
