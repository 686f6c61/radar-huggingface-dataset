# 10e0/minimax-h3-fused-turbo-int8-convrot

## Resumen

MiniMax-H3 Fused Turbo (INT8 ConvRot) es un fichero único de 21 GB para ComfyUI que empaqueta el modelo de difusión MiniMax-H3 en una variante optimizada para generar vídeo a partir de texto o imagen, y también vídeo condicionado por referencia, en tan solo 4 pasos de muestreo. Lo publica el usuario 10e0 como un merge derivado del transformer podado `fl2va` de MiniMax-H3, al que se le ha fusionado un delta de pesos de rango 1024 que permite que una sola partición sirva tanto para condicionamiento de primer/último fotograma como para condicionamiento por referencia.

Sobre esa base se han integrado dos adaptadores: el turbo destilado FL2VA 8-step v1.0 de lightx2v (redimensionado a rango 24 y aplicado a fuerza 1.0) y el LoRA de estilo Mystic v2.0 (a fuerza 0.7, orientado a suavidad de movimiento). Tras la fusión se aplica una única pasada de cuantización INT8 con ConvRot (grupo 256, por canal) sobre las cuatro matrices Linear pesadas de cada uno de los 50 bloques, mientras el resto de pesos permanece en BF16/F32.

La relevancia de esta ficha es práctica: reduce el coste de inferencia de un modelo de vídeo de gran tamaño a una receta de 4 pasos con audio sincronizado, y evita el sobrecoste de VRAM que supone apilar los LoRA en vivo (unos 21 GB adicionales de copia de respaldo de pesos parcheados). Está pensado para flujos de trabajo en ComfyUI con GPUs de gran capacidad, aunque también funciona con offloading en tarjetas menores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (MiniMax-H3, variante `fl2va` podada con delta de referencia fusionado); 50 bloques con Linear `qkv_proj`, `out_proj`, `fc1`, `fc2` |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT8 con ConvRot (grupo 256, por canal) en las cuatro Linear pesadas de cada bloque; resto en BF16/F32 |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (etiquetada como `other`) |
| Formato de pesos | safetensors (single-file para ComfyUI, `comfy_quant` nativo) |

## Arquitectura y entrenamiento

El modelo es un transformer de difusión derivado de MiniMax-H3, en concreto de la variante podada `fl2va` que sirve para condicionamiento de primer y último fotograma. Sobre ella se fusiona un delta de pesos (`ref2va` - `fl2va`) aproximado mediante SVD de rango 1024, de modo que una única partición de pesos cubre tanto el modo texto/imagen a vídeo como el modo referencia a vídeo. El resultado se convirtió a ComfyUI en `xmarre/MiniMax-H3-Pruned-Ref-Delta-Fused-r1024-ComfyUI` a partir de `diffusers-modular/MiniMax-H3-Pruned-Ref-Delta-Fused-r1024`.

El entrenamiento original de MiniMax-H3 no se detalla en la información disponible. Lo que sí se documenta es el proceso de fusión: se integra el turbo destilado FL2VA 8-step v1.0 de lightx2v (original a rango completo, redimensionado a rango 24 mediante promedio y aplicado a fuerza 1.0) y el LoRA Mystic v2.0 de Civitai (a fuerza 0.7, para suavidad de movimiento). Posteriormente se realiza una sola pasada de cuantización INT8 con ConvRot en las capas Linear pesadas, manteniendo el resto en BF16/F32, y se empaqueta todo en un único safetensors cargable con `UNETLoader` y `weight_dtype` `default`, sin loader personalizado.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) e imagen (image-to-video).
- Generación de vídeo condicionado por referencia (reference-to-video), gracias al delta de rango 1024 fusionado.
- Condicionamiento de primer y último fotograma en la misma partición de pesos.
- Generación de audio sincronizado con el vídeo (synchronized-audio-video).
- Muestreo rápido en 4 pasos gracias al turbo destilado integrado, con calidad que mejora ligeramente a 6, 8 o 25 pasos.
- Suavidad de movimiento mejorada por el LoRA Mystic v2.0 fusionado.
- Compatibilidad con atención dispersa SLA (sparse attention) mediante nodo específico.
- Soporte de técnicas de posprocesado como de-rope (dos pasadas 4+4 con oráculo de jerk) y DyRoPE (`physical_blocks` 30-49).
- Integración nativa en ComfyUI con gestión automática de carga y offloading del transformer, text encoder y VAEs.

## Casos de uso

- Generación rápida de clips de 10 segundos con audio: con 1152x640 y 243 fotogramas, una pasada de 4 pasos tarda 76 s en una RTX PRO 6000 de 96 GB, lo que permite iterar sobre prompts en cuestión de minutos.
- Prototipado de anuncios o piezas cortas: el modo 4 pasos con audio sincronizado permite producir borradores con banda sonora sin pipeline separado de audio.
- Vídeo condicionado por referencia para sustitución de personajes o productos: el delta `ref2va` fusionado permite mantener una identidad visual de referencia a lo largo del clip.
- Interpolación y control entre primer y último fotograma: útil para transiciones, animaciones de logotipos o continuidad de escenas donde se fijan los extremos.
- Refinado selectivo con de-rope 4+4: la segunda pasada solo gasta pasos en los fotogramas marcados por el oráculo de jerk, con un coste total similar a una pasada de 25 pasos (~374 s) pero con regiones retenidas más limpias.
- Despliegue en estaciones de trabajo con GPU de 96 GB: la receta completa con todo residente encaja en una RTX PRO 6000, y en tarjetas menores ComfyUI aplica offloading automático a costa de mayor latencia.
- Flujos en AMD/ROCm: la receta se desarrolló en una máquina AMD y funciona con el fork de ComfyUI ROCm de patientx, que incluye una build ROCm del nodo de atención SLA.

## Benchmarks y rendimiento

Los datos disponibles son tiempos de ejecución medidos con el mismo prompt, semilla 42, resolución 1152x640, 243 fotogramas (10 s), atención SLA y una RTX PRO 6000 de 96 GB. No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

| Pipeline | Pasos | Tiempo total |
|---|---|---|
| Referencia, pasada única | 4 | 76 s |
| De-rope 4+4 (Motion Lab) | 4 + 4 | ~374 s en frío (~65 s pasada 1, ~65 s smear + VAE encode, ~240 s pasada 2 + decode + recover) |
| De-rope 4+4 + DyRoPE (`physical_blocks` 30-49) + adaptador warm375 @1.0 | 4 + 4 | ~374 s en frío (DyRoPE y el adaptador no añaden tiempo medible) |
| Pasada única | 6 | 80 s |
| Pasada única | 8 | 103 s |
| Pasada única | 25 | 292 s |

Comparativa de memoria medida a 8 pasos con SLA: la versión fusionada alcanza 47,8 GB de pico y 42 GB residentes, frente a 68,9 GB de pico y 64 GB residentes con los LoRA apilados en vivo, con el mismo tiempo total (103 s).

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero pesa 21 GB; con todo residente en una GPU de 96 GB el pico medido es de 47,8 GB a 8 pasos. En tarjetas menores, ComfyUI carga y descarga el transformer, el text encoder y los VAEs según se necesitan, por lo que los mismos grafos funcionan más lentos; los 21 GB del fichero son el mínimo de huella de esta receta.
- GPU recomendadas: RTX PRO 6000 (96 GB) para la receta completa residente; GPUs de 48 GB o más para evitar offloading frecuente. En GPUs de 24 GB o menos el modelo funcionará con offloading intensivo.
- Cabe en GPU de consumo: sí, con offloading, aunque con latencias muy superiores. No se especifican modelos concretos de consumo en la información disponible.
- Opciones de despliegue: ComfyUI con `UNETLoader` (weight_dtype `default`), nodo de atención SLA, nodo de shift y samplers en el orden de los workflows publicados. En AMD/ROCm, fork de ComfyUI ROCm de patientx con build ROCm del nodo SLA.
- Latencia y throughput: 76 s por clip de 10 s a 4 pasos; 103 s a 8 pasos; 292 s a 25 pasos en RTX PRO 6000 de 96 GB. El de-rope 4+4 ronda los 374 s en frío.
- Ahorro de VRAM: frente a la ruta con LoRA en vivo, el fichero fusionado ahorra unos 21 GB de VRAM (copia de respaldo de pesos parcheados) y una ronda de cuantización. Fuera de `--gpu-only`, esa copia de respaldo va a RAM del sistema.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3 Fused Turbo (INT8 ConvRot) | no disponible | no disponible | 4 pasos, 76 s por clip de 10 s en RTX PRO 6000 | minimax-h3-community-license-agreement | Hugging Face (single-file ComfyUI) |
| MiniMax-H3-Pruned-Ref-Delta-Fused-r1024 (base, sin turbo) | no disponible | no disponible | requiere más pasos (no se detalla) | minimax-h3-community-license-agreement | Hugging Face (xmarre) |
| Ruta live-LoRA (base + turbo lightx2v + Mystic v2.0) | no disponible | no disponible | mismo tiempo (103 s a 8 pasos) pero 68,9 GB de pico | depende de cada componente | Hugging Face (Kijai, lightx2v) y Civitai |

No se dispone de datos de otros modelos de vídeo comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia `minimax-h3-community-license-agreement`: es una licencia comunitaria, no estándar; hay que revisar sus términos antes de cualquier uso comercial.
- El modelo es un merge de terceros: la calidad depende de la combinación de turbo y LoRA de estilo, y no hay garantía de que se comporte igual que el MiniMax-H3 original en todos los prompts.
- Riesgo de alucinación visual y artefactos propios de la difusión de vídeo, especialmente en movimiento rápido, manos, texto en escena y coherencia temporal en clips largos.
- El modo 4 pasos prioriza velocidad sobre detalle: más pasos afinan el dibujo ligeramente, aunque no cambian la banda sonora.
- La receta de de-rope y DyRoPE añade complejidad y tiempo (~374 s en frío) y depende de nodos y adaptadores externos.
- Idiomas soportados no disponibles; el comportamiento multilingüe de prompts no está documentado.
- En GPUs menores de 96 GB el offloading degrada la latencia; los tiempos publicados no son representativos de tarjetas de consumo.
- En AMD/ROCm requiere el fork de ComfyUI de patientx y su build específica del nodo SLA; no es un despliegue estándar.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es todavía inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/10e0/minimax-h3-fused-turbo-int8-convrot
- Modelo base convertido a ComfyUI: https://huggingface.co/xmarre/MiniMax-H3-Pruned-Ref-Delta-Fused-r1024-ComfyUI
- Modelo base diffusers: https://huggingface.co/diffusers-modular/MiniMax-H3-Pruned-Ref-Delta-Fused-r1024
- Modelo base Comfy-Org: https://huggingface.co/Comfy-Org/MiniMax-H3
- Modelo original: https://huggingface.co/MiniMaxAI/MiniMax-H3
- LoRA turbo de lightx2v: https://huggingface.co/lightx2v/Minimax-h3-Turbo
- LoRAs en Kijai/MiniMax-H3_comfy: https://huggingface.co/Kijai/MiniMax-H3_comfy/tree/main/loras
- LoRA Mystic v2.0 en Civitai: https://civitai.com/models/2856467
- Fork de ComfyUI ROCm: https://github.com/patientx-cfz/comfyui-rocm
