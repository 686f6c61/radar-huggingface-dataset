# edougawa/Muse-Glimmer-1.5-30B-FP8-dynamic

## Resumen
Muse-Glimmer-1.5-30B-FP8-dynamic es una cuantizacion comunitaria en FP8 W8A8 del modelo multimodal Muse-Glimmer 1.5 30B de Meta, publicada por el usuario edougawa en Hugging Face. El modelo base es un sistema image-text-to-text de aproximadamente 29.776 millones de parametros, con arquitectura Muse Glimmer de 52 capas de lenguaje y un codificador de vision, disenado para tareas conversacionales que combinan imagenes y texto.

La conversion reduce el almacenamiento de pesos de 59,55 GB a 34,40 GB (un 42,2% menos), cuantizando las 416 matrices lineales de las 52 capas del lenguaje a FP8 E4M3FN con escalas por canal de salida en FP32 y activaciones FP8 dinamicas por token en tiempo de inferencia. Los componentes de vision, embeddings, capas de normalizacion y cabeza de salida conservan sus pesos originales en BF16, y no se ha aplicado ningun fine-tuning ni adaptador LoRA.

Es relevante porque permite ejecutar un modelo multimodal de 30B en un unico acelerador con soporte FP8, reduciendo requisitos de memoria de GPU para despliegues en produccion, a cambio de una perdida de reconstruccion de pesos del 2,65% en error L2 relativo y sin garantias de paridad de calidad en tareas agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Muse Glimmer, transformer con codificador de vision y 52 capas de lenguaje |
| Parametros totales | 29.776.626.688 (aprox. 29,8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de vLLM usa `--max-model-len 8192`) |
| Tipos de cuantizacion | FP8 W8A8: pesos FP8 E4M3FN con escala por canal de salida FP32; activaciones FP8 dinamicas por token en inferencia |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (12 shards), formato compressed-tensors |

## Arquitectura y entrenamiento
El modelo base Muse-Glimmer-1.5-30B es un modelo multimodal de tipo image-text-to-text. Segun la model card de la conversion, la parte de lenguaje esta formada por 52 capas con 416 matrices lineales, y el sistema incluye un componente de vision que procesa imagenes junto con texto. No se detallan en la informacion disponible el esquema de atencion, la composicion del dataset de entrenamiento, el numero de tokens, ni si el entrenamiento incluyo RLHF o DPO.

La innovacion de esta version es la cuantizacion dinamica FP8 sin dataset de calibracion: cada fila de salida de las 416 matrices lineales se escala en FP32 dividiendo por su maximo absoluto entre 448 (el rango de E4M3FN), con escala 1 para filas todo cero; las activaciones se cuantizan dinamicamente por token en runtime con compresion W8A8. Los pesos de vision, embeddings, normalizacion y cabeza de salida quedan en FP16/BF16 originales. La validacion se realizo con PyTorch 2.13.0 y compressed-tensors 0.21.0 en una NVIDIA RTX PRO 6000 Blackwell, leyendo los 12 shards de salida: los tensores sin cuantizar coincidieron exactamente y el error L2 relativo de reconstruccion de pesos cuantizados fue del 2,65%.

## Capacidades
- Generacion de texto y conversacion multimodal image-text-to-text (entrada de imagenes y texto, salida de texto).
- Razonamiento y respuesta conversacional, con plantilla de chat heredada del modelo base.
- Procesamiento de imagenes mediante el codificador de vision conservado sin cuantizar.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Capacidades especiales (modo pensamiento, audio, etc.): no disponible.

## Casos de uso
- Analisis de documentos con imagenes: el modelo acepta imagenes y texto, adecuado para extraer informacion de capturas, facturas o diagramas en un flujo conversacional.
- Asistente de soporte con imagenes: permite que un usuario adjunte una captura de error y reciba una explicacion tecnica en un unico turno.
- Clasificacion y descripcion de contenido visual: generacion de titulos, etiquetas y descripciones para catalogos o moderacion asistida.
- Razonamiento visual sobre tablas y graficos: interpretacion de graficos para responder preguntas de analisis de negocio.
- Despliegue en un solo acelerador con FP8: la reduccion a 34,4 GB permite servir el modelo en GPUs con soporte FP8 como RTX PRO 6000 Blackwell o H100, util en entornos con presupuesto de VRAM ajustado.
- Prototipado de interfaces conversacionales multimodales: integrable via transformers (validado con Transformers 5.27.1) o vLLM para demos y pruebas de concepto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se reclaman puntuaciones de benchmark para esta conversion y que la validacion se limita a un chequeo breve de generacion de texto con Transformers y al error de reconstruccion de pesos del 2,65%.

## Requisitos de hardware
- VRAM estimada para inferencia: pesos en FP8 de aproximadamente 34,4 GB; a ello hay que sumar KV cache e asignaciones del runtime, por lo que se recomienda al menos 40-48 GB de VRAM para contexto de 8192 tokens en inferencia de un usuario.
- GPUs recomendadas: NVIDIA H100, H200, B200 o RTX PRO 6000 Blackwell (la conversion se valido en esta ultima); cualquier GPU con soporte de kernels FP8 W8A8.
- GPU de consumo: no cabe en GPUs de consumo sin FP8 nativo o con menos de 24 GB (por ejemplo RTX 4090), salvo runtime que descomprima a FP16 (lo que elevaria los requisitos a mas de 60 GB).
- Opciones de despliegue: vLLM con soporte Muse Glimmer 1.5 y compressed-tensors W8A8 (`vllm serve edougawa/Muse-Glimmer-1.5-30B-FP8-dynamic --max-model-len 8192`); Transformers 5.27.1 para generacion de texto; llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles. La model card advierte que el consumo real depende del runtime, la longitud de contexto, la concurrencia y el soporte de kernels.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| edougawa/Muse-Glimmer-1.5-30B-FP8-dynamic | 29,8B | safetensors FP8 W8A8, 34,4 GB | no disponible | Apache 2.0 | Hugging Face (comunitaria) |
| meta-models/Muse-Glimmer-1.5-30B | 29,8B | BF16 original, 59,55 GB | no disponible | Apache 2.0 | Hugging Face (oficial) |

No se dispone de informacion sobre otros modelos comparables de la misma categoria o tamano en la informacion proporcionada.

## Limitaciones y advertencias
- La cuantizacion puede alterar las respuestas: no hay garantia de paridad con el modelo BF16 original; se recomienda evaluar sobre entradas representativas antes de desplegar.
- Error de reconstruccion de pesos del 2,65% en L2 relativo; esta metrica mide diferencias de pesos, no precision en tareas.
- No se han publicado resultados de benchmarks ni evaluaciones de seguridad especificas para esta conversion.
- Riesgo de alucinacion y sesgos: no disponible en la informacion (se remite a la model card del modelo base).
- Limitaciones de contexto e idioma: no disponibles; el ejemplo de despliegue usa 8192 tokens de contexto.
- Algunos loaders pueden descomprimir los pesos a precision mayor, anulando la reduccion de memoria; es necesario un runtime con soporte compressed-tensors W8A8.
- La licencia Apache 2.0 se mantiene, pero el autor incluye tambien un archivo USAGE_POLICY.md del modelo base cuyas restricciones de uso comercial deben revisarse.
- Conversion comunitaria con 0 descargas y 0 likes en el momento de la ficha: no hay validacion independiente de terceros.

## Enlaces
- Hugging Face (conversion FP8): https://huggingface.co/edougawa/Muse-Glimmer-1.5-30B-FP8-dynamic
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Pesos BF16 originales (revision 4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Licencia y politica de uso: incluidas en el repositorio de la conversion (LICENSE y USAGE_POLICY.md)
