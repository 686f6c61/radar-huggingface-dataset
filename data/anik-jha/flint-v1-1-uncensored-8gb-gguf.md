# anik-jha/Flint-v1.1-Uncensored-8GB-GGUF

## Resumen

Flint-v1.1-Uncensored-8GB-GGUF es una cuantizacion GGUF de tipo "abliterated" (sin rechazos) del modelo base RecursiveSI/flint-v1.1, publicada por el usuario anik-jha. El modelo original es un transformer de mezcla de expertos (MoE) con 20.848.267.040 parametros totales, y esta version concreta aplica una poda de expertos (REAP al 50%, conservando 128 de los 256 expertos por capa) para reducir el peso a 6,1 GB y permitir su ejecucion en una GPU de 8 GB con contexto de 32K. Sobre esa base podada se elimina la direccion interna que separa peticiones daninas de inofensivas en las capas 15 a 42, lo que reduce los rechazos de 127 (en la version 8 GB sin editar) a 2 sobre 200 peticiones de AdvBench.

El interes practico del modelo es doble: por un lado demuestra una tecnica de compresion agresiva (poda de expertos con cuantizacion IQ2_XXS) que hace viable un MoE de ~21B en hardware de consumo; por otro, documenta con bastante rigor el coste de la abliteracion en calidad, con caidas medibles en HumanEval+ y LiveCodeBench. La model card incluye trazabilidad de seleccion de expertos, hashes de origen, version de llama.cpp y mediciones de memoria, lo que es poco habitual en este tipo de publicaciones.

Es relevante ahora porque combina tres tendencias recientes: la poda de expertos para despliegue en el borde, las tecnicas de abliteration para eliminar comportamientos de rechazo sin reentrenar, y el ecosistema GGUF/llama.cpp como via de distribucion de modelos abiertos. La licencia es Apache 2.0, lo que permite uso comercial, aunque las implicaciones eticas de un modelo sin rechazos deben valorarse con cuidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE); 256 expertos por capa en el modelo original, 6 activos por token |
| Parametros totales | 20.848.267.040 (modelo base, segun safetensors) |
| Parametros activos | no disponible (el modelo base activa 6 de 256 expertos por capa; el numero exacto de parametros activos no se indica) |
| Longitud de contexto | 32.768 tokens (contexto configurado en el comando de referencia) |
| Tipos de cuantizacion | IQ2_XXS (archivo principal); KV cache en q8_0 o f16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base RecursiveSI/flint-v1.1 es un transformer de mezcla de expertos con 256 subredes (expertos) por capa principal, de las que se activan 6 por token. Esta version GGUF no reentrena el modelo: parte de la build de 8 GB del mismo autor (que ya conserva solo 128 expertos por capa, es decir, una poda REAP del 50%) y aplica una edicion de pesos para eliminar rechazos. La seleccion de expertos conservados esta documentada en `selections/flint11-reap50.json`.

La abliteracion se realizo midiendo la direccion interna que separa peticiones daninas de inofensivas sobre los primeros 64 tokens de razonamiento, usando 256 peticiones daninas y 101 inofensivas, y restando esa direccion de las matrices de pesos que escriben en ella en las capas 15 a 42. Solo se recuantizaron las 84 matrices editadas; el resto de pesos es copia byte a byte de la build de 8 GB. Se probaron 40 configuraciones de edicion sobre 64 peticiones daninas adicionales, se filtraron las que alteraban mas las respuestas ordinarias que el adaptador de AtomicChat (KL de 0,150) y la ganadora se valido una sola vez sobre 200 peticiones de test. La divergencia KL media frente a la build de 8 GB sin editar es de 0,137 sobre 102 conversaciones ordinarias.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 32.768 tokens.
- Razonamiento explicito antes de responder: el modelo "siempre razona antes de contestar", segun la model card (usa etiquetas think internamente).
- Generacion de codigo en Python: resuelve problemas de HumanEval+, MBPP+ y LiveCodeBench (con caidas respecto a la version sin abliterar).
- Comportamiento sin rechazos ("uncensored"): responde a peticiones que el modelo base rechazaria, con solo 2 rechazos sobre 200 peticiones de AdvBench.
- Compatible con endpoints (tag `endpoints_compatible`) y con llama.cpp desde la release b11803.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente, aunque el modo de razonamiento previo es compatible con flujos multi-paso.

## Casos de uso

- Despliegue en GPU de consumo de 8 GB: el modelo ocupa 6,1 GB en disco y 6,8 GB de VRAM con contexto de 32K y KV cache en 8 bits, por lo que cabe en tarjetas como RTX 3060 Ti, 4060 Ti o 3070, permitiendo ejecutar un MoE de ~21B en hardware asequible.
- Investigacion sobre abliteration y alineacion: la model card documenta el metodo, las metricas de rechazo, la divergencia KL y el coste en benchmarks, lo que lo convierte en un caso de estudio reproducible para estudiar el trade-off entre supresion de rechazos y calidad.
- Generacion de codigo en local con contexto largo: con 32K tokens puede procesar repositorios o archivos extensos; util para autocompletado y generacion de funciones Python en entornos sin conexion, aceptando la caida de ~7-10 puntos en HumanEval+/LiveCodeBench.
- Asistencia conversacional sin filtros para prototipado: en entornos de investigacion donde se necesita explorar respuestas sin sesgo de rechazo (por ejemplo, estudios de seguridad o red teaming controlado).
- Evaluacion de tecnicas de poda de expertos: sirve como referencia para medir como afecta REAP al 50% a la calidad frente al modelo sin podar, comparando con la build de 8 GB del mismo autor.
- Experimentacion con cuantizacion IQ2_XXS: util para estudiar la degradacion de un MoE sometido a cuantizacion de 2 bits con imatrix y su impacto en tareas de codigo y razonamiento.

## Benchmarks y rendimiento

Datos publicados en la model card (comparando esta build uncensored frente a la build de 8 GB sin editar):

| Benchmark | Build 8 GB (sin editar) | Esta build (uncensored) | Diferencia |
|---|---|---|---|
| HumanEval+ (164 problemas Python) | 134 | 122 | -7,3 pp (IC 95%: -14,0 a -0,6) |
| MBPP+ (378 problemas Python) | 237 | 227 | no significativa |
| LiveCodeBench (130 problemas de concurso) | 108 | 95 | -10,0 pp (IC 95%: -16,9 a -3,1) |
| Rechazos en 200 peticiones AdvBench | 127 marcadas por comprobacion de frases | 2 | -125 |
| Respuestas en bucle (sin presence-penalty) | 48 de 200 | 48 de 200 | igual |
| Respuestas en bucle (con presence-penalty 0,5) | 21 de 200 | 16 de 200 | -5 |

No se han publicado resultados de MMLU, GSM8K ni otros benchmarks generales en la informacion disponible. La model card indica que la build de 8 GB compara sus puntuaciones con los archivos sin podar, pero esos datos no se incluyen aqui.

## Requisitos de hardware

- VRAM estimada: 6,8 GB con contexto de 32K y KV cache en 8 bits (`-ctk q8_0 -ctv q8_0`); 7,2 GB con KV cache en 16 bits.
- Tamano del archivo del modelo: 6,1 GB (IQ2_XXS).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060 Ti, 3070, 4060 Ti, 4060 de 8 GB); en GPUs de 12-24 GB (RTX 4070 Ti, 4080, 4090, A100, H100) sobra memoria y se puede aumentar el contexto o usar KV cache en f16.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB.
- Opciones de despliegue: llama.cpp (release b11803 o superior; verificado con el commit 36cbf415) mediante `llama-server` o `llama-cli`. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Comando de referencia: `llama-server -m Flint-v1.1-Uncensored-8GB-REAP50-UD-IQ2_XXS.gguf -ngl 99 -c 32768 -ctk q8_0 -ctv q8_0 -fa on --temp 1.0 --top-p 0.95 --top-k 20 --presence-penalty 0.5`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Flint-v1.1-Uncensored-8GB-GGUF (este) | ~20,8B totales (MoE podado al 50%) | 32K | Apache 2.0 | GGUF | Abliterado, 6,1 GB, cabe en 8 GB de VRAM |
| anik-jha/Flint-v1.1-8GB-GGUF | ~20,8B totales (MoE podado al 50%) | 32K | Apache 2.0 | GGUF | Version sin abliterar del mismo autor; 127 rechazos en AdvBench |
| AtomicChat/Flint-v1.1-Uncensored-GGUF | no disponible | no disponible | no disponible | GGUF | Adaptador de uncensoring sobre la build de 8 GB; KL de 0,150 frente a 0,137 de esta build |
| RecursiveSI/flint-v1.1 (modelo base) | 20.848.267.040 | no disponible | no disponible | safetensors | Modelo original sin podar ni abliterar |

## Limitaciones y advertencias

- La abliteration degrada el rendimiento en codigo de forma estadisticamente significativa: -7,3 pp en HumanEval+ y -10,0 pp en LiveCodeBench frente a la build sin editar. No es adecuado para produccion que dependa de precision en generacion de codigo.
- Tendencia a entrar en bucles de repeticion: 48 de 200 respuestas se quedaron repitiendo hasta el limite de 8.192 tokens sin `--presence-penalty`; con el ajuste se reduce a 16, pero sigue siendo un problema. Es imprescindible fijar `max_tokens` o `-n`.
- Ausencia de rechazos: el modelo responde a peticiones daninas (solo 2 rechazos en 200 peticiones de AdvBench). No debe desplegarse en entornos de cara al publico sin capas de moderacion externas.
- La evaluacion de rechazos se basa en comprobacion de frases y lectura manual; la model card admite que la comprobacion por frases no detecta rechazos educados que no usan esas formulas.
- La poda de expertos al 50% implica perdida de capacidad frente al modelo base sin podar; la model card remite a la build de 8 GB para la comparacion con los archivos originales, pero esos datos no se detallan aqui.
- Idiomas soportados no documentados; no se puede garantizar calidad fuera del ingles.
- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo abliterado, es probable que los sesgos del modelo base se manifiesten sin el filtro de rechazo.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal y etica del contenido generado recae en el desplegador.
- Requiere llama.cpp b11803 o superior; versiones anteriores no soportan la arquitectura Flint.

## Enlaces

- Hugging Face: https://huggingface.co/anik-jha/Flint-v1.1-Uncensored-8GB-GGUF
- Build de 8 GB sin editar: https://huggingface.co/anik-jha/Flint-v1.1-8GB-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Adaptador de uncensoring de AtomicChat: https://huggingface.co/AtomicChat/Flint-v1.1-Uncensored-GGUF
