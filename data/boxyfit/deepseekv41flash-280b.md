# BoxyFit/DeepSeekV41Flash-280B

## Resumen

DeepSeekV41Flash-280B es un contenedor de cuantizacion publicado por BoxyFit sobre el checkpoint Groot-280B-A16B de GrootTeam, un derivado podado de la familia DeepSeek V4.1 Flash. No es un modelo entrenado por BoxyFit: el autor empaqueta los pesos de un checkpoint de terceros (poda del 50% de expertos con una tabla PLE reconstruida de 196.900 millones de valores) en dos contenedores, uno para el motor Basalt y otro en GGUF para llama.cpp. El resultado es un modelo Mixture-of-Experts con 476.700 millones de parametros totales y 16.000 millones activos por token.

La relevancia del paquete es de ingenieria de despliegue: demuestra que un MoE de este tamano puede servirse en una GPU de consumo de 16 GB (RTX 5070 Ti) manteniendo el pool de expertos en memoria de sistema, con 21,4 tok/s de decodificacion usando Basalt y 8,07 tok/s con llama.cpp. En una Blackwell de 72 GB alcanza 76,4 tok/s de decodificacion con prompts de mas de 510.000 tokens y una ventana declarada de 1.048.576 tokens.

El pack incluye receta de cuantizacion por roles (IQ2_XXS en gate/up, IQ3_XXS en down, IQ4_NL para la tabla PLE, Q8_0 en densas, F32 en matrices de hiperconexion y BF16 en compresor/indexador), ademas de la cabeza DSpark de decodificacion especulativa y el proyector mmproj dentro del propio contenedor. La licencia es MIT, heredada del modelo fuente DeepSeek.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (transformer) derivada de DeepSeek V4.1 Flash; 16B activos por token |
| Parametros totales | 476.664.407.664 (476,7B), incluyendo tabla PLE de 196,9B valores |
| Parametros activos | 16B por token |
| Longitud de contexto | 1.048.576 tokens (1M) declarados |
| Tipos de cuantizacion | IQ2_XXS (expertos gate/up), IQ3_XXS (expertos down), IQ4_NL (tabla PLE), Q8_0 (capas densas), F32 (matrices de hiperconexion), BF16 (compresor/indexador) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.basalt` (contenedor Basalt, 211.676.412.855 bytes) y `.gguf` (201.063.366.368 bytes) |

## Arquitectura y entrenamiento

El modelo subyacente es un Mixture-of-Experts de la familia DeepSeek V4.1 Flash con 16.000 millones de parametros activos por token sobre un total de 476.700 millones. El checkpoint Groot-280B-A16B del que procede aplica una poda del 50% de expertos sobre el modelo original y reconstruye la tabla PLE (parametric lookup embedding) con 196.900 millones de valores. BoxyFit no entrena ni ajusta el modelo: solo cuantiza y reempaqueta los pesos.

La innovacion tecnica del paquete esta en la receta de cuantizacion por roles y en el reparto de memoria. El contenedor Basalt incluye la cabeza DSpark de decodificacion especulativa y el proyector mmproj, de modo que un unico fichero sirve para inferencia multimodal y especulativa. En el caso de llama.cpp, el GGUF se reempaqueta con offsets de tensor contiguos para que el loader lo acepte. La tabla PLE se fija en CPU y se usa atencion flash con KV en q8_0. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre las fases de RLHF o DPO aplicadas por DeepSeek o GrootTeam.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso; el modelo emite un flujo `reasoning_content` separado del `content` final.
- Modo de razonamiento activable (reasoning enabled), con temperatura recomendada de 1,0 en las pruebas del autor.
- Soporte multimodal a traves del proyector mmproj incluido en el contenedor Basalt.
- Decodificacion especulativa mediante la cabeza DSpark entrenada (aunque en esta cuantizacion concreta acepto 0 de 255 borradores, segun el autor).
- Contexto largo de hasta 1.048.576 tokens, con KV en fp8 de aproximadamente 1 GB en el limite de 1M.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con llama.cpp mediante el GGUF.
- Capacidades multilingues: no disponible.

## Casos de uso

- Analisis de documentos extensos: con 1M de tokens de contexto, el modelo puede procesar libros completos, expedientes o bases de codigo en una sola pasada; en la Blackwell de 72 GB, un prompt de 510.783 tokens se prellena a 4.467 tok/s con un TTFT de 114,4 s.
- Asistentes conversacionales de razonamiento: el flujo separado `reasoning_content` permite construir interfaces que muestren el razonamiento y la respuesta final por canales distintos, util para depuracion y para auditoria de respuestas.
- Despliegue en estaciones de trabajo con GPU de consumo: con 16 GB de VRAM y 48 GB de RAM de sistema, el modelo se sirve a 21,4 tok/s de decodificacion con Basalt, suficiente para prototipado y uso interactivo individual.
- Procesamiento por lotes de prompts largos: en una GPU de 72 GB, la decodificacion de 76 tok/s con prompts de medio millon de tokens permite resumir, clasificar o extraer informacion de corpus grandes sin trocear el contexto.
- Evaluacion y comparacion de motores de inferencia: el pack incluye dos contenedores con los mismos pesos y cifras de referencia para Basalt y llama.cpp, lo que lo convierte en un banco de pruebas para medir el impacto del reparto de expertos entre GPU y CPU.
- Investigacion sobre cuantizacion extrema: la receta FIQ por roles (IQ2_XXS, IQ3_XXS, IQ4_NL, Q8_0, F32, BF16) sirve como referencia para estudiar la degradacion de calidad de un MoE de 476B comprimido a unos 200 GB.
- Servicio con contexto muy largo y KV en fp8: la combinacion de ventana de 1M y KV fp8 de ~1 GB permite atender sesiones de agente de larga duracion sin agotar la VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo aporta mediciones de motor en vivo, no un protocolo fijo:

| Escenario | Motor | Prefill | Decodificacion | Notas |
|---|---|---|---|---|
| RTX 5070 Ti 16 GB, contexto 32k | Basalt (`--kv fp8 --spec 0`) | 68 tok/s | 21,4 tok/s | Pool de expertos en host, 48 GB RAM |
| RTX 5070 Ti 16 GB, prompt 512 tok | llama.cpp (`-ngl 99 --n-cpu-moe 999`) | 11,8 tok/s | 8,07 tok/s | Usa 9,4 GB de 16 GB, GPU al 5-15% |
| RTX 5070 Ti 16 GB, prompt 2048 tok | llama.cpp | 15,2 tok/s | no disponible | — |
| Blackwell 72 GB, prompt 510.783 tok | Basalt | 4.467 tok/s | 76,4 tok/s | TTFT 114,4 s |
| Blackwell 72 GB, prompt 518.280 tok | Basalt | 4.460 tok/s | 75,9 tok/s | TTFT 116,2 s |
| Blackwell 72 GB, prompts cortos | Basalt | no disponible | 92-105 tok/s | — |

Suelo de memoria medido en la configuracion 16V48D: 48 GB de RAM de sistema rinde dentro del ruido (20,1 y 21,5 tok/s frente a 20,8 sin limite); con 32 GB baja a 8 tok/s.

## Requisitos de hardware

- VRAM minima: 16 GB para el modo con expertos en host (RTX 5070 Ti); el GGUF de llama.cpp ocupa 9,4 GB de esos 16 GB.
- RAM de sistema: 48 GB como suelo medido para el modo 16V48D; 32 GB funciona pero cae a 8 tok/s.
- GPU recomendadas: RTX 5070 Ti o similar de 16 GB para el modo mixto; RTX PRO Blackwell o RTX 50-series (sm_120) para Basalt; GPU de 72 GB (Blackwell) para el modo de maxima velocidad.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB con streaming de expertos desde RAM; no cabe entera en una sola GPU de consumo.
- Opciones de despliegue: Basalt (`basalt serve` con `--max-context 1048576 --kv fp8 --spec 0`) y llama.cpp (`-ngl 99 --n-cpu-moe 999`, flash-attn, KV q8_0). Basalt requiere compilacion con `-DBASALT_MODELS="qwen4exp;deepseek41;inkling2"`.
- Latencia y throughput: 21,4 tok/s de decodificacion y 68 tok/s de prefill en 16 GB; 76-105 tok/s de decodificacion en 72 GB; TTFT de ~115 s para prompts de ~510.000 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeekV41Flash-280B (este pack) | 476,7B | 16B | 1.048.576 | MIT | Hugging Face, formato .basalt y GGUF |
| GrootTeam/Groot-280B-A16B-261023 (base) | ~280B nominales | 16B | no disponible | no disponible | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (fuente) | no disponible | no disponible | no disponible | MIT | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- El autor declara explicitamente que el pack es una referencia de pruebas para la familia DeepSeek V4.1 Flash y no una afirmacion final de calidad.
- La cabeza DSpark acepto 0 de 255 borradores en esta cuantizacion, por lo que la decodificacion especulativa no aporta aceleracion y se recomienda `--spec 0`; el autor no descarta un fallo de integracion.
- La cuantizacion IQ2_XXS/IQ3_XXS en los expertos es muy agresiva; no hay benchmarks de calidad publicados que cuantifiquen la degradacion frente al modelo original.
- Los clientes que solo lean el campo `content` veran respuestas parciales: es necesario recoger tambien `reasoning_content`.
- El modelo base es un derivado podado de terceros; BoxyFit no posee los pesos ni responde de su calidad.
- Idiomas soportados no disponibles; no se puede garantizar un comportamiento multilingue concreto.
- Riesgo de alucinacion inherente a los modelos generativos; no hay evaluaciones de sesgo publicadas en la informacion disponible.
- Licencia MIT permite uso comercial, pero conviene verificar la cadena de licencias del checkpoint Groot y del modelo DeepSeek fuente.
- Basalt exige GPU sm_120 (RTX PRO Blackwell o RTX 50-series); en otras arquitecturas hay que usar la ruta llama.cpp.
- El rendimiento en 16 GB depende del ancho de banda de la RAM del host: la GPU queda al 5-15% de utilizacion porque la decodificacion espera al streaming de expertos desde CPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BoxyFit/DeepSeekV41Flash-280B
- Modelo base Groot: https://huggingface.co/GrootTeam/Groot-280B-A16B-261023
- Modelo fuente DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Licencia del modelo fuente: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017/blob/main/LICENSE
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
