# mradermacher/yam-pastiche-7B-GGUF

## Resumen

yam-pastiche-7B-GGUF es la version cuantizada en formato GGUF del modelo yam-pastiche-7B, un merge de modelos de 7B publicado por el usuario mayacinka. La cuantizacion la ha realizado mradermacher, un conocido creador de versiones GGUF de modelos open source, y esta pensada para su uso con llama.cpp y herramientas compatibles (Ollama, LM Studio, etc.) en hardware de consumo.

El modelo subyacente es un merge construido con mergekit/lazymergekit a partir de tres modelos Experiment de yam-peleg (Experiment24-7B, Experiment26-7B y Experiment28-7B), lo que sugiere una fusion de capacidades de modelos de la familia Mistral/Mistral-7B. El resultado es un modelo de 7.241.732.096 parametros (aproximadamente 7,2B) orientado a generacion de texto en ingles.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo de 7B fusionado en GPUs de consumo gracias a la amplia gama de cuantizaciones GGUF disponibles (desde Q2_K de 2,8 GB hasta f16 de 14,6 GB), aunque la informacion publica sobre el modelo es muy limitada: no hay benchmarks, no hay model card detallada del merge original y la licencia no esta declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (merge de modelos de 7B, presumiblemente familia Mistral; no confirmado en la informacion disponible) |
| Parametros totales | 7.241.732.096 (aproximadamente 7,2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base esta en safetensors |
| Tamano del repositorio | 63,9 GB (incluye todas las cuantizaciones) |
| Modelo base | mayacinka/yam-pastiche-7B |
| Modelos origen del merge | yam-peleg/Experiment24-7B, Experiment26-7B, Experiment28-7B |
| Herramienta de merge | mergekit / lazymergekit |

## Arquitectura y entrenamiento

El modelo es un merge de pesos (weight merge) generado con mergekit/lazymergekit a partir de tres modelos Experiment de yam-peleg. No se trata de un entrenamiento desde cero ni de un fine-tuning, sino de una fusion de los tensores de tres modelos de 7B. La model card no especifica la estrategia exacta de merge (SLERP, TIES, DARE, linear, etc.) ni los pesos relativos asignados a cada modelo fuente.

No hay informacion disponible sobre el dataset de entrenamiento de los modelos base, el numero de tokens procesados, ni si se aplico RLHF, DPO o cualquier otra fase de alineamiento. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal o arquitecturas hibridas. La unica informacion tecnica concreta es que el proceso de cuantizacion uso quantize_version 2 y output_tensor_quantised 1, y que no se han publicado cuantizaciones con imatrix (weighted) para este modelo en el momento de la ficha.

## Capacidades

- Generacion de texto en ingles: el modelo esta etiquetado unicamente con el idioma `en`, por lo que su uso fiable se limita al ingles.
- Razonamiento y conocimiento general: al ser un merge de modelos Experiment de 7B, se espera capacidad de razonamiento basico y respuesta a preguntas, aunque no hay evaluaciones publicadas que lo confirmen.
- Generacion de codigo: presumiblemente soportada por herencia de los modelos base, pero no verificada en la informacion disponible.
- Matematicas: no confirmado; depende de las capacidades de los modelos Experiment fusionados.
- Tool calling / function calling: no disponible; la model card no lo menciona.
- Soporte de agentes y razonamiento multi-paso: no disponible; no documentado.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades especiales (vision, audio, thinking mode): no disponibles; no se documentan.

## Casos de uso

- Experimentacion local con modelos fusionados: el modelo permite probar en una GPU de consumo (por ejemplo, una RTX 3060 de 12 GB con Q4_K_M) el comportamiento de un merge de tres Experiment de 7B sin necesidad de infraestructura en la nube, gracias a las cuantizaciones GGUF de bajo tamano.
- Prototipado rapido de chatbots en ingles: con Q4_K_S (4,2 GB) se puede desplegar un asistente conversacional basico en llama.cpp u Ollama para validar flujos de producto antes de invertir en modelos mayores.
- Generacion de texto creativo y redaccion en ingles: el modelo puede emplearse para borradores, resumenes y reescritura en ingles en entornos donde no se requiere precision factual alta.
- Evaluacion comparativa de merges: investigadores que estudien el efecto de distintas combinaciones de mergekit pueden usar este modelo como punto de comparacion frente a los Experiment individuales.
- Educacion y docencia: util para demostrar en clase como funcionan las cuantizaciones GGUF y el impacto del tamano de cuantizacion en la calidad, usando las distintas variantes del repositorio.
- Inferencia en CPU o equipos sin GPU: las cuantizaciones Q2_K (2,8 GB) y Q3_K_S (3,3 GB) permiten ejecutar el modelo en portatiles con RAM suficiente mediante llama.cpp, aunque con perdida notable de calidad.
- Base para fine-tuning ligero: al estar disponible el modelo base en safetensors, se puede partir de el para LoRA/QLoRA en tareas especificas en ingles, aunque la licencia no declarada supone un riesgo legal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio GGUF no incluye metricas de MMLU, HumanEval, GSM8K ni ninguna otra evaluacion, y tampoco se referencian resultados del modelo base mayacinka/yam-pastiche-7B.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto):
  - Q2_K: aproximadamente 3,5-4 GB de VRAM.
  - Q3_K_M: aproximadamente 4,5-5 GB.
  - Q4_K_M: aproximadamente 5,5-6 GB.
  - Q5_K_M: aproximadamente 6,5-7 GB.
  - Q6_K: aproximadamente 7,5-8 GB.
  - Q8_0: aproximadamente 9,5-10 GB.
  - f16: aproximadamente 16-17 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090, A100 y H100 para las variantes de mayor precision o para servir multiples peticiones.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas usando Q4_K_M o inferiores; para Q8_0 se recomienda 12 GB o mas; f16 requiere 16 GB o mas.
- Opciones de despliegue: llama.cpp (referencia para GGUF), Ollama, LM Studio, text-generation-webui, koboldcpp y servidores compatibles con la API de OpenAI a traves de llama.cpp. vLLM y TGI no soportan GGUF de forma nativa generalizada, por lo que para esos motores habria que usar el modelo base en safetensors.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion. Como referencia cualitativa, la model card marca Q4_K_S, Q4_K_M y Q8_0 como "fast", y Q6_K como "very good quality".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| yam-pastiche-7B-GGUF (este) | 7,2B | No disponible | No disponible | GGUF | Merge de 3 Experiment; sin benchmarks publicados |
| Mistral-7B-Instruct-v0.2 (GGUF) | 7,2B | 32.768 tokens | Apache 2.0 | GGUF, safetensors | Referencia de la familia; ampliamente evaluado |
| Llama-3.1-8B-Instruct (GGUF) | 8,0B | 131.072 tokens | Llama 3.1 Community License | GGUF, safetensors | Mas reciente, contexto mucho mayor, benchmarks publicados |
| Qwen2.5-7B-Instruct (GGUF) | 7,6B | 131.072 tokens | Apache 2.0 | GGUF, safetensors | Multilingue, buenos resultados en codigo y matematicas |

La comparacion con Mistral-7B-Instruct es la mas directa por familia y tamano, pero conviene senalar que yam-pastiche carece de la documentacion, licencia clara y evaluaciones publicas de los modelos citados, lo que limita su uso en produccion frente a estas alternativas.

## Limitaciones y advertencias

- Licencia no declarada: es el riesgo mas importante. Sin licencia explicita no se puede asumir permiso para uso comercial; hay que contactar con los autores o tratar el modelo como no apto para produccion.
- Idiomas: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta verificado y probablemente sea deficiente.
- Sin benchmarks: no hay evidencia publica de calidad, lo que impide comparar objetivamente con alternativas.
- Riesgo de alucinacion: al ser un merge sin alineamiento documentado, no hay garantias sobre la frecuencia de alucinaciones ni sobre el comportamiento en dominios especializados.
- Sesgos: no documentados; los sesgos de los modelos Experiment de origen se heredan sin analisis.
- Contexto desconocido: no se especifica la longitud de contexto soportada, lo que complica el diseno de aplicaciones con documentos largos.
- Cuantizaciones sin imatrix: el autor indica que no hay cuantizaciones ponderadas (imatrix) para este modelo, lo que puede suponer una perdida de calidad mayor en las cuantizaciones bajas (Q2, Q3) frente a alternativas con imatrix.
- Procedencia del merge: la estrategia exacta de fusion y los pesos no estan documentados, lo que dificulta la reproducibilidad.
- Fecha de actualizacion: el repositorio muestra una actualizacion en 2026, pero la creacion es de diciembre de 2024; conviene verificar si el contenido ha cambiado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/yam-pastiche-7B-GGUF
- Modelo base (merge original): https://huggingface.co/mayacinka/yam-pastiche-7B
- Modelo origen Experiment24-7B: https://huggingface.co/yam-peleg/Experiment24-7B
- Modelo origen Experiment26-7B: https://huggingface.co/yam-peleg/Experiment26-7B
- Modelo origen Experiment28-7B: https://huggingface.co/yam-peleg/Experiment28-7B
- Pagina de descargas del autor: https://hf.tst.eu/model#yam-pastiche-7B-GGUF
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
