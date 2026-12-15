# elf00213/Qwen3-VL-32B-Ultra-Heretic-H3-ComfyUI-INT8-ConvRot

## Resumen

Qwen3-VL-32B-Ultra-Heretic-H3-ComfyUI-INT8-ConvRot es un repositorio de checkpoints parciales derivado de `llmfan46/Qwen3-VL-32B-Instruct-ultra-uncensored-heretic`, un fine-tune "abliterated" (sin censura) del modelo multimodal Qwen3-VL-32B-Instruct de Alibaba. Lo publica el usuario elf00213 y no es un modelo completo utilizable de forma independiente, sino un conjunto de piezas divididas por capas para el ecosistema ComfyUI: un encoder de condicionamiento H3 (capas 0-49 mas la torre de vision) y "colas" de generacion opcionales (capas 50-63, norma final y LM head).

La relevancia de este checkpoint reside en su formato: incluye variantes BF16 e INT8 con cuantizacion ConvRot (group size 256) pensadas para reducir el peso del encoder de 47,97 GiB a 24,55 GiB, ademas de una cola NVFP4/AWQ de 5,4 GB para GPUs con soporte de FP4. El modelo base Qwen3-VL-32B es un transformer multimodal de 32.000 millones de parametros con capacidades de imagen-texto, pero este repositorio solo distribuye un subconjunto de sus pesos y requiere nodos personalizados de ComfyUI para funcionar.

La licencia declarada es Apache 2.0 y el idioma soportado es ingles. El repositorio ocupa 128,9 GB en total y no presenta descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL), dividido en encoder H3 (capas 0-49 + vision tower) y colas de generacion (capas 50-63 + norm + LM head) |
| Parametros totales | 32B (modelo base Qwen3-VL-32B); el repo distribuye solo subconjuntos |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16, INT8 ConvRot (group size 256), NVFP4/AWQ (solo cola Instruct) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (ComfyUI checkpoints, no repositorio Transformers completo) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-VL-32B-Instruct, un transformer multimodal de 32.000 millones de parametros de Alibaba, sobre el que se aplico un proceso de "abliteration" y fine-tune sin censura por parte de llmfan46. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO en el fine-tune heretic.

La peculiaridad tecnica de este repositorio es la division por capas para el flujo H3 de ComfyUI: el encoder de condicionamiento contiene el embedding, las capas de lenguaje 0-49 y la torre de vision completa, omitiendo deliberadamente las capas 50-63, la norma final y el LM head. Las colas de generacion contienen esas capas 50-63, la norma final y el LM head, y se cargan temporalmente durante la generacion para luego descargarse. La cuantizacion ConvRot aplica matrices INT8 row-wise con group size 256 sobre las capas de lenguaje, manteniendo en BF16 la torre de vision y todas las normas (551 tensores en BF16 en el encoder INT8). La cola NVFP4/AWQ usa FP4 con norma y LM head en BF16.

## Capacidades

- Generacion de texto y vision-language (image-text-to-text) mediante el nodo standalone H3 Qwen VL Generate Text.
- Procesamiento de imagenes: la torre de vision completa se incluye en el encoder de condicionamiento.
- Mejora de prompts (H3 Prompt Enhancer) usando la cola de generacion opcional.
- Generacion sin censura por el proceso de abliteration del modelo base heretic.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion local de texto y vision-language en ComfyUI: el encoder H3 0-49 junto con una cola 50-63 permite usar Qwen3-VL-32B como generador generalista dentro de un flujo ComfyUI, sin necesidad del nodo separado de prompt-guide.
- Mejora automatica de prompts para pipelines de difusion: el nodo H3 Prompt Enhancer consume la cola de generacion para reescribir prompts de usuario antes de pasarlos a un modelo de imagen, aprovechando las capacidades de comprension del modelo base.
- Despliegue con restricciones de VRAM: la variante INT8 ConvRot del encoder reduce el peso de 47,97 GiB a 24,55 GiB, lo que permite cargar el condicionamiento en GPUs de 32-48 GB donde la version BF16 no cabe.
- Flujos con GPUs Blackwell o con soporte FP4: la cola NVFP4/AWQ de 5,4 GB reduce el coste de la fase de generacion en hardware compatible con FP4.
- Investigacion sobre modelos abliterated: el checkpoint heretic permite estudiar el comportamiento de un Qwen3-VL-32B sin las restricciones de seguridad del modelo Instruct original, en entornos controlados.
- Integracion en pipelines de generacion multimodal con control de memoria: la carga temporal de la cola y su descarga posterior permiten mantener el encoder residente mientras se alterna entre distintas colas (Ultra Heretic, Instruct, BF16, INT8, NVFP4).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para el encoder BF16: 47,97 GiB (51.506.295.440 bytes), lo que exige GPUs de 80 GB o configuraciones multi-GPU.
- VRAM para el encoder INT8 ConvRot: 24,55 GiB (26.363.476.151 bytes), cabe en GPUs de 32 GB o superiores.
- VRAM para la cola de generacion: 7,09 GiB en INT8 ConvRot, 14,16 GiB en BF16, 5,03 GiB en NVFP4/AWQ.
- GPU recomendadas: A100 80 GB o H100 para BF16; RTX 5090, A6000 o GPUs de 32-48 GB para INT8 ConvRot; hardware con soporte FP4 para la cola NVFP4.
- Cabe en consumer GPU: la variante INT8 ConvRot del encoder (24,55 GiB) entra en RTX 4090 de 24 GB solo de forma muy ajustada; la cola INT8 (7,09 GiB) y la NVFP4 (5,03 GiB) si caben en consumer GPU.
- Opciones de despliegue: ComfyUI con `CLIPLoader` y el nodo `H3 Qwen VL Generation Tail Loader`; generacion standalone mediante `ethanfel/ComfyUI-H3-Qwen3VL-TextGen`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-VL-32B-Ultra-Heretic-H3-ComfyUI-INT8-ConvRot | 32B (subconjuntos) | no disponible | apache-2.0 | ComfyUI (repo parcial) | Checkpoint dividido en encoder 0-49 y colas 50-63; cuantizacion ConvRot y NVFP4 |
| llmfan46/Qwen3-VL-32B-Instruct-ultra-uncensored-heretic (modelo base) | 32B | no disponible | no disponible | Hugging Face | Modelo completo sin censura del que derivan estos checkpoints |
| Qwen3-VL-32B-Instruct (modelo original) | 32B | no disponible | no disponible | Hugging Face | Version oficial de Alibaba con restricciones de seguridad |

## Limitaciones y advertencias

- El repositorio no contiene un modelo completo: el encoder omite las capas 50-63, la norma final y el LM head, y las colas no son CLIPs independientes. No funciona con `transformers` sin los nodos personalizados de ComfyUI.
- Es un modelo "abliterated" y "uncensored": se ha eliminado la censura del modelo base, por lo que puede generar contenido sensible sin las salvaguardas del Qwen3-VL-32B-Instruct original.
- Idioma limitado al ingles; no se declara soporte para castellano ni otros idiomas.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad del fine-tune heretic.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el proceso de abliteration puede afectar al cumplimiento de las politicas de uso del modelo original de Alibaba.
- Requiere una version actual de ComfyUI con la dependencia fijada `comfy-kitchen`; la compatibilidad con versiones anteriores no esta garantizada.
- La cuantizacion ConvRot INT8 con group size 256 puede introducir degradacion de calidad frente al BF16, especialmente en tareas de vision.
- El repo ocupa 128,9 GB en total, lo que exige espacio de almacenamiento considerable aunque solo se descarguen algunos ficheros.

## Enlaces

- [Hugging Face: elf00213/Qwen3-VL-32B-Ultra-Heretic-H3-ComfyUI-INT8-ConvRot](https://huggingface.co/elf00213/Qwen3-VL-32B-Ultra-Heretic-H3-ComfyUI-INT8-ConvRot)
- [Modelo base: llmfan46/Qwen3-VL-32B-Instruct-ultra-uncensored-heretic](https://huggingface.co/llmfan46/Qwen3-VL-32B-Instruct-ultra-uncensored-heretic)
- [Repositorio ComfyUI-H3-Qwen3VL-TextGen](https://github.com/ethanfel/ComfyUI-H3-Qwen3VL-TextGen)
