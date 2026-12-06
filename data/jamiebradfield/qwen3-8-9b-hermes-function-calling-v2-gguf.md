# JamieBradfield/qwen3.8-9b-hermes-function-calling-v2-GGUF

## Resumen

Qwen3.8-9B Hermes FC v2 es un modelo de generación de texto de 9.195.119.616 parámetros (aproximadamente 9,2 mil millones) afinado específicamente para function calling y publicado por JamieBradfield bajo licencia Apache 2.0. Se construye sobre la familia Qwen3.5 (según las etiquetas del repositorio) y se distribuye en este repositorio como una cuantización GGUF Q4_0_ROCMFP4_FAST de 4,92 GB, generada a partir del merge en BF16 del modelo base. El interés práctico del modelo reside en su especialización: no es un modelo generalista, sino un ajuste orientado a trazas reales de llamadas a funciones, lo que lo hace relevante para pipelines de agentes y orquestación de herramientas.

La particularidad técnica de esta publicación es el formato de cuantización ROCmFPX, que emplea kernels ROCMFP4 de un fork de llama.cpp denominado `llama-rocmfpx`, orientado a GPUs AMD con arquitectura RDNA3 (el autor cita la RX 7700 XT). Esto implica que los pesos no son portables directamente a builds estándar de CUDA ni a ejecución exclusiva en CPU sin los kernels del fork. El merge en BF16 conserva la cabeza de predicción multi-token (MTP) y elimina únicamente la torre de visión, lo que sugiere que el modelo base incorporaba capacidades multimodales que esta variante no expone.

El modelo acumula 185 descargas y 1 like desde su creación el 28 de agosto de 2026, con última actualización el 30 de octubre de 2026. La información pública disponible es escasa: la model card es muy breve y remite al repositorio del modelo base para la tarjeta completa y el estado de evaluación, de modo que numerosos datos técnicos quedan como no disponibles en esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, según etiquetas); detalles no disponibles |
| Parámetros totales | 9.195.119.616 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_0_ROCMFP4_FAST (único archivo publicado); el modelo base en BF16 está en otro repositorio |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `qwen3.8-9b-hf-fc-v2-Q4_0_ROCMFP4_FAST.gguf`, 4,92 GB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de su pertenencia a la familia Qwen3.5 y de la presencia de una cabeza de predicción multi-token (MTP) que se preserva en la conversión a GGUF. El modelo base es un merge en BF16 publicado por el mismo autor (`JamieBradfield/qwen3.8-9b-hermes-function-calling-v2`), y este repositorio es una cuantización del mismo. El nombre del modelo base del ajuste (`qwen3.8-9b-hermes-fc-real-traces`) sugiere que el afinado se realizó sobre trazas reales de llamadas a funciones, aunque no se especifica el volumen de datos, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

En el plano de la innovación técnica, lo destacable es el pipeline de cuantización: conversión con `convert_hf_to_gguf.py --outtype bf16` y posterior cuantización con `llama-quantize Q4_0_ROCMFP4_FAST`, empleando kernels ROCMFP4 del fork `llama-rocmfpx`. El merge descarta la torre de visión pero mantiene la cabeza MTP, un detalle relevante porque la MTP puede habilitar decodificación especulativa o generación multi-token en runtimes que la soporten. No se han publicado detalles sobre el número de tokens de entrenamiento ni sobre la mezcla de datos.

## Capacidades

- Generación de texto conversacional en formato multi-turno (etiqueta `conversational` en el repositorio).
- Function calling y tool calling: es la capacidad central del ajuste, entrenado explícitamente sobre trazas de llamadas a funciones.
- Integración con endpoints compatibles (etiqueta `endpoints_compatible`), lo que facilita su despliegue tras APIs con formato compatible con OpenAI.
- Razonamiento multi-paso orientado a agentes, derivado del entrenamiento en trazas de herramientas.
- Predicción multi-token (cabeza MTP preservada en el GGUF), aprovechable en runtimes que implementen decodificación especulativa.
- Capacidades multilingües: no disponibles (no se declaran idiomas en el repositorio).
- Visión: no soportada en esta variante (la torre de visión se elimina en el merge).
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Orquestación de agentes con herramientas: el ajuste sobre trazas reales de function calling permite construir agentes que seleccionan funciones, rellenan argumentos y encadenan llamadas en varios pasos con una tasa de formato inválido presumiblemente baja, aunque no se publican métricas que lo confirmen.
- Backend de asistentes con API compatible: al estar marcado como `endpoints_compatible`, puede servirse detrás de una capa compatible con OpenAI y actuar como motor de un asistente que necesite invocar servicios internos (CRM, ticketing, bases de datos) mediante esquemas JSON.
- Automatización de flujos RPA con LLM: el modelo traduce instrucciones en lenguaje natural a llamadas estructuradas a funciones de automatización, lo que encaja en pipelines donde cada acción debe ser una invocación validable.
- Enrutamiento de consultas y clasificación con salida estructurada: el entrenamiento en function calling lo hace adecuado para tareas donde la salida debe ser un objeto con campos fijos, como extracción de entidades o clasificación con esquemas predefinidos.
- Prototipado en hardware AMD consumer: al estar cuantizado en Q4_0_ROCMFP4_FAST (4,92 GB), cabe en GPUs RDNA3 de gama media como la RX 7700 XT citada por el autor, lo que permite montar un entorno de desarrollo de agentes en estación de trabajo sin GPU de datacenter.
- Evaluación de pipelines de herramientas en CI: un modelo de 9B en 4 bits es lo bastante pequeño para ejecutarse en tests automatizados que validen la generación de llamadas correctas contra esquemas versionados antes de desplegar un agente en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite explícitamente al repositorio del modelo base para el estado de evaluación, y no se incluyen cifras de MMLU, HumanEval, GSM8K ni de precisión en function calling (por ejemplo, BFCL) en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 5-6 GB con la cuantización Q4_0_ROCMFP4_FAST publicada (archivo de 4,92 GB más overhead de contexto y caché KV); el modelo base en BF16 requeriría aproximadamente 18-19 GB.
- GPU recomendadas: el autor apunta a AMD RDNA3 (RX 7700 XT) por el uso de kernels ROCMFP4; en el ecosistema CUDA no hay soporte directo sin el fork `llama-rocmfpx`.
- Cabe en GPU consumer: sí, en GPUs AMD RDNA3 con al menos 8 GB de VRAM; en NVIDIA consumer (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090) requeriría reconvertir o recompilar con kernels compatibles, ya que la cuantización publicada no es portable a CUDA.
- Opciones de despliegue: llama.cpp a través del fork `llama-rocmfpx` (requisito para esta cuantización); para otros backends (vLLM, TGI, Ollama) sería necesario partir del modelo base en BF16 o generar una cuantización GGUF estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparación se limita a características estructurales. Los datos de los modelos alternativos se indican solo cuando son conocidos; en caso contrario se marcan como no disponibles.

| Modelo | Parámetros | Contexto | Cuantización publicada | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen3.8-9B Hermes FC v2 (este) | 9,2 B | no disponible | GGUF Q4_0_ROCMFP4_FAST (4,92 GB) | Apache 2.0 | Function calling |
| Modelo base BF16 del mismo autor | 9,2 B | no disponible | BF16 | Apache 2.0 | Function calling |
| Alternativas de ~7-9B para function calling | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada modelos comparables concretos con métricas verificables; cualquier comparación de rendimiento con alternativas de la misma categoría quedaría sin respaldo numérico.

## Limitaciones y advertencias

- Portabilidad restringida: la cuantización ROCMFP4 depende de kernels del fork `llama-rocmfpx`; no funciona en builds estándar de llama.cpp con CUDA ni en ejecución solo con CPU sin dichos kernels.
- Ecosistema limitado: al estar orientada a AMD RDNA3, el grueso del parque de GPUs NVIDIA en producción no puede ejecutar este archivo tal cual.
- Sin datos de evaluación: no hay benchmarks publicados en esta ficha ni en la model card, por lo que no es posible estimar la precisión real en function calling antes de desplegar.
- Riesgo de alucinación: inherente a los modelos de 9B, especialmente en la generación de argumentos de funciones; se recomienda validación de esquema en el lado del servidor.
- Idiomas no declarados: no se especifica cobertura multilingüe, lo que desaconseja su uso en producción con idiomas distintos del inglés sin evaluación previa.
- Sin capacidades de visión en esta variante: la torre de visión se elimina en el merge BF16 del que deriva el GGUF.
- Contexto desconocido: no se publica la longitud de ventana, lo que impide planificar cargas con historiales largos o documentos extensos.
- Trazabilidad escasa: el modelo es un merge y una cuantización de un ajuste del mismo autor, sin paper asociado ni documentación de datos de entrenamiento; la reproducibilidad es baja.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las obligaciones de atribución y las condiciones de la licencia del modelo Qwen3.5 subyacente.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/JamieBradfield/qwen3.8-9b-hermes-function-calling-v2-GGUF
- Modelo base en BF16: https://huggingface.co/JamieBradfield/qwen3.8-9b-hermes-function-calling-v2
- Modelo de ajuste con trazas reales: https://huggingface.co/JamieBradfield/qwen3.8-9b-hermes-fc-real-traces
- Apoyo al autor (Ko-fi): https://ko-fi.com/jamesonbradfield
