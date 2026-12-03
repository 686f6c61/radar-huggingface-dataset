# ansteinhuynh/MiniMax-H3-TextEncoder-ComfyUI-Quants

## Resumen

MiniMax-H3-TextEncoder-ComfyUI-Quants es una colección de seis compilaciones cuantizadas del codificador de texto del modelo MiniMax H3, preparadas específicamente para su uso dentro de ComfyUI. El codificador subyacente no es otro que Qwen3-VL-32B-Instruct de Qwen, reempaquetado por el autor ansteinhuynh para servir como text encoder del pipeline de generación de MiniMax H3. El objetivo del repositorio es claro: hacer que un modelo de aproximadamente 25.700 millones de parámetros quepa y funcione con velocidad razonable en una GPU de 24 GB, algo que el original en BF16 no consigue.

La relevancia de esta ficha es doble. Por un lado, documenta una práctica cada vez más común en el ecosistema open source: la cuantización quirúrgica de componentes concretos de un pipeline (en este caso el text encoder) para ajustarlos a presupuestos de VRAM concretos. Por otro, el autor publica mediciones reproducibles de error de pesos, similitud coseno, SNR y tiempos de codificación sobre una RTX 4090, lo que permite elegir el fichero con criterio en lugar de a ciegas.

El repositorio incluye tres variantes en formato safetensors (W6A8 con grupos de 32 y 16, y W4A8 con grupo 16), tres variantes GGUF (Q5_K_M, Q5_K_M Dynamic de 21 GB y Q5_K_M Dynamic de 24 GB) y referencia al fichero nvfp4 AWQ publicado por Comfy-Org. La licencia es Apache 2.0, heredada del modelo base Qwen3-VL-32B-Instruct.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL-32B-Instruct) reempaquetado como text encoder para MiniMax H3 |
| Parámetros totales | 25.753.095.920 (dato real de safetensors) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | W6A8 int8 grupo 32, W6A8 int8 grupo 16, W4A8 int8 grupo 16, GGUF Q5_K_M, GGUF Q5_K_M Dynamic (21 GB y 24 GB), nvfp4 AWQ (externo, Comfy-Org) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (int8 con activaciones convrot) y GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-VL-32B-Instruct, un transformer multimodal de la familia Qwen3-VL orientado a instrucciones. El repositorio no entrena ningún modelo nuevo: parte de los pesos BF16 del codificador de texto de MiniMax H3 (derivado de Qwen3-VL-32B-Instruct) y aplica cuantización post-entrenamiento sobre las 350 capas lineales del modelo. Las variantes int8 usan el esquema W6A8 y W4A8 con activaciones int8-convrot, un formato experimental desarrollado en el ecosistema de Kijai para MiniMax H3 que el propio autor describe como trabajo en curso.

Las variantes GGUF Q5_K_M Dynamic incorporan una innovación destacable: selección de sensibilidad por tensor basada en estadísticas reales de activación. Las capas lineales cuyo error de cuantización impacta de forma medible en la salida se promueven a Q8_0, mientras que el resto sigue la receta Q5_K_M estándar. La variante Dynamic de 24 GB promueve 158 tensores a Q8_0 y la de 21 GB promueve 118. El autor no ha encontrado otro codificador de texto H3 de clase Q5 con este enfoque y mediciones publicadas. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO, ya que el repositorio es una receta de cuantización, no una model card de entrenamiento.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del Qwen3-VL-32B-Instruct original, incluyendo razonamiento multi-paso.
- Codificación de prompts para MiniMax H3: función principal dentro de ComfyUI, convirtiendo texto en embeddings que alimentan el pipeline de generación.
- Procesamiento multimodal: al derivar de Qwen3-VL, el modelo base soporta visión, aunque el uso previsto aquí es como text encoder.
- Comprensión multilingüe limitada: la model card declara únicamente inglés como idioma soportado.
- Integración con ComfyUI: carga mediante el `CLIPLoader` estándar (tipo `minimax`) para safetensors y mediante `CLIPLoader (GGUF)` de ComfyUI-GGUF para los ficheros GGUF.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere soporte para despliegue vía Inference Endpoints de Hugging Face.
- No se documenta soporte explícito de tool calling ni de modo thinking en esta información.

## Casos de uso

- Generación de imágenes y vídeo con MiniMax H3 en ComfyUI: el caso principal. El codificador convierte el prompt del usuario en embeddings que el DiT de MiniMax H3 consume; elegir el fichero adecuado según la VRAM libre de la tarjeta determina si la generación es fluida o se degrada por thrashing.
- Estaciones de trabajo con una sola RTX 4090 (24 GB): usar `w6a8_g32` (1,19 s por prompt de 203 tokens, 21,81 GB) cuando la tarjeta está dedicada al text encoder, o `Q5_K_M_Dynamic-21G.gguf` (1,30 s, 22,89 GB de pico) cuando se necesita dejar espacio al DiT.
- Equipos con GPUs de gama alta pero VRAM ajustada (RTX 3090, 4080 Super): el fichero `w4a8_g16` (16,48 GB, 1,29 s) o el `nvfp4_awq` de Comfy-Org (15,69 GB, 0,78 s) permiten ejecutar el pipeline completo sin desbordar a RAM del sistema.
- Portabilidad entre entornos: los GGUF cargan en cualquier instalación de ComfyUI-GGUF sin operadores personalizados, lo que facilita distribuir flujos de trabajo entre máquinas con distintas configuraciones.
- Investigación sobre cuantización: el repositorio publica scripts reproducibles y métricas (relL2, coseno, SNR) sobre 350 capas lineales, lo que lo convierte en un banco de pruebas para estudiar el impacto de distintos esquemas de cuantización en un codificador de texto de 25.700 millones de parámetros.
- Despliegue en endpoints compatibles: la etiqueta `endpoints_compatible` permite servir el codificador como servicio para pipelines externos que necesiten generar embeddings de prompt para MiniMax H3.
- Evaluación comparativa de ficheros: los scripts del repositorio permiten reproducir las mediciones y validar la elección de fichero antes de comprometer un despliegue en producción.

## Benchmarks y rendimiento

El autor publica mediciones de fidelidad frente al BF16 original sobre las 350 capas lineales cuantizadas, además de tiempos de codificación para un prompt de 203 tokens en una RTX 4090. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Fichero | Formato | Tamaño (GB) | Tiempo de codificación | relL2 de pesos (menor mejor) | Coseno (mayor mejor) | SNR dB (mayor mejor) | Pico de VRAM (GB) |
|---|---|---|---|---|---|---|---|
| w6a8_g32 | W6A8 int8, grupo 32 | 21,81 | 1,19 s | 0,0234 | 0,999726 | 32,62 | no disponible |
| Q5_K_M_Dynamic-21G | GGUF Q5_K_M, 118 tensores Q8_0 | 20,91 | 1,30 s | 0,0307 | 0,999530 | 30,27 | 22,89 |
| Q5_K_M | GGUF Q5_K_M | 19,05 | 1,62 s | 0,0347 | 0,999399 | 29,20 | 21,05 |
| w4a8_g16 | W4A8 int8, grupo 16 | 16,48 | 1,29 s | 0,0732 | 0,997321 | 22,72 | 17,79 |
| nvfp4_awq (Comfy-Org) | nvfp4 AWQ | 15,69 | 0,78 s | 0,0990 | 0,99510 | 20,09 | 16,35 |
| w6a8_g16 | W6A8 int8, grupo 16 | 22,57 | 1,47 s, después 39–106 s | 0,0209 | 0,999781 | 33,58 | 23,44 |
| Q5_K_M_Dynamic-24G | GGUF Q5_K_M, 158 tensores Q8_0 | 22,48 | 14–26 s | 0,0266 | 0,999646 | 31,50 | 23,93 |

Observaciones clave del autor: el formato no determina la velocidad, lo hace el margen de VRAM. Los ficheros `w6a8_g16` y `Q5_K_M_Dynamic-24G` son los más precisos de su formato pero superan los 23,4 GB en el momento de la codificación, lo que provoca que el driver vierta pesos a RAM del sistema y el tiempo de codificación se dispare de 1,3 s a 40 s o más.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 15,69 GB (nvfp4_awq) y 23,93 GB (Q5_K_M_Dynamic-24G) según el fichero, medidos como pico durante la codificación.
- GPU recomendadas: RTX 4090 (24 GB) es la referencia usada por el autor; A100 y H100 tienen margen sobrado pero no se han medido en la información disponible.
- Cabe en GPU de consumo: sí, en RTX 4090 y presumiblemente en RTX 3090 (24 GB). En tarjetas de 16 GB solo el `nvfp4_awq` (16,35 GB de pico) se acerca al límite y probablemente requiere ajustes.
- Opciones de despliegue: ComfyUI con `CLIPLoader` estándar (tipo `minimax`) para safetensors int8 y nvfp4; ComfyUI-GGUF con `CLIPLoader (GGUF)` para los ficheros GGUF. Los pesos int8 se leen mediante `comfy-kitchen`, incluido en ComfyUI actual.
- Latencia: 0,78 s (nvfp4_awq) a 1,62 s (Q5_K_M) por prompt de 203 tokens en RTX 4090, con la excepción de los dos ficheros que desbordan VRAM (40 s o más).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-TextEncoder-ComfyUI-Quants (este) | 25.753 M | no disponible | safetensors int8, GGUF | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-32B-Instruct (base) | 32B (nominal) | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |
| Comfy-Org/MiniMax-H3 nvfp4_awq | mismo codificador | no disponible | nvfp4 AWQ | Apache 2.0 | Hugging Face (Comfy-Org) |
| Qwen2.5-VL-7B INT8-ConvRot (mismo autor) | 7B | no disponible | int8 convrot | Apache 2.0 | Hugging Face |

La comparación relevante es contra el BF16 original (que no cabe en 24 GB) y contra el nvfp4 AWQ de Comfy-Org (más rápido y pequeño, pero con 4,2 veces el error de pesos del `w6a8_g32`). El Qwen2.5-VL-7B del mismo autor sirve como alternativa de menor tamaño para pipelines que no necesiten la fidelidad del codificador de 32B.

## Limitaciones y advertencias

- Dos ficheros (`w6a8_g16` y `Q5_K_M_Dynamic-24G`) superan el presupuesto estable de VRAM de una RTX 4090 y provocan thrashing severo: la primera codificación va a velocidad completa y las siguientes tardan 40 s o más.
- Los formatos W6A8 y W4A8 se describen como "trabajo en curso" por parte de Kijai; no deben considerarse estables para producción sin validación propia.
- El modelo declara únicamente inglés como idioma soportado; el uso en castellano u otros idiomas no está garantizado.
- El repositorio es una receta de cuantización, no un modelo entrenado: no hay información sobre sesgos, alucinación o datos de entrenamiento del Qwen3-VL-32B-Instruct subyacente en esta información.
- El fichero `nvfp4_awq` no está en este repositorio sino en Comfy-Org/MiniMax-H3; los enlaces y hashes deben verificarse por separado.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene revisar los términos del modelo base Qwen3-VL-32B-Instruct y del pipeline MiniMax H3 antes de desplegar en producción.
- La reproducibilidad depende de los scripts incluidos; el autor afirma que todas las cifras son reproducibles, pero no se han verificado de forma independiente en esta información.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ansteinhuynh/MiniMax-H3-TextEncoder-ComfyUI-Quants
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Fichero nvfp4 AWQ de Comfy-Org: https://huggingface.co/Comfy-Org/MiniMax-H3/blob/main/text_encoders/qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors
- Formatos W6A8/W4A8 de Kijai: https://huggingface.co/Kijai/MiniMax-H3-experimental
- ComfyUI-GGUF: https://github.com/city96/ComfyUI-GGUF
- Qwen2.5-VL-7B INT8-ConvRot del mismo autor: https://huggingface.co/ansteinhuynh/Qwen2.5-VL-7B-Instruct-int8-convrot-comfyui
- Q-ReAlign int8 scorers: https://huggingface.co/ansteinhuynh/Q-ReAlign-int8-convrot
- ComfyUI-pyiqa-toolbox: https://github.com/AnsteinHuynh/ComfyUI-pyiqa-toolbox
