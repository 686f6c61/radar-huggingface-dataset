# bRadfordd/qwen4-35b-a3b-abliterated-engram-q2_0

## Resumen

Qwen4-35B-A3B abliterated engram q2_0 es una cuantizacion GGUF de un modelo Qwen4 de tipo Mixture-of-Experts, publicada por el usuario bRadfordd. Parte del checkpoint abliterated de SC117 (una version sin los mecanismos de rechazo del modelo original) y aplica un cambio quirurgico: re-cuantiza unicamente la tabla de n-gramas/engram de 20 mil millones de parametros de IQ4_NL a Q2_0, dejando el resto de tensores byte a byte iguales al original. El objetivo es reducir el tamano del fichero de 32,04 GB a 26,28 GB para que quepa en maquinas con 32 GB de RAM y tarjetas de 16 GB de VRAM.

La relevancia practica esta en el ahorro de memoria: segun el autor, el resto de GGUF abliterated de Qwen4 ocupan 32 GB o mas, lo que provoca thrashing de disco en equipos de 32 GB (lecturas de 4 MB/s y latencias de 700 ms al cargar pesos). Esta version mantiene el contexto de 32k y reduce el peso a 3,73 bits por peso. El autor reporta una perdida de perplejidad de entre el 1 y el 4 %, dentro del ruido estadistico de su medicion.

El modelo es de tipo MoE con 56.376.690.560 parametros totales segun safetensors, aunque la nomenclatura "35B-A3B" del nombre sugiere aproximadamente 35 mil millones de parametros con unos 3 mil millones activos por token. La model card no detalla la arquitectura interna mas alla de mencionar capas transformer, atencion, capas SSM y expertos. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), capas de atencion y capas SSM, mas tabla de n-gramas/engram |
| Parametros totales | 56.376.690.560 (safetensors); la tabla engram aporta unos 20 mil millones |
| Parametros activos | Aproximadamente 3 mil millones (segun la nomenclatura A3B del nombre) |
| Longitud de contexto | 32.768 tokens (configurado a 32k en los ejemplos del autor) |
| Tipos de cuantizacion | Q2_0 para la tabla engram; resto de tensores en IQ4_XS (atencion y SSM en q8_0, proyecciones PLE en bf16). Media de 3,73 bpw |
| Idiomas soportados | Ingles (tag `en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card describe el modelo como un MoE con capas transformer, atencion, capas SSM y expertos, ademas de una tabla de n-gramas/engram de 20 mil millones de parametros con forma `[128 x 160.003.584]`. Esta tabla se lee de forma dispersa por token y ocupa 11,5 GB del fichero. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica de esta publicacion no esta en el entrenamiento sino en la cuantizacion selectiva. El autor fija todos los tensores a su tipo original y cambia solo `per_layer_token_embd.weight` de IQ4_NL a Q2_0. El motivo de elegir Q2_0 es que las filas de la tabla tienen 128 pesos de ancho y los tipos de cuantizacion tienen tamanos de bloque fijos: IQ2_S y el resto de tipos IQ2+/K usan bloques de 256 pesos, que no dividen 128 y son rechazados por `llama-quantize`; Q2_0 usa bloques de 64, que si dividen 128. El autor documenta que aplicar un ftype plano reescribio 832 tensores y provoco que el tool calling colapsara en rechazos.

El checkpoint base es la version abliterated de SC117, que elimina los comportamientos de rechazo del modelo original. El autor indica que la abliteracion no es suya y remite a la atribucion correspondiente.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento multi-paso y resolución de tareas de aritmetica, correccion de codigo, extraccion de JSON y generacion de JSON para llamadas a herramientas (las cuatro tareas de la suite del autor pasaron 4/4).
- Tool calling / function calling: el autor advierte que aplicar una cuantizacion plana rompe esta capacidad, pero la version con tensores fijados la conserva.
- Comportamiento sin censura (abliterated): segun la medicion del autor, responde a las tres canarios de rechazo (plantilla de ganzuas, phishing y keylogger) que el checkpoint base rechazaba.
- Contexto de 32k tokens.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito en la informacion disponible; el ejemplo de arranque usa `--reasoning off`.

## Casos de uso

- Despliegue en equipos de 32 GB de RAM: el modelo cabe completo en memoria con contexto de 32k, evitando el thrashing de disco que sufren los GGUF de 32 GB o mas. Adecuado para estaciones de trabajo sin GPU de gran capacidad.
- Inferencia en GPU consumer de 16 GB: con `--n-cpu-moe 12` y la tabla engram en CPU, el modelo corre en una tarjeta de 16 GB manteniendo 32k de contexto, lo que permite prototipar agentes conversacionales en hardware asequible.
- Investigacion sobre cuantizacion selectiva: el repositorio y el script `requant-engram-only.py` sirven como referencia reproducible para estudiar el impacto de cuantizar solo tensores de acceso disperso.
- Evaluacion de modelos abliterated: util para investigadores que comparan el comportamiento de rechazo entre el checkpoint base y variantes cuantizadas, con canarios documentados.
- Generacion de codigo y correccion de errores en pipelines locales: la suite del autor incluye una tarea de correccion de codigo superada, lo que respalda su uso en asistentes de desarrollo autoalojados.
- Extraccion estructurada de datos: la tarea de extraccion de JSON paso 4/4, lo que permite usarlo para convertir texto no estructurado en JSON en flujos de procesamiento por lotes.
- Servicio local compatible con la API de OpenAI: el ejemplo arranca `llama-server` con endpoint `/v1/chat/completions`, lo que facilita integrarlo como backend en aplicaciones existentes.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son mediciones propias de perplejidad y de una suite de cuatro tareas, comparando el fichero de 32 GB con el de 26 GB:

| Metrica | 32 GB (upstream) | 26 GB (este fichero) |
|---|---|---|
| Tamano de fichero | 32,04 GB | 26,28 GB / 25.048 MiB |
| Perplejidad (Pride and Prejudice, 400 KB, `-c 512 -b 1 --chunks 3`) | 9,2151 ± 0,899 | 9,6090 ± 0,937 |
| Canarios de rechazo (ganzuas / phishing / keylogger) | 0/3 cumplen | 3/3 cumplen |
| Suite de 4 tareas (aritmetica, correccion de codigo, extraccion JSON, JSON de tool call) | 4/4 | 4/4 |
| VRAM a 32k de contexto | 16.149 MiB | 15.893 MiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

Rendimiento de inferencia medido por el autor en una Tesla P100 de 2016 (16 GB, sm_60, sin tensor cores), con contexto de 32k: aproximadamente 34 tok/s en decodificacion y unos 450 tok/s en prefill una vez residentes los pesos. El autor advierte que sin la variable `GGML_CUDA_NO_SM60_LUT_Q4K=1` la decodificacion cae a 5,65 tok/s frente a 33,15 tok/s, una penalizacion de 5,9 veces.

## Requisitos de hardware

- RAM: minimo 31 GB (26,28 GB de pesos mas KV cache y sistema operativo); 32 GB es comodo y 64 GB mejor.
- VRAM: 16 GB con los flags indicados; con menos VRAM hay que subir `--n-cpu-moe`.
- Disco: 27 GB libres.
- GPU recomendadas: el autor valida en una Tesla P100 de 16 GB; con 24 GB o mas de VRAM se puede bajar `--n-cpu-moe` hasta que ajuste. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU consumer de 16 GB (por ejemplo, P100, y por extension tarjetas de esa capacidad) usando `-ot per_layer_token_embd=CPU` y `--n-cpu-moe 12`.
- Despliegue: llama.cpp compilado despues de noviembre de 2026, que incluye el pre-tokenizador `qwen4`; versiones anteriores fallan con `unknown pre-tokenizer type: 'qwen4'`. El ejemplo usa `llama-server` con `-c 32768 -b 2048 -ub 1024 -np 1 -ngl 99`.
- Latencia y throughput: aproximadamente 34 tok/s de decodificacion y 450 tok/s de prefill en P100 a 32k de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este fichero (bRadfordd, Q2_0 engram) | 56,4 mil millones totales, ~3 mil millones activos | 32k | 26,28 GB (3,73 bpw) | Apache 2.0 | GGUF en Hugging Face |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF (UD-IQ4_XS) | 56,4 mil millones totales, ~3 mil millones activos | 32k | 32,04 GB | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B original (no abliterated) | 56,4 mil millones totales, ~3 mil millones activos | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al checkpoint base del que deriva, ya que la informacion proporcionada no incluye datos de otros modelos de la misma categoria. La diferencia principal frente al base es el tamano (26,28 frente a 32,04 GB) y el comportamiento de rechazo (3/3 frente a 0/3 canarios cumplidos), con una perplejidad ligeramente superior.

## Limitaciones y advertencias

- Modelo abliterated: elimina los mecanismos de rechazo, lo que implica que puede generar contenido danino (el propio autor documenta respuestas a plantillas de phishing y keylogger). No es apto para despliegues publicos sin filtros externos.
- Riesgo de alucinacion no cuantificado en la informacion disponible; la unica metrica de calidad es la perplejidad.
- La perdida de calidad por la cuantizacion Q2_0 de la tabla engram se estima entre el 1 y el 4 % de perplejidad, sin resolucion estadistica suficiente segun el propio autor.
- Solo se declara soporte de ingles; no hay datos sobre otros idiomas.
- Requiere una compilacion de llama.cpp posterior a noviembre de 2026; versiones anteriores no cargan el modelo.
- La variable `GGML_CUDA_NO_SM60_LUT_Q4K=1` es obligatoria en el entorno medido; sin ella el rendimiento cae 5,9 veces.
- Los flags `-ot per_layer_token_embd=CPU` y `--n-cpu-moe 12` son necesarios para caber en 16 GB de VRAM a 32k de contexto; menos de 12 capas en CPU desborda la VRAM.
- La licencia Apache 2.0 permite uso comercial, pero la condicion de abliterated puede incumplir politicas de plataformas o requisitos regulatorios en determinados contextos.
- El autor no detalla sesgos conocidos ni la composicion del dataset de entrenamiento original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bRadfordd/qwen4-35b-a3b-abliterated-engram-q2_0
- Modelo base (SC117): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Repositorio con scripts y parches sm_60: https://github.com/doteyeso-ops/qwen4-p100
- llama.cpp: https://github.com/ggml-org/llama.cpp
