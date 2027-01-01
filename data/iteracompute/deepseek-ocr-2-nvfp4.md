# IteraCompute/DeepSeek-OCR-2-NVFP4

## Resumen

DeepSeek-OCR-2-NVFP4 es una cuantizacion en NVFP4 del modelo DeepSeek-OCR-2, publicada por IteraCompute sobre el modelo base de DeepSeek (`deepseek-ai/DeepSeek-OCR-2`). Se trata de un modelo vision-lenguaje especializado en OCR y comprension de documentos, con arquitectura MoE dispersa en el decodificador y un codificador visual compuesto por un backbone SAM mas un encoder Qwen2 con proyector. El pipeline declarado es image-text-to-text y la tarea principal es la extraccion de texto y la comprension de documentos a partir de imagenes.

La aportacion de esta variante es la compresion de pesos: el artefacto pasa de 6,31 GiB en BF16 a 2,93 GiB en NVFP4 (una reduccion del 53,6%), lo que habilita despliegue en una unica GPU de 4-6 GB. La cuantizacion es weight-only (W4A16) con `compressed-tensors`, formato de dos niveles E2M1 con grupo de 16, escala de bloque FP8 E4M3 y escala global FP32. IteraCompute declara proteger en BF16/FP32 los modulos sensibles (SAM, encoder Qwen2, proyector, routers MoE, embeddings, lm_head y normalizaciones), que suman 1,61 GiB, y cuantizar solo 2.163 matrices lineales.

El modelo es relevante porque demuestra que un VLM de OCR con MoE puede ejecutarse en hardware de consumo con una perdida de reconstruccion de pesos acotada, manteniendo la licencia Apache-2.0 heredada del modelo original. No obstante, el autor no publica resultados de evaluacion a nivel de tarea, por lo que la idoneidad para produccion debe validarse en el workload concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje con backbone SAM, encoder visual Qwen2, proyector y decodificador MoE disperso (`DeepseekOCR2ForCausalLM`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (se indica que el decodificador es MoE disperso, sin cifra) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue de vLLM usa `--max-model-len 16384` |
| Tipos de cuantizacion | NVFP4 weight-only (W4A16) con `compressed-tensors`: E2M1, grupo 16, escala de bloque FP8 E4M3 y escala global FP32; modulos sensibles mantenidos en BF16/FP32; existe tambien una edicion MXFP4 publicada por el mismo autor |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (un unico shard, 3,1 GB de repositorio), con `custom_code` para la definicion del modelo |

## Arquitectura y entrenamiento

La model card describe la segunda generacion de `DeepseekOCR2ForCausalLM`, que combina un backbone visual SAM (`model.sam_model.*`) y un encoder visual Qwen2 (`model.qwen2_model.*`) con un proyector y un decodificador MoE disperso. En esta variante cuantizada, la politica de proteccion de precision mantiene en BF16/FP32 el backbone SAM, el encoder Qwen2, el proyector, `view_seperator`, los routers MoE, los embeddings, la `lm_head` y las normalizaciones (1,61 GiB en total); solo las 2.163 matrices lineales restantes se cuantizan a NVFP4 (1,32 GiB empaquetados).

No se dispone de informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni sobre innovaciones de inferencia como decodificacion especulativa. El artefacto de cuantizacion se genero contra la revision fijada `aaa02f3811945a91062062994c5c4a3f4c0af2b0` del modelo upstream y se verifico con comprobaciones de divisibilidad de grupos, formas de las escalas, ausencia de NaN/Inf y sumas SHA256. El SQNR medio de reconstruccion de pesos medido sobre 7.033 tensores de salida es de 20,441 dB (minimo 20,41 dB, equivalente a un RMSE del 9,51%).

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos.
- Comprension de documentos (`document-understanding`) y extraccion de contenido estructurado desde imagenes.
- Generacion de texto condicionada por imagen, con pipeline `image-text-to-text`.
- Uso de decodificador MoE disperso, que reduce el coste de computo por token al activar solo una parte de los expertos.
- Idiomas: ingles y chino (`en`, `zh`) segun los metadatos del repositorio.
- Soporte de carga mediante `transformers` con `trust_remote_code=True` por el codigo personalizado del modelo base.
- Compatibilidad de ejecucion con vLLM (perfil W4A16 en Marlin/Blackwell) y con la libreria `compressed-tensors`.
- Tool calling, modo razonamiento, agentes, capacidades de audio y otras funciones avanzadas: no disponibles en la informacion proporcionada.

## Casos de uso

- Digitalizacion masiva de archivos: procesamiento de lotes de escaneos para obtener texto y estructura de tablas o formularios; la compresion a 2,93 GiB permite ejecutar el modelo en una unica GPU de gama media o baja, lo que reduce el coste por documento.
- Extraccion de datos en flujos de negocio (facturas, albaranes, recibos): el modelo convierte la imagen del documento en texto estructurado que despues se valida con reglas o con un LLM posterior; la cuantizacion NVFP4 habilita despliegue on-premise en servidores sin aceleradores de gran memoria.
- Procesamiento de documentos en el borde o en equipos con GPU de 4-6 GB: la reduccion del 53,6% del artefacto permite llevar OCR de calidad a estaciones de trabajo o entornos con restricciones de memoria, algo inviable con los 6,31 GiB en BF16.
- Indexacion y busqueda documental: conversion de PDFs e imagenes a texto para construir un indice vectorial; el tamaño reducido facilita mantener el modelo residente en memoria junto con el resto del pipeline de ingesta.
- Atencion a usuarios con documentos en chino e ingles: el soporte bilingue `en`/`zh` cubre escenarios de oficina con documentacion mixta en ambos idiomas.
- Evaluacion de arquitecturas MoE cuantizadas en investigacion: el artefacto sirve como referencia reproducible para estudiar el impacto de NVFP4 W4A16 en VLMs de OCR, con SQNR de reconstruccion publicado y verificado.
- Servicio de OCR mediante vLLM: el ejemplo oficial usa `vllm serve` con `--dtype bfloat16` y `--max-model-len 16384`, lo que permite exponer una API compatible con OpenAI sobre una unica GPU.

## Benchmarks y rendimiento

El `model-index` del repositorio declara una entrada vacia (`results: []`). No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de calidad es el SQNR de reconstruccion de pesos: 20,441 dB de media (minimo 20,41 dB, RMSE equivalente del 9,51%) sobre 7.033 tensores de salida.

## Requisitos de hardware

- VRAM en inferencia: el artefacto de pesos ocupa 2,93 GiB; el ejemplo de vLLM fija `--max-model-len 16384` y `--gpu-memory-utilization 0.90`, por lo que el consumo real incluye cache KV y activaciones y no esta cuantificado en la model card.
- Objetivo declarado por el autor: una unica GPU o servidor de 4-6 GB, como minimo.
- Plataformas con soporte de W4A16 en Marlin o Blackwell para el formato NVFP4.
- Opciones de despliegue: vLLM 0.8.5 o superior, `transformers` 4.53.0 o superior y `compressed-tensors`; carga directa con `transformers` y `trust_remote_code=True`.
- llama.cpp, Ollama y TGI: no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-OCR-2-NVFP4 | no disponible | no disponible (ejemplo vLLM: 16384) | NVFP4 W4A16 (`compressed-tensors`), artefacto de 2,93 GiB | Apache-2.0 | Hugging Face, repo de IteraCompute |
| deepseek-ai/DeepSeek-OCR-2 (BF16) | no disponible | no disponible | BF16, artefacto de 6,31 GiB | Apache-2.0 | Hugging Face, repo upstream |
| IteraCompute/DeepSeek-OCR-2-MXFP4 | no disponible | no disponible | MXFP4 | Apache-2.0 (heredada) | Hugging Face, repo de IteraCompute |
| Otros modelos de OCR basados en VLM | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa con datos concretos es entre el BF16 original (6,31 GiB) y esta variante NVFP4 (2,93 GiB, -53,6%), junto con la edicion MXFP4 del mismo autor. No se dispone de otros modelos de la misma categoria con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- No hay evaluacion a nivel de tarea: la model card indica explicitamente que no se afirma ningun resultado de precision sobre el modelo upstream. Cualquier uso en produccion requiere evaluacion propia en el hardware y workload objetivo.
- Riesgo de alucinacion y errores de transcripcion propio de modelos de OCR generativos; el SQNR de pesos de 20,441 dB (RMSE del 9,51%) mide reconstruccion de pesos, no calidad de reconocimiento.
- Idiomas limitados a ingles y chino; el castellano no figura entre los idiomas soportados.
- La carga requiere `trust_remote_code=True` por el codigo personalizado del modelo base, lo que implica ejecutar codigo de terceros en el entorno de inferencia.
- Requiere `compressed-tensors` y, para el formato NVFP4 con Marlin/Blackwell, kernels compatibles; en hardware sin soporte puede no ejecutarse o degradar a rutas no optimizadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad sobre este artefacto concreto.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo upstream y no incluye compromisos de soporte o responsabilidad del autor de la cuantizacion.
- La model card promociona servicios de pago del publicador (API y aplicacion de escritorio) con una comision de pago del 8%; esto no afecta a los pesos, pero conviene tenerlo presente al seguir los enlaces.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/IteraCompute/DeepSeek-OCR-2-NVFP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-OCR-2
- Edicion MXFP4: https://huggingface.co/IteraCompute/DeepSeek-OCR-2-MXFP4
- Perfil del autor en Hugging Face: https://huggingface.co/IteraCompute
- Coleccion de modelos FP4 y FP8 del autor: https://huggingface.co/IteraCompute/collections
- Proyecto compressed-tensors (formato de cuantizacion): https://github.com/vllm-project/compressed-tensors
- Pagina de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- Ficha en Microsoft Store de IteraBot: https://apps.microsoft.com/detail/9MT45W3LQC6N
- Imagen de portada del repositorio: https://huggingface.co/IteraCompute/DeepSeek-OCR-2-NVFP4/resolve/main/assets/iteracompute-cover.png
