# liodon-ai/Marlin-4B-FP8

## Resumen
Marlin-4B-FP8 es una version cuantizada en FP8 dinamico del modelo de lenguaje SimeronAI/Marlin-4B, publicada por Liodon AI. Se trata de un modelo de generacion de texto de 4.205.751.296 parametros (aproximadamente 4,2 mil millones) orientado a conversacion, con arquitectura de tipo transformer y clase `qwen3_5_text`, distribuido en formato safetensors y compatible con el ecosistema `transformers`.

La relevancia de esta publicacion radica en la reduccion de huella de memoria: la cuantizacion a FP8 reduce el peso de los pesos originales de 8,4 GB a 4,8 GB (el repositorio ocupa 4,9 GB), lo que facilita el despliegue en GPUs de gama profesional y consumer reciente con menos VRAM, manteniendo una fidelidad numerica alta al no depender de un conjunto de calibracion.

El modelo se publica bajo licencia "other" y no declara idiomas soportados en los metadatos de Hugging Face. Al ser una cuantizacion del modelo base, sus capacidades y limitaciones heredan directamente las del original SimeronAI/Marlin-4B, ampliadas por las restricciones de hardware propias de la ejecucion en FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, clase `qwen3_5_text` (segun metadatos) |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 dinamico (esquema `FP8_DYNAMIC`), pesos E4M3 por canal, activaciones FP8 por token; `lm_head` sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento
El modelo es una cuantizacion post-entrenamiento del modelo base SimeronAI/Marlin-4B, que presenta una arquitectura de tipo transformer identificada en los metadatos como `qwen3_5_text`. No se dispone de informacion publicada en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni otras innovaciones tecnicas del modelo original; esos datos quedan fuera del alcance de esta ficha.

El proceso de cuantizacion se realizo con la herramienta `llm-compressor` del proyecto vLLM aplicando el esquema `FP8_DYNAMIC`: los pesos se convierten a FP8 (formato E4M3) por canal de forma anticipada y las activaciones se cuantizan dinamicamente a FP8 por token durante la inferencia. Este esquema no requiere un dataset de calibracion, de modo que los pesos cuantizados son una conversion directa de los originales sin sesgo introducido por un conjunto de calibracion. La cabeza de salida (`lm_head`) se mantiene sin cuantizar, practica habitual para preservar calidad con un coste de memoria minimo.

## Capacidades
- Generacion de texto conversacional y completado de texto, segun la etiqueta `conversational` y el pipeline `text-generation`.
- Razonamiento, codigo y matematicas: no hay informacion especifica publicada, por lo que se asume herencia del modelo base sin datos verificables.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los metadatos no declaran idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Ejecucion optimizada en FP8 nativo en hardware NVIDIA con compute capability mayor o igual a 8.9.

## Casos de uso
- Chat conversacional de bajo coste: el modelo puede gestionar conversaciones multi-turno en entornos donde el espacio de memoria es limitado, aprovechando la reduccion de 8,4 GB a 4,8 GB para alojar la inferencia en una sola GPU.
- Asistentes integrados en aplicaciones de escritorio o locales: al caber en GPUs consumer de la serie RTX 40, puede servir como backend local de generacion de texto sin depender de la nube.
- Generacion de texto en pipelines por lotes: con servidores como vLLM, TGI o SGLang, se puede desplegar como servicio HTTP para tareas de resumen, reescritura o clasificacion textual.
- Prototipado e investigacion: la ausencia de calibracion en la cuantizacion permite usar el modelo como referencia rapida y esperar un comportamiento numerico cercano al original con menor huella de memoria.
- Evaluacion comparativa frente al modelo base: util para medir la degradacion de calidad introducida por la cuantizacion FP8 en tareas concretas antes de adoptarla en produccion.
- Despliegue edge-con-GPU: en estaciones de trabajo con L4, L40S o tarjetas Ada/Hopper, encaja en presupuestos de memoria de 6-8 GB y deja margen para el contexto y el servidor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: los pesos en FP8 ocupan aproximadamente 4,8 GB; sumando overhead del runtime, KV cache y contexto, se recomienda al menos 6-8 GB de VRAM para uso interactivo basico.
- GPU recomendadas: NVIDIA con compute capability mayor o igual a 8.9, es decir, Ada (RTX 40-series, L4, L40S), Hopper (H100, H200) y Blackwell (B100, B200, GB10). La ejecucion FP8 nativa se obtiene solo en estos modelos.
- Cabe en GPU consumer: si, en tarjetas RTX 40-series con suficiente VRAM (por ejemplo, RTX 4060 Ti 16 GB, RTX 4070 12 GB o superiores). En GPUs anteriores a Ada, vLLM/TGI de-cuantizan a formato superior y se pierden las ventajas de velocidad y memoria.
- Opciones de despliegue: vLLM (`vllm serve liodon-ai/Marlin-4B-FP8`), Text Generation Inference (contenedor oficial), SGLang (`python -m sglang.launch_server --model-path liodon-ai/Marlin-4B-FP8`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| liodon-ai/Marlin-4B-FP8 | 4.205.751.296 | no disponible | FP8 dinamico | other | Hugging Face |
| SimeronAI/Marlin-4B (base) | no disponible (aprox. 4B) | no disponible | no cuantizado (8,4 GB) | other | Hugging Face |
| Otros modelos de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se disponen de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a la relacion con el modelo base del que deriva la cuantizacion.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser una cuantizacion, hereda los del modelo base SimeronAI/Marlin-4B.
- Riesgo de alucinacion: no se han publicado evaluaciones; los modelos de 4B presentan tipicamente mayor riesgo de alucinacion que modelos mayores.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan declarados; no debe asumirse cobertura multilingue.
- Restricciones de licencia: la licencia es "other"; es necesario revisar los terminos del modelo base SimeronAI/Marlin-4B antes de un uso comercial.
- Caveat de hardware: la ejecucion FP8 nativa requiere GPUs con compute capability mayor o igual a 8.9; en GPUs anteriores se pierde el ahorro de memoria y velocidad al de-cuantizar.
- Caveat de cuantizacion: aunque el esquema `FP8_DYNAMIC` no usa calibracion, la conversion a FP8 puede introducir degradacion de calidad frente al modelo base; conviene validar en tareas concretas.
- `lm_head` sin cuantizar: parte de la memoria del modelo no se beneficia de la compresion FP8.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/liodon-ai/Marlin-4B-FP8
- Modelo base: https://huggingface.co/SimeronAI/Marlin-4B
- Organizacion Liodon AI: https://huggingface.co/liodon-ai
- Herramienta de cuantizacion llm-compressor: https://github.com/vllm-project/llm-compressor
