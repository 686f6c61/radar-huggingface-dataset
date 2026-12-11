# Leeshine/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B Uncensored GGUF es una cuantizacion no oficial del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario Leeshine y derivada del trabajo de cuantizacion de AtomicChat. El modelo base es un transformer de tipo Mixture of Experts (MoE) de Qwen, con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, segun indica el propio nombre del modelo. Esta version concreta aplica una tecnica de "abliteration" (eliminacion de rechazos) sobre los pesos originales y los distribuye en formato GGUF para su ejecucion en llama.cpp.

El problema que aborda es doble: por un lado, ofrece una version del modelo sin los mecanismos de rechazo entrenados por el fabricante, orientada a casos de uso donde el filtrado de contenido resulta limitativo; por otro, empaqueta el modelo en cuantizaciones de 2 a 8 bits para hacerlo ejecutable en hardware de consumo. La model card menciona cuantizaciones que van de 23 GB a 60 GB, con variantes AD-IQ2_XS, AD-IQ4_XS y otras, e incluye un adaptador LoRA opcional de reparacion (rank 8) que mejora la eficiencia de generacion.

Es relevante en el contexto de la IA open source porque combina tres tendencias: la popularizacion de arquitecturas MoE eficientes en inferencia, la distribucion comunitaria de modelos "sin censura" y la madurez del ecosistema GGUF/llama.cpp para despliegue local. La licencia declarada es Apache 2.0, aunque la modificacion de pesos plantea dudas sobre la validez de esa licencia respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun el nombre del modelo base |
| Parametros totales | 35.000 millones (35B) segun nombre; el campo safetensors del repo indica 26.817.024 (dato inconsistente, probablemente recuento parcial) |
| Parametros activos | Aproximadamente 3.000 millones (3B) por token, segun el sufijo A3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AD-IQ2_XS, AD-IQ4_XS y otras variantes GGUF; rangos de 23 GB a 60 GB; tambien safetensors BF16, NVFP4 y FP8 en el repo de AtomicChat |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (declarada) |
| Formato de pesos | GGUF (llama.cpp), safetensors (BF16/FP8/NVFP4 en repo asociado) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es, por su denominacion, un transformer con arquitectura Mixture of Experts: 35.000 millones de parametros totales de los cuales se activan aproximadamente 3.000 millones por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF, DPO o aprendizaje por refuerzo. Tampoco se especifica si emplea innovaciones como atencion lineal, decodificacion especulativa o modos de razonamiento extendido, aunque la referencia a "high reasoning effort" en los benchmarks sugiere soporte de razonamiento configurable.

La modificacion principal de esta ficha es la abliteration: se eliminan o atenuan las direcciones de activacion asociadas al rechazo de peticiones, de modo que el modelo deja de declinar instrucciones que el original rechazaria. Segun la model card, en sus pruebas el Qwen original rechazo 19 de 20 prompts daninos, mientras que la variante AD-IQ4_XS no rechazo ninguno de ellos ni ninguno de 20 prompts seguros. Ademas, la version v6 incorpora una actualizacion de "shared-expert" y un adaptador LoRA de reparacion de rango 8 que reduce la verbosidad: en 300 tareas emparejadas genero un 19,1% menos de tokens y tardo un 17,1% menos en completar, con una precision agregada de 259/300 frente a 256/300 del baseline.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con soporte de un modo de razonamiento de alta intensidad ("high reasoning effort") segun la configuracion de los benchmarks.
- Procesamiento de imagen y texto: el pipeline declarado es image-text-to-text, por lo que el modelo base es multimodal.
- Codigo y matematicas: los benchmarks reportados incluyen MATH-500 y tareas de BIG-Bench Hard, lo que indica capacitacion para razonamiento matematico y logico.
- Respuesta sin rechazos: la abliteration elimina los mecanismos de negativa ante prompts considerados daninos por el modelo original.
- Soporte de cuantizacion dinamica con tabla n-gram separada (tensor `per_layer_token_embd.weight` en el segundo shard), lo que sugiere decodificacion asistida por n-gramas para acelerar la generacion.
- Compatibilidad con llama.cpp y llama-server, incluyendo carga de adaptadores LoRA en tiempo de ejecucion.
- Capacidades de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y multi-step reasoning: no disponible de forma explicita, aunque el modo de razonamiento elevado es compatible con flujos agenticos.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar como la abliteration afecta a la distribucion de respuestas y a la calibracion del modelo, comparando pares de prompts seguros y daninos con las metricas publicadas (20 prompts de cada tipo).
- Generacion creativa sin restricciones tematicas: escritura de ficcion, guiones o narrativa que aborde violencia, temas adultos o contenido sensible que el modelo original rechazaria, ejecutandose localmente en llama.cpp.
- Despliegue local en hardware de consumo: las cuantizaciones de 23 GB (AD-IQ2_XS) o superiores permiten ejecutar un MoE de 35B en GPU con 24-48 GB de VRAM, algo inviable con el modelo en BF16.
- Evaluacion comparativa de cuantizaciones: el repo incluye benchmarks emparejados sobre AD-IQ4_XS con intervalos bootstrap, util para estudiar el impacto de la cuantizacion y del adaptador de reparacion en calidad y latencia.
- Prototipado de asistentes multimodales: al ser image-text-to-text, puede emplearse en tareas de descripcion de imagenes, respuesta visual a preguntas o extraccion de informacion de documentos escaneados, siempre que se acepte el riesgo de contenido no filtrado.
- Reduccion de coste en inferencia por token: con solo 3B parametros activos por token, es adecuado para servir cargas de trabajo de razonamiento a bajo coste computacional en comparacion con modelos densos de 30B o mas.
- Integracion en pipelines de llama.cpp: el soporte de llama-server y de LoRA en caliente facilita su inclusion en servicios internos con requisitos de privacidad (sin salida a APIs externas).

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a la comparacion entre la version anterior de AD-IQ4_XS y la v6 con adaptador de reparacion, sobre 300 tareas emparejadas, con dos A100 PCIe de 40 GB, seed 42, razonamiento alto y limite de 2.048 tokens de generacion.

| Metrica | AD-IQ4_XS anterior | v6 + repair |
|---|---:|---:|
| Tokens generados medios | 646,7 | 523,2 |
| Segundos medios hasta completar | 6,45 | 5,35 |
| Respuestas que alcanzan el limite de tokens | 32/300 | 15/300 |
| MMLU-Pro correctas | 103/140 | 107/140 |
| MATH-500 correctas (subconjunto entero) | 94/100 | 94/100 |
| BIG-Bench Hard correctas (6 tareas) | 59/60 | 58/60 |
| Total correctas | 256/300 | 259/300 |

Los intervalos bootstrap del 95% indican un ahorro de 84-166 tokens y 0,71-1,52 segundos por tarea; la diferencia de precision fue de +1,0 punto porcentual (intervalo -2,3 a +4,3). La proporcion de spans repetidos de 16 tokens en el razonamiento cayo del 0,216% al 0,127%. No se han publicado resultados de benchmarks del modelo base ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 23 GB para AD-IQ2_XS y hasta 60 GB para las cuantizaciones mas grandes, segun la horquilla indicada en la model card. AD-IQ4_XS se situa en el rango medio.
- GPU recomendadas: los benchmarks se ejecutaron en dos A100 PCIe de 40 GB, lo que sugiere que las cuantizaciones altas requieren 40-80 GB. Para AD-IQ2_XS o AD-IQ4_XS podria bastar una RTX 4090 (24 GB) o una A6000 (48 GB), aunque no se confirma en la informacion.
- Cabe en GPU de consumo: probablemente si con las cuantizaciones de 2-4 bits en tarjetas de 24 GB, siempre que se acepte el deterioro de calidad asociado.
- Opciones de despliegue: llama.cpp (llama-server), Atomic Chat, y API a traves de aimlapi.com. No se menciona soporte de vLLM ni TGI.
- Latencia y throughput: en la configuracion de dos A100 40 GB, 5,35 segundos medios por tarea con hasta 2.048 tokens de generacion en la version v6 + repair. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored GGUF (este) | 35B totales / ~3B activos | no disponible | apache-2.0 | GGUF, safetensors | Abliterado, multimodal, con LoRA de reparacion |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | no disponible | safetensors | Modelo original con rechazos; referencia de comparacion |
| Otras variantes uncensored de Qwen | no disponible | no disponible | no disponible | GGUF | No se dispone de datos en la informacion proporcionada |

No se dispone de informacion sobre modelos comparables de otros fabricantes (por ejemplo, Llama o Mistral en configuracion MoE equivalente) en la documentacion aportada.

## Limitaciones y advertencias

- La abliteration elimina los rechazos: el modelo respondera a prompts daninos, lo que supone un riesgo de seguridad y de cumplimiento normativo si se despliega sin filtros externos.
- No se han publicado evaluaciones de sesgo, toxicidad ni robustez mas alla del test de 20+20 prompts de la model card.
- Riesgo elevado de alucinacion en tareas factuales, sin datos de calibracion disponibles.
- La licencia Apache 2.0 esta declarada por el autor de la cuantizacion, pero la modificacion de pesos puede entrar en conflicto con los terminos del modelo base Qwen; conviene verificar antes de un uso comercial.
- El campo de parametros totales del repo (26.817.024) no coincide con el nombre del modelo (35B); la discrepancia no se explica en la informacion.
- No se especifican idiomas soportados ni longitud de contexto, lo que impide garantizar su comportamiento en castellano o en tareas de contexto largo.
- El adaptador LoRA de reparacion es opcional y solo se ha evaluado sobre AD-IQ4_XS; el resto de formatos carece de benchmark asociado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.
- El tamano del repo (517,5 GB) refleja la multiplicidad de cuantizaciones; descargar solo los shards necesarios para evitar consumo excesivo de disco.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/Leeshine/Qwen4-35B-A3B-Uncensored-GGUF
- Repo de cuantizacion original de AtomicChat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Atomic Chat: https://atomic.chat/
- Discord: https://discord.gg/8wGSsvmg4V
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X (Twitter): https://x.com/atomic_chat_hq
- API: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Resultados de test publicos: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
