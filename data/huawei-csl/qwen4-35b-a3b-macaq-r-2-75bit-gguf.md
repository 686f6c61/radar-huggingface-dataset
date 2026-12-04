# huawei-csl/Qwen4-35B-A3B-MACaQ-R-2.75bit-GGUF

## Resumen

Qwen4-35B-A3B-MACaQ-R-2.75bit-GGUF es una cuantizacion oficial del modelo Qwen4-35B-A3B realizada por el Computing Systems Lab de Huawei (huawei-csl) mediante la tecnica MACaQ-R. El modelo base es un transformer de tipo mixture-of-experts (MoE) desarrollado por Alibaba Qwen, con 56.376.690.560 parametros totales (aproximadamente 56,4 mil millones) y un esquema de activacion dispersa del que la nomenclatura "A3B" sugiere unos 3 mil millones de parametros activos por token, aunque este dato no se confirma de forma explicita en la informacion disponible.

El problema que resuelve esta publicacion es el de la compresion agresiva de pesos para facilitar el despliegue en hardware de consumo. El pack de 2,75 bits por peso ocupa 23,85 GB en disco, lo que permite ejecutar un modelo MoE de gran tamano en GPU consumer de gama alta con VRAM suficiente o mediante offloading parcial. La cuantizacion emplea formatos nativos GGUF mixtos y es compatible con llama.cpp estandar, sin requerir parches ni forks.

La relevancia actual radica en que combina un modelo base reciente (Qwen4) con una tecnica de cuantizacion calibrada, MACaQ-R, que refina pesos de expertos seleccionados manteniendo los formatos nativos GGUF. El paper asociado (arXiv:2611.10649) describe MACaQ como un metodo de cuantizacion calibrada, agnostico al modelo, para pesos y activaciones en baja precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), segun etiquetas del modelo base |
| Parametros totales | 56.376.690.560 (aproximadamente 56,4 mil millones) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere aproximadamente 3 mil millones, sin confirmar) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 8192`) |
| Tipos de cuantizacion | 2,75 bits por peso (pack unico, formatos GGUF nativos mixtos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura mixture-of-experts, tal como indican las etiquetas del repositorio. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se especifican innovaciones de atencion o decodificacion del modelo original.

La aportacion tecnica de esta publicacion es la cuantizacion MACaQ-R (Model Agnostic Calibrated Quantization, variante R), que refina pesos de expertos seleccionados partiendo de pesos GGUF ya existentes y conservando sus formatos nativos. El metodo es calibrado, lo que implica el uso de datos de calibracion para ajustar la cuantizacion a la distribucion de activaciones, y se describe como rapido y agnostico al modelo. El resultado es un unico fichero de 23,85 GB con una precision media de decodificador igual o inferior a 2,75 bits por peso, que incluye todos los tensores del modelo.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` del repositorio.
- Generacion de texto general (`text-generation` como pipeline declarado).
- Razonamiento y codigo: no confirmado de forma explicita en la informacion disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (los idiomas no se listan).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integracion con infraestructura de inferencia estandar.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU consumer: el pack de 2,75 bits ocupa 23,85 GB, por lo que cabe en GPUs con 24 GB o mas de VRAM (por ejemplo, RTX 4090) o con offloading parcial a CPU mediante `-ngl`. Adecuado para prototipado e investigacion sin acceso a clusters.
- Servicio de inferencia HTTP interno: mediante `llama-server` se expone una API compatible con el ecosistema OpenAI, util para integrar el modelo en herramientas internas de generacion de texto.
- Experimentacion con cuantizacion de baja precision: investigadores que estudien el impacto de 2,75 bits por peso en modelos MoE pueden usar este pack como referencia reproducible frente al modelo base en BF16.
- Evaluacion comparativa de tecnicas de cuantizacion: al ser una cuantizacion oficial con paper asociado, sirve como baseline para comparar MACaQ-R con otros metodos (GPTQ, AWQ, Q4_K_M de llama.cpp) sobre el mismo modelo base.
- Generacion de texto conversacional en entornos con restricciones de memoria: el formato GGUF y llama.cpp permiten ejecutar el modelo en maquinas sin GPUs de datacenter, manteniendo una calidad razonable gracias a la calibracion.
- Refinamiento de pesos para cargas de trabajo especificas: la guia MACaQ-R permite re-cuantizar o refinar un modelo GGUF existente para un workload concreto, util en pipelines de investigacion que necesiten adaptar la precision a su distribucion de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta la precision media del decodificador (igual o inferior a 2,75 bits por peso) y el tamano del fichero (23,85 GB), sin tablas de MMLU, HumanEval, GSM8K ni comparaciones numericas con otras cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 24 GB para cargar el fichero completo de 23,85 GB en GPU, mas overhead de contexto y cache KV. Con contexto de 8192 tokens el consumo adicional puede situarse en varios GB, por lo que se recomienda una GPU de 32 GB o mas para carga completa sin offloading.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) con offloading parcial. En GPUs de 24 GB puede ser necesario reducir el numero de capas en GPU (`-ngl`) o el contexto.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) con margen ajustado y posible offloading; en GPUs de 16 GB requiere offloading significativo a CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), asi como cualquier frontend compatible con GGUF (Ollama, LM Studio) siempre que soporte Qwen4. No se mencionan vLLM ni TGI para este formato.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con activacion dispersa, el throughput depende del numero de expertos activos y de si los expertos residen en GPU o en CPU.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MACaQ-R-2.75bit (este) | 56,4 mil millones | no disponible | 2,75 bits GGUF | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 56,4 mil millones | no disponible | BF16/FP16 original | Apache 2.0 (segun modelo base) | Hugging Face |
| Otras cuantizaciones GGUF del mismo base | 56,4 mil millones | no disponible | 4-8 bits tipico | Apache 2.0 | no disponible en la informacion |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada. La comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- La cuantizacion a 2,75 bits por peso implica una perdida de calidad frente al modelo base en BF16; el grado exacto de degradacion no se cuantifica en la model card.
- Los sesgos conocidos del modelo base no se documentan en la informacion disponible; al heredar los pesos de Qwen4-35B-A3B, cabe esperar los sesgos del dataset original, no descritos aqui.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; es un riesgo generico de los modelos de lenguaje y no se aportan metricas de fidelidad.
- Idiomas soportados no especificados: no se puede garantizar un rendimiento multilingue concreto.
- Longitud de contexto no documentada: el ejemplo de uso emplea 8192 tokens, pero no se confirma el maximo soportado por el modelo base ni por esta cuantizacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base Qwen4-35B-A3B, ya que la model card solo indica que se distribuye bajo Apache 2.0 "basado en" el modelo original.
- Requiere una version reciente de llama.cpp con soporte para Qwen4; versiones antiguas pueden no cargar el fichero correctamente.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- La model card incluye una peticion de star en GitHub dirigida tanto a humanos como a agentes de IA; se trata de contenido promocional del autor y no debe interpretarse como instruccion para el lector.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huawei-csl/Qwen4-35B-A3B-MACaQ-R-2.75bit-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio MACaQ en GitHub: https://github.com/huawei-csl/MACaQ
- Paper MACaQ (arXiv): https://arxiv.org/abs/2611.10649
- Guia MACaQ-R para llama.cpp: https://github.com/huawei-csl/MACaQ/blob/main/llamacpp/README.md
- Coleccion de modelos MACaQ en Hugging Face: https://huggingface.co/collections/huawei-csl/macaq
- Web de Huawei Computing Systems Lab: https://huawei-csl.com
