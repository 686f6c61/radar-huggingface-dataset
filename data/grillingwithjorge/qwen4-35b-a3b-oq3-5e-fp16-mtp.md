# GrillingWithJorge/Qwen4-35B-A3B-oQ3.5e-fp16-mtp

## Resumen

Qwen4-35B-A3B-oQ3.5e-fp16-mtp es una cuantizacion de 3,5 bits (nivel "oQ", variante enhanced) del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario GrillingWithJorge. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35 000 millones de parametros nominales y unos 3 000 millones activos por token, capaz de procesar imagen y texto y de generar texto. Esta version esta empaquetada para Apple Silicon mediante la libreria MLX y utiliza pesos en float16, pensados para chips M1 y M2 que no tienen soporte nativo de bfloat16.

El repositorio se presenta como una build para inferencia local en Macs, con las capas de prediccion multi-token (MTP) preservadas y la entrada de vision incluida. Segun los metadatos de safetensors, el checkpoint contiene 56 823 261 843 parametros reales almacenados, lo que refleja la estructura MoE del modelo base y no un aumento del modelo nominal. El tamano del repositorio es de 32,6 GB.

La relevancia de esta ficha es practica: permite ejecutar un modelo MoE multimodal de gran tamano en hardware de consumo de Apple con una huella de memoria moderada, manteniendo la licencia Apache 2.0 del modelo original. La informacion publicada por el autor es escasa y se limita a los detalles de cuantizacion y requisitos de carga; no hay datos de entrenamiento, benchmarks ni evaluaciones propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con capas MTP y vision |
| Parametros totales | 56 823 261 843 almacenados en safetensors (modelo nominal: 35B, 3B activos) |
| Parametros activos | Aproximadamente 3 000 millones (segun denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ nivel 3,5 enhanced (oQ4e), pesos en float16; 3-bit segun tags |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), requiere codigo remoto |
| Libreria | mlx |
| Herramienta de cuantizacion | oMLX 0.8.5 |
| Entrada | imagen y texto (image-text-to-text) |
| Hardware objetivo | Apple Silicon M1 y M2 (float16); M3 o superior puede preferir bfloat16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con atencion estandar, disenado para procesar entradas multimodales de imagen y texto. La variante aqui publicada conserva la arquitectura del modelo original e incorpora capas de prediccion multi-token (MTP), que permiten predecir varios tokens por paso y se emplean habitualmente para decodificacion especulativa o aceleracion de la generacion. El checkpoint incluye tambien el codificador de vision, por lo que mantiene la capacidad image-text-to-text.

El proceso de cuantizacion se realizo con la funcion `quantize_oq_streaming` de oMLX 0.8.5, con `oq_level=3.5`, `enhanced=True`, `dtype="float16"`, `preserve_mtp=True` y reutilizacion de cache de imatrix. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF o DPO. Tampoco se documentan innovaciones adicionales mas alla de las propias del modelo base y de las capas MTP.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con soporte de entrada visual.
- Prediccion multi-token (MTP) para acelerar la decodificacion.
- Capacidad de ejecucion local en Apple Silicon mediante MLX.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac: ejecutar un MoE multimodal de 35B en un Mac con chip M1 o M2, usando la build float16 para evitar la penalizacion de bfloat16 en esos chips.
- Prototipado de asistentes multimodales: procesar capturas de pantalla o imagenes junto con texto para generar descripciones o respuestas, aprovechando el pipeline image-text-to-text.
- Desarrollo y pruebas sin GPU dedicada: validar flujos de vision-lenguaje en un portatil Apple antes de desplegar en infraestructura mayor.
- Generacion de texto asistida por imagen: redactar informes o resumenes a partir de documentos escaneados o figuras, con la ventaja de mantener los datos en local.
- Aceleracion de la generacion mediante MTP: usar las capas de prediccion multi-token para reducir la latencia en tareas de decodificacion larga sobre MLX.
- Evaluacion comparativa de cuantizaciones: servir como referencia para medir la perdida de calidad de una cuantizacion de 3,5 bits frente al modelo base en tareas concretas.
- Experimentacion academica con modelos MoE: estudiar el comportamiento de un MoE multimodal cuantizado en hardware de consumo, con licencia Apache 2.0 que facilita la publicacion de resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones de calidad tras la cuantizacion, y tampoco se proporcionan datos de latencia o throughput.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 32,6 GB, por lo que se necesita al menos esa cantidad de memoria unificada mas el overhead de ejecucion; se recomienda un Mac con 48 GB o 64 GB de memoria unificada.
- GPU recomendadas: Apple Silicon M1 y M2 (objetivo declarado, por el uso de float16); en M3 o superior el autor sugiere una build bfloat16.
- Cabe en GPU de consumo: si, en Macs con memoria unificada suficiente; no esta pensado para GPUs NVIDIA ni para CUDA.
- Opciones de despliegue: libreria MLX y oMLX; requiere `trust_remote_code=True` o la opcion equivalente de ejecucion de scripts en la aplicacion o servidor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / hardware | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ3.5e-fp16-mtp (este) | 35B nominales, ~3B activos, 56,8B almacenados | no disponible | Apache 2.0 | MLX safetensors, Apple Silicon | Cuantizacion 3,5 bits con MTP y vision |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales, ~3B activos | no disponible | Apache 2.0 | safetensors originales | Referencia de calidad sin cuantizar |
| Otras cuantizaciones del mismo base | 35B nominales | no disponible | Apache 2.0 | GGUF, MLX u otros | No disponibles en la informacion proporcionada |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3,5 bits puede degradar la calidad respecto al modelo base; no se han publicado evaluaciones que cuantifiquen esa perdida.
- Requiere ejecucion de codigo remoto (`trust_remote_code=True`), lo que implica riesgos de seguridad si no se audita el codigo.
- El uso de float16 esta pensado para M1 y M2; en M3 o superior puede ser mas lento que una build bfloat16.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma del modelo base en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Qwen4-35B-A3B.
- El repositorio tiene muy pocas descargas y likes, por lo que no cuenta con validacion comunitaria amplia.
- La model card menciona "oQ4e" en el titulo interno mientras que el identificador del repositorio indica "oQ3.5e"; conviene verificar la configuracion exacta antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GrillingWithJorge/Qwen4-35B-A3B-oQ3.5e-fp16-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de cuantizacion oMLX: no disponible en la informacion proporcionada
- Paper, blog o demo: no disponible en la informacion proporcionada
