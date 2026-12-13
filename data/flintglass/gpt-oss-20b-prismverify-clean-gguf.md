# flintglass/GPT-OSS-20B-PrismVerify-Clean-GGUF

## Resumen

GPT-OSS-20B-PrismVerify-Clean-GGUF es la version cuantizada en formato GGUF del modelo flintglass/GPT-OSS-20B-PrismVerify-Clean, un ajuste fino del modelo abierto openai/gpt-oss-20b orientado especificamente a la deteccion de alucinaciones y a la evaluacion de fidelidad (faithfulness) en contextos de generacion aumentada por recuperacion (RAG). Lo desarrolla Flintglass Labs y se distribuye bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

El modelo parte de una arquitectura MoE (mezcla de expertos) de 20.914.757.184 parametros totales, con aproximadamente 3.600 millones de parametros activos por token, segun indica la model card. Se ofrece en tres cuantizaciones verificadas de llama.cpp (Q4_K_M, Q5_K_M y Q8_0), lo que facilita su despliegue en entornos locales y en infraestructura con GPU de gama media.

Su relevancia actual radica en que ataca un problema concreto de los sistemas RAG en produccion: decidir si una respuesta generada esta respaldada por el contexto recuperado. El ajuste se entreno con un corpus propio (flintglass/PrismVerify-Clean-Corpus) y declara no haber usado los conjuntos RAGTruth ni HaluEval, lo que reduce el riesgo de sobreajuste a benchmarks publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), base openai/gpt-oss-20b |
| Parametros totales | 20.914.757.184 (~21B) |
| Parametros activos | ~3.6B (segun model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (GGUF); pesos BF16 en el repo base |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors BF16 en el modelo base |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del gpt-oss-20b de OpenAI: un transformer con capas de mezcla de expertos, con unos 21B de parametros totales y aproximadamente 3.6B activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. Sobre esa base, Flintglass Labs aplico un ajuste fino supervisado con el corpus PrismVerify-Clean-Corpus, orientado a tareas de verificacion de fidelidad y deteccion de alucinaciones.

La model card indica que el entrenamiento empleo RLVR (reinforcement learning con recompensas verificables) y que el checkpoint final (step 20) se selecciono exclusivamente sobre el conjunto de validacion (400 pares, 800 filas, con una precision por pares del 97,00%). El conjunto de test consta de 500 pares contrafactuales disjuntos entre dominios (1.000 filas), incluyendo 209 pares de QA financiero y numerico. La evaluacion se realizo con decodificacion Harmony en modo greedy (temperature=0.0, max_tokens=512, reasoning_effort="low"). El modelo emplea las etiquetas think propias del formato Harmony para el razonamiento.

## Capacidades

- Deteccion de alucinaciones: clasifica si una respuesta esta respaldada por el contexto recuperado, con metricas especificas de fidelidad (Hallucination F1, tasa de falsos positivos).
- Verificacion de faithfulness en pipelines RAG: compara afirmaciones generadas contra documentos fuente.
- Clasificacion en tres clases: distingue entre respuestas fieles, alucinadas y casos intermedios, segun la metrica de 3-Class Accuracy reportada.
- Razonamiento con modo thinking: usa el formato Harmony de gpt-oss con etiquetas think y un parametro reasoning_effort configurable.
- QA financiero y numerico: rendimiento especifico medido en el subconjunto FinQA del benchmark interno.
- Generacion de texto conversacional: pipeline text-generation con soporte de conversaciones multi-turno.
- Despliegue local: compatible con llama.cpp y ecosistema GGUF (Ollama, LM Studio, etc.).
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Verificacion de respuestas en sistemas RAG: el modelo actua como capa de control tras la generacion, comparando la respuesta con los fragmentos recuperados y marcando posibles alucinaciones antes de mostrarla al usuario. Es adecuado por su F1 de alucinacion del 98,90% en el benchmark interno.
- Auditoria de QA financiero: con una precision por pares del 96,65% en el subconjunto FinQA, sirve para validar respuestas numericas generadas a partir de informes y estados financieros.
- Filtrado de contenido en produccion: al ejecutarse en formato GGUF con cuantizacion Q4_K_M, puede desplegarse como servicio de moderacion de fidelidad en infraestructura modesta.
- Evaluacion offline de pipelines de generacion: integrado en procesos batch para puntuar la fidelidad de grandes volumenes de respuestas generadas contra sus fuentes.
- Deteccion de contradicciones en resumenes: el modelo puede comparar un resumen con el documento original y senalar afirmaciones no respaldadas.
- Prototipado e investigacion en entornos sin GPU de datacenter: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecucion local con llama.cpp para experimentar con tecnicas de verificacion.
- Control de calidad en asistentes conversacionales: como paso previo a la entrega de respuestas en atencion al cliente automatizada, reduciendo el riesgo de afirmaciones sin respaldo documental.

## Benchmarks y rendimiento

Resultados medidos sobre el modelo sin cuantizar (n = 500 pares, 1.000 filas, decodificacion Harmony greedy, max_tokens=512):

| Modelo | Precision por pares | F1 alucinacion | FPR | Precision 3 clases | FinQA por pares | FPR FinQA | Tokens medios |
|---|---:|---:|---:|---:|---:|---:|---:|
| openai/gpt-oss-20b (base) | 94,80% | 97,36% | 1,20% | 94,30% | 91,39% | 1,44% | 126,7 |
| flintglass/GPT-OSS-20B-PrismVerify-Clean | 97,80% | 98,90% | 1,40% | 98,70% | 96,65% | 1,91% | 177,9 |
| Delta vs base | +3,00 pts | +1,54 pts | +0,20 pts | +4,40 pts | +5,26 pts | +0,47 pts | +51,2 |

Baselines de referencia medidos en OpenRouter con max_tokens=384 y prompt no Harmony (segun la model card):

| Modelo de referencia | Precision por pares | F1 alucinacion | FPR | Precision 3 clases | FinQA por pares |
|---|---:|---:|---:|---:|---:|
| openai/gpt-oss-120b | 98,40% | 99,20% | 1,20% | 98,90% | 98,56% |
| qwen/qwen3.6-35b-a3b | 97,20% | 98,60% | 1,40% | 98,30% | 95,69% |
| google/gemma-4-31b-it | 97,00% | 98,49% | 1,00% | 97,00% | 93,78% |
| qwen/qwen3.8-27b | 96,40% | 98,20% | 2,00% | 97,70% | 94,74% |
| deepseek/deepseek-v3.2 | 88,20% | 93,74% | 1,80% | 90,90% | 76,56% |

Nota: los baselines de OpenRouter se midieron con una configuracion de decodificacion distinta (max_tokens=384, sin Harmony), por lo que la comparacion no es estrictamente equivalente.

## Requisitos de hardware

- VRAM estimada: Q4_K_M en torno a 12-13 GB; Q5_K_M en torno a 15-16 GB; Q8_0 en torno a 22-24 GB (estimaciones a partir de los ~21B parametros; no confirmadas en la model card).
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0; RTX 3090 o RTX 4080 para Q5_K_M; GPUs de 12 GB o superiores para Q4_K_M. Para despliegue en datacenter, A100 o H100 permiten ejecutar BF16 con holgura.
- Cabe en GPU de consumo: si, en RTX 4090 y GPUs con 12 GB o mas segun cuantizacion.
- Opciones de despliegue: llama.cpp (verificado con llama-cli segun la model card), Ollama y LM Studio por compatibilidad GGUF; vLLM y TGI requeririan los pesos BF16 del modelo base.
- Latencia y throughput: no disponibles; la model card solo reporta el consumo de tokens (177,9 de media frente a 126,7 del base).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision por pares (benchmark interno) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT-OSS-20B-PrismVerify-Clean | ~21B totales / 3,6B activos | no disponible | 97,80% | Apache-2.0 | GGUF y BF16 en Hugging Face |
| openai/gpt-oss-20b (base) | ~21B totales / 3,6B activos | no disponible | 94,80% | Apache-2.0 | Hugging Face |
| openai/gpt-oss-120b | ~120B | no disponible | 98,40% (OpenRouter, max=384) | Apache-2.0 | Hugging Face / OpenRouter |
| qwen/qwen3.6-35b-a3b | ~35B totales / MoE | no disponible | 97,20% (OpenRouter, max=384) | no disponible | OpenRouter |

La comparacion con los baselines de OpenRouter no es estrictamente equivalente por diferencias en la configuracion de decodificacion (max_tokens y formato de prompt).

## Limitaciones y advertencias

- Solo soporta ingles; no se declara soporte multilingue.
- La longitud de contexto no se especifica en la informacion disponible.
- El ajuste esta especializado en deteccion de fidelidad; su rendimiento en tareas generales de generacion puede degradarse respecto al modelo base.
- El FPR aumento ligeramente (de 1,20% a 1,40%) y el consumo de tokens crecio un 40% (de 126,7 a 177,9), lo que encarece la inferencia en produccion.
- Los benchmarks se midieron sobre el modelo sin cuantizar; las cuantizaciones GGUF solo pasaron una prueba de humo con llama-cli, sin evaluacion completa.
- Los conjuntos de evaluacion son internos (500 pares), por lo que la generalizacion a otros dominios no esta validada publicamente.
- Riesgo de alucinacion residual: aunque el modelo detecta alucinaciones, el propio modelo puede producir clasificaciones erroneas, especialmente en dominios alejados del corpus de entrenamiento.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales, pero conviene revisar las condiciones del modelo base gpt-oss-20b de OpenAI.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/GPT-OSS-20B-PrismVerify-Clean-GGUF
- Modelo base (BF16): https://huggingface.co/flintglass/GPT-OSS-20B-PrismVerify-Clean
- Modelo original de OpenAI: https://huggingface.co/openai/gpt-oss-20b
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismVerify-Clean-Corpus
- llama.cpp (runtime compatible): https://github.com/ggml-org/llama.cpp
