# IteraCompute/IteraCoder-9B-v3-GGUF

## Resumen

IteraCoder-9B-v3-GGUF es la distribucion cuantizada en formato GGUF del modelo IteraCoder-9B-v3 de IteraCompute, un modelo de 9.197 millones de parametros orientado a generacion de codigo y uso de herramientas (tool use). El autor lo describe como un "coding agent" destilado de un modelo maestro y afinado en tres etapas: rsLoRA+ SFT, ORPO ligero y RLVR (refuerzo con recompensa verificable) de 96 tareas. Su objetivo es ofrecer capacidades de agente de codigo en hardware de consumo, concretamente en una unica GPU de 8 GB (RTX 4060) o un Mac de 16 GB.

El modelo parte de la base Qwen/Qwen3.5-9B, de la que hereda la arquitectura transformer y los idiomas ingles y chino. IteraCompute reporta un 72,22 % de Pass@1, un 100,00 % de exito en tool use y una velocidad 1,26x superior en su evaluacion interna. Esta version GGUF incluye tres cuantizaciones (Q4_K_M, Q6_K y Q8_0) que permiten desplegar el modelo con Ollama, llama.cpp o LM Studio sin necesitar acceso a la GPU del servidor de origen.

Es relevante porque combina un peso relativamente pequeno (5,43 GiB en Q4_K_M) con especializacion en generacion de codigo, tool calling y razonamiento en varios pasos, y se publica bajo licencia Apache 2.0, lo que facilita el uso comercial y la integracion local en pipelines de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-9B) |
| Parametros totales | 9.197.093.888 (9.197 millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (5.561,8 MiB / 5,43 GiB), Q6_K (7.208,7 MiB / 7,04 GiB), Q8_0 (9.332,7 MiB / 9,11 GiB) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Modelo base | IteraCompute/IteraCoder-9B-v3, Qwen/Qwen3.5-9B |
| Tamano del repositorio | 23,2 GB |
| Libreria | gguf |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen/Qwen3.5-9B, con 9.197 millones de parametros totales. IteraCompute indica que el afinado se realizo en tres fases: una primera etapa de rsLoRA+ SFT sobre conocimiento destilado de un modelo maestro, una segunda de ORPO (odd ratio preference optimisation) con peso ligero y una tercera de RLVR (reinforcement learning with verifiable rewards) sobre 96 tareas. La model card menciona tambien un pipeline publicado en GitHub con esas tres etapas (rsLoRA+ SFT, ORPO y Online GRPO-RLVR).

La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset. Si se indica que el modelo esta especializado en tareas de codigo y agentes, y que las etiquetas think reducen su uso (se menciona una reduccion en el modelo hermano de 4B, no en este 9B, por lo que el dato concreto no aplica a esta ficha). El formato GGUF se genero a partir del modelo original IteraCoder-9B-v3, que a su vez deriva de Qwen3.5-9B.

## Capacidades

- Generacion de codigo en multiples lenguajes (el autor destaca capacidades de coding agent).
- Razonamiento en varios pasos con modo de pensamiento (etiquetas think), orientado a tareas de agente.
- Soporte de tool calling / function calling con un 100,00 % de exito reportado por el autor.
- Capacidades de agente: la model card lo describe como un "coding agent" entrenado con RLVR de 96 tareas.
- Multilingue: ingles y chino (segun el campo language de la model card).
- Conversacional: la etiqueta conversational y el pipeline text-generation indican uso en chat multi-turno.
- Compatibilidad con endpoints OpenAI (etiqueta endpoints_compatible).

## Casos de uso

- Asistente de codigo en el IDE: el modelo puede ejecutarse localmente en una GPU de 8 GB (RTX 4060) o un Mac de 16 GB con Q4_K_M, integrarse via Ollama o llama.cpp y ofrecer autocompletado o generacion de funciones sin enviar codigo a una API externa.
- Agente de desarrollo automatizado: su 100 % de exito reportado en tool use y su entrenamiento con RLVR de 96 tareas lo hacen adecuado para agentes que llaman herramientas (busqueda en repositorio, ejecucion de tests, edicion de ficheros) en flujos multi-paso.
- Generacion de tests y parches: con soporte de razonamiento multi-paso, se puede usar en pipelines de integracion continua para proponer tests o parches y validarlos con ejecucion real.
- Despliegue en portatil o estacion sin GPU dedicada: las cuantizaciones Q4_K_M y Q6_K caben en 8-16 GB de RAM y permiten uso offline en entornos de desarrollo sin conexion.
- Atencion al cliente tecnica con tool calling: el modelo puede contestar consultas y llamar funciones de backend (consulta de estado, creacion de tickets) gracias a su soporte conversacional y de function calling.
- Razonamiento asistido en chino: al soportar ingles y chino, sirve para equipos que documentan o consultan codigo en chino sin depender de modelos multilingues mayores.
- Evaluacion comparativa local: al incluir tres cuantizaciones, permite medir el impacto de Q4_K_M vs Q6_K vs Q8_0 en calidad y velocidad en el propio hardware antes de fijar una configuracion de produccion.

## Benchmarks y rendimiento

La model card reporta resultados agregados en su evaluacion interna de 36 tareas deterministas, sin tabla de benchmarks por tarea ni comparativa con modelos de terceros:

| Metrica | Resultado reportado |
|---|---|
| Pass@1 | 72,22 % |
| Exito en tool use | 100,00 % |
| Velocidad relativa | 1,26x |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otras pruebas estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,4 GiB en Q4_K_M, 7,0 GiB en Q6_K y 9,1 GiB en Q8_0 (datos del tamano de los ficheros GGUF). Conviene anadir margen para la cache KV segun la longitud de contexto, que no se especifica.
- GPU objetivo declarada por el autor: 1x GPU de 8 GB (RTX 4060) o Mac de 16 GB.
- Cabe en GPUs de consumo: si en RTX 4060 8 GB con Q4_K_M; en GPU de 8-10 GB con Q6_K; Q8_0 requiere unos 10 GB o mas o puede ejecutarse en CPU.
- Opciones de despliegue: Ollama (`ollama run hf.co/IteraCompute/IteraCoder-9B-v3-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf IteraCompute/IteraCoder-9B-v3-GGUF:Q4_K_M -cnv`) y LM Studio (etiquetas lm-studio, ollama, llama-cpp). No se indica soporte de vLLM o TGI para esta publicacion GGUF.
- Latencia y throughput: no disponible; el autor solo declara una mejora de 1,26x respecto a su version base, sin valores absolutos.

## Comparativa con modelos similares

Dentro de la propia familia IteraCoder, la model card incluye estos datos:

| Modelo | Parametros | Cuantizacion Q4_K_M | Pass@1 | Licencia | Observaciones |
|---|---|---|---|---|---|
| IteraCoder-9B-v3-GGUF | 9,2B (dato de metadatos) | 5,43 GiB | 72,22 % | Apache 2.0 | Modelo de esta ficha; base Qwen3.5-9B |
| IteraCoder-9B-v2-GGUF | 9B | 5,43 GiB | 91,7 % | No disponible en esta busqueda | El autor reporta un Pass@1 superior al de v3 en su evaluacion |
| IteraCoder-27B-v3-GGUF | 27B | 15,84 GiB | 86,1 % | No disponible en esta busqueda | Requiere 24 GB GPU o 32 GB Mac |
| IteraCoder-4B-v2 | 4B | 2,62 GiB | 69,4 % | No disponible en esta busqueda | Version menor; 2,58x mas rapido |

No se dispone de comparativas frente a modelos de terceros (por ejemplo, bases Qwen equivalentes o CodeLlama) en la informacion proporcionada, ni de datos por tarea que permitan verificar las cifras.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; el modelo hereda los posibles sesgos de Qwen/Qwen3.5-9B y del dataset de codigo usado en el afinado.
- Riesgo de alucinacion: no se reporta tasa de alucinacion medida; como modelo generativo de codigo y agentes, puede proponer APIs, ficheros o resultados inexistentes. No hay evaluacion publicada de fiabilidad.
- Contexto e idioma: no se especifica la longitud de contexto; el campo language de la model card solo lista ingles y chino (no castellano). El uso en espanol no esta garantizado por el autor.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card no incluye avisos legales adicionales; conviene revisar el modelo base Qwen/Qwen3.5-9B por si impusiera terminos adicionales.
- Caveats de produccion: el repositorio tiene 0 descargas y esta recien creado (2026-12-24), sin validacion independiente; las cifras de Pass@1, tool use y velocidad son autoinformadas en 36 tareas deterministas y sin tabla detallada por tarea. Ademas, el propio autor reporta un Pass@1 inferior al de IteraCoder-9B-v2 (72,22 % frente a 91,7 %), por lo que v3 no debe considerarse una mejora automatica sobre v2 sin evaluacion propia.
- Solo incluye cuantizaciones Q4_K_M, Q6_K y Q8_0; no hay Q2, Q3 ni Q5 publicadas.
- La model card contiene numerosos apartados promocionales con enlaces a productos comerciales de IteraCompute (API, IteraBot, kits de cuantizacion) que no afectan al modelo pero deben separarse de la documentacion tecnica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-9B-v3-GGUF
- Modelo base (no cuantizado): https://huggingface.co/IteraCompute/IteraCoder-9B-v3
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B
- IteraCoder-9B-v2: https://huggingface.co/IteraCompute/IteraCoder-9B-v2
- IteraCoder-9B-v2-GGUF: https://huggingface.co/IteraCompute/IteraCoder-9B-v2-GGUF
- IteraCoder-27B-v3: https://huggingface.co/IteraCompute/IteraCoder-27B-v3
- IteraCoder-27B-v3-GGUF: https://huggingface.co/IteraCompute/IteraCoder-27B-v3-GGUF
- IteraCoder-4B-v2: https://huggingface.co/IteraCompute/IteraCoder-4B-v2
- IteraCoder-2B-v2: https://huggingface.co/IteraCompute/IteraCoder-2B-v2
- Coleccion IteraCoder Adaptive Family: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-family-08b-2b-4b-9b-27b-6b18fca94c0b2c3f98c28deb
- Coleccion de cuantizaciones NVFP4 y MXFP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Organizacion IteraCompute: https://huggingface.co/IteraCompute
- Web IteraCompute: https://iteracompute.com/
- Catalogo de modelos: https://iteracompute.com/models/
- Repositorio de pipeline de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Repositorio iteraCoder-4b-adaptive: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Repositorio agent-skills-mcp: https://github.com/IteraCompute/agent-skills-mcp
- IteraBot (asistente de escritorio): https://iteracompute.com/harness/
- IteraBot en Microsoft Store: https://apps.microsoft.com/detail/9MT45W3LQC6N
- Releases de IteraBot: https://github.com/IteraCompute/IteraBot-Releases
