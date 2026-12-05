# amd/Step-3.5-Flash_gpuep_1.0_gpu_128

## Resumen

Step-3.5-Flash_gpuep_1.0_gpu_128 es una version cuantizada y convertida a ONNX del modelo Step-3.5-Flash desarrollado por StepFun, publicada por AMD para su despliegue optimizado sobre hardware AMD mediante la libreria onnxruntime-genai. El modelo base es un transformer de arquitectura Mixture-of-Experts (MoE), segun indican las etiquetas del repositorio, disenado para generacion de texto y conversacion. AMD ha aplicado una estrategia de cuantizacion agresiva orientada a reducir el peso en memoria y acelerar la inferencia en GPUs AMD, manteniendo las activaciones y el router en FP16.

La relevancia de esta publicacion es doble: por un lado, ofrece una ruta de despliegue lista para produccion del modelo Step-3.5-Flash sobre el stack ONNX Runtime GenAI con particionado de expertos (etiqueta hip-ep), lo que facilita la ejecucion distribuida de modelos MoE en GPUs AMD; por otro lado, demuestra la viabilidad de cuantizar los expertos MoE a INT2 con ponderacion por imatrix, una tecnica que reduce drasticamente el footprint del modelo a costa de una perdida de precision controlada.

El repositorio ocupa 122,3 GB y esta distribuido bajo licencia Apache 2.0, la misma que el modelo fuente. El idioma declarado es unicamente ingles. No se dispone de informacion publica sobre el numero exacto de parametros totales o activos del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Activaciones FP16; expertos MoE INT2 asimetrico (grupo 64, RTN ponderado por imatrix); lineales densos INT4 asimetrico (grupo 128, RTN ponderado por imatrix); lm_head INT4 simetrico (grupo 32, RTN); router FP16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (onnxruntime-genai) |

## Arquitectura y entrenamiento

El modelo base Step-3.5-Flash emplea una arquitectura Mixture-of-Experts, tal como reflejan las etiquetas del repositorio (moe) y la propia estrategia de cuantizacion, que distingue entre expertos MoE y lineales densos. La publicacion de AMD no documenta el numero de capas, la dimension oculta, el numero de expertos ni el numero de tokens de entrenamiento del modelo original; esa informacion debe consultarse en la model card del modelo fuente stepfun-ai/Step-3.5-Flash.

La innovacion tecnica principal de esta version es el pipeline de cuantizacion aplicado con Olive Mobius Builder: los expertos MoE se comprimen a INT2 asimetrico con tamano de grupo 64 y cuantizacion RTN ponderada por imatrix, mientras que las capas densas se mantienen en INT4 asimetrico (grupo 128) y el lm_head en INT4 simetrico (grupo 32). Las activaciones y el router permanecen en FP16 para preservar la calidad del enrutamiento entre expertos. Ademas, la etiqueta hip-ep sugiere soporte de paralelismo de expertos sobre ROCm/HIP, lo que permite repartir los expertos entre varias GPUs AMD. No se dispone de informacion sobre el proceso de alineacion (RLHF/DPO) del modelo base en la documentacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, etiqueta conversational).
- Razonamiento y generacion de codigo, heredados del modelo base Step-3.5-Flash (no detallados en la model card de AMD).
- Ejecucion de modelos MoE con paralelismo de expertos sobre GPUs AMD mediante el backend onnxruntime-genai.
- Inferencia optimizada en hardware AMD gracias a la conversion a ONNX y a la cuantizacion mixta INT2/INT4.
- Soporte de tool calling, agentes o modos de razonamiento extendido: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma del repositorio.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Despliegue de un modelo MoE de gran tamano en clústeres de GPUs AMD: la version ONNX con particionado de expertos (hip-ep) permite servir el modelo repartiendo expertos entre varias GPUs, lo que resulta adecuado para entornos con hardware AMD Instinct y requisitos de alta concurrencia.
- Generacion de texto en produccion con onnxruntime-genai: al estar empaquetado como ONNX, el modelo se integra directamente en aplicaciones que ya usan el runtime de Microsoft, sin necesidad de convertir pesos adicionales.
- Prototipado rapido en entornos con memoria limitada: la cuantizacion INT2 de los expertos reduce el footprint del repositorio a 122,3 GB, lo que facilita su despliegue en configuraciones multi-GPU que de otro modo no podrian alojar el modelo en FP16.
- Asistentes conversacionales en ingles: la etiqueta conversational y el pipeline text-generation lo hacen apto para chatbots de soporte y asistentes internos donde el idioma de trabajo sea el ingles.
- Evaluacion comparativa de tecnicas de cuantizacion: investigadores pueden usar esta publicacion como referencia para medir el impacto de INT2 con imatrix en la calidad de un MoE frente a otras estrategias de compresion.
- Integracion en pipelines de inferencia existentes basados en ONNX Runtime: equipos que ya operan con ONNX Runtime GenAI pueden incorporar el modelo sin cambiar de stack, aprovechando la optimizacion especifica para AMD.
- Benchmarking de hardware AMD frente a NVIDIA: al ser una publicacion oficial de AMD, sirve para comparar throughput y latencia de un mismo modelo cuantizado en distintas plataformas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 122,3 GB, por lo que se requiere un conjunto de GPUs cuya memoria agregada supere ese tamano mas el espacio para activaciones FP16 y cache KV. No se dispone de una cifra oficial de VRAM minima.
- GPU recomendadas: GPUs AMD con soporte ROCm/HIP, dado que la publicacion esta optimizada para hardware AMD y emplea paralelismo de expertos (hip-ep). No se especifican modelos concretos en la model card.
- Cabe en GPU de consumo: no disponible; el tamano del repositorio (122,3 GB) excede la VRAM de las GPUs de consumo habituales, por lo que se anticipa un despliegue multi-GPU o en hardware de centro de datos.
- Opciones de despliegue: onnxruntime-genai es el runtime declarado; no se mencionan vLLM, llama.cpp, Ollama ni TGI como alternativas soportadas para estos pesos ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| amd/Step-3.5-Flash_gpuep_1.0_gpu_128 | no disponible (MoE) | no disponible | INT2/INT4/FP16 mixta, ONNX | Apache 2.0 | Hugging Face (AMD) |
| stepfun-ai/Step-3.5-Flash | no disponible (MoE) | no disponible | pesos originales | Apache 2.0 | Hugging Face (StepFun) |
| Alternativas MoE cuantizadas para AMD | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa posible con la informacion disponible es frente al modelo fuente Step-3.5-Flash, del que esta publicacion es una derivada cuantizada. No se dispone de datos de rendimiento ni de especificaciones detalladas de terceros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion INT2 de los expertos MoE y INT4 de las capas densas introduce perdida de precision respecto al modelo original en FP16/BF16; la calidad en tareas sensibles puede degradarse y no se han publicado evaluaciones que lo cuantifiquen.
- El modelo solo declara soporte de ingles; el uso en castellano u otros idiomas no esta garantizado.
- No se documentan en la model card los sesgos, la tasa de alucinacion ni las limitaciones de contexto del modelo base; deben consultarse en la documentacion de stepfun-ai/Step-3.5-Flash.
- Aunque la licencia es Apache 2.0, AMD anade avisos de copyright sobre las modificaciones (cuantizacion y conversion a ONNX); conviene revisar el fichero LICENSE del repositorio antes de un uso comercial.
- El despliegue esta orientado al stack onnxruntime-genai sobre hardware AMD; el rendimiento en otras plataformas o runtimes no esta garantizado.
- El modelo se distribuye "AS IS", sin garantias, segun los terminos de la licencia Apache 2.0.
- El repositorio tiene un numero muy bajo de descargas (148) y ningun "like", lo que sugiere una validacion comunitaria limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/amd/Step-3.5-Flash_gpuep_1.0_gpu_128
- Modelo base Step-3.5-Flash: https://huggingface.co/stepfun-ai/Step-3.5-Flash
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- ONNX Runtime GenAI: https://github.com/microsoft/onnxruntime-genai
- Olive (herramienta de optimizacion de modelos): https://github.com/microsoft/Olive
