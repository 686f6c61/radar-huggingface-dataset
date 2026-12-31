# MATLOWAI/RelayVSR-X4-Quants

## Resumen

RelayVSR-X4-Quants es un conjunto de checkpoints cuantizados en int8, W6A8 y W4A8 del modelo de superresolución de vídeo RelayVSR X4 (kopper/RelayVSR), publicados por MATLOWAI para su uso dentro de ComfyUI mediante los nodos de ComfyUI-MAINodes. El objetivo es ejecutar el modelo original a resolución completa (1280x704 de entrada a 2560x1408 de salida) en tarjetas gráficas de 16 GB y 24 GB, donde el checkpoint en precisión completa no cabe, manteniendo un tiempo de inferencia igual o inferior al de la versión original.

La cuantización afecta a las 300 capas lineales de los 30 bloques del backbone Wan, dejando en bf16 las normalizaciones, sesgos, tablas de modulación y las capas de entrada y salida. La memoria de inferencia está dominada por el caché clave/valor de Wan sobre cuatro keyframes (19,6 GiB en bf16 a esa resolución), que las variantes cuantizadas almacenan como int8 o int4 con rotación de Hadamard en tiempo de ejecución.

El repo tiene 12,6 GB e incluye también `flash.safetensors`, byte a byte idéntico al del repositorio original. Los archivos solo cargan a través del worker RelayVSR de MAINodes, ya que el formato de tensores cuantizados no corresponde al layout nativo de LightX2V.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Wan (30 bloques, 300 capas lineales cuantizadas) con el modulo Flash de RelayVSR |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesamiento de video; cache KV sobre cuatro keyframes) |
| Tipos de cuantizacion | W8A8 ConvRot (int8 pesos y activaciones), W6A8, W4A8 con activaciones int8; KV cache en int8 o int4 con rotacion de Hadamard |
| Idiomas soportados | no disponible (modelo de video, sin procesamiento de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`wan_int8_convrot.safetensors`, `wan_w6a8.safetensors`, `wan_w4a8.safetensors`, `flash.safetensors`) |

## Arquitectura y entrenamiento

RelayVSR es un modelo de superresolución de vídeo de un solo paso construido sobre Wan 2.2 y FlashVSR, con inferencia a través de LightX2V. El modelo original es de escalado X4; estas variantes son pesos derivados producidos con `relayvsr/tools/quantize_wan.py` sobre `wan.safetensors`, usando comfy-kitchen 0.2.40 como librería de kernels cuantizados. Las 300 capas lineales de los 30 bloques se cuantizan y el resto de tensores permanece en bf16, conservando los metadatos originales más una entrada `relayvsr_quant`.

No se dispone de información sobre el entrenamiento del modelo base en la documentación proporcionada: no se indica número de tokens, composición del dataset ni si hubo etapas de RLHF o DPO. El repo tampoco documenta el paradigma de entrenamiento de RelayVSR más allá de su dependencia de Wan 2.2 y FlashVSR. La innovación relevante de este repo es la cuantización del caché KV y de los pesos para reducir el pico de VRAM de 27,9 GB a 21,8 GB (tier 24 GB), 13,5 GiB (W6A8) y 13,0 GiB (W4A8), con deriva de PSNR frente a precisión completa de 53,1 dB, 47,0 dB y 44,3 dB respectivamente.

## Capacidades

- Superresolución de vídeo X4 con salida configurable a X2 mediante reescalado posterior.
- Procesamiento a resolución de entrada 1280x704 y salida 2560x1408.
- Procesamiento de clips de 3 segundos (73 frames) con el preset de calidad `faithful`.
- Modo de ejecución en GPU única (`execution_mode = single GPU`).
- Selección automática de tier de VRAM (`vram = auto`) según los archivos presentes y la tarjeta.
- Integración como nodo de ComfyUI (`RelayVSR • X2 / X4 Settings`) dentro de ComfyUI-MAINodes.
- Compatibilidad con offload de bloques de Wan en el tier de precisión completa.
- Sin texto, tool calling, agentes, visión ni capacidades multilingües: es exclusivamente un modelo video-to-video.

## Casos de uso

- Restauración y ampliación de material de archivo: un clip de 1280x704 se escala a 2560x1408 a razón de unos 22 segundos por cada 3 segundos de vídeo en una RTX 5090, lo que permite procesar lotes en tarjetas de gama alta sin repositorio de precisión completa.
- Postproducción en equipos con 24 GB de VRAM: el tier int8 ConvRot de 5,2 GB con pico de 21,8 GB cubre flujos de trabajo que excederían 32 GB en precisión completa, con deriva de 53,1 dB que el autor considera invisible.
- Pipelines en ComfyUI con tarjeta de 16 GB: los tiers W6A8 y W4A8 caben bajo límites de 13,5 y 13,0 GiB, lo que permite realizar upscaling a resolución H3 sin offload.
- Automatización de producción de entregables 2560x1408: el nodo `RelayVSR • X2 / X4 Settings` expone `output_scale` y `vram`, y `vram = auto` elige el tier disponible, lo que simplifica pipelines reproducibles.
- Integración de superresolución X2 con cómputo X4: aunque se puede usar el modelo nativo X2 (lightx2v/RelayVSR_X2), el autor recomienda el X4 con `output_scale = 2` por calidad superior, útil para flujos que solo necesitan X2.
- Prototipado e investigación con despliegue local: los archivos se cargan mediante el worker de MAINodes, lo que permite montar experimentos sobre el modelo sin reproducir un entorno LightX2V completo.

## Benchmarks y rendimiento

Mediciones del autor en una RTX 5090 sobre un clip MiniMax-H3 de 3 segundos (73 frames), 1280x704 a 2560x1408, preset `faithful`:

| Tier | Archivo | Tamano | Pico VRAM | Tiempo por clip 3 s | Deriva PSNR vs precision completa |
|---|---|---|---|---|---|
| 32 GB, precision completa | `wan.safetensors` | 10,1 GB | 27,9 GB | 28,4 s | — |
| 24 GB+, int8 ConvRot | `wan_int8_convrot.safetensors` | 5,2 GB | 21,8 GB | 22,0 s | 53,1 dB |
| 16 GB, W6A8 | `wan_w6a8.safetensors` | 4,2 GB | cabe en 13,5 GiB | 23,0 s | 47,0 dB |
| 16 GB, W4A8 | `wan_w4a8.safetensors` | 3,0 GB | cabe en 13,0 GiB | 22,8 s | 44,3 dB |

En cinco clips de 3 segundos evaluados frente a ground truth (2x desde media resolución), todos los tiers obtuvieron 35,9-36,0 dB globales y 34,3-34,5 dB en el recorte del bigote, iguales a precisión completa. El autor indica que por encima de ~45 dB la diferencia es invisible. No hay datos de benchmarks estandarizados (MMLU, HumanEval, etc.) por no ser aplicables.

## Requisitos de hardware

- VRAM minima estimada: pico de 21,8 GB en el tier int8 (24 GB+), 13,5 GiB en W6A8 y 13,0 GiB en W4A8. El tier de precisión completa requiere 27,9 GB.
- GPU recomendadas: cualquier GPU con 24 GB o mas (RTX 5090, RTX 4090, A10/RTX A6000, L4) para int8 ConvRot; GPU de 16 GB con suficiente memoria libre para los tiers W6A8 y W4A8.
- GPU de 12 GB: no alcanza para esta resolución, porque el caché KV en bf16 ocupa 19,6 GiB y solo la cuantización de pesos no es suficiente.
- Opciones de despliegue: exclusivamente a traves del worker RelayVSR de ComfyUI-MAINodes sobre LightX2V; no es compatible con el layout de cuantizacion nativo de LightX2V ni con llama.cpp, vLLM, Ollama o TGI.
- Latencia y throughput: 22,0-23,0 s por clip de 3 segundos (73 frames) a 1280x704 a 2560x1408 en RTX 5090, dependiendo del tier; la memoria la determina la resolucion, no la duracion del clip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MATLOWAI/RelayVSR-X4-Quants (tier int8) | no disponible; repo 12,6 GB | 1280x704 a 2560x1408 | 22,0 s por 3 s en RTX 5090; 53,1 dB de deriva | Apache-2.0 | Hugging Face, requiere MAINodes |
| kopper/RelayVSR (original X4, bf16) | no disponible; checkpoint `wan.safetensors` 10,1 GB | 1280x704 a 2560x1408 | 28,4 s por 3 s en RTX 5090; pico 27,9 GB | sin campo de licencia en el repo | Hugging Face |
| lightx2v/RelayVSR_X2 (retrain nativo 2x) | no disponible | X2 | el autor indica que la calidad X4 con reescalado es claramente superior en sus clips | no disponible | Hugging Face |

## Limitaciones y advertencias

- Los archivos solo cargan a traves del worker RelayVSR de MAINodes; el layout de los tensores cuantizados no es compatible con LightX2V puro.
- Resolución fija de trabajo a 1280x704 de entrada; no se documentan otras resoluciones.
- Requiere un entorno ComfyUI con los nodos de MAINodes instalados, lo que limita la portabilidad.
- En tarjetas de 12 GB no es viable a esta resolucion incluso con W4A8, porque el cache KV domina el consumo.
- Los archivos son pesos derivados cuantizados: si los autores de kopper/RelayVSR publican terminos distintos para los pesos originales, esos prevalecen. El repositorio original no lleva campo de licencia propio.
- La Ley de Transparencia de IA de California (Cal. Bus. & Prof. Code § 22757 et seq.) puede aplicar a licenciatarios, modificadores, hosts o despliegues; existen obligaciones de conservar las divulgaciones de procedencia latentes.
- Riesgo de alucinacion: no aplicable en el sentido habitual de modelos de lenguaje; en este modelo de generacion de video sintetico, la advertencia relevante es la alteracion de medios sinteticos y la necesidad de divulgacion.
- Sesgos conocidos: no disponibles.
- Idiomas: no aplica, modelo de video sin procesamiento de texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MATLOWAI/RelayVSR-X4-Quants
- Modelo base: https://huggingface.co/kopper/RelayVSR
- Modelo nativo X2 de LightX2V: https://huggingface.co/lightx2v/RelayVSR_X2
- Codigo y proyecto RelayVSR: https://github.com/kopperx/RelayVSR
- Paper: https://arxiv.org/abs/2609.37850
- Pagina del proyecto: https://kopperx.github.io/RelayVSR/
- Nodos ComfyUI de MATLOWAI: https://github.com/matlowai/ComfyUI-MAINodes
- Documentacion RelayVSR de MAINodes: https://github.com/matlowai/ComfyUI-MAINodes/blob/main/relayvsr/README.md
- comfy-kitchen (kernels de cuantizacion): https://github.com/Comfy-Org/comfy-kitchen
- Wan 2.2: https://github.com/Wan-Video/Wan2.2
- FlashVSR: https://github.com/OpenImagingLab/FlashVSR
- LightX2V: https://github.com/ModelTC/LightX2V
- Checksums: https://huggingface.co/MATLOWAI/RelayVSR-X4-Quants/blob/main/SHA256SUMS
