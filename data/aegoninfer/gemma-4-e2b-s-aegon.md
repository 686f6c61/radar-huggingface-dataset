# AegonInfer/Gemma-4-E2B-S-aegon

## Resumen

Gemma-4-E2B-S-aegon es un paquete de pesos cuantizados del modelo `google/gemma-4-E2B-it` de Google, publicado por AegonInfer para su uso con Aegon, un motor de inferencia on-device para Android sin SDK. El archivo `.aegon` v1 empaqueta el modelo en el nivel «Tier S», con cuantización agresiva de 2,50 bits por peso (Dense FITQ 2.0 saneado) y zero-copy, con el codificador de visión y los Per-Layer Embeddings (PLE) incrustados.

El objetivo es ejecutar un modelo multimodal de Google en móviles Android con 6–8 GB de RAM y SoC Snapdragon, aprovechando los backends Hexagon NPU (v68/v69/v73/v75), Adreno Vulkan GPU y CPU. El paquete completo ocupa 2,50 GB (2,32 GiB) frente a los 2,95 GB de la variante Tier M en Q4, una reducción del 44 % en los pesos del tronco.

Es relevante ahora porque demuestra que es viable llevar inferencia multimodal (texto y visión) a dispositivos de gama media mediante cuantización sub-3 bits combinada con aceleración NPU, un paso más allá de los despliegues habituales en la nube o en estaciones de trabajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de google/gemma-4-E2B-it; no se detalla en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0 Dense, 2,50 bits por peso (nivel «Tier S») |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aegon` v1 (archivo propietario zero-copy, 2,50 GB / 2.32 GiB) |

## Arquitectura y entrenamiento

El paquete se construye a partir de los safetensors BF16 oficiales de `google/gemma-4-E2B-it`. Incluye 659 tensores de visión y los Per-Layer Embeddings (PLE) mapeados en memoria del host, lo que confirma que el modelo base es multimodal (texto + visión) y que la variante Tier S preserva ambas ramas sin podar el codificador visual.

AegonInfer aplica una cuantización Dense FITQ 2.0 «saneada» de 2,50 bits por peso. No se detallan en la model card el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en el modelo base; toda esa información pertenece al modelo original de Google y no se reproduce aquí. Tampoco se documentan innovaciones como decodificación especulativa en esta variante (la model card la atribuye al «companion drafter» de la variante Tier M).

## Capacidades

- Generación de texto (pipeline `text-generation`).
- Procesamiento de imágenes mediante el codificador de visión incrustado (659 tensores preservados).
- Ejecución en Qualcomm Hexagon NPU (versiones v68, v69, v73 y v75).
- Aceleración por Adreno Vulkan GPU y fallback a CPU.
- Carga zero-copy del archivo `.aegon` v1, pensada para minimizar el uso de RAM en Android.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento en la información disponible.

## Casos de uso

- Asistente en dispositivo Android: ejecutar el modelo localmente en un móvil Snapdragon con 6–8 GB de RAM sin conexión a la nube, aprovechando el backend Hexagon NPU.
- Descripción y análisis de imágenes en el móvil: el codificador de visión incrustado permite clasificar o describir fotos en local, útil para aplicaciones de accesibilidad o catalogación de imágenes.
- Traducción o resumen on-device: integrable en aplicaciones de notas o mensajería para procesar texto sin enviar datos a servidores externos.
- Automatización de tareas personales sin conectividad: como redacción de correos o resúmenes en escenarios sin red (viajes, zonas rurales).
- Prototipado de aplicaciones Android con IA generativa: usando Aegon v0.3.1 o posterior y el paquete `.aegon` como modelo base sin SDK adicional.
- Investigación en cuantización extrema: el paquete sirve como referencia reproducible para medir el impacto de 2,50 bits por peso frente a Q4 (comparación directa con el Tier M).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: archivo de pesos de 2,50 GB (2,32 GiB) en disco; el requisito de memoria en ejecución no se detalla en la model card.
- Dispositivos objetivo: teléfonos Android con 6–8 GB de RAM y SoC Snapdragon equipado con Hexagon NPU v68/v69/v73/v75.
- GPUs móviles compatibles: Adreno con backend Vulkan.
- Backend de CPU: disponible como fallback, sin datos de latencia publicados.
- Motor de despliegue: exclusivamente Aegon v0.3.1 o posterior (no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato / Tamaño | Cuantización | Backends | Licencia |
|---|---|---|---|---|
| Gemma-4-E2B-S-aegon | `.aegon`, 2,50 GB | FITQ 2.0, 2,50 bpw | Hexagon NPU, Vulkan, CPU | Apache 2.0 |
| Gemma-4-E2B-M-aegon (+ drafter) | `.aegon`, 2,95 GB | Q4 con companion drafter | Aegon | Apache 2.0 |
| google/gemma-4-E2B-it (upstream) | safetensors BF16 | sin cuantizar | genérico (no especificado) | Apache 2.0 |

La diferencia principal entre los tres es el formato y el compromiso tamaño/calidad: el Tier S reduce el peso a 2,50 GB frente a los 2,95 GB del Tier M y del Q4 genérico, pero prescinde del drafter de decodificación especulativa que acompaña a la variante Tier M.

## Limitaciones y advertencias

- Solo funciona con el motor Aegon v0.3.1 o superior; no es portable a otros frameworks de inferencia sin conversión.
- La cuantización a 2,50 bits por peso puede degradar la precisión respecto al BF16 original; no se publican medidas de esa degradación.
- No se documentan idiomas soportados ni longitud de contexto: no es posible garantizar rendimiento en castellano sin pruebas propias.
- El paquete solo se ha probado, según la model card, en arquitecturas Hexagon v68/v69/v73/v75 y Adreno Vulkan; en otros dispositivos se recurriría a la CPU sin datos de rendimiento.
- No hay benchmarks, descargas ni likes registrados (0 en el momento de la consulta), por lo que la madurez y el soporte comunitario del paquete son limitados.
- Licencia Apache 2.0 en el paquete y en el modelo base, sin restricciones comerciales adicionales declaradas.

## Enlaces

- Hugging Face: https://huggingface.co/AegonInfer/Gemma-4-E2B-S-aegon
- Manifest y checksums: https://huggingface.co/AegonInfer/Gemma-4-E2B-S-aegon/blob/main/manifest.json
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Variante Tier M: https://huggingface.co/AegonInfer/Gemma-4-E2B-M-aegon
- Sitio del proyecto: https://aegoninfer.dev
- Repositorio: https://github.com/azaeldrm/aegon
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
