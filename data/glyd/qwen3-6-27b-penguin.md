# glyd/Qwen3.6-27B-penguin

## Resumen

Qwen3.6-27B-penguin es una compresion sin perdida del modelo Qwen/Qwen3.6-27B, publicada por el usuario glyd bajo el identificador glyd/Qwen3.6-27B-penguin. No se trata de un modelo entrenado desde cero, sino de un checkpoint cuantizado que, segun su autor, decodifica cada peso a su valor bf16 original bit a bit, es decir, con una divergencia nula respecto al modelo base. El repositorio ocupa 37,0 GB, un 31 % menos que los 53,8 GB del checkpoint bf16 de referencia.

La relevancia de esta ficha reside en el formato de compresion: frente a alternativas con perdida del mismo autor (kestrel, 22,0 GB y KL de 0,0137; swift, 18,6 GB y KL de 0,0302), penguin prioriza la fidelidad numerica absoluta a costa de un mayor tamano en disco. El modelo base pertenece a la familia Qwen3.6, con arquitectura transformer y etiqueta qwen3_5 en Hugging Face, y esta orientado a generacion de texto y conversacion.

El checkpoint declara 35.670.840.303 parametros en safetensors, aunque la model card matiza que el modelo subyacente tiene 26.895.998.464 parametros y que el checkpoint almacena unos 11,0 bits por peso en bytes empaquetados. Esta discrepancia entre el conteo de safetensors y el numero real de parametros conviene tenerla presente al planificar el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta qwen3_5 en Hugging Face) |
| Parametros totales | 35.670.840.303 segun safetensors; 26.895.998.464 segun la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Compresion propietaria sin perdida de glyd, ~11,0 bits por peso empaquetado; el Hub la etiqueta como 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (requiere el runtime glyd para decodificar) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.6-27B es un transformer de la familia Qwen3.6, segun la etiqueta qwen3_5 del repositorio. Esta publicacion no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden al modelo original y no se detallan en la informacion disponible.

La innovacion tecnica de este checkpoint es el esquema de compresion de glyd: un codec que empaqueta los pesos bf16 en aproximadamente 11,0 bits por peso y los reconstruye de forma exacta en tiempo de carga. El autor afirma que la divergencia KL frente a bf16 es cero, medido sobre WikiText-2, lo que lo distingue de las variantes kestrel y swift, que si introducen perdida. La decodificacion requiere el motor glyd (version 0.29.4 o superior), por lo que no es un checkpoint utilizable directamente con transformers, vLLM o llama.cpp sin ese runtime.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline text-generation declarado.
- Capacidades de razonamiento y codigo heredadas del modelo base Qwen3.6-27B; no se detallan en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el repositorio no declara idiomas.
- Vision: explicitamente no incluida. La model card indica que la parte de vision del modelo no forma parte de este checkpoint, por lo que es un modelo solo de texto.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Validacion de pipelines de cuantizacion: al ser una compresion sin perdida, permite comparar las salidas de una implementacion comprimida con las del bf16 original y verificar que la divergencia es nula, util para auditar codecs o entornos de evaluacion.
- Despliegue en servidores con VRAM ajustada pero requisitos de fidelidad: cuando no se tolera ninguna degradacion respecto al modelo base, penguin reduce el peso en disco un 31 % frente a bf16 manteniendo la salida identica.
- Generacion de texto en produccion con requisitos de reproducibilidad: al decodificar exactamente los pesos originales, los resultados son reproducibles frente al checkpoint de referencia, lo que simplifica la certificacion de comportamiento.
- Investigacion sobre cuantizacion: sirve como linea base "sin perdida" frente a kestrel y swift en estudios que midan el impacto de la compresion con perdida en tareas concretas.
- Archivado a largo plazo del modelo base: el menor tamano en disco (37,0 GB frente a 53,8 GB) reduce el coste de almacenamiento de una copia fiel del modelo.
- Evaluacion comparativa de motores de inferencia: permite medir el rendimiento del runtime glyd frente a otras soluciones sobre el mismo modelo, aislando el efecto del codec del efecto de la cuantizacion.

## Benchmarks y rendimiento

La model card solo publica metricas de compresion y fidelidad, no resultados de tareas estandar. Se reproducen a continuacion:

| Modelo | Tamano | Reduccion vs bf16 | KL vs bf16 (WikiText-2) | RTX 4090 |
|---|---|---|---|---|
| bf16 (original) | 53,8 GB | – | 0 | – |
| Qwen FP8 | 29,5 GB | 45 % | no disponible | no disponible |
| penguin (sin perdida) | 37,0 GB | 31 % | 0 | no disponible |
| kestrel | 22,0 GB | 59 % | 0,0137 | 40 tok/s |
| swift | 18,6 GB | 65 % | 0,0302 | 46 tok/s |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Tampoco se indica el throughput de penguin en RTX 4090, a diferencia de kestrel y swift.

## Requisitos de hardware

- Sistema operativo: Linux con GPU NVIDIA Ampere o posterior y driver 580 o superior.
- Runtime: glyd 0.29.4 o superior, instalable mediante el script oficial o el paquete pip "glyd[gpu]".
- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint pesa 37,0 GB en disco, por lo que se necesita al menos esa cantidad de memoria para cargarlo, mas el overhead del runtime y de la cache KV.
- GPU recomendadas: no disponible; por el tamano, se requiere una GPU profesional con 40-80 GB (A100 80 GB, H100) o configuraciones multi-GPU. No cabe en una RTX 4090 de 24 GB.
- Opciones de despliegue: exclusivamente el motor glyd; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible para penguin.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | KL vs bf16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.6-27B-penguin | 26,9 B (card) | no disponible | 37,0 GB | 0 | Apache-2.0 | Hugging Face, runtime glyd |
| Qwen3.6-27B-kestrel | mismo base | no disponible | 22,0 GB | 0,0137 | Apache-2.0 | Hugging Face, runtime glyd |
| Qwen3.6-27B-swift | mismo base | no disponible | 18,6 GB | 0,0302 | Apache-2.0 | Hugging Face, runtime glyd |
| Qwen3.6-27B (bf16) | 26,9 B (card) | no disponible | 53,8 GB | 0 | Apache-2.0 | Hugging Face |

Las tres variantes comparten modelo base y licencia; la eleccion depende del equilibrio entre tamano y fidelidad. Frente a alternativas de otros fabricantes de tamano similar, no se dispone de datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia del runtime glyd: el checkpoint no es cargable con transformers, vLLM ni llama.cpp; sin el motor propietario de glyd no se puede ejecutar.
- Solo texto: la parte de vision del modelo base queda fuera de este checkpoint.
- Incompatibilidad con GPU de consumo: 37,0 GB de pesos no caben en tarjetas de 24 GB como la RTX 4090.
- Discrepancia en el conteo de parametros: safetensors declara 35,67 mil millones y la model card 26,90 mil millones; conviene verificar el uso real de memoria antes de dimensionar el hardware.
- Idiomas no declarados: el repositorio no especifica que idiomas soporta, lo que impide garantizar cobertura multilingue en produccion.
- Sin benchmarks de tareas: no hay datos de MMLU, HumanEval ni similares para esta variante concreta.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; son los heredados del modelo base Qwen3.6-27B.
- Licencia Apache-2.0: permite uso comercial, pero el motor glyd tambien es Apache-2.0 y debe cumplirse su licencia por separado.
- Madurez del ecosistema: 42 descargas y 1 like en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/glyd/Qwen3.6-27B-penguin
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Commit del modelo base: https://huggingface.co/Qwen/Qwen3.6-27B/tree/6a9e13bd6fc8f0983b9b99948120bc37f49c13e9
- Variante kestrel: https://huggingface.co/glyd/Qwen3.6-27B-kestrel
- Variante swift: https://huggingface.co/glyd/Qwen3.6-27B-swift
- Motor glyd: https://github.com/surya-koritala/Glyd
- Instalacion de glyd: https://getglyd.com/install.sh
