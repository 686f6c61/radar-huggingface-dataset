# LTM-Lab/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4-v14

## Resumen

NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4-v14 es una conversión comunitaria del checkpoint oficial `nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4`, publicada por el usuario LTM-Lab. No se ha reentrenado, fusionado ni cuantizado nada: los pesos son idénticos bit a bit a los del modelo base. Lo que añade esta versión es una arquitectura de memoria episódica (`NemotronHV14ForConditionalGeneration`) implementada en dos ficheros de código (`configuration_nemotron_h_v14_reinstatement.py` y `modeling_nemotron_h_v14_reinstatement.py`) más un `auto_map` y opciones de memoria en `config.json`.

El modelo base es un transformer multimodal de tipo `nemotron_h_omni` para tareas image-text-to-text, con 65.769.840.138 parámetros reales según los safetensors (el nombre comercial "120B-A12B" sugiere una arquitectura MoE con unos 12B parámetros activos, aunque la model card no detalla la configuración de expertos). Soporta inglés, español, francés, alemán, italiano y japonés, y se sirve con una imagen Docker modificada de SGLang que habilita memoria persistente entre peticiones.

La relevancia de esta ficha es doble: por un lado documenta un modelo multimodal de gran tamaño con contexto de 262.144 tokens; por otro, advierte de que la "memoria episódica" es una capa de servidor patentada, no una capacidad del modelo, con implicaciones serias de privacidad y aislamiento entre usuarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemotronH omni (transformer multimodal con capas recurrentes; `nemotron_h_omni` en el checkpoint base, `NemotronHV14ForConditionalGeneration` en esta conversión) |
| Parametros totales | 65.769.840.138 (según safetensors) |
| Parametros activos | no disponible (el nombre sugiere ~12B activos, sin confirmar en la model card) |
| Longitud de contexto | 262.144 tokens (según los argumentos de servicio de SGLang) |
| Tipos de cuantizacion | NVFP4 (8-bit según tags, `modelopt_mixed`); el resto de cuantizaciones no disponible |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | openmdw-1.1 (enlace: https://openmdw.ai/license/1-1/) |
| Formato de pesos | safetensors (repo de 75,0 GB) |

## Arquitectura y entrenamiento

El checkpoint base emplea la arquitectura NemotronH de NVIDIA, que combina capas de atención con capas recurrentes (SSM/Mamba) y un codificador visual para entrada image-text-to-text. Esta conversión concreta no entrena nada: mantiene los pesos byte a byte y añade una capa de memoria episódica implementada en Python. La memoria funciona extrayendo, durante la lectura del prompt, las claves y valores de atención en eventos de hasta 128 tokens, que se escriben en disco junto con un "engram" de bajo rango del estado que dejan en las capas recurrentes. En una petición posterior, un mecanismo de voto entre capas y cabezas decide qué eventos recordar, compone sus engrams en el estado recurrente de la nueva petición y relee el prompt con esas claves y valores fusionados en la atención. No se recupera texto ni se inyecta nada en el prompt.

El servicio requiere la imagen Docker `lovewin10/sglang-v14:nightly-dev-cu13-20260924-ffac53d7-v14`, que es SGLang `lmsysorg/sglang:nightly-dev-cu13-20260924-ffac53d7` con el motor reemplazado. Los argumentos de servicio incluyen decodificación especulativa EAGLE (topk 1, 3 pasos, 4 tokens draft), caché KV en fp8_e4m3, backend de atención FlashInfer, `--tp-size 1`, `--max-running-requests 2` y `--max-total-tokens 1016382`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, con pipeline image-text-to-text.
- Procesamiento de imágenes, vídeo y audio: las peticiones con estos contenidos se sirven como el modelo plano, sin leer ni escribir la memoria.
- Memoria episódica entre peticiones (solo en el servidor SGLang modificado): lo dicho en una conversación puede responderse en otra conversación nueva y separada, con almacén en disco que sobrevive a reinicios.
- Recuperación por atención sobre eventos almacenados, sin recuperación textual ni aumento del prompt.
- Modo "foresight": durante la generación, la petición atiende también al evento que el modelo del mundo de la memoria espera a continuación.
- Multilingüe en inglés, español, francés, alemán, italiano y japonés.
- Parsers incluidos en el servicio: `nemotron_3` para razonamiento y `qwen3_coder` para tool calling (soporte de function calling a través del servidor SGLang).
- Compatibilidad con la API OpenAI en el puerto 8000 del contenedor.

## Casos de uso

- Asistentes conversacionales con memoria entre sesiones: el servidor puede recordar hechos dichos en una conversación anterior y responderlos en una nueva, gracias al almacén en disco de eventos y engrams. Adecuado para asistentes personales de un único usuario con su propio contenedor y volumen `/memory`.
- Análisis de documentos e imágenes de gran extensión: con 262.144 tokens de contexto y entrada multimodal, permite procesar informes, capturas o vídeos junto a texto largo en una sola petición.
- Agentes con tool calling: el parser `qwen3_coder` y la API OpenAI permiten integrar el modelo en pipelines de agentes que invocan funciones externas, con decodificación especulativa EAGLE para reducir latencia.
- Razonamiento multi-paso con modo thinking: el parser `nemotron_3` separa el razonamiento de la respuesta final, útil en tareas de análisis y planificación.
- Atención al cliente multilingüe: cubre seis idiomas europeos y japonés, con contexto largo para historiales de conversación.
- Investigación sobre memoria en modelos: el código de reinstatement y las variables `SGLANG_V14_TRACE=1` permiten registrar y estudiar cada decisión de recuperación (votos y eventos recordados), útil para experimentación académica.
- Procesamiento de vídeo y audio en lote: las peticiones multimodales se sirven como el modelo plano, sin contaminar el almacén de memoria, lo que facilita pipelines de análisis de medios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona "resultados medidos" y "limitaciones conocidas" pero no incluye cifras de MMLU, HumanEval, GSM8K ni de ningún otro conjunto.

## Requisitos de hardware

- VRAM: requiere una GPU de 96 GB. El repositorio ocupa 75,0 GB en safetensors NVFP4.
- GPU recomendadas: RTX PRO 6000 (96 GB), según los argumentos de servicio del cookbook de SGLang para este checkpoint. Otras GPU de 96 GB no se detallan.
- GPU de consumo: no cabe en ninguna GPU consumer actual (máximo 24-32 GB), ni siquiera con cuantización adicional, dado el tamaño de pesos y el contexto de 262.144 tokens.
- Despliegue: exclusivamente mediante la imagen Docker `lovewin10/sglang-v14:nightly-dev-cu13-20260924-ffac53d7-v14` con runtime NVIDIA, montaje de `/model` en solo lectura y `/memory` escribible. vLLM, llama.cpp, Ollama y TGI no están soportados en la información disponible.
- Latencia y throughput: no disponibles. Los parámetros `--max-running-requests 2`, `--cuda-graph-max-bs-decode 2` y `--chunked-prefill-size 1024` indican un despliegue de baja concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Memoria entre peticiones |
|---|---|---|---|---|---|
| LTM-Lab/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4-v14 | 65,77B (safetensors) | 262.144 | openmdw-1.1 | SGLang modificado (Docker) | Sí (capa de servidor) |
| nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4 | no disponible | no disponible | openmdw-1.1 | SGLang estándar | No |
| Otros modelos de la familia Nemotron 3.5 | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de otros fabricantes no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La memoria no es una capacidad del modelo: es una modificación del servidor SGLang. Sin la imagen Docker concreta, el checkpoint se comporta como el modelo base.
- Todos los usuarios comparten el mismo almacén `/memory`: no hay separación entre usuarios ni inquilinos. Para aislar memorias hay que levantar un servidor con su propio volumen por usuario.
- El volumen `/memory` contiene los token ids y las claves y valores de atención de cada prompt leído: debe tratarse como registro de conversaciones y borrarse para olvidar.
- El texto generado no se escribe en memoria; solo entra cuando un prompt posterior lo incluye, como hacen los frontends de chat al reenviar la conversación.
- Una pregunta que no coincide con nada almacenado puede aun así recuperar eventos parecidos que superen el voto, y la respuesta no siempre coincide palabra por palabra con la del modelo plano.
- La opción `recall_while_decoding` está desactivada en este directorio; el modo foresight sí opera durante la generación.
- `SGLANG_V14_INDEX_GB` (2 GB por defecto) limita la memoria GPU del índice: con más carga almacenada, un voto lee del disco y puede tardar segundos. `SGLANG_V14_WRITE_QUEUE_GB` (8 GB por defecto) acota la RAM de eventos pendientes; superado el límite, la petición no almacena más.
- Imágenes publicadas antes de la noche del 2026-11-12 retenían unos 0,2 MB de memoria de host de forma permanente.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplicables a cualquier modelo generativo de este tamaño.
- Licencia openmdw-1.1: es una licencia "other" con términos propios; conviene revisar el enlace antes de uso comercial.
- La model card está mayoritariamente en chino tradicional e inglés; no hay documentación en castellano.
- El modelo base tiene 129 descargas y 0 likes en el momento de la consulta, y la conversión es de un autor individual (LTM-Lab), no de NVIDIA.

## Enlaces

- Hugging Face: https://huggingface.co/LTM-Lab/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4-v14
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Imagen Docker del servidor: https://hub.docker.com/r/lovewin10/sglang-v14
- Imagen SGLang de referencia: `lmsysorg/sglang:nightly-dev-cu13-20260924-ffac53d7`
