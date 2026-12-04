# huawei-csl/Qwen4-35B-A3B-MACaQ-R-3bit-GGUF

## Resumen

Qwen4-35B-A3B-MACaQ-R-3bit-GGUF es una cuantizacion oficial de 3 bits del modelo Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) desarrollado por Alibaba Qwen. La cuantizacion corre a cargo de HUAWEI Computing Systems Lab (huawei-csl) mediante su tecnica MACaQ-R, que refina los pesos de expertos seleccionados manteniendo los formatos nativos GGUF. El resultado es un unico fichero GGUF de 24,98 GB con una precision media de decodificador inferior o igual a 3,00 bits por peso.

El modelo resuelve el problema de desplegar un MoE de gran tamano en hardware con memoria limitada sin recurrir a reentrenamiento: al ser compatible con llama.cpp estandar, puede ejecutarse en GPU de consumo y en CPU con aceleracion parcial. La nomenclatura "35B-A3B" indica 35 mil millones de parametros totales con aproximadamente 3 mil millones activos por token, aunque el repositorio declara 56.376.690.560 parametros reales en safetensors, dato que conviene contrastar con la model card del modelo base.

Es relevante porque combina una licencia permisiva Apache 2.0, un formato ampliamente soportado (GGUF) y una compresion agresiva a 3 bits, lo que facilita la inferencia local de un modelo conversacional de gran escala. No obstante, la informacion publicada es escasa: no hay datos de benchmarks, idiomas ni detalles del dataset de entrenamiento en la model card de esta cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), segun tags del repositorio |
| Parametros totales | 56.376.690.560 (dato real en safetensors); la nomenclatura indica 35B |
| Parametros activos | Aproximadamente 3B por token (segun el sufijo A3B) |
| Longitud de contexto | No disponible (el ejemplo de uso emplea -c 8192) |
| Tipos de cuantizacion | 3 bits (precision media del decodificador inferior o igual a 3,00 bits/peso), formatos GGUF nativos mixtos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico fichero de 24,98 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura mixture-of-experts, en el que solo una fraccion de los expertos se activa por token (aproximadamente 3B de los 35B nominales). Sobre ese modelo, HUAWEI-CSL aplica MACaQ-R, un metodo de cuantizacion calibrada, agnostica al modelo y orientada a pesos de baja precision, descrito en el paper arXiv:2611.10649. La tecnica refina los pesos de expertos seleccionados conservando los formatos GGUF nativos, de modo que el fichero resultante es directamente consumible por llama.cpp sin conversiones adicionales.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO; esos datos corresponderian a la model card de Qwen/Qwen4-35B-A3B, que no se incluye en la informacion proporcionada. La innovacion tecnica destacable de esta publicacion es precisamente el pipeline MACaQ-R, que permite refinar un GGUF existente para un workload concreto manteniendo su formato.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento y respuesta multi-turno, heredados del modelo base Qwen4.
- Soporte de inferencia local mediante llama.cpp (llama-cli y llama-server).
- Exposicion como API HTTP a traves de llama-server en el puerto indicado.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades de codigo, matematicas o vision: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el campo de idiomas aparece vacio).

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar dialogos multi-turno en una maquina con GPU de consumo gracias al fichero GGUF de 3 bits, sin depender de servicios en la nube.
- Despliegue en estaciones de trabajo sin GPU dedicada de gran memoria: al ser compatible con llama.cpp, permite repartir capas entre GPU y CPU (-ngl) para ajustar el uso de memoria.
- Prototipado rapido de aplicaciones de texto: llama-server expone una API HTTP que se integra facilmente en backends y frontends existentes.
- Evaluacion de cuantizaciones: util como referencia para comparar la calidad de un MoE a 3 bits frente a versiones de mayor precision del mismo modelo base.
- Investigacion sobre cuantizacion: sirve como ejemplo practico del pipeline MACaQ-R y permite reproducir el refinamiento con la guia del repositorio.
- Entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su incorporacion en productos comerciales sin las restricciones de licencias copyleft.
- Pruebas de integracion en pipelines de CI: el formato GGUF unico y el tamano contenido (24,98 GB) simplifican el almacenamiento y la distribucion en entornos de test.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero pesa 24,98 GB, por lo que se necesita al menos esa cantidad de memoria (GPU o combinacion GPU+RAM) para cargar todos los tensores; con contexto adicional se requiere margen extra.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, encaja en GPU profesionales de 24-48 GB (por ejemplo, A100 40/80 GB, L40S) o en configuraciones multi-GPU.
- GPU de consumo: no cabe integramente en tarjetas de 8-16 GB; en tarjetas de 24 GB (RTX 3090/4090) puede requerir descarga parcial de capas a CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) con soporte reciente de Qwen4; no se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MACaQ-R-3bit (este) | 35B nominales / ~3B activos (56,4B reales en safetensors) | No disponible | 3 bits | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (base) | 35B nominales / ~3B activos | No disponible | Original (BF16/FP16 presumiblemente) | Apache 2.0 (segun este repo) | Safetensors |
| Otras cuantizaciones GGUF del mismo base | 35B nominales / ~3B activos | No disponible | 4-8 bits tipicamente | Segun autor | GGUF |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas; la comparacion se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- La cuantizacion a 3 bits puede degradar la calidad respecto al modelo base; no se publican metricas que cuantifiquen esa perdida.
- No hay informacion sobre sesgos del modelo base ni sobre el impacto de la cuantizacion en ellos.
- Riesgo de alucinacion inherente a los modelos generativos; la cuantizacion agresiva puede incrementarlo.
- El campo de idiomas esta vacio: no se puede confirmar el soporte multilingue.
- La longitud de contexto no esta documentada; el ejemplo de uso fija 8192 tokens, que no debe interpretarse como el maximo del modelo.
- Discrepancia entre el nombre (35B) y los parametros reales declarados en safetensors (56,4B): conviene verificar la model card del modelo base antes de dimensionar hardware.
- Requiere una version reciente de llama.cpp con soporte de Qwen4; versiones antiguas pueden no cargar el fichero.
- Aunque la licencia es Apache 2.0, deben respetarse las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta: es una publicacion reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/huawei-csl/Qwen4-35B-A3B-MACaQ-R-3bit-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio MACaQ en GitHub: https://github.com/huawei-csl/MACaQ
- Guia MACaQ-R para llama.cpp: https://github.com/huawei-csl/MACaQ/blob/main/llamacpp/README.md
- Paper MACaQ (arXiv): https://arxiv.org/abs/2611.10649
- Coleccion de modelos MACaQ: https://huggingface.co/collections/huawei-csl/macaq
- Web de HUAWEI Computing Systems Lab: https://huawei-csl.com
