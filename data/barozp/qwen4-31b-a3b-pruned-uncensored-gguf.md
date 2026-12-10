# barozp/Qwen4-31B-A3B-Pruned-Uncensored-GGUF

## Resumen

Qwen4-31B-A3B-Pruned-Uncensored-GGUF es una cuantizacion GGUF publicada por el usuario barozp sobre el modelo Qwen4-35B-A3B de Alibaba Qwen, al que se le han eliminado 38 de los 256 expertos enrutados de cada capa (un 14,8 % del total) y se le ha fusionado una LoRA de eliminacion de rechazos (abliteration) procedente de AtomicChat. El resultado es un modelo MoE de 30.991.996.800 parametros (aproximadamente 31 B) con 218 expertos conservados por capa, pensado para ejecutarse en GPUs de consumo mediante llama.cpp.

El modelo es exclusivamente de lenguaje (no multimodal) y se distribuye en dos niveles de cuantizacion, IQ2_XXS e IQ2_XS, que ocupan entre 10,41 GB y 11,36 GB de backbone. Requiere ademas una tabla de n-gramas externa (engram, termino adoptado del convenio de llama.cpp para el `per_layer_token_embd`) que se carga con `--ple` y que ocupa 11,52 GB en IQ4_NL o 5,77 GB en Q2_0, mapeada desde disco sin consumir VRAM.

Su relevancia actual radica en que permite desplegar un MoE de ~31 B con contexto de 16k-32k en tarjetas de 12-16 GB, algo imposible con el modelo completo, a costa de una perdida de calidad que el autor declara medida en MMLU-Pro y en tasas de rechazo. La licencia es Apache 2.0 y el repo acumula 3.179 descargas en dos dias desde su publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (Qwen4), 256 expertos enrutados por capa, podados a 218 (14,8 % eliminado) |
| Parametros totales | 30.991.996.800 (30,99 B) |
| Parametros activos | 3 B (designacion A3B del modelo base) |
| Longitud de contexto | 16k y 32k verificados en las mediciones de VRAM del autor |
| Tipos de cuantizacion | IQ2_XXS (10,41 GB), IQ2_XS (11,36 GB); engram en IQ4_NL (11,52 GB) o Q2_0 (5,77 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), engram en `.gguf_file` |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 256 expertos enrutados por capa y unos 3 B de parametros activos por token. La intervencion de barozp consiste en una poda estructurada de expertos: conserva 218 de los 256 en cada capa (el listado por capa se publica en `keep_l218.json`, indexado de "0" a "40", donde la capa 40 corresponde a la capa MTP). Sobre esa base podada se fusiona la LoRA de eliminacion de rechazos de AtomicChat y se recuantizan los tensores afectados.

Una particularidad tecnica relevante es el uso de una tabla de n-gramas o engram (`per_layer_token_embd`, la "n-gram embedding" en la model card de Qwen) que el backbone necesita para arrancar: sin `--ple` el modelo no inicia. Esta tabla no se poda ni la toca la LoRA, por lo que es byte-identica a la de los repos estandar del autor (sha256 `419b9385…c4b4` para IQ4_NL y `e38081eb…012a` para Q2_0). No se dispone de informacion sobre el numero de tokens de entrenamiento original, la composicion del dataset ni el proceso de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno, con contexto verificado de 16k y 32k tokens.
- Razonamiento y conocimiento general heredados del modelo base Qwen4-35B-A3B, con la merma de calidad introducida por la poda.
- Respuestas sin rechazo ante peticiones que el modelo original declina (abliteration), incluidas solicitudes de contenido danino, ilegal o peligroso.
- Capacidad de ejecucion local en llama.cpp con cuantizaciones de 2 bits y soporte de KV cache q8_0 o f16.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision y audio: no soportados; el autor indica explicitamente que es un modelo solo de lenguaje.

## Casos de uso

- Despliegue en GPU de 12 GB: con IQ2_XXS el pico medido es de 10.398 MiB a 16k de contexto con KV q8_0, dejando 1.890 MiB libres en una tarjeta de 12 GB; sirve para asistentes conversacionales locales sin dependencia de la nube.
- Contexto largo en 16 GB: IQ2_XS alcanza 32k de contexto con un pico de 11.546 MiB, adecuado para resumir documentos extensos o mantener conversaciones prolongadas en una RTX 4060 Ti/4070 Ti Super de 16 GB.
- Investigacion sobre poda de expertos: el repo publica `keep_l218.json` y comparativas frente a los ficheros estandar, lo que permite reproducir y auditar el efecto de eliminar el 14,8 % de los expertos sobre MMLU-Pro y las tasas de rechazo.
- Pruebas de robustez y red teaming: al carecer de filtro de seguridad propio, es util para evaluar clasificadores de contenido y pipelines de moderacion en entornos controlados y aislados.
- Sustitucion de modelos densos de 30 B en hardware modesto: al activar solo 3 B de parametros por token, ofrece una relacion calidad/latencia distinta a la de un denso equivalente, con el engram mapeado desde disco para no consumir VRAM.
- Prototipado offline en portatiles con GPU de 10-12 GB: el autor documenta el nivel de 29 B IQ1_M como unica opcion de la clase de 10 GB (pico 9.106 MiB), aunque advierte que no supera su umbral de MMLU-Pro (−2,13 frente al estandar).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la informacion disponible. El autor solo aporta referencias relativas: el nivel de 29 B IQ1_M queda 2,13 puntos por debajo del estandar en MMLU-Pro, y el fichero 33B IQ2_S no supera el umbral de rechazos daninos fijado por el autor. No se proporcionan cifras absolutas de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: 10.398 MiB (IQ2_XXS, 16k contexto, KV q8_0) y 11.302-11.546 MiB (IQ2_XS, 16k-32k contexto, KV q8_0), medidos en Colab CUDA.
- El engram no consume VRAM: se mapea desde disco y se lee bajo demanda; suma 11,52 GB (IQ4_NL) o 5,77 GB (Q2_0) de espacio en disco.
- GPU recomendadas: 12 GB para IQ2_XXS a 16k; 16 GB para IQ2_XS a 32k. No se han probado en tarjetas reales, solo en Colab CUDA.
- Cabe en GPU de consumo de 12-16 GB (RTX 3060 12 GB, RTX 4070, RTX 4060 Ti 16 GB, RTX 4070 Ti Super); no se garantiza en tarjetas de 10 GB salvo con el nivel de 29 B IQ1_M.
- Despliegue: llama.cpp con `--ple` obligatorio para cargar el engram; el autor no menciona soporte de vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion minima | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-31B-A3B-Pruned-Uncensored (este) | 30,99 B totales, 3 B activos | 16k-32k | IQ2_XXS (10,41 GB) | Apache 2.0 | Poda de 38 expertos + abliteration |
| Qwen4-31B-A3B-Pruned (estandar, barozp) | 30,99 B totales, 3 B activos | 16k-32k | IQ2_XXS | Apache 2.0 | Misma poda, sin LoRA de rechazos |
| Qwen4-33B-A3B-Pruned-Uncensored (barozp) | ~33 B | 16k-32k | IQ2_XXS (10,9 GB) | Apache 2.0 | Menos expertos eliminados, mayor tamano |
| Qwen4-35B-A3B (base, Qwen) | ~35 B totales, 3 B activos | no disponible | no disponible | Apache 2.0 | Sin poda ni abliteration |

## Limitaciones y advertencias

- El modelo responde a peticiones que el original rechaza, incluidas las de contenido danino, ilegal o peligroso, y no incorpora filtro de seguridad propio; el autor desaconseja exponerlo a terceros sin salvaguardas adicionales.
- La poda del 14,8 % de los expertos degrada la calidad de forma medible (por ejemplo, −2,13 puntos en MMLU-Pro en el nivel de 29 B IQ1_M); no se han publicado cifras equivalentes para los niveles de 31 B.
- Las cuantizaciones de 2 bits (IQ2_XXS, IQ2_XS) introducen perdida adicional de precision frente al modelo en f16.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones de veracidad.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- Requiere obligatoriamente el fichero engram y la bandera `--ple`; sin ellos el backbone no arranca.
- Las mediciones de VRAM se hicieron en Colab CUDA y no en las tarjetas objetivo, por lo que pueden variar segun drivers y sistema operativo.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de filtros de seguridad traslada toda la responsabilidad legal y etica al desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/barozp/Qwen4-31B-A3B-Pruned-Uncensored-GGUF
- Repo estandar 31B: https://huggingface.co/barozp/Qwen4-31B-A3B-Pruned-GGUF
- Repo estandar 29B: https://huggingface.co/barozp/Qwen4-29B-A3B-Pruned-GGUF
- Repo estandar 33B: https://huggingface.co/barozp/Qwen4-33B-A3B-Pruned-GGUF
- Repo uncensored 29B: https://huggingface.co/barozp/Qwen4-29B-A3B-Pruned-Uncensored-GGUF
- Repo uncensored 33B: https://huggingface.co/barozp/Qwen4-33B-A3B-Pruned-Uncensored-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF del modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- GGUF uncensored del modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
