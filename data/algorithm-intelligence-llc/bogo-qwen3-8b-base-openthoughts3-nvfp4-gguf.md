# algorithm-intelligence-llc/BOGO-Qwen3-8B-Base-OpenThoughts3-NVFP4-GGUF

## Resumen

BOGO-Qwen3-8B-Base-OpenThoughts3-NVFP4-GGUF es un ajuste fino completo del modelo Qwen/Qwen3-8B-Base (8.190.735.612 parametros) entrenado por Algorithm Intelligence LLC mediante BOGO, un metodo de entrenamiento de parametros completos en 4 bits NVFP4. El resultado se exporta directamente a GGUF para llama.cpp sin cuantizacion posterior al entrenamiento (PTQ), de modo que los tensores de 4 bits del fichero son exactamente los pesos entrenados.

El modelo se entrena durante una epoca sobre 2.365 ejemplos de trazas de razonamiento de OpenThoughts3-1.2M (24,5 millones de tokens entrenados, secuencias de 16.384 tokens en la plantilla de chat de Qwen3). Su relevancia radica en que demuestra que un ajuste fino de parametros completos puede hacerse en 4 bits con una perdida de calidad minima: el fichero NVFP4 conserva el 99,9% de la ganancia del ajuste fino frente al modelo base, mientras que cuantizar a posteriori un ajuste fino en AdamW8bit solo conserva entre el 91% y el 93%.

El fichero pesa 5,82 GB y esta pensado para ejecutarse en llama.cpp con soporte del tipo de tensor NVFP4 (tipo 40 de GGUF). La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B-Base), 36 capas |
| Parametros totales | 8.190.735.612 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (longitud de entrenamiento; contexto nativo del base no disponible en la informacion) |
| Tipos de cuantizacion | NVFP4 (tipo de tensor GGUF 40) en 252 matrices de peso; embeddings en Q8_0; capa de salida en bf16; normalizacion en fp32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B-Base, un transformer decoder-only de 36 capas con 8.190.735.612 parametros. El ajuste fino cubre todos los parametros y se realiza directamente en precision NVFP4: 252 matrices de peso (todas las proyecciones de atencion y MLP de las 36 capas) se entrenan en 4 bits con una escala de 8 bits cada 16 valores y un factor de 32 bits por matriz. Los embeddings de tokens se guardan en Q8_0, la capa de salida en bf16 (1,24 GB) y los pesos de normalizacion en fp32, tal como se entrenaron. Nada en el fichero se redondea ni se recuantiza despues del entrenamiento.

El entrenamiento consistio en una epoca sobre 2.365 ejemplos de OpenThoughts3-1.2M (24,5 millones de tokens, secuencias de 16.384 tokens en la plantilla de chat de Qwen3), con pares pregunta-respuesta razonada. Se ejecuto en una sola NVIDIA H200 con un pico de memoria de 56,6 GB y unos 6.800 tokens por segundo. Como referencia, el ajuste fino equivalente con AdamW8bit en la misma tarjeta requirio 108 GB a unos 6.500 tokens por segundo. La innovacion tecnica principal es el propio metodo BOGO: entrena en 4 bits y escribe el GGUF directamente, evitando la PTQ; existe tambien una ruta de 8 bits que produce un Q8_0 a unos 8.100 tokens por segundo en 55,2 GB, aunque ese fichero no forma parte de este repositorio.

## Capacidades

- Generacion de texto con trazas de razonamiento largas: el modelo responde con cadenas de pensamiento extensas, ya que se entreno sobre pares pregunta-respuesta razonada.
- Razonamiento matematico y logico: los datos de OpenThoughts3 estan orientados a problemas de razonamiento, matematicas y codigo.
- Generacion de codigo: el corpus de entrenamiento incluye ejemplos de programacion.
- Conversacion multi-turno mediante la plantilla de chat de Qwen3 (etiquetas im_start/im_end).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Agentes y razonamiento multi-paso: no disponible de forma explicita; el formato de trazas de razonamiento es compatible con flujos de pensamiento en varios pasos.
- Capacidades especiales: no se documentan vision, audio ni modo thinking explicito; el razonamiento se emite como texto en la respuesta.

## Casos de uso

- Generacion de trazas de razonamiento para destilacion: el modelo produce cadenas de pensamiento largas y coherentes que pueden usarse como datos de entrenamiento para modelos mas pequenos o para generar datasets sinteticos de razonamiento.
- Resolucion de problemas matematicos en produccion: el ajuste sobre OpenThoughts3 mejora el razonamiento paso a paso, adecuado para tutoria automatica o verificacion de ejercicios con explicacion intermedia.
- Asistente de programacion en local: al caber en 5,82 GB, puede desplegarse en una GPU de consumo o en CPU con llama.cpp para autocompletado y explicacion de codigo sin depender de la nube.
- Evaluacion de metodos de cuantizacion: el repositorio incluye una tabla comparativa de perdida held-out frente a bf16, Q4_K_M y PTQ NVFP4, util como referencia para investigar el impacto de la precision en ajustes finos.
- Despliegue en entornos con VRAM limitada: el formato NVFP4 reduce el peso a 5,82 GB frente a 16,39 GB en bf16, permitiendo servir el modelo en tarjetas de 8-12 GB con llama.cpp y `-ngl 99`.
- Prototipado de pipelines de razonamiento en CI: con llama-cli y una plantilla de chat fija, puede integrarse en scripts de evaluacion automatica de problemas de matematicas o logica.
- Investigacion sobre entrenamiento de parametros completos en baja precision: sirve como caso de estudio reproducible del metodo BOGO frente a AdamW8bit y ModelOpt.

## Benchmarks y rendimiento

Los datos disponibles son de perdida held-out en llama.cpp (commit `6db905fd`) sobre una NVIDIA L40S, con 232 bloques de 16.384 tokens de validacion de OpenThoughts3 (3.091.316 tokens puntuados). Menor es mejor.

| Fichero | Formato | Tamano | Perdida held-out | Ganancia conservada |
|---|---|---|---|---|
| Modelo base | bf16 | 16,39 GB | 1,2388 | - |
| BOGO, este fichero | NVFP4, tal como se entreno | 5,82 GB | 1,0388 | 99,9% |
| BOGO, mismos pesos | bf16 | 16,39 GB | 1,0386 | 100% |
| Ajuste fino AdamW8bit | bf16 | 16,39 GB | 1,0310 | 100% |
| AdamW8bit redondeado a NVFP4 | NVFP4, PTQ | 6,40 GB | 1,0490 | 91,3% |
| AdamW8bit + llama-quantize | Q4_K_M, PTQ | 5,03 GB | 1,0453 | 93,1% |
| ModelOpt QAT | NVFP4 | 6,40 GB | 1,0378 | - |
| Base redondeado a NVFP4 | NVFP4, PTQ | 6,40 GB | 1,2668 | - |
| Base + llama-quantize | Q4_K_M, PTQ | 5,03 GB | 1,2652 | - |

La ganancia conservada se define como (perdida base - perdida del fichero) / (perdida base - perdida del mismo ajuste fino en bf16). El paso a 4 bits cuesta 0,0002 de perdida; cuantizar a posteriori el ajuste AdamW8bit cuesta entre 0,014 y 0,018. El fichero es 0,0065 mejor que Q4_K_M y 0,0102 mejor que la PTQ NVFP4. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 5,82 GB de pesos; con contexto de 16.384 tokens y cache KV en bf16, el consumo total depende de la implementacion, pero cabe holgadamente en tarjetas de 12 GB y en muchas de 8 GB con contexto reducido.
- GPU recomendadas: NVIDIA H200 para entrenamiento (56,6 GB de pico); para inferencia, L40S es la tarjeta usada en las mediciones del autor. Cualquier GPU con soporte de llama.cpp y suficiente VRAM es valida.
- GPU de consumo: cabe en RTX 4090 (24 GB) y en tarjetas de 12 GB; en 8 GB puede requerir reducir el contexto o descargar capas a CPU.
- Opciones de despliegue: llama.cpp con soporte del tipo de tensor NVFP4 (commit `6db905fd` o posterior, de 2026-12-24). El autor no documenta vLLM, Ollama ni TGI para este fichero.
- Latencia y throughput: no se proporcionan cifras de inferencia; solo se documenta el throughput de entrenamiento (unos 6.800 tokens por segundo en H200).
- Nota de aritmetica: en L40S y CPU, llama.cpp redondea las activaciones a 8 bits antes de multiplicar por pesos cuantizados; los tensores de 4 bits estan marcados con `general.tensor_extra.prec_a4 = false`, por lo que en tarjetas con productos nativos de 4 bits se mantienen las activaciones en 8 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Perdida held-out | Licencia |
|---|---|---|---|---|---|
| BOGO-Qwen3-8B-Base-OpenThoughts3-NVFP4 (este) | 8,19B | 16.384 (entrenamiento) | NVFP4 GGUF, 5,82 GB | 1,0388 | Apache-2.0 |
| Ajuste AdamW8bit del mismo base (bf16) | 8,19B | 16.384 | bf16 GGUF, 16,39 GB | 1,0310 | Apache-2.0 |
| AdamW8bit + llama-quantize Q4_K_M | 8,19B | 16.384 | Q4_K_M GGUF, 5,03 GB | 1,0453 | Apache-2.0 |
| ModelOpt QAT NVFP4 | 8,19B | 16.384 | NVFP4, 6,40 GB | 1,0378 | Apache-2.0 |
| Qwen3-8B-Base original | 8,19B | no disponible | bf16, 16,39 GB | 1,2388 | Apache-2.0 |

La comparativa se limita a variantes del mismo modelo base porque el autor solo publica esos datos. Frente a Q4_K_M, este fichero es 0,79 GB mayor (por la capa de salida en bf16 de 1,24 GB) pero 0,0065 mejor en perdida. Frente al ajuste AdamW8bit en bf16, es 0,0077 peor a 2,8 veces menos tamano. Frente a ModelOpt QAT, es 0,0010 peor y 0,58 GB mas pequeno.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al derivar de Qwen3-8B-Base, hereda los sesgos del modelo base y de OpenThoughts3, no evaluados en la informacion disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad; el entrenamiento en trazas de razonamiento puede producir cadenas de pensamiento plausibles pero incorrectas.
- Limitaciones de contexto: el modelo se entreno con secuencias de 16.384 tokens; no se documenta el contexto nativo del base ni el comportamiento mas alla de esa longitud.
- Idiomas: no disponible; el dataset OpenThoughts3 esta mayoritariamente en ingles, por lo que el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: Apache-2.0, permite uso comercial con atribucion y sin garantias; el modelo base Qwen3-8B-Base tambien es Apache-2.0.
- Caveat de produccion: requiere una version de llama.cpp con el tipo de tensor NVFP4 (commit `6db905fd` o posterior); versiones anteriores no podran cargar el fichero. El redondeo de activaciones a 8 bits en llama.cpp introduce la diferencia de 0,0002 frente a bf16.
- El modelo responde con trazas de razonamiento largas, lo que incrementa el numero de tokens generados y el coste de inferencia frente a un modelo sin razonamiento explicito.
- No se documentan capacidades de tool calling, vision ni audio; no deben asumirse en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/algorithm-intelligence-llc/BOGO-Qwen3-8B-Base-OpenThoughts3-NVFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Dataset: https://huggingface.co/datasets/open-thoughts/OpenThoughts3-1.2M
- Commit de llama.cpp con soporte NVFP4: https://github.com/ggml-org/llama.cpp/commit/6db905fd7330a1684474c418282effaf8f418a6a
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
