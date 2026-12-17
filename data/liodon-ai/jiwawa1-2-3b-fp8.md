# liodon-ai/Jiwawa1.2-3B-FP8

## Resumen

Jiwawa1.2-3B-FP8 es una cuantizacion en FP8 dinamico del modelo Jiwawa/Jiwawa1.2-3B, publicada por Liodon AI. Se trata de un modelo de generacion de texto de tipo conversacional, orientado a despliegue en produccion con motores de inferencia de alto rendimiento como vLLM, TGI o SGLang. El paquete de pesos completo ocupa 4.205.751.296 parametros (aproximadamente 4,2 mil millones), lo que lo situa en la categoria de modelos pequenos de ~3-4B.

La relevancia de esta publicacion radica en la tecnica de cuantizacion empleada: el esquema `FP8_DYNAMIC` de llm-compressor, que convierte los pesos a FP8 (E4M3) por canal de forma anticipada y cuantiza las activaciones dinamicamente por token en tiempo de inferencia. Al no requerir dataset de calibracion, los pesos cuantizados son un cast directo de los originales, sin sesgo de calibracion. El tamano se reduce de 5,9 GB a 4,8 GB.

El modelo base es Jiwawa/Jiwawa1.2-3B, de arquitectura `qwen3_5_text` segun los metadatos del Hub, lo que sugiere una familia derivada de Qwen. La licencia es "other" y no se especifican idiomas soportados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (transformer, segun metadatos del Hub) |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3) dinamico: pesos por canal, activaciones por token; `lm_head` sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

La arquitectura corresponde a `qwen3_5_text`, segun los metadatos del Hub, es decir, un transformer de la familia Qwen 3.5 orientado a texto. No se dispone de informacion sobre el numero de capas, dimensiones de atencion, mecanismo de atencion (estandar o lineal) ni detalles del entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO).

La innovacion tecnica destacable de esta ficha es la cuantizacion: se aplico el esquema `FP8_DYNAMIC` mediante llm-compressor, con pesos en FP8 E4M3 por canal pre-cast y activaciones cuantizadas dinamicamente por token en inferencia. Esta combinacion evita la necesidad de un conjunto de calibracion y reduce el sesgo introducido por el proceso de cuantizacion. El `lm_head` se mantiene en precision original por su impacto desproporcionado en calidad frente a su tamano reducido. La ejecucion nativa en FP8 requiere GPU NVIDIA con compute capability >= 8.9 (Ada, Hopper, Blackwell).

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Cuantizacion FP8 compatible con vLLM, TGI y SGLang.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, matematicas, codigo, vision, audio ni modo de pensamiento.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue conversacional de baja latencia en produccion: el modelo puede servirse con vLLM o TGI en GPUs Ada/Hopper para obtener el beneficio de memoria y velocidad del FP8, adecuado para chatbots de proposito general con presupuesto de VRAM reducido.
- Servicio de generacion de texto en endpoints compatibles con la API de Hugging Face: el tag `endpoints_compatible` permite integrarlo en infraestructuras gestionadas sin cambios de codigo adicionales.
- Prototipado rapido de asistentes conversacionales: al ser un modelo de ~4,2B parametros y 4,8 GB de pesos, cabe en GPUs de consumo de gama alta (RTX 40-series) con compute capability >= 8.9, lo que facilita pruebas locales.
- Inferencia por lotes en pipelines de generacion de texto: el menor tamano de pesos (4,8 GB frente a 5,9 GB) permite mayor concurrencia en un mismo nodo GPU.
- Evaluacion comparativa de cuantizacion FP8: sirve como referencia para medir la perdida de calidad del esquema `FP8_DYNAMIC` frente al modelo base en tareas de generacion.
- Integracion en stacks SGLang/TGI para servicios de texto con requisitos de throughput: los tres motores listados en la model card son compatibles de forma directa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,8 GB solo para pesos en FP8; hay que anadir la memoria de activaciones, KV cache y overhead del motor de inferencia (no se proporcionan cifras exactas).
- GPU recomendadas: NVIDIA con compute capability >= 8.9 para ejecucion FP8 nativa: RTX 40-series, L4/L40S, H100/H200, B100/B200/GB10.
- En GPUs anteriores a Ada/Hopper, vLLM/TGI de-cuantizan a precision mayor, perdiendo las ventajas de velocidad y memoria del FP8.
- Cabe en GPU de consumo de gama alta con soporte FP8 (RTX 40-series en adelante).
- Opciones de despliegue documentadas: vLLM (`vllm serve liodon-ai/Jiwawa1.2-3B-FP8`), TGI (imagen `ghcr.io/huggingface/text-generation-inference`) y SGLang (`python -m sglang.launch_server --model-path liodon-ai/Jiwawa1.2-3B-FP8`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jiwawa1.2-3B-FP8 | ~4,2B | no disponible | FP8 dinamico | other | Hugging Face (liodon-ai) |
| Jiwawa/Jiwawa1.2-3B (base) | ~4,2B | no disponible | pesos originales (5,9 GB) | other | Hugging Face (Jiwawa) |
| Alternativas de ~3-4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible en la informacion es frente al modelo base: misma arquitectura y parametros, con reduccion de 5,9 GB a 4,8 GB mediante FP8 dinamico. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia es "other": no se detallan los terminos, por lo que el uso comercial requiere revisar la licencia del modelo base Jiwawa/Jiwawa1.2-3B.
- La cuantizacion FP8 puede introducir degradacion de calidad frente al modelo base; no se publican evaluaciones que cuantifiquen esta perdida.
- La ejecucion FP8 nativa requiere GPU con compute capability >= 8.9; en GPUs anteriores se de-cuantiza y se pierden las ventajas de rendimiento.
- No se especifican idiomas soportados ni longitud de contexto, lo que limita la evaluacion de su idoneidad para casos multilingues o de contexto largo.
- No hay informacion sobre sesgos, riesgo de alucinacion ni capacidades de tool calling o agentes.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso en produccion.
- El tag de arquitectura `qwen3_5_text` y la fecha de creacion (2026-12-17) proceden de los metadatos del Hub; no hay documentacion adicional que los confirme.

## Enlaces

- Hugging Face: https://huggingface.co/liodon-ai/Jiwawa1.2-3B-FP8
- Modelo base: https://huggingface.co/Jiwawa/Jiwawa1.2-3B
- Perfil del cuantizador: https://huggingface.co/liodon-ai
- Herramienta de cuantizacion (llm-compressor): https://github.com/vllm-project/llm-compressor
