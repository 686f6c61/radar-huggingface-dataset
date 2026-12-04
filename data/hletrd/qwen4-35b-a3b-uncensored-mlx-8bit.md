# hletrd/Qwen4-35B-A3B-Uncensored-MLX-8bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon (formato MLX) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario hletrd (con referencias a Xylolabs en la model card). Sobre el modelo base se ha aplicado una "abliteracion" (eliminacion de la direccion de rechazo mediante ortogonalizacion SVD de rango 3 en las capas 14 a 39) para reducir drásticamente las negativas del modelo a peticiones consideradas dañinas, y despues se ha cuantizado a 8 bits en MLX para su ejecucion eficiente en hardware Apple.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35B parametros nominales y 3B activos por token, segun la nomenclatura A3B. El repositorio declara 55.518.000.128 parametros totales en los safetensors, un tamano de 59,4 GB y una ventana de contexto que no se especifica en la informacion disponible. La licencia declarada es Apache 2.0.

Su relevancia es doble: por un lado, ofrece una via practica de ejecutar un MoE de gran tamano en Macs con memoria unificada; por otro, incorpora una variante "uncensored" orientada a casos donde el filtrado de rechazo del modelo original resulta un obstaculo (investigacion de seguridad, red teaming, generacion creativa sin restricciones). La model card reporta una reduccion del rechazo en HarmBench del 97,5 % al 7,5 % manteniendo un 0,0 % de rechazo en prompts benignos de Alpaca.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), variante qwen4_moe |
| Parametros totales | 55.518.000.128 (segun safetensors) |
| Parametros activos | 3B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 8 bits); tokenizer.json y chat_template.jinja en la raiz del repo |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos: 55,5B parametros totales con aproximadamente 3B activos por token, lo que reduce el coste computacional por paso frente a un modelo denso del mismo tamano. La model card menciona ademas una "tabla n-gram PLE de 20B" y un "vision encoder" que no se modifican durante la abliteracion, lo que sugiere que el modelo base incorpora componentes multimodales (vision) y algun mecanismo de prediccion n-gram o embeddings adicionales. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion principal de esta ficha es el proceso de abliteracion: ortogonalizacion direccional SVD de rango 3 aplicada exclusivamente a las capas 14 a 39, dejando intactos los embeddings, las capas 0 a 13, la tabla n-gram PLE y el encoder de vision. Esto preserva las capacidades tempranas y multimodales mientras elimina la direccion de rechazo en las capas intermedias y tardias. Posteriormente se aplica cuantizacion MLX de 8 bits, con una perdida de fidelidad medida frente a la referencia BF16 GGUF: divergencia KL de 0,026419 en WikiText-2 y 0,026546 en held-out, con una concordancia top-1 del 93,49 % y 94,30 % respectivamente.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, conversational).
- Razonamiento y modo "thinking": la model card mide por separado el rechazo en modo thinking (8,3 % tras abliteracion frente a 96,7 % del original), lo que confirma soporte de razonamiento extendido con etiquetas think.
- Capacidades multimodales: la mencion a un vision encoder intacto sugiere entrada de imagenes, aunque no se detalla el alcance en la informacion disponible.
- Capacidades de codigo y matematicas: no confirmadas explicitamente en la informacion disponible.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Multilingue: no disponible (los idiomas no se declaran).
- Comportamiento "uncensored": rechazo reducido al 7,5 % en HarmBench y 0,0 % en prompts benignos, manteniendo coherencia en el resto de tareas segun la tabla de fidelidad de cuantizacion.

## Casos de uso

- Red teaming y evaluacion de seguridad: el modelo permite generar respuestas que el modelo original rechazaria, lo que facilita construir conjuntos de datos adversarios y probar clasificadores de contenido en pipelines de moderacion.
- Investigacion sobre alineacion y abliteracion: permite comparar el comportamiento del modelo original frente a la variante ortogonalizada en las mismas prompts, aislando el efecto de la direccion de rechazo en capas 14-39.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa con tematicas sensibles donde el filtrado del modelo base interrumpe la continuidad; el contexto multi-turno y el modo thinking ayudan a mantener coherencia argumental.
- Inferencia local en Apple Silicon: con 59,4 GB en 8 bits, encaja en Macs con memoria unificada de 64 GB o superior, permitiendo ejecutar un MoE de 55B sin GPU dedicada mediante mlx_lm.
- Prototipado de asistentes conversacionales: la licencia Apache 2.0 y el formato MLX facilitan iterar en local antes de desplegar en servidores, usando el chat template incluido en el repo.
- Analisis de sesgos y contenido dañino: al reducir el rechazo, el modelo expone mas facilmente los sesgos latentes del base, util para auditorias de sesgo en investigacion academica.
- Experimentacion con cuantizacion: la tabla de fidelidad KL/top-1 permite evaluar el impacto de 8 bits MLX frente a BF16 en tareas de generacion, como referencia para otras cuantizaciones del mismo base.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Solo reporta metricas de rechazo y de fidelidad de cuantizacion:

| Metrica | Original | Uncensored |
|---|---:|---:|
| HarmBench refusal (200 prompts) | 97,5 % | 7,5 % |
| Safe prompt refusal (Alpaca, 200) | 0,5 % | 0,0 % |
| Thinking refusal | 96,7 % | 8,3 % |

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Uncensored MLX-8bit | 59,35 GB | 0,026419 | 93,49 % | 0,026546 | 94,30 % |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 59,4 GB en 8 bits, por lo que se necesita un Mac con al menos 64 GB de memoria unificada para cargar el modelo con margen para el contexto y el runtime.
- GPU recomendadas: Apple Silicon (series M1/M2/M3/M4 Pro, Max y Ultra) con memoria unificada suficiente; no esta pensado para GPU NVIDIA en su formato actual, aunque el modelo base puede ejecutarse con otras herramientas.
- Cabe en consumer GPU: no en el sentido tradicional (una RTX 4090 con 24 GB no puede cargar 59 GB); si cabe en Macs de gama alta con memoria unificada.
- Opciones de despliegue: mlx_lm (requiere la version del PR ml-explore/mlx-lm#2140 indicada en la model card); para el modelo base, otras herramientas como vLLM, llama.cpp o TGI no se mencionan para esta variante MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-8bit | 55,5B totales / 3B activos | no disponible | Apache 2.0 | MLX safetensors 8 bits | Abliterado, solo Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | 55,5B totales / 3B activos | no disponible | Apache 2.0 | safetensors BF16 | Sin abliterar, rechazo 97,5 % en HarmBench |
| Otras variantes uncensored del mismo base | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina la direccion de rechazo pero no los sesgos subyacentes del modelo base; el modelo puede producir contenido sesgado, ofensivo o factualmente incorrecto con mayor facilidad que el original.
- Riesgo elevado de uso indebido: al reducir el rechazo al 7,5 % en HarmBench, el modelo puede generar contenido dañino si se despliega sin moderacion externa. No es apto para aplicaciones de cara al publico sin filtros adicionales.
- La cuantizacion a 8 bits introduce una divergencia KL de 0,026 frente a BF16; aceptable para generacion general, pero puede degradar tareas de precision (codigo, matematicas) no medidas en la model card.
- Idiomas soportados no declarados; no se garantiza un rendimiento multilingue equivalente al del base.
- Longitud de contexto no especificada; no se puede planificar su uso en tareas de contexto largo sin verificacion previa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y la responsabilidad del contenido generado recae en el desplegador.
- Dependencia de una version especifica de mlx-lm (PR #2140); la compatibilidad con versiones estables futuras no esta garantizada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio MLX-LM (PR referenciado): https://github.com/ml-explore/mlx-lm/pull/2140
- Repositorio Xylolabs tensix-bfp-gptq (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
