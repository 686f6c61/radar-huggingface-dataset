# nanashix74/Qwen3.6-35B-A3B-UD-IQ4_XS-Kquant-experts-GGUF

## Resumen

Qwen3.6-35B-A3B-UD-IQ4_XS-Kquant-experts-GGUF es una cuantizacion derivada del modelo Qwen3.6-35B-A3B, publicado por el usuario nanashix74 sobre la cuantizacion UD-IQ4_XS de Unsloth. El modelo base es un transformer de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen, con 35.505.251.456 parametros totales, licencia Apache-2.0 y disenado para generacion de texto conversacional. Esta version concreta no es un modelo nuevo: es un reempaquetado de pesos en formato GGUF optimizado para ejecucion en llama.cpp sobre hardware modesto.

La modificacion realizada por el autor afecta unicamente a los tensores de los expertos enrutados. Los tensores `ffn_gate_exps` y `ffn_up_exps` (78 tensores) se reconvirtieron de IQ3_S a Q3_K, y `ffn_down_exps` se paso a Q4_K. El resto de tensores se copian sin cambios del fichero original de Unsloth. El motivo es tecnico: los formatos IQ decodifican mediante tablas de busqueda, lentas en CPU x86, mientras que los K-quants disponen de kernels AVX2 rapidos. Dado que en esta configuracion los expertos se ejecutan en RAM del sistema (offload de CPU), la ganancia en velocidad de decodificacion es significativa.

El resultado es un fichero de 18,51 GB (17,24 GiB) pensado para portatiles con GPU de 8 GB y 24 GB de RAM, que alcanza velocidades de decodificacion de 31,1 tok/s en pruebas del autor (hasta 42,0 tok/s con decodificacion especulativa MTP) manteniendo una divergencia KL de 0,046 frente al original y un 92,5% de coincidencia en el token top-1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun modelo base Qwen3.6-35B-A3B |
| Parametros totales | 35.505.251.456 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 65.536 tokens en la configuracion recomendada (sujeta al modelo base) |
| Tipos de cuantizacion | GGUF mixta: expertos gate/up en Q3_K, expertos down en Q4_K, resto de tensores heredados de UD-IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero unico `Qwen3.6-35B-A3B-UD-IQ4_XS-q3k-q4kdown.gguf`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer de tipo mezcla de expertos con 35.505.251.456 parametros totales. La arquitectura exacta, el numero de expertos, el numero de parametros activos por token y la composicion del dataset de entrenamiento no se detallan en la informacion disponible. Tampoco se especifica si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion.

La innovacion tecnica de esta ficha no reside en el entrenamiento, sino en la re-cuantizacion selectiva de los tensores de expertos enrutados. El autor aplico dos pasadas de `llama-quantize --allow-requantize` usando la importance matrix de Unsloth y una lista completa de tipos por tensor: primero convirtio gate/up a Q3_K y despues down a Q4_K. Esta estrategia busca alinear el formato de cuantizacion con los kernels rapidos de CPU (AVX2), ya que en el modo `--n-cpu-moe` los expertos se ejecutan en RAM y dominan el tiempo de decodificacion. Ademas, el autor documenta el uso de decodificacion especulativa MTP (multi-token prediction) combinada con n-gram drafting, que incrementa el rendimiento sin alterar la salida.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el pipeline declarado (text-generation) y la etiqueta `conversational`.
- Razonamiento y generacion de codigo, inferidos del modelo base Qwen3.6 y de las pruebas del autor con edicion de codigo (73-83 tok/s).
- Soporte de plantillas de chat mediante `--jinja` en llama.cpp.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita su integracion en servicios de inferencia.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en portatil con GPU de 8 GB: el modelo cabe en una RTX 4060 Laptop (8 GB) manteniendo los 35 expertos en RAM del sistema mediante `--n-cpu-moe 35`, lo que permite ejecutar un MoE de 35B en hardware de consumo.
- Asistente de programacion en local: con velocidades de 73-83 tok/s en edicion de codigo y decodificacion especulativa MTP, es adecuado para autocompletado y refactorizacion en entornos sin conexion.
- Generacion de texto y redaccion asistida: el autor reporta 50-58 tok/s en escritura plana, suficiente para tareas interactivas de redaccion.
- Procesamiento de documentos largos: la configuracion recomendada soporta 64K de contexto con KV cache en q8_0, util para resumir o consultar documentos extensos.
- Despliegue en servidores modestos con llama.cpp: el binario `llama-server` con `--jinja` permite exponer el modelo como API compatible con plantillas de chat.
- Experimentacion e investigacion: al ser una cuantizacion derivada con metricas de divergencia KL y perplejidad documentadas, sirve para estudiar el impacto de la re-cuantizacion selectiva de expertos en calidad y velocidad.
- Prototipado de agentes conversacionales: la compatibilidad con endpoints y plantillas de chat facilita integrarlo en pipelines de agentes, aunque las capacidades de tool calling no estan confirmadas en la informacion disponible.

## Benchmarks y rendimiento

El autor publica mediciones propias de velocidad y calidad, no benchmarks estandar (MMLU, HumanEval, GSM8K). Se reproducen a continuacion.

| Variante | Decodificacion | Divergencia KL vs original | Mismo token top-1 | Perplejidad |
|---|---|---|---|---|
| Q3_K gate/up | 29,3 tok/s | 0,042 | 92,9% | 4,050 vs 4,053 |
| + Q4_K down (este fichero) | 31,1 tok/s | 0,046 | 92,5% | 4,049 |
| + MTP drafting (2 tokens) | 42,0 tok/s | misma salida | misma salida | misma salida |

La perplejidad se midio con `llama-perplexity` sobre 16x512 tokens de codigo y prosa mixtos. En la prueba de `llama-bench` (`tg128`), la conversion gate/up sola elevo el rendimiento de 21,3/18,0 a 23,1/24,2 tok/s (aproximadamente +20%). Con la configuracion recomendada, el autor reporta: escritura plana 50-58 tok/s, edicion de codigo 73-83 tok/s y prefill 1.150-1.250 tok/s. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 8 GB de GPU para los tensores no-expertos, con los 35 expertos en RAM del sistema.
- RAM del sistema: 24 GB DDR5 en la maquina de prueba del autor; el fichero ocupa 18,51 GB.
- GPU recomendadas: RTX 4060 Laptop (8 GB) validada por el autor; cualquier GPU con 8 GB o mas compatible con llama.cpp.
- Cabe en GPU de consumo: si, en GPUs de 8 GB o superior con offload de expertos a CPU.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-bench`, `llama-perplexity`, `llama-quantize`). No se mencionan vLLM, Ollama ni TGI.
- Configuracion recomendada: `-ngl 99 --n-cpu-moe 35 -c 65536 -fa on -ctk q8_0 -ctv q8_0 -ub 3072 -b 3072 --jinja --load-mode none` con decodificacion especulativa `--spec-type draft-mtp,ngram-mod`.
- En Windows se recomienda `--load-mode none` para evitar fallos de pagina (25.000-48.000 por segundo reportados con mmap), que ralentizaban el trabajo de expertos en CPU aproximadamente 3x.
- Latencia y throughput: ver tabla de benchmarks; prefill de 1.150-1.250 tok/s y decodificacion de 31-83 tok/s segun carga.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este fichero (nanashix74) | 35,5B | 64K en config recomendada | GGUF mixto Q3_K/Q4_K | Apache-2.0 | Optimizado para CPU offload de expertos |
| unsloth/Qwen3.6-35B-A3B-GGUF (UD-IQ4_XS) | 35,5B | segun modelo base | GGUF IQ4_XS | Apache-2.0 | Base de esta cuantizacion; expertos en IQ3_S, mas lento en CPU x86 |
| Qwen/Qwen3.6-35B-A3B | 35,5B | no disponible | safetensors | Apache-2.0 | Modelo original en precision completa; requiere mucha mas VRAM |

No se dispone de datos de rendimiento comparativo en benchmarks estandar entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un lanzamiento oficial de Qwen ni de Unsloth; es una modificacion de terceros bajo Apache-2.0.
- La re-cuantizacion introduce perdida de calidad medible: divergencia KL de 0,046 y 92,5% de coincidencia en token top-1 frente al original.
- Los formatos IQ del fichero base son lentos en CPU x86; esta version mejora la velocidad pero no recupera la precision del modelo original.
- El rendimiento depende fuertemente de la configuracion de llama.cpp y del hardware; los numeros reportados corresponden a una maquina concreta (RTX 4060 Laptop, i7-13650HX, 24 GB DDR5).
- En Windows, el uso de mmap provoca fallos de pagina que degradan el rendimiento; es necesario `--load-mode none`.
- Idiomas soportados no disponibles; no se puede confirmar cobertura multilingue.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones de sesgo.
- Capacidades de tool calling, agentes o vision no confirmadas en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo derivado.

## Enlaces

- Hugging Face: https://huggingface.co/nanashix74/Qwen3.6-35B-A3B-UD-IQ4_XS-Kquant-experts-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Cuantizacion de origen: https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF
- Repositorio con listas de tipos y script generador: https://github.com/adixg/qwen_laptop_tuning
