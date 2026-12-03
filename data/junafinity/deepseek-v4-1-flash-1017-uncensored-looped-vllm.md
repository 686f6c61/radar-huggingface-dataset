# junafinity/DeepSeek-V4.1-Flash-1017-Uncensored-Looped-vllm

## Resumen

DeepSeek-V4.1-Flash-1017-Uncensored-Looped-vllm es un derivado de pesos completos del modelo DeepSeek-V4.1-Flash-1017 publicado por el colectivo VeriSafe.Live bajo el identificador `junafinity`. Combina tres intervenciones sobre el modelo base de DeepSeek: una edición de eliminación de rechazos ("overlay") tomada sin cambios de `pqhaz/DeepSeek-V4.1-Flash-1017-heretic` (38 tensores de salida de atención), un adaptador de bucle de profundidad recurrente propio ("gated workspace", T=2 sobre las capas 24-35) y un plugin de vLLM que permite servir el conjunto con el bucle activado o desactivado.

El modelo tiene 763.205.315.794 parámetros totales según los safetensors del repositorio (unos 512 GB en 48 shards), con pesos en formato MXFP4/FP8 tal y como los distribuye DeepSeek. El autor es explícito: el bucle **no** mejora la capacidad del modelo base en los diez benchmarks evaluados; la release se presenta como un runtime probado más un resultado nulo honesto, no como un modelo más potente.

Es relevante ahora porque documenta un patrón poco habitual: publicar pesos completos con verificación SHA256, permitir desactivar tanto el bucle (`NUM_PASSES=1`) como el overlay (`OVERLAY=0`) y separar claramente qué bytes son del vendor y cuáles son de terceros. La licencia es mixta: pesos MIT, adaptador/plugin/configuración Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 40 capas con adaptador de profundidad recurrente (looped transformer, T=2 sobre capas 24-35); base DeepSeek V4.1 Flash |
| Parametros totales | 763.205.315.794 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 / FP8 E4M3 (formatos nativos del vendor); 8-bit; fp8 |
| Idiomas soportados | en |
| Licencia | MIT (pesos) + Apache-2.0 (adaptador, plugin, configuración); etiqueta `license: other` con `license_name: mit-and-apache-2.0` |
| Formato de pesos | safetensors (48 shards, 510.311.055.192 bytes / 475,26 GiB en 82 ficheros) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 40 capas de DeepSeek (revisión fijada `08c8657f02291e11b6f6b63e0e16014f8e748518`), servido en MXFP4/FP8. Sobre él, VeriSafe.Live aplica un adaptador de bucle de profundidad recurrente v3.1 denominado "gated workspace": una entrada de workspace con condicionamiento por pasada, un mezclador entre pasadas antes de cada una de las 12 capas núcleo, LoRA por pasada en las capas 24-35 y LoRA en las capas coda 36-39. El adaptador tiene 105.131.264 parámetros entrenados (paso 300 de su propio run) y se carga como fichero separado, no fusionado en los pesos.

El "overlay" de eliminación de rechazos son 38 tensores `layers.{2..39}.attn.wo_b.weight` en FP8 E4M3 (1.593.839.624 bytes) tomados sin cambios de `pqhaz/DeepSeek-V4.1-Flash-1017-heretic`; el autor declara que no produjo esa edición. El resto de pesos son bytes del vendor. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO sobre el modelo base.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, `conversational`).
- Razonamiento y respuestas extensas; el autor indica que el bucle altera la longitud de las respuestas, lo que ayuda bajo un tope estricto de tokens con thinking desactivado y perjudica con thinking activado.
- Modo thinking (etiquetas think) heredado del modelo base; no se confirma en la información disponible el soporte de tool calling ni de function calling.
- Capacidades multilingües limitadas al inglés según la model card (`language: en`).
- Sin visión: la model card indica explícitamente "text only; image input is not available".
- Variante "uncensored": el overlay elimina parte de los rechazos, pero el autor advierte que no los elimina todos.
- Bucle desactivable en tiempo de servicio (`NUM_PASSES=1`).

## Casos de uso

- Investigación sobre looped transformers: el adaptador y el plugin permiten comparar el mismo modelo con T=1 y T=2 sobre el mismo checkpoint, aislando el efecto del bucle en longitud de respuesta y calidad.
- Estudio de ediciones de rechazo: al poder servir con `OVERLAY=0`, se puede medir el impacto del overlay de 38 tensores sobre seguridad y comportamiento sin cambiar el resto de pesos.
- Generación de texto en inglés con tope de tokens ajustado: según el autor, el bucle ayuda cuando se sirve con thinking desactivado y un límite de tokens estricto.
- Despliegue en vLLM: el repositorio incluye `config/serve.sh`, verificación de `SHA256SUMS` y de hashes de pesos, lo que facilita montar un endpoint reproducible en infraestructura propia.
- Auditoría de licencias y procedencia: la separación entre bytes del vendor (MIT) y adaptador/plugin (Apache-2.0) permite usar el modelo en productos comerciales con trazabilidad clara.
- Evaluación comparativa de derivados comunitarios: sirve como referencia frente a otros fine-tunes del mismo base (por ejemplo, el propio `pqhaz/...-heretic`) para estudiar qué aporta cada intervención.

## Benchmarks y rendimiento

El autor declara que, en diez benchmarks, el modelo con bucle no supera al modelo del vendor cuando ambos dan una respuesta completa; difiere en la longitud de las respuestas. No se publican cifras numéricas por benchmark en la información disponible.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 475,26 GiB en pesos; la inferencia requiere al menos ese orden de magnitud en memoria de GPU o un esquema de offload/particionado, ya que no hay versiones GGUF ni cuantizaciones adicionales publicadas.
- GPU recomendadas: no disponible en la model card; por tamaño, el despliegue exige nodos multi-GPU de clase datacenter (A100/H100/H200) o clústeres equivalentes.
- Consumer GPU: no cabe en GPUs de consumo (RTX 4090, 24 GB) sin cuantización adicional no publicada.
- Opciones de despliegue: vLLM con el plugin `vllm-gwloop-dsv41`; el repositorio incluye `config/serve.sh` con verificación de hashes. No se documentan soportes para llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este modelo (junafinity, looped + uncensored) | 763,2 B | no disponible | MIT + Apache-2.0 | Pesos completos, bucle T=2, overlay de 38 tensores |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | según vendor | Modelo base del vendor, MXFP4/FP8, sin bucle ni overlay |
| pqhaz/DeepSeek-V4.1-Flash-1017-heretic | no disponible | no disponible | no disponible | Fuente del overlay de eliminación de rechazos |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El propio autor declara que el bucle no mejora la capacidad: es un resultado nulo, no un modelo más fuerte.
- El overlay no elimina todos los rechazos; el autor remite a la sección de evaluación para los recuentos medidos.
- Solo inglés (`language: en`); sin soporte de imagen.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplicables al modelo base.
- Licencia mixta: pesos MIT, adaptador/plugin Apache-2.0; la etiqueta `license: other` obliga a revisar el fichero `NOTICE` antes de uso comercial.
- El bucle y el overlay son intervenciones de terceros sobre pesos del vendor; la reproducibilidad depende de los hashes publicados y del plugin de vLLM.
- Tamaño de 475 GiB: inviable en hardware de consumo y con requisitos de infraestructura considerables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/junafinity/DeepSeek-V4.1-Flash-1017-Uncensored-Looped-vllm
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Fuente del overlay: https://huggingface.co/pqhaz/DeepSeek-V4.1-Flash-1017-heretic
- Sitio del autor: https://verisafe.live
- Fichero de licencia/NOTICE: https://huggingface.co/junafinity/DeepSeek-V4.1-Flash-1017-Uncensored-Looped-vllm/blob/main/NOTICE
