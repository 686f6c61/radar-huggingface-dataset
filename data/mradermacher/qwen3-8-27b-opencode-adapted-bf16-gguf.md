# mradermacher/Qwen3.8-27B-opencode-adapted-bf16-GGUF

## Resumen

Qwen3.8-27B-opencode-adapted-bf16-GGUF es una coleccion de cuantizaciones GGUF estaticas del modelo prithivMLmods/Qwen3.8-27B-opencode-adapted-bf16, un ajuste fino de la familia Qwen3.8 orientado a tareas de agentes y generacion de codigo en entornos de tipo opencode. El trabajo de cuantizacion lo firma mradermacher, conocido por publicar versiones GGUF de modelos populares para su uso con llama.cpp y derivados. El modelo base cuenta con 27.320.697.856 parametros (aproximadamente 27,3 mil millones) y se distribuye bajo licencia Apache 2.0.

El interes de esta publicacion radica en que empaqueta un modelo de 27B especializado en agentes y harness de evaluacion en formatos GGUF que van desde 11,3 GB (Q2_K) hasta 29,1 GB (Q8_0), lo que permite ejecutarlo en hardware de consumo con cuantizaciones agresivas o en GPUs profesionales con las de mayor calidad. Los tags del modelo (mtp, grpo, async-grpo, lora, agents, harbor, openenv, opencode, harness-adapter) apuntan a un entrenamiento con refuerzo asincrono y adaptadores LoRA sobre entornos de agente, lo que lo hace relevante para quienes construyen pipelines de agentes que ejecutan codigo.

No obstante, la informacion publicada es escasa: no se detalla la longitud de contexto, los idiomas soportados (solo se declara "en"), ni se incluyen resultados de benchmarks. Esta ficha se limita a lo que la model card y los metadatos de Hugging Face permiten verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base Qwen3.8-27B; no se detalla en la model card) |
| Parametros totales | 27.320.697.856 (27,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); existen tambien cuantizaciones ponderadas/imatrix en el repo i1-GGUF |
| Idiomas soportados | en (segun la model card); no se detallan mas idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base se publica en bf16 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. Por el nombre y la familia (Qwen3.8-27B) se infiere que se trata de un transformer denso de 27,3 mil millones de parametros, pero no se confirma en la documentacion disponible. El modelo base es prithivMLmods/Qwen3.8-27B-opencode-adapted-bf16, y esta publicacion es unicamente su conversion a GGUF mediante el pipeline de mradermacher (quantize_version 2, output_tensor_quantised 1, convert_type hf).

Los tags del modelo base revelan parte del proceso de entrenamiento: grpo y async-grpo (Group Relative Policy Optimization, en variante asincrona), lora (adaptadores de bajo rango), y una bateria de datasets orientados a agentes (harness-hub/scale800-harbor, harness-hub/harness-adapters, harness-hub/termgrade-train-harbor, ai-and/termgrade-environments). Tambien aparece el tag mtp, que en la familia Qwen suele asociarse a multi-token prediction. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases adicionales de RLHF o DPO mas alla del GRPO mencionado. Cualquier afirmacion sobre atencion lineal, decodificacion especulativa u otras innovaciones no esta respaldada por la informacion disponible.

## Capacidades

- Generacion de texto conversacional (pipeline declarado: text-generation-inference, conversacional).
- Especializacion en tareas de agente: los tags agents, harbor, openenv, opencode y harness-adapter indican entrenamiento sobre entornos de ejecucion de codigo y harness de evaluacion.
- Soporte de tool calling y function calling: inferido del enfoque en agentes y del tag harness-adapter, aunque no se documenta explicitamente en la model card.
- Razonamiento multi-paso y ejecucion de tareas en entornos: el uso de GRPO asincrono sugiere entrenamiento con recompensas basadas en resultados de entorno.
- Generacion de codigo: el sufijo opencode y los datasets termgrade apuntan a evaluacion y entrenamiento en tareas de terminal y codigo.
- Capacidades multilingues: limitadas a ingles segun la model card; no se declaran otros idiomas.
- Modo thinking: no confirmado en la informacion disponible.

## Casos de uso

- Agentes de codigo autonomos: el modelo esta ajustado sobre harness de tipo opencode y entornos termgrade, por lo que encaja en pipelines donde el agente edita ficheros, ejecuta comandos y verifica resultados en terminal. Su cuantizacion Q4_K_M (17,1 GB) permite desplegarlo en una unica GPU de 24 GB.
- Automatizacion de tareas de terminal: los datasets termgrade-train-harbor y termgrade-environments sugieren entrenamiento especifico en resolucion de tareas de linea de comandos, util para agentes de operaciones y CI/CD.
- Evaluacion de agentes en harness personalizados: el tag harness-adapter indica que el modelo fue adaptado para integrarse en harness de evaluacion, lo que lo hace adecuado como sujeto de pruebas en benchmarks de agentes.
- Asistente de programacion en local: con Q4_K_S o Q4_K_M (15,9-17,1 GB) puede ejecutarse en una RTX 4090 o similar mediante llama.cpp u Ollama, ofreciendo asistencia de codigo sin dependencia de la nube.
- Prototipado de pipelines de RL para agentes: al estar entrenado con GRPO asincrono, sirve como punto de partida para experimentos de refuerzo sobre entornos de ejecucion.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 permite uso comercial sin restricciones adicionales, adecuado para productos internos o servicios externos.
- Investigacion sobre cuantizacion: la disponibilidad de 11 variantes GGUF (desde Q2_K hasta Q8_0) permite estudiar el impacto de la cuantizacion en tareas de agente con un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: 11,3 GB
  - Q3_K_S: 12,4 GB
  - Q3_K_M: 13,8 GB
  - Q3_K_L: 15,0 GB
  - IQ4_XS: 15,8 GB
  - Q4_K_S: 15,9 GB
  - Q4_K_M: 17,1 GB
  - Q5_K_S: 19,1 GB
  - Q5_K_M: 19,7 GB
  - Q6_K: 22,5 GB
  - Q8_0: 29,1 GB
- GPU recomendadas: para Q4_K_M y superiores, una RTX 4090 (24 GB) o A100/H100 de 40-80 GB segun la cuantizacion y la longitud de contexto. Las cuantizaciones Q2_K a Q3_K_L caben en GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) con contexto limitado.
- Cabe en GPU de consumo: si, en RTX 4090 con Q6_K o Q8_0 (con contexto moderado) y en GPUs de 16 GB con Q3_K_L o inferiores. En GPUs de 12 GB solo Q2_K con contexto muy reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF (por ejemplo, llama-cpp-python). El modelo base tambien puede servirse con vLLM o TGI en formato bf16, pero esta publicacion es exclusivamente GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-opencode-adapted-bf16-GGUF (este) | 27,3 B | no disponible | Apache 2.0 | GGUF | Ajuste para agentes y opencode |
| Qwen3.8-27B-opencode-adapted-bf16 (base) | 27,3 B | no disponible | Apache 2.0 | safetensors/bf16 | Modelo original sin cuantizar |
| Otras cuantizaciones del mismo base (i1-GGUF) | 27,3 B | no disponible | Apache 2.0 | GGUF (imatrix) | Variante ponderada del mismo modelo |

No se dispone de datos de rendimiento para comparar con alternativas de la misma categoria; la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- La model card no documenta la longitud de contexto, lo que impide planificar despliegues con ventanas largas sin verificar empiricamente.
- Solo se declara soporte de ingles; el rendimiento en castellano no esta verificado y podria degradarse.
- No se han publicado benchmarks, por lo que no es posible evaluar su calidad frente a alternativas sin pruebas propias.
- El ajuste fino se realizo sobre datasets de harness de agentes (harbor, termgrade, opencode); su comportamiento fuera de esos entornos puede ser menos fiable.
- Riesgo de alucinacion y de ejecucion de comandos incorrectos en tareas de terminal: cualquier agente que lo use debe operar en sandbox con permisos limitados.
- Las cuantizaciones Q2_K y Q3_K_S degradan notablemente la calidad; para tareas de agente se recomienda Q4_K_M o superior.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre el modelo base ni sobre los datos de entrenamiento.
- El repo ocupa 190,7 GB; la descarga de cuantizaciones individuales requiere seleccionar el fichero concreto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.8-27B-opencode-adapted-bf16-GGUF
- Modelo base: https://huggingface.co/prithivMLmods/Qwen3.8-27B-opencode-adapted-bf16
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Qwen3.8-27B-opencode-adapted-bf16-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen3.8-27B-opencode-adapted-bf16-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
