# Edge0/GPA-v1.5-onnx-runtime

## Resumen
GPA v1.5 es un modelo de audio de proposito general (ARK Audio) que unifica sintesis de voz (text-to-speech) y reconocimiento automatico del habla (ASR) en un unico sistema. Lo desarrolla AutoArk/Edge0 y se apoya en el modelo de lenguaje Qwen/Qwen3-0.6B como backbone. La ficha descrita aqui corresponde al paquete de activos (`GPA-v1.5-onnx-runtime`), un bundle preparado para ejecucion con ONNX Runtime, no al checkpoint principal.

Este repositorio contiene exclusivamente los activos de inferencia (pesos exportados en ONNX, manifiestos, tokenizador de voz y referencias) y debe combinarse con el codigo de runtime open source disponible en el repositorio `GPA_1.5/onnx_runtime` de GitHub. Incluye dos variantes del modelo principal (`fp16` e `int4`) y un decodificador seleccionable en precision `int8`, lo que permite ejecutar TTS y ASR en local con distintos compromisos de fidelidad y memoria.

Es relevante ahora porque ofrece una via de despliegue estandarizada con ONNX Runtime que funciona igual en CLI, servicio FastAPI con interfaz web y rutas compatibles con la API de OpenAI (`/v1/audio/speech`, `/v1/audio/transcriptions`), ademas de registro de voces personalizadas. Su licencia Apache 2.0 y su backbone de 0.6B parametros lo orientan a entornos de inferencia en borde (edge) y despliegues con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible de forma explicita; utiliza Qwen/Qwen3-0.6B como modelo base y exportacion ONNX Runtime de encoder/decoder para audio |
| Parametros totales | No disponible (el backbone Qwen3-0.6B tiene 0,6B parametros; el total del sistema TTS/ASR no se detalla) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Modelo principal en fp16 e int4; decodificador en int8 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`genai_fp16_qwen/model.onnx`, `genai_int4_qwen/model.onnx`); tokenizador de voz en safetensors (`voice/spark_tokenizer_model/model.safetensors`) y archivos `.npy` |

## Arquitectura y entrenamiento
El runtime de GPA v1.5 se presenta como un sistema de audio basado en un modelo de lenguaje de 0.6B parametros (Qwen/Qwen3-0.6B, etiquetado como `base_model:quantized` en los metadatos de Hugging Face). Sobre ese backbone, el paquete ONNX expone dos variantes de precision del modelo principal (`fp16` e `int4`) y un decodificador `int8` seleccionable por el usuario, ademas de un tokenizador de voz dedicado (`spark_tokenizer_model`, en safetensors) empleado para el registro y control de voces. El repositorio apunta a un articulo (arXiv:2601.10770) como referencia tecnica.

No se detallan en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF/DPO. Tampoco se describen innovaciones especificas mas alla de la integracion dual TTS/ASR y la exportacion a ONNX Runtime con cuantizacion mixta. El tokenizador de texto para TTS usa por defecto el modo `han_char`. Para detalles arquitectonicos y de entrenamiento completos, remitirse al paper y al repositorio de GitHub, no a esta ficha.

## Capacidades
- Sintesis de voz (TTS) a partir de texto, con soporte de voces personalizadas registradas a traves del tokenizador de voz incluido.
- Reconocimiento automatico del habla (ASR): transcripcion de audio a texto.
- Gestion de voces: registro por ruta o por subida, almacenando tokens de control TTS por voz (`global_tokens.npy`), utilizables con `--voice-global-token`.
- Despliegue como servicio: FastAPI con UI web y rutas compatibles con OpenAI (`/v1/audio/speech`, `/v1/audio/transcriptions`, `/v1/models`, `/v1/audio/voices`).
- Observabilidad: endpoints `/api/health`, `/api/memory` y `/api/voices` para monitorizacion de memoria en runtime.
- Multilingue limitado: ingles y chino.
- Ejecucion local en CLI mediante `infer_ark_audio_onnx.py` para tareas `tts` y `asr`, con seleccion de precision del modelo principal y del decodificador.

## Casos de uso
- Sintesis de voz en local para asistentes y aplicaciones de escritorio: el CLI permite generar audio desde texto con el modelo principal en `int4` y decodificador `int8`, lo que reduce el consumo de memoria y es adecuado para entornos sin GPU de gran capacidad o sin conexion.
- Transcripcion de audio en pipelines automaticos: el modo ASR del mismo runtime convierte audio en texto y puede invocarse desde scripts o servicios internos, reutilizando el mismo bundle de activos.
- Servicio HTTP con interfaz web de pruebas: `uvicorn service:app` levanta un FastAPI con UI que soporta TTS, ASR, comprobacion de voces por defecto y monitorizacion de memoria, util para validacion interna y prototipado rapido.
- Integracion con aplicaciones compatibles con la API de OpenAI: las rutas `/v1/audio/speech` y `/v1/audio/transcriptions` permiten sustituir un proveedor de audio por este modelo local con cambios minimos en el cliente.
- Clonacion o registro de voces personalizadas: el flujo de registro genera tokens de control (`global_tokens.npy`) que luego se aplican en TTS, adecuado para productos que necesitan voces de marca o personalizadas dentro de un catalogo controlado.
- Despliegue en borde y entornos con memoria limitada: la disponibilidad de variantes `fp16`/`int4` junto con el decodificador `int8` permite ajustar precision frente a calidad segun el hardware disponible, desde portatiles hasta servidores modestos.
- Evaluacion comparativa de runtime: el manifiesto `model/runtime_manifest.json` y los endpoints de salud y memoria facilitan pruebas de rendimiento y consumo dentro de un proceso de seleccion de runtime (ONNX frente a otras alternativas del ecosistema).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible como cifra oficial. El repo ocupa 7,2 GB en total; el backbone declarado es de 0,6B parametros y el runtime permite elegir `fp16` o `int4` en el modelo principal y `int8` en el decodificador, lo que reduce la huella respecto a un despliegue en fp16 puro.
- GPU recomendadas: no disponibles de forma explicita. El uso de ONNX Runtime con precisiones reducidas permite plantear ejecucion en GPU de consumo, pero no hay lista de modelos validados.
- Compatibilidad con GPU de consumo: no confirmada en la informacion proporcionada; la oferta de `int4` e `int8` sugiere esa intencion, pero no hay datos de pruebas.
- Opciones de despliegue: ONNX Runtime (CLI via `infer_ark_audio_onnx.py`), servicio FastAPI/uvicorn con UI web integrada y rutas compatibles con OpenAI. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye modelos comparables ni metricas para establecer una comparativa rigurosa.

## Limitaciones y advertencias
- Repositorio de activos, no modelo autonomo: solo contiene los pesos ONNX y utilidades; requiere el codigo de runtime del repositorio `AutoArk/GPA` para funcionar. No incluye codigo de servicio, scripts de exportacion ni salidas de pruebas.
- Idiomas limitados: ingles y chino; no hay soporte declarado para castellano ni otras lenguas.
- Bagaje del backbone: al partir de Qwen/Qwen3-0.6B se heredan las limitaciones de un modelo joven y pequeno, incluyendo posible sesgo y hallazgos de razonamiento limitado en tareas complejas.
- Riesgo de alucinacion y errores de transcripcion: inherente a modelos de 0,6B parametros y a sistemas TTS/ASR; no se publican tasas de error ni evaluaciones.
- Sin datos de licencia sobre el tokenizador de voz: la licencia declarada del paquete es Apache 2.0, pero el origen del tokenizador (`spark_tokenizer_model`) no se detalla en la informacion; conviene revisar el repo de origen antes de uso comercial en produccion.
- Contexto y parametros totales del sistema completo no publicados: dificulta dimensionar despliegues y planificar limites de longitud de audio o texto.
- Dependencia de rutas: el runtime espera una estructura de directorios concreta (`GPA-v1.5-HF/GPA-v1.5-onnx-runtime`) o la variable `ARK_AUDIO_RUNTIME_ASSET_ROOT`; los errores de configuracion pueden dificultar la puesta en marcha.
- Sin benchmarks publicados: no es posible avalar calidad subjetiva, inteligibilidad ni fidelidad frente a alternativas sin pruebas propias.

## Enlaces
- Hugging Face: https://huggingface.co/Edge0/GPA-v1.5-onnx-runtime
- Checkpoint principal GPA v1.5: https://huggingface.co/AutoArk-AI/GPA-v1.5
- Repositorio GitHub: https://github.com/AutoArk/GPA
- Codigo de runtime ONNX: https://github.com/AutoArk/GPA/tree/main/GPA_1.5/onnx_runtime
- Guia de runtime: https://github.com/AutoArk/GPA/blob/main/GPA_1.5/onnx_runtime/README.md
- Homepage del proyecto: https://autoark.github.io/GPA/
- Web de Edge0: https://edge0.ai/
- Paper (referencia arXiv en las etiquetas): https://arxiv.org/abs/2601.10770
