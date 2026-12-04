# huawei-csl/Qwen4-35B-A3B-MACaQ-R-Q4-GGUF

## Resumen

Qwen4-35B-A3B-MACaQ-R-Q4-GGUF es una cuantizacion oficial del modelo Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) desarrollado por el equipo Qwen (Alibaba). La cuantizacion la firma el HUAWEI Computing Systems Lab (Huawei-CSL) mediante su tecnica MACaQ-R, un metodo de cuantizacion calibrada, agnostica al modelo y orientada a pesos de baja precision. El resultado se distribuye en formato GGUF Q4_K_M, listo para llama.cpp, con un peso de fichero de 35,18 GB.

El modelo base es un MoE con 56.376.690.560 parametros totales (segun los datos de safetensors del repo base) y, segun la nomenclatura "35B-A3B", aproximadamente 35 mil millones de parametros totales y 3 mil millones activos por token; el nombre comercial y el recuento exacto de parametros activos no se detallan en la informacion proporcionada. La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamano en infraestructura mas modesta gracias a la cuantizacion a 4 bits, manteniendo compatibilidad con el ecosistema llama.cpp.

La licencia es Apache 2.0, lo que facilita su adopcion comercial. La model card no aporta detalles sobre longitud de contexto, idiomas soportados, composicion del dataset de entrenamiento ni resultados de benchmarks; estos datos se marcan como no disponibles en las secciones correspondientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo mixture-of-experts (MoE) |
| Parametros totales | 56.376.690.560 (repo base); nomenclatura comercial 35B |
| Parametros activos | Aproximadamente 3 mil millones por token (segun nomenclatura A3B; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico pack publicado); metodo MACaQ-R sobre GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con capas de mezcla de expertos (MoE), en la que solo una fraccion de los parametros se activa por token (de ahi la denominacion A3B, en torno a 3 mil millones de parametros activos). Esta configuracion reduce el coste computacional por token frente a un modelo denso del mismo tamano total, a costa de un mayor uso de memoria para almacenar todos los expertos.

Sobre el entrenamiento del modelo base no se proporciona informacion en la documentacion disponible: no se detallan el numero de tokens, la composicion del dataset, ni si hubo fases de RLHF o DPO. La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion MACaQ-R, descrito en el paper arXiv:2611.10649, que refina pesos GGUF ya existentes manteniendo sus formatos nativos y aplicando calibracion para preservar la precision en pesos de baja resolucion. El resultado es un fichero Q4_K_M compatible con versiones recientes de llama.cpp con soporte para Qwen4.

## Capacidades

- Generacion de texto conversacional (pipeline declarado: text-generation, etiqueta conversational).
- Razonamiento y generacion de codigo: capacidades esperables del modelo base Qwen4, aunque no se documentan explicitamente en la model card.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Inferencia local mediante llama.cpp con aceleracion por GPU (`-ngl`).

## Casos de uso

- Despliegue local de un MoE de gran tamano en estaciones de trabajo: con 35,18 GB en Q4_K_M, el modelo se puede cargar en una GPU de 48 GB o repartir entre varias GPUs, permitiendo experimentar con un modelo de escala 35B sin infraestructura de datacenter.
- Servicio de API HTTP ligero: mediante `llama-server` se expone un endpoint compatible con clientes HTTP, adecuado para prototipos de chatbots o asistentes internos.
- Prototipado de aplicaciones conversacionales: el modelo esta etiquetado como conversational, por lo que encaja en flujos de dialogo multi-turno para pruebas de producto.
- Evaluacion de tecnicas de cuantizacion: el repo sirve como referencia para comparar la calidad de MACaQ-R frente a cuantizaciones GGUF convencionales en tareas de generacion de texto.
- Investigacion en eficiencia de inferencia: util para medir throughput y latencia de un MoE con activacion dispersa en hardware consumer o de gama profesional.
- Fine-tuning o adaptacion posterior: al estar bajo Apache 2.0 y en formato GGUF, se puede usar como base para experimentos de ajuste o para pipelines de evaluacion comparativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M ocupa 35,18 GB, por lo que se necesita al menos esa cantidad de memoria (VRAM o RAM) para cargar los pesos; con overhead de contexto, se recomienda un margen adicional.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU. Una unica RTX 4090 (24 GB) no puede alojar el modelo completo en VRAM.
- Cabe en consumer GPU: no de forma completa en GPUs de 24 GB; es posible el offload parcial a RAM del sistema mediante llama.cpp, con penalizacion de velocidad.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y herramientas compatibles con GGUF como Ollama o interfaces basadas en llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MACaQ-R-Q4-GGUF | 56,4 B totales (MoE) | no disponible | GGUF Q4_K_M | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 56,4 B totales (MoE) | no disponible | safetensors | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits (Q4_K_M) puede introducir perdida de precision frente a los pesos originales en tareas sensibles, como razonamiento matematico o generacion de codigo complejo.
- No se documentan sesgos conocidos, pero al no publicarse la composicion del dataset de entrenamiento no es posible evaluar sesgos de forma rigurosa.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad.
- No se especifican los idiomas soportados; el rendimiento en castellano no esta verificado.
- La longitud de contexto no esta documentada; el ejemplo de la model card usa `-c 8192`, lo que sugiere un contexto de trabajo de 8192 tokens en esa configuracion, pero no confirma el maximo del modelo.
- Requiere una version reciente de llama.cpp con soporte para Qwen4; versiones antiguas pueden no cargar el modelo.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B.
- El repo tiene 0 descargas en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/huawei-csl/Qwen4-35B-A3B-MACaQ-R-Q4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio MACaQ en GitHub: https://github.com/huawei-csl/MACaQ
- Guia MACaQ-R para llama.cpp: https://github.com/huawei-csl/MACaQ/blob/main/llamacpp/README.md
- Paper MACaQ (arXiv): https://arxiv.org/abs/2611.10649
- Coleccion de modelos MACaQ en Hugging Face: https://huggingface.co/collections/huawei-csl/macaq
- Web de HUAWEI Computing Systems Lab: https://huawei-csl.com
