# dxcvzvzxcv/radiance-noctq-v4-uncensored-fp8

## Resumen

Radiance NoctQ V4 Uncensored FP8 es un contenedor `.rad` de un solo archivo para el motor de inferencia radiance (orientado a GPU AMD RDNA4 con ROCm), que empaqueta el fine-tune Noct Q V4 de Noctaluna sobre el transformer de difusion de Qwen-Image 2.1, junto con la red de condicionamiento Qwen3-VL-8B y el VAE originales. El modelo base es un text-to-image de la familia Qwen-Image 2.1 que, segun la model card del autor, genera contenido explicito sin necesidad de LoRA; este contenedor lo reencuadra en FP8 E4M3 por bloques de 128x128 para reducir el peso a 16,08 GiB.

El contenedor expone un servidor compatible con la Images API de OpenAI (`/v1/images/generations` y `/v1/images/edits`), soporta edicion con hasta 10 imagenes de referencia y mascara, y esta pensado para despliegues en dos tarjetas Radeon AI PRO R9700 con tensor parallelism. Su relevancia es acotada: es un artefacto muy especifico de cuantizacion y empaquetado para un motor concreto, no un modelo nuevo, y su licencia Qwen Research restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) de Qwen-Image 2.1 con red de condicionamiento Qwen3-VL-8B y VAE; contenedor radiance `.rad` |
| Parametros totales | no disponible (peso del archivo: 16,08 GiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 E4M3 por bloque 128x128 con escalas bf16 en los linears del transformer y de la red de condicionamiento; torre de vision, linears pequenos, norms y VAE en bf16 |
| Idiomas soportados | no disponible (prompts de texto; la card no detalla idiomas) |
| Licencia | Qwen Research License Agreement (no comercial), heredada de Qwen-Image 2.1 |
| Formato de pesos | `.rad` (contenedor radiance); el fine-tune original se publica como `int8_tensorwise` + ConvRot de ComfyUI y bf16 en Civitai |

## Arquitectura y entrenamiento

El modelo es un text-to-image basado en el transformer de difusion de Qwen-Image 2.1, con una red de condicionamiento Qwen3-VL-8B que procesa el prompt y un VAE que decodifica las imagenes. Noct Q V4 modifica, respecto a Qwen/Qwen-Image-2.1, unicamente los bloques 0-15 del transformer de difusion en sus seis linears (q, k, v, out, gate/up y down), con un cambio de aproximadamente el 1,1 % de su norma. Los bloques 16-31, el resto de tensores del transformer, la red de condicionamiento y el VAE son los del modelo stock.

El proceso de conversion parte del archivo `int8_tensorwise` + ConvRot de ComfyUI: se decodifica la rotacion Hadamard normalizada de orden 256 y el int8 por fila, se sustituyen los bloques 0-15 por los de Noct Q y los bloques 16-31 se toman del checkpoint bf16 stock (re-cuantizar los pesos stock reproduce los codigos de los bloques no tocados). Despues se aplica una receta FP8 (`qwen-image-2.1-fp8.recipe`) que cuantiza a FP8 E4M3 por bloques de 128x128 los linears `attn_qkv`, `attn_output`, `ffn_gate_up` y `ffn_down` tanto del transformer como de la red de condicionamiento, y castea el VAE a bf16. No hay datos publicados sobre el dataset de entrenamiento del fine-tune, el numero de tokens ni si se uso RLHF o DPO.

## Capacidades

- Generacion de imagenes text-to-image a partir de prompts de texto.
- Edicion de imagenes con 1 a 10 imagenes de referencia y mascara opcional.
- Control de generacion: `n`, `size` (`WxH` o `auto` = 2048x2048), `seed`, `negative_prompt` con `true_cfg_scale`, `background: transparent` y streaming con `partial_images`.
- Generacion de contenido explicito y NSFW sin LoRA, segun la model card del autor (solo para adultos).
- Servidor compatible con la Images API de OpenAI: `POST /v1/images/generations` y `POST /v1/images/edits`, con respuesta en `b64_json` (png, jpeg o webp); `response_format: url` no esta soportado.
- Ejecucion distribuida con tensor parallelism (`--tp 2`) y all-reduce comprimido a 6 bits (`--tp-wire wht6`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni audio.

## Casos de uso

- Generacion de imagenes por API en produccion: el servidor expone `/v1/images/generations` con parametros compatibles con el SDK de OpenAI (`n`, `size`, `seed`, `negative_prompt`), lo que permite integrarlo en pipelines existentes sin adaptadores propios.
- Edicion de imagenes con mascara: `/v1/images/edits` acepta de 1 a 10 imagenes de referencia y una mascara, adecuado para flujos de retoque, inpainting o composicion por lotes.
- Creacion de contenido artistico para adultos: el fine-tune genera escenas explicitas sin LoRA adicional, orientado a estudios y plataformas con verificacion de edad.
- Prototipado en hardware AMD RDNA4: al ser un contenedor `.rad` para radiance con ROCm, sirve para evaluar generacion de imagenes de alta resolucion (hasta 2048x2048) en GPUs Radeon AI PRO R9700 sin pasar por CUDA.
- Generacion de fondos transparentes: la opcion `background: transparent` permite producir assets con canal alfa para interfaces y composicion.
- Investigacion sobre cuantizacion FP8 en modelos de difusion: el repositorio incluye `decode_noctq.py` y la receta FP8, utiles para reproducir y comparar el efecto de la cuantizacion por bloques en el transformer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta cifras de latencia en dos Radeon AI PRO R9700 con `--tp-wire wht6`: 55,3 s a 2048x2048 y 40 pasos, 5,2 s a 1024x1024 y 20 pasos, y 6,6 s para una edicion a 1024x1024, con la misma velocidad que el modelo stock.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el archivo pesa 16,08 GiB, por lo que el despliegue documentado usa dos tarjetas (tensor parallelism con `--tp 2`).
- GPU recomendadas: Radeon AI PRO R9700 (RDNA4) con ROCm; el motor radiance esta orientado a AMD RDNA4.
- Compatibilidad con GPU de consumo: no disponible; no se documenta ejecucion en una sola GPU de consumo.
- Software necesario: radiance compilado desde `main` posterior a la version 1.5.0 (el soporte de Qwen-Image no esta en 1.5.0).
- Opciones de despliegue: servidor radiance con `--tp 2 --tp-wire wht6 --host 0.0.0.0 --port 8000`; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 55,3 s a 2048x2048 y 40 pasos; 5,2 s a 1024x1024 y 20 pasos; 6,6 s para una edicion a 1024x1024 (dos Radeon AI PRO R9700, `--tp-wire wht6`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Radiance NoctQ V4 Uncensored FP8 | no disponible (16,08 GiB en FP8) | no disponible | 55,3 s a 2048x2048 y 40 pasos en 2x R9700 | Qwen Research (no comercial) | Contenedor `.rad` en Hugging Face |
| Qwen-Image 2.1 (stock) | no disponible | no disponible | Misma velocidad segun la card | Qwen Research (no comercial) | Checkpoint oficial en Hugging Face |
| Noct Q V4 (Noctaluna) | no disponible | no disponible | no disponible | Qwen Research (no comercial) | `int8_tensorwise` + ConvRot en Hugging Face; bf16 en Civitai |

## Limitaciones y advertencias

- Licencia Qwen Research License Agreement: uso no comercial; cualquier despliegue comercial requiere revisar los terminos.
- Contenido para adultos: el modelo genera desnudos y escenas explicitas; la card advierte que es solo para adultos y esta etiquetado como `not-for-all-audiences`.
- Sesgos y alucinaciones: no hay informacion publicada sobre sesgos del fine-tune ni sobre fidelidad de prompts.
- Dependencia de software: requiere radiance posterior a 1.5.0; no funciona con la version 1.5.0 ni con motores CUDA habituales.
- Restricciones de la API: `response_format: url` no esta soportado; las respuestas son siempre `b64_json`.
- Idiomas y contexto: no se documentan idiomas soportados ni longitud de contexto.
- Ajustes recomendados: la card de Noct Q recomienda 25 pasos con guidance 3 y prompt negativo, frente a los 40 pasos por defecto del contenedor.

## Enlaces

- Hugging Face: https://huggingface.co/dxcvzvzxcv/radiance-noctq-v4-uncensored-fp8
- Modelo base: https://huggingface.co/Noctaluna/Noct-Q-Uncensored-Qwen-Image-2.1
- Modelo stock: https://huggingface.co/Qwen/Qwen-Image-2.1
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
