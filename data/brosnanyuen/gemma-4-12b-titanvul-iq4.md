# brosnanyuen/gemma-4-12B-titanvul-iq4

## Resumen

gemma-4-12B-titanvul-iq4 es un artefacto de inferencia publicado por el usuario brosnanyuen que contiene un ajuste fino del modelo base google/gemma-4-12B-it, orientado a la deteccion de vulnerabilidades en codigo. El modelo original ha sido fusionado con su adaptador LoRA (brosnanyuen/gemma-4-12B-titanvul-lora) y reempaquetado en un contenedor Radiance `.rad` de 4 bits, con un codebook de 16 entradas sobre una rejilla rotada de Hadamard. No es un checkpoint de `transformers`, sino un formato propietario consumido por Radiance, un servidor C++20/HIP para GPUs AMD.

El modelo esta pensado para clasificacion binaria de vulnerabilidades (respuesta `Yes`/`No` sobre un prompt que termina justo antes de la respuesta). El autor reporta resultados medidos sobre BenchVul (n=2.099) y sobre un conjunto de test de TitanVul (n=518), con MCC de 0,7238 y 0,2222 respectivamente. La relevancia actual radica en que demuestra que una cuantizacion de 4 bits con codebook rotado puede igualar al bf16 en esta tarea, reduciendo el peso de 24 GB a 9,5 GB y acelerando la inferencia 1,41 veces en hardware AMD Radeon AI PRO R9700.

La arquitectura subyacente es `gemma4` (Gemma4Unified), con 48 capas y una longitud de contexto declarada de 262.144 tokens. El contenedor esta testeado en 2x AMD Radeon AI PRO R9700 (gfx1201) con ROCm 7.2 y Radiance 2.9.0. El repositorio tiene 9,5 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4 (Gemma4Unified), 48 capas, transformer |
| Parametros totales | no disponible (modelo base de 12B segun el nombre) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (declarada en el contenedor) |
| Tipos de cuantizacion | IQ4 (4 bits, codebook de 16 entradas, escala bf16, grupo 128, transformada FWHT128); el autor menciona tambien variantes IQ8R y bf16 en las comparativas |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | contenedor Radiance `.rad` (no es safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-12B-it, un transformer denso de 48 capas con atencion global y local. El autor indica que la arquitectura `gemma4` usa `global_head_dim: 512` y `num_global_key_value_heads: 1`, con capas alternas (5, 11, ..., 47) que tienen `kv_dim=512` frente a `kv_dim=2048` en el resto. Esta heterogeneidad es relevante porque el proceso de merge con `save_pretrained` reescribe el `config.json` con un bloque `per_layer_config` expandido que el plugin de Radiance no lee correctamente; el autor documenta que hay que restaurar el `config.json` original del modelo base tras el merge para evitar un error de shape en `attn_k.scale`.

El ajuste fino se realizo mediante LoRA sobre el modelo base y se fusiono con `merge_and_unload`. La cuantizacion a 4 bits se hizo con `rtn` (round-to-nearest con busqueda de escala), sin datos de calibracion, por lo que el cuantizador no vio ninguna muestra de los benchmarks. El formato de 4 bits que Radiance acepta en declaracion y ejecucion es el codebook de 16 entradas (`table=i8{1x16}/fwht128`), no el int4 crudo: el int4 plano se rechaza en tiempo de declaracion y el int4 rotado crudo se rechaza en tiempo de ejecucion por incompatibilidad de grupo (`group == 256, have 128`). No se especifica el numero de tokens de entrenamiento ni la composicion del dataset de ajuste.

## Capacidades

- Clasificacion binaria de vulnerabilidades: el modelo responde `Yes` o `No` a un prompt que termina justo antes de la respuesta, con probabilidad calculada como `softmax([lp_Yes, lp_No])[0]` usando los token ids `Yes`=10784 y `No`=3771.
- Generacion de texto: el pipeline declarado es `text-generation`, aunque el uso documentado es la clasificacion de un solo token.
- Razonamiento sobre codigo: el ajuste fino esta orientado a detectar vulnerabilidades en fragmentos de codigo, segun los tags `vulnerability-detection`, `titanvul` y `benchvul`.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el autor no documenta idiomas.
- Capacidades especiales: modo thinking, vision o audio no documentados. El modelo base se carga con `AutoModelForImageTextToText`, lo que sugiere que gemma-4-12B-it podria tener capacidades multimodales, pero el contenedor Radiance solo se documenta para clasificacion de texto.

## Casos de uso

- Clasificacion de vulnerabilidades en pipelines de CI/CD: el modelo se puede integrar como paso de analisis estatico que recibe un fragmento de codigo y devuelve `Yes`/`No` con logprobs, usando `max_tokens: 1` y `temperature: 0`. Es adecuado porque el autor reporta 9,59 muestras/s en una Radeon AI PRO R9700, lo que permite procesar lotes grandes de candidatos.
- Triaje de hallazgos de SAST: dado un aviso de un analizador estatico, el modelo puede clasificar si el fragmento es realmente vulnerable, reduciendo falsos positivos antes de la revision manual. El MCC de 0,7238 en BenchVul sugiere una separacion razonable para esta tarea.
- Analisis de pull requests: el modelo puede puntuar diffs o fragmentos de codigo nuevo en busca de patrones vulnerables antes del merge, con una ventana de contexto de 262.144 tokens que permite incluir archivos completos o varios ficheros relacionados.
- Investigacion en seguridad: el contenedor sirve como referencia reproducible para estudiar el efecto de la cuantizacion de 4 bits en tareas de clasificacion, ya que el autor publica las metricas bf16, IQ8R e IQ4 sobre el mismo conjunto de 2.099 prompts.
- Despliegue en hardware AMD de gama profesional: al ocupar 9,5 GB, una sola tarjeta de 32 GB aloja el modelo mas una cache KV bf16 para unos 50.000 tokens, lo que permite servir el modelo en estaciones de trabajo con Radeon AI PRO R9700 sin recurrir a GPUs NVIDIA.
- Evaluacion comparativa de motores de inferencia: el autor compara Radiance 4 bits con PyTorch bf16 (5,3 veces mas rapido a 40 % de la memoria) y con Radiance bf16 (1,41 veces mas rapido), lo que lo hace util para estudios de rendimiento en ROCm.
- Filtrado previo en plataformas de bug bounty: el modelo puede clasificar reportes o fragmentos de codigo adjuntos para priorizar la revision humana, siempre que se valide su calibracion en el dominio concreto.

## Benchmarks y rendimiento

BenchVul, conjunto completo (n = 2.099), misma regla de puntuacion en todas las filas:

| Condicion | MCC | Accuracy | F1 | ROC-AUC |
|---|---:|---:|---:|---:|
| Modelo base bf16 (zero-shot) | 0,6128 | 0,8032 | 0,7879 | 0,8711 |
| Ajustado, Radiance bf16 | 0,7181 | 0,8590 | 0,8573 | 0,9202 |
| Ajustado, Radiance 8 bits (IQ8R) | 0,7202 | 0,8599 | 0,8576 | 0,9204 |
| Ajustado, Radiance 4 bits (este) | 0,7238 | 0,8618 | 0,8628 | 0,9197 |

Sonda BenchVul (n = 244):

| Modelo | MCC | Accuracy | F1 | ROC-AUC |
|---|---:|---:|---:|---:|
| Radiance bf16 | 0,6969 | 0,8484 | 0,8465 | 0,8941 |
| Radiance 8 bits | 0,6967 | 0,8484 | 0,8490 | 0,8932 |
| Radiance 4 bits (este) | 0,7459 | 0,8730 | 0,8735 | 0,8957 |

Test TitanVul retenido (n = 518, en distribucion):

| Motor | MCC | Accuracy | F1 | ROC-AUC |
|---|---:|---:|---:|---:|
| PyTorch bf16 | 0,2109 | 0,6042 | 0,5720 | 0,6529 |
| Radiance bf16 | 0,2140 | 0,6062 | 0,6291 | 0,6551 |
| Radiance 4 bits (este) | 0,2222 | 0,6100 | 0,6354 | 0,6496 |

Velocidad medida:

| Conjunto | bf16 (s) | 4 bits (s) | Aceleracion |
|---|---:|---:|---:|
| BenchVul completo, n=2.099 | 349 | 248 | 1,41x |
| tv_test300, n=518 (240.234 tokens de prompt) | 76 | 54 | 1,41x |

En el conjunto de 518 muestras, el contenedor alcanza 9,59 muestras/s (4.449 tokens de prompt/s), frente a 1,82 muestras/s (846 tokens/s) de PyTorch bf16 en el mismo hardware: 5,3 veces mas rapido con el 40 % de la huella de memoria del bf16. El coste de precision de los 4 bits es un delta de MCC de +0,006 y un delta de AUC de -0,001 frente a Radiance bf16 en el conjunto completo; el autor aclara que la mejora de +0,049 MCC en la sonda de 244 muestras esta dentro del intervalo de confianza de ±0,06 y no la reclama como mejora real.

## Requisitos de hardware

- VRAM estimada: 9,5 GB para los pesos en el contenedor IQ4, mas la cache KV. El autor indica que una tarjeta de 32 GB aloja el modelo y una cache KV bf16 para unos 50.000 tokens.
- GPU recomendadas: AMD Radeon AI PRO R9700 (gfx1201), probada por el autor en configuracion de 2 tarjetas. El contenedor usa ROCm 7.2 y el servidor Radiance 2.9.0, basado en HIP, por lo que no esta pensado para CUDA.
- GPU de consumo: no hay datos de ejecucion en GPUs de consumo; el autor solo documenta la R9700. No se confirma compatibilidad con RTX 4090 ni con GPUs AMD de gama domestica.
- Opciones de despliegue: Radiance (servidor C++20/HIP), con configuracion YAML y endpoint compatible con `/v1/completions`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.rad` es especifico de Radiance.
- Latencia y throughput: 9,59 muestras/s y 4.449 tokens de prompt/s en el conjunto de 518 muestras con dos R9700; 1,41 veces mas rapido que Radiance bf16 y 5,3 veces mas rapido que PyTorch bf16 en el mismo hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MCC en BenchVul (n=2.099) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-12B-titanvul-iq4 (este) | 12B (segun nombre) | 262.144 | 0,7238 | no disponible | Radiance `.rad`, 9,5 GB |
| gemma-4-12B-titanvul (Radiance bf16) | 12B | 262.144 | 0,7181 | no disponible | Radiance, 24 GB |
| gemma-4-12B-titanvul (Radiance IQ8R) | 12B | 262.144 | 0,7202 | no disponible | Radiance, formato 8 bits |
| google/gemma-4-12B-it (base zero-shot) | 12B | 262.144 | 0,6128 | no disponible | `transformers` |

La comparativa se limita a las variantes del mismo ajuste fino y al modelo base, porque el autor no incluye otros modelos de deteccion de vulnerabilidades en la informacion proporcionada. No se dispone de datos de modelos comparables de terceros (por ejemplo, clasificadores especializados en CWE) en esta ficha.

## Limitaciones y advertencias

- El contenedor no es un checkpoint de `transformers`: solo funciona con el servidor Radiance y el formato `.rad`. No se puede cargar con `AutoModelForCausalLM` ni con llama.cpp.
- La licencia no esta disponible en la informacion proporcionada; no se puede confirmar el uso comercial. El modelo base google/gemma-4-12B-it tiene sus propias condiciones, que el autor no reproduce.
- El rendimiento en el test retenido de TitanVul es bajo (MCC 0,2222, ROC-AUC 0,6496), muy por debajo del de BenchVul (MCC 0,7238). Esto sugiere una generalizacion limitada fuera de la distribucion de BenchVul y un riesgo alto de falsos positivos y negativos en dominios distintos.
- El autor no documenta sesgos conocidos, idiomas soportados ni riesgos de alucinacion; al ser un clasificador binario, el riesgo principal es la clasificacion erronea, no la generacion libre.
- La cuantizacion se hizo con `rtn` sin datos de calibracion, por lo que no se garantiza que el comportamiento se mantenga en dominios alejados de los datos de ajuste.
- El endpoint `/v1/completions` de Radiance usa `logprobs` como entero (numero de alternativas), no como booleano de OpenAI; un booleano devuelve HTTP 400. Esto rompe la compatibilidad directa con clientes OpenAI.
- El proceso de merge requiere restaurar manualmente el `config.json` del modelo base; si se omite, el plugin de Radiance asume `kv_dim=2048` en todas las capas y falla en las capas 5, 11, ..., 47.
- El repositorio no tiene descargas ni likes y fue creado en diciembre de 2026; no hay validacion independiente de los resultados reportados por el autor.
- El hardware de referencia es AMD con ROCm; no hay pruebas documentadas en NVIDIA ni en GPUs de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brosnanyuen/gemma-4-12B-titanvul-iq4
- Adaptador LoRA de origen: https://huggingface.co/brosnanyuen/gemma-4-12B-titanvul-lora
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Servidor Radiance: https://codeberg.org/StillDeadcode/radiance
- Paper referenciado en los tags (arXiv:2507.21817): https://arxiv.org/abs/2507.21817
