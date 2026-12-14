# barozp/Qwen4-33B-A3B-Pruned-Uncensored-GGUF

## Resumen

Qwen4-33B-A3B-Pruned-Uncensored-GGUF es una cuantizacion GGUF de 1 y 2 bits del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario barozp. El modelo parte del backbone original, al que se le han eliminado 26 de los 256 expertos enrutados de cada capa (un 10,2 % del total), quedando 230 expertos y 32.540 millones de parametros. Sobre esa base podada se ha fusionado el LoRA de eliminacion de rechazos (abliteration) de AtomicChat, dando lugar a una variante "uncensored" que responde a peticiones que el modelo original rechazaria.

La relevancia de esta ficha radica en su orientacion practica: es una de las pocas opciones que permite ejecutar un modelo MoE de mas de 32.000 millones de parametros en GPUs de consumo de 12 o 16 GB de VRAM mediante cuantizaciones IQ1_M, IQ2_XXS, IQ2_XS e IQ2_S, apoyandose ademas en un fichero engram (tabla de n-gramas) que se mapea en memoria desde disco y no consume VRAM.

La arquitectura es un transformer con mezcla de expertos (MoE) de la familia Qwen4, con el modelo base Qwen/Qwen4-35B-A3B. La licencia es Apache 2.0. El autor publica resultados de validacion propios (KLD no medido en estos ficheros, MMLU-Pro y recuento de rechazos en prompts daninos) y advierte explicitamente de que algunas cuantizaciones no superan su regla pre-registrada de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), familia Qwen4 |
| Parametros totales | 32.540.702.592 (32,54 B) tras poda; modelo base original 35 B |
| Parametros activos | A3B (aproximadamente 3 B activos por token, segun nomenclatura del modelo base) |
| Longitud de contexto | Hasta 32k verificado en los ficheros publicados (16k y 32k probados con KV cache q8_0) |
| Tipos de cuantizacion | IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S (1 y 2 bits); engram en IQ4_NL y Q2_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), mas fichero engram GGUF separado |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer con mezcla de expertos: 256 expertos enrutados por capa en el original. El proceso de esta publicacion consiste en tres pasos: primero se podan 26 expertos por capa (se conservan 230, un 89,8 %), reduciendo el total a 32,54 B de parametros; despues se fusiona el LoRA de eliminacion de rechazos de AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF; finalmente se recuantizan los tensores afectados a IQ1_M, IQ2_XXS, IQ2_XS e IQ2_S con llama.cpp, usando una matriz de importancia (imatrix).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base dentro de la informacion proporcionada. La innovacion tecnica destacable es el uso de un fichero engram (tabla de n-gramas) que se carga con el flag `--ple` de llama.cpp, se mapea en memoria desde disco y no ocupa VRAM, lo que permite mantener el contexto y la calidad con un coste de memoria adicional nulo en GPU.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta `conversational` del repositorio.
- Razonamiento y respuesta a prompts complejos heredados del modelo base Qwen4-35B-A3B.
- Generacion de codigo y matematicas (capacidades propias de la familia Qwen4; no se detallan resultados en la informacion disponible).
- Comportamiento "uncensored"/abliterated: responde a peticiones que el modelo original rechazaria, incluido contenido danino, ilegal o peligroso.
- Soporte de contexto largo verificado hasta 32k tokens con KV cache q8_0.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y con llama.cpp.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU de 12 GB: el fichero IQ2_XXS (10,88 GB de backbone) permite ejecutar un MoE de 32,54 B con contexto de 16k y 32k en tarjetas de 12 GB, con un pico de 10.818 MiB a 16k y 11.062 MiB a 32k, dejando margen bajo el limite de la tarjeta menos 768 MiB.
- Despliegue en GPU de 16 GB: el fichero IQ2_XS (11,87 GB) ofrece contexto de 32k con un pico de 12.004 MiB, adecuado para estaciones de trabajo con RTX 4060 Ti 16 GB, RTX 4070 Ti Super o similares.
- Investigacion sobre alineacion y seguridad: la variante uncensored permite estudiar el comportamiento de rechazo de un modelo abliterated y comparar con el backbone estandar del mismo nivel, ya que el autor publica ambos y mide recuentos de rechazo en 100 prompts daninos.
- Experimentacion con tecnicas de poda de expertos: el repositorio documenta el efecto de conservar 205, 218 o 230 expertos por capa, lo que sirve para evaluar el compromiso entre tamano y calidad en MoE.
- Prototipado de asistentes conversacionales sin filtros: para entornos controlados de investigacion donde se necesita un modelo que no aplique rechazos y se dispone de salvaguardas externas propias.
- Evaluacion de cuantizaciones de muy baja precision: los ficheros IQ1_M, IQ2_XXS, IQ2_XS e IQ2_S permiten medir la degradacion de MMLU-Pro y de la tasa de rechazo frente al fichero estandar del mismo nivel.
- Uso con engram para reducir VRAM: cargando el fichero engram IQ4_NL (11,52 GB) o Q2_0 (5,77 GB) con `--ple`, se mantiene la calidad sin consumir VRAM adicional, util en equipos con poca memoria de GPU.

## Benchmarks y rendimiento

El autor no publica resultados absolutos de benchmarks tipo MMLU, HumanEval o GSM8K, sino deltas frente a sus ficheros estandar del mismo nivel y recuentos de rechazo. Los datos disponibles son:

| Metrica | IQ1_M | IQ2_XXS | IQ2_XS | IQ2_S |
|---|---|---|---|---|
| KLD vs Q8_0 sin podar | no medido | no medido | no medido | no medido |
| Regla pre-registrada | FAIL (MMLU-Pro −1,73 [−3,07, −0,40]) | PASS | PASS | FAIL (rechazos daninos, 6 de 100) |
| Pico VRAM 16k (q8_0 KV) | 9.904 MiB | 10.818 MiB | 11.760 MiB | 12.654 MiB |
| Pico VRAM 32k (q8_0 KV) | 10.148 MiB | 11.062 MiB | 12.004 MiB | 12.898 MiB |

No se han publicado resultados de benchmarks absolutos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 9,9 GB (IQ1_M), 10,8 GB (IQ2_XXS), 11,8 GB (IQ2_XS) y 12,7 GB (IQ2_S) a 16k de contexto con KV cache q8_0; a 32k, entre 10,1 y 12,9 GB.
- GPU recomendadas: tarjetas de 12 GB (RTX 3060 12 GB, RTX 4070) para IQ1_M e IQ2_XXS; tarjetas de 16 GB (RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080) para IQ2_XS e IQ2_S.
- Cabe en GPU de consumo: si, en las tarjetas indicadas; el autor mide en Colab CUDA, no en las tarjetas reales.
- Opciones de despliegue: llama.cpp (formato GGUF nativo, con flag `--ple` para el engram), endpoints compatibles; Ollama y vLLM no se mencionan en la informacion disponible.
- Fichero engram: IQ4_NL de 11,52 GB (por defecto) o Q2_0 de 5,77 GB; se mapea en memoria desde disco y no consume VRAM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| barozp/Qwen4-33B-A3B-Pruned-Uncensored-GGUF | 32,54 B (230 expertos) | 32k | Apache 2.0 | Variante uncensored, 1-2 bits |
| barozp/Qwen4-33B-A3B-Pruned-GGUF | 32,54 B (230 expertos) | 32k | Apache 2.0 | Misma poda, sin abliteration |
| barozp/Qwen4-29B-A3B-Pruned-Uncensored-GGUF | ~29 B (205 expertos) | 32k | Apache 2.0 | Cabe en 10 GB con IQ1_M |
| barozp/Qwen4-31B-A3B-Pruned-Uncensored-GGUF | ~31 B (218 expertos) | 32k | Apache 2.0 | Punto intermedio de poda |
| Qwen/Qwen4-35B-A3B | 35 B (256 expertos) | no disponible | Apache 2.0 | Modelo base sin podar |

## Limitaciones y advertencias

- Modelo abliterated/uncensored: responde a peticiones daninas, ilegales o peligrosas que el modelo original rechazaria; no aplica filtro de contenido mas alla de lo que hay en los pesos.
- Responsabilidad del despliegue: el autor advierte de que no debe exponerse a terceros sin salvaguardas propias y de que el uso debe respetar la legislacion local.
- IQ1_M no supera la regla pre-registrada del autor: pierde 1,73 puntos en MMLU-Pro (IC [−3,07, −0,40]) frente al fichero estandar del mismo nivel; se publica solo para ofrecer una opcion uncensored de 9-10 GB.
- IQ2_S tampoco supera la regla: rechaza 6 de 100 prompts daninos (el umbral era 5 o menos), por lo que conserva cierto comportamiento de rechazo.
- La poda de 26 expertos por capa introduce degradacion respecto al modelo sin podar; el KLD frente al Q8_0 sin podar no se ha medido en estos ficheros.
- Las mediciones de VRAM se hicieron en Colab CUDA, no en las tarjetas objetivo, por lo que pueden variar en hardware real.
- Idiomas soportados: no disponible; no se documenta cobertura multilingue especifica.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero previsible en cuantizaciones de 1-2 bits.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado por la variante uncensored puede infringir normativa; la responsabilidad recae en el desplegador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/barozp/Qwen4-33B-A3B-Pruned-Uncensored-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version estandar (sin uncensored): https://huggingface.co/barozp/Qwen4-33B-A3B-Pruned-GGUF
- Version uncensored de 29 B (205 expertos): https://huggingface.co/barozp/Qwen4-29B-A3B-Pruned-Uncensored-GGUF
- Version uncensored de 31 B (218 expertos): https://huggingface.co/barozp/Qwen4-31B-A3B-Pruned-Uncensored-GGUF
- LoRA de eliminacion de rechazos: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Cuantizaciones GGUF del modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
