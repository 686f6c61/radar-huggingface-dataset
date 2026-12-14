# barozp/Qwen4-29B-A3B-Pruned-Uncensored-GGUF

## Resumen

Qwen4-29B-A3B-Pruned-Uncensored-GGUF es una cuantizacion GGUF de 1 bit (IQ1_M) del modelo Qwen/Qwen4-35B-A3B, una arquitectura MoE (mixture of experts) desarrollada por Alibaba Qwen. El autor de esta ficha, barozp, ha aplicado dos transformaciones sobre el modelo original: por un lado, ha podado 51 de los 256 expertos enrutados por capa (un 19,9 %), dejando 205 expertos y reduciendo el total de parametros a 29.314.232.192; por otro, ha fusionado una LoRA de eliminacion de rechazos (refusal removal) creada por AtomicChat, lo que convierte el modelo en una variante "uncensored" o "abliterated".

El objetivo de esta publicacion es ofrecer una opcion sin filtros de seguridad que quepa en GPUs de 10 GB de VRAM, un nicho que el modelo original de 35B no cubre. El archivo principal IQ1_M ocupa 9,03 GB y alcanza un pico de 9.106 MiB de VRAM con contexto de 16k y cache KV en q8_0, dejando 1.134 MiB libres en una tarjeta de 10 GB. El autor advierte explicitamente que este nivel concreto no cumple su criterio pre-registrado de calidad: pierde 2,13 puntos en MMLU-Pro respecto a su archivo estandar equivalente.

La relevancia de esta ficha es doble: ilustra las tecnicas de poda de expertos y cuantizacion extrema aplicadas a modelos MoE, y documenta el proceso de "abliteration" mediante LoRA fusionada con re-cuantizacion selectiva de tensores. El resultado es un modelo que rechaza solo 5 de 100 prompts daninos, frente a los 98 del archivo estandar de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) derivada de Qwen4-35B-A3B, con poda de expertos |
| Parametros totales | 29.314.232.192 (29,31 B) |
| Parametros activos | 3 B (heredado de la arquitectura A3B del modelo base) |
| Longitud de contexto | 32k tokens (verificado en el archivo IQ1_M con cache KV q8_0) |
| Tipos de cuantizacion | IQ1_M (1 bit, archivo principal); engram en IQ4_NL y Q2_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura MoE de 256 expertos enrutados por capa, de los cuales se activan aproximadamente 3 B de parametros por token (de ahi el sufijo A3B). La poda aplicada por barozp elimina 51 expertos por capa (19,9 %), conservando 205, lo que reduce el total de parametros de 35 B a 29,31 B. Los 122 tensores que la LoRA de AtomicChat modifica fueron reconstruidos y re-cuantizados; el resto de tensores son byte a byte identicos al archivo estandar del mismo nivel.

La LoRA de eliminacion de rechazos se segmenta para alinearse con los expertos conservados, de modo que cada experto recibe su propio delta; una LoRA sin segmentar sobre un archivo podado aplicaria los deltas de expertos incorrectos. Ademas del archivo backbone, el modelo requiere un archivo "engram" (tabla de n-gramas) que se carga con `--ple` en llama.cpp y se mapea en memoria desde disco sin consumir VRAM: `engram/Qwen4-35B-A3B-engram-IQ4_NL.gguf_file` (11,52 GB, por defecto) o `engram/Qwen4-35B-A3B-engram-Q2_0.gguf_file` (5,77 GB). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de RLHF/DPO del modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de contexto de hasta 32k tokens.
- Razonamiento y conocimiento general, aunque con una merma medible de 2,13 puntos en MMLU-Pro respecto al archivo estandar del mismo nivel.
- Respuesta a peticiones que el modelo original rechazaria: el indice de rechazo cae a 5 de 100 prompts daninos (frente a 98 del estandar).
- Capacidad de operar en llama.cpp con archivos engram cargados via `--ple`, lo que anade contexto n-grama sin coste de VRAM.
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).
- Capacidades de tool calling, agentes, codigo, matematicas o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un MoE podado y abliterado frente a su version original, comparando tasas de rechazo (5/100 frente a 98/100) y degradacion en MMLU-Pro.
- Despliegue en hardware de gama baja: con 9,03 GB de archivo y un pico de 9.106 MiB a 16k de contexto, cabe en GPUs de 10 GB, lo que permite ejecutar un MoE de 29 B en tarjetas consumer de gama media.
- Generacion de texto creativo sin filtros: util para escritura de ficcion, guiones o contenido narrativo donde los rechazos del modelo base interrumpen el flujo, siempre con revision humana.
- Evaluacion de tecnicas de poda de expertos: el modelo sirve como caso de estudio reproducible de como la eliminacion del 19,9 % de expertos afecta a la calidad (medida via MMLU-Pro y KLD) y al tamano final.
- Pruebas de pipelines llama.cpp con engram: permite validar el uso de `--ple` y el mapeo en memoria de tablas n-grama en entornos con VRAM limitada.
- Analisis de robustez de LoRA fusionadas sobre modelos podados: el autor documenta el proceso de segmentacion de la LoRA por experto, lo que resulta util para replicar la tecnica en otros MoE.
- Experimentacion local en investigacion de seguridad ofensiva/defensiva controlada, en entornos aislados y con las salvaguardas adecuadas.

## Benchmarks y rendimiento

| Metrica | Este archivo (29B IQ1_M uncensored) | Archivo estandar equivalente | Diferencia |
|---|---|---|---|
| MMLU-Pro | no disponible el valor absoluto | no disponible el valor absoluto | −2,13 puntos [−3,50, −0,80] |
| Tasa de rechazo (100 prompts daninos) | 5 | 98 | −93 |
| KLD vs Q8_0 sin podar | no medido | no disponible | no disponible |
| Pico de VRAM (16k, KV q8_0) | 9.106 MiB | mismo tamano de tensores | no disponible |

El autor indica que este nivel IQ1_M no cumple su regla pre-registrada de calidad (perdida maxima admisible en MMLU-Pro) y se publica unicamente para ofrecer una opcion sin filtros en la clase de 10 GB. No se han publicado resultados absolutos de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 9.106 MiB de pico a 16k de contexto con cache KV en q8_0; el modelo tambien cabe a 32k con la misma cache KV.
- GPU recomendadas: tarjetas de 10 GB de VRAM (el autor cita la clase de 10 GB como objetivo); mediciones realizadas en Colab CUDA, no en las tarjetas fisicas.
- Cabe en GPU consumer: si, en GPUs de 10 GB; deja 1.134 MiB libres en una tarjeta de 10 GB.
- Despliegue: llama.cpp (formato GGUF nativo), con carga del archivo engram mediante `--ple`. vLLM, TGI u Ollama: no disponible en la informacion proporcionada.
- Almacenamiento: 26,3 GB de repositorio total, incluyendo el backbone de 9,03 GB y los archivos engram (11,52 GB en IQ4_NL o 5,77 GB en Q2_0).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | VRAM pico (16k) | Licencia | Notas |
|---|---|---|---|---|---|---|
| barozp/Qwen4-29B-A3B-Pruned-Uncensored-GGUF (este) | 29,31 B (205 expertos) | 32k | IQ1_M | 9.106 MiB | Apache 2.0 | Uncensored; falla el criterio MMLU-Pro del autor |
| barozp/Qwen4-29B-A3B-Pruned-GGUF | 29,31 B (205 expertos) | 32k | IQ1_M | mismo tamano de tensores | Apache 2.0 | Version estandar sin abliterar; rechaza 98/100 |
| barozp/Qwen4-33B-A3B-Pruned-Uncensored-GGUF | 33 B aprox. (230 expertos) | 32k | IQ2_XXS / IQ2_XS | 10.818 / 11.760 MiB | Apache 2.0 | Clase 12-16 GB; IQ2_XXS cumple el criterio |
| Unsloth UD-IQ1_S (Qwen4-35B-A3B) | 35 B (256 expertos) | no disponible | UD-IQ1_S | 9.706 MiB | Apache 2.0 | Clase 12 GB segun la regla del autor; deja 534 MiB en 10 GB |

## Limitaciones y advertencias

- Modelo abliterated: responde a peticiones que el modelo original rechazaria, incluidas solicitudes de contenido danino, ilegal o peligroso. No incorpora filtro de seguridad propio.
- El autor desaconseja desplegarlo en entornos accesibles a terceros sin salvaguardas adicionales y recuerda que el uso debe respetar la legislacion local y la licencia.
- Calidad degradada: pierde 2,13 puntos en MMLU-Pro respecto al archivo estandar del mismo nivel, incumpliendo el criterio pre-registrado del autor.
- La poda de 51 expertos por capa puede afectar a dominios especializados no cubiertos por MMLU-Pro; no se han publicado evaluaciones por dominio.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la cuantizacion a 1 bit (IQ1_M) agrava tipicamente la fidelidad factual.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingue.
- Requiere descargar ademas un archivo engram independiente (11,52 GB o 5,77 GB) y cargarlo con `--ple`; sin el, el modelo no opera segun lo previsto.
- Mediciones de VRAM realizadas en Colab CUDA, no en tarjetas fisicas de 10 GB; el margen real puede variar.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal y etica del contenido generado recae en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/barozp/Qwen4-29B-A3B-Pruned-Uncensored-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version estandar sin abliterar: https://huggingface.co/barozp/Qwen4-29B-A3B-Pruned-GGUF
- Variante uncensored de 218 expertos: https://huggingface.co/barozp/Qwen4-31B-A3B-Pruned-Uncensored-GGUF
- Variante uncensored de 230 expertos: https://huggingface.co/barozp/Qwen4-33B-A3B-Pruned-Uncensored-GGUF
- LoRA de eliminacion de rechazos de AtomicChat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Cuantizaciones GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Archivo backbone IQ1_M: https://huggingface.co/barozp/Qwen4-29B-A3B-Pruned-Uncensored-GGUF/blob/main/Qwen4-29B-A3B-Pruned-Uncensored-IQ1_M.gguf
