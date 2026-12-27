# mando2222/flux3-klein-tt

## Resumen

`mando2222/flux3-klein-tt` es un paquete "thin" de código y lanzador para Tenstorrent (tt-model-manager v6) que sirve el modelo de generación de imágenes `black-forest-labs/flux-3-image-klein` a través de la API de imágenes compatible con OpenAI de vLLM-Omni. El repositorio no contiene pesos: solo código de despliegue, perfiles de ejecución y configuración para ejecutar el pipeline completo (text encoder, DiT, VAE encoder y decoder) en ttnn sobre hardware Tenstorrent Blackhole (p150a).

El autor del paquete es `mando2222`, mientras que el modelo base original pertenece a Black Forest Labs. La relevancia de este bundle es su valor como receta reproducible de despliegue de FLUX 3 Klein sobre aceleradores Tenstorrent con perfiles de 1 o 2 tarjetas p150a, incluyendo soporte para LoRAs, cajas de layout y reescalado/upsampling opcional del prompt.

El pipeline es text-to-image, con capacidades de edición sobre hasta 10 imágenes de referencia y tamaños de salida desde 512x512 hasta 2048x2048 (o hasta relaciones 6:1 en configuración de dos tarjetas).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base FLUX 3 Klein: DiT con text encoder Qwen3-VL-4B-Instruct; detalles internos no disponibles en la información proporcionada) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (se menciona ejecución en bf16) |
| Idiomas soportados | no disponible |
| Licencia | flux-kommunity-license (FLUX Kommunity License, licencia "other") |
| Formato de pesos | no incluidos en el repo (pesos gestionados externamente; LoRAs en `.safetensors`) |

## Arquitectura y entrenamiento

El paquete desplegado corresponde a FLUX 3 Klein, cuyo pipeline comprende un text encoder (Qwen3-VL-4B-Instruct, Apache-2.0), un DiT y un VAE encoder/decoder, todos ejecutados en ttnn sobre Tenstorrent Blackhole. En la edición, las imágenes de referencia reciben una proyección de entrada propia y pasan por 5 bloques tempranos del DiT antes de unirse a los bloques conjuntos, tal como en el DiT de BFL. Los pesos se mantienen en bf16.

En la configuración de dos tarjetas `p150x2`, el DiT usa paralelismo tensorial sobre una malla 1x2 y el decoder VAE se divide por filas. La tarjeta única `p150` usa una malla 1x1 con los mismos pesos bf16, a aproximadamente la mitad de velocidad.

No se proporcionan detalles sobre el número de tokens de entrenamiento, composición del dataset ni si el entrenamiento de FLUX 3 Klein incluyó RLHF o DPO. Como innovación aplicativa destacable del bundle, está la integración de LoRAs por petición: se fusionan en los pesos del DiT, por lo que una vez cargadas no añaden coste por imagen; cambiar el conjunto de LoRAs entre peticiones obliga a re-fusionar y re-subir los bloques modificados (13-16 s medidos con un perfil `p150`).

## Capacidades

- Generación de imagen a partir de texto (`/v1/images/generations`), con tamaños cuyos lados son múltiplos de 16; probado de 512x512 a 2048x2048 y relaciones hasta 6:1 (3072x512, 512x3072) en dos tarjetas; hasta 2048x2048 en una.
- Edición de imágenes (`/v1/images/edits`) con 1-10 imágenes de referencia; una referencia se ajusta bajo 4 MP y se rellena por reflexión a la rejilla de 16 px; varias referencias se limitan cada una a 1 MP. Con `size=auto` la salida adopta el tamaño de la primera referencia.
- Cajas de layout mediante `extra_args.boxes` en generación (formato BFL: `[{"id", "desc", "bbox": [y_min, x_min, y_max, x_max]}]` en 0-1) y, en edición, `{"id", "desc", "from": "ref_image_0" | "target", "src_bbox", "tgt_bbox"}`; también admite la tabla de captions de BFL anexada al prompt (`<caption> [rows]` en lienzo 0-1000).
- Prompt upsampling opcional (desactivado por defecto) delegando en cualquier servidor de chat compatible con OpenAI configurado mediante `FLUX3_PROMPT_URL`, con `FLUX3_PROMPT_MODEL`, `FLUX3_PROMPT_KEY` y `FLUX3_PROMPT_TIMEOUT` como variables opcionales; requiere un modelo con capacidad de visión para ediciones. Cada petición se puede marcar con `extra_args.upsample: false`.
- Soporte de LoRAs en número arbitrario, tanto al arrancar como por petición: formatos BFL-native (ComfyUI, ai-toolkit), diffusers/PEFT y kohya (`lora_down`/`lora_up` con `.alpha`, `qkv` fusionado dividido en q/k/v). No soporta LoKr, LoHa, DoRA, LoRAs de convolución ni checkpoints completos; los LoRAs de text encoder se omiten con un aviso.
- Carga de LoRAs desde nombre de LoRA en lanzamiento, archivo `.safetensors`, directorio, repo de Hugging Face o URL `http(s)://` (con caché `TT_LORA_URL_CACHE`, por defecto `~/.cache/tt-lora`); controles de seguridad mediante `TT_LORA_DIRS`, `TT_LORA_HF=0`, `TT_LORA_URLS=0`, `TT_LORA_MAX_MB` (2048 por defecto), `CIVITAI_TOKEN` y `HF_TOKEN`.
- API compatible con OpenAI en el puerto `localhost:20000`, con despliegue mediante `tt-model pull` y `tt-model serve` con perfiles `p150x2` (dos tarjetas, por defecto) o `p150` (una tarjeta).
- Capacidades multilingües, de código y de razonamiento: no disponibles (el pipeline es text-to-image).

## Casos de uso

- Generación de imágenes en producción sobre hardware Tenstorrent: desplegar el bundle con `tt-model serve` en configuración `p150x2` y exponer `/v1/images/generations` para servir solicitudes de creación de imágenes a un tamaño fijo como 1024x1024, aprovechando la compatibilidad con OpenAI para integrarlo en clientes existentes.
- Edición de imagen con múltiples referencias: usar `/v1/images/edits` con hasta 10 referencias para tareas como cambiar color de ropa, añadir objetos o componer escenas; la salida puede conservarse al tamaño de la primera referencia con `size=auto`.
- Control de composición por layout: llamar a `/v1/images/generations` con `extra_args.boxes` para situar objetos en una escena con cajas normalizadas, útil en generación publicitaria o edición con maquetación controlada.
- Aplicación de estilos personalizados mediante LoRAs: cargar LoRAs de estilo (por ejemplo, `diffusers-modular/flux3-tarot-lora` con escala 0,8) por petición en el campo `lora`, teniendo en cuenta que cambiar el conjunto obliga a re-fusionar y re-subir los bloques modificados; los LoRAs fijos al arrancar no consumen tiempo por imagen.
- Sistemas de edición asistida con prompts detallados: activar `FLUX3_PROMPT_URL` apuntando a un servidor de chat compatible con OpenAI (con modelo de visión para ediciones) para que el servidor amplíe automáticamente los prompts antes de generar, replicando el upsampler de 9B que BFL usa en producción.
- Generación en escenarios con límites de infraestructura: en despliegues con una sola tarjeta Tenstorrent `p150`, usar `--profile p150` para servir hasta 2048x2048, asumiendo aproximadamente la mitad de velocidad respecto a la configuración de dos tarjetas.
- Experimentación e investigación en modelos de imagen: probar combinaciones de cajas de layout, captions `<caption> [rows]` y múltiples referencias en un entorno reproducible sobre ttnn, con supervisión del caption resultante registrado por el servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tarjeta única (perfil `p150`): una p150a, malla 1x1, pesos bf16; aproximadamente la mitad de velocidad que el perfil de dos tarjetas. Procesado de imágenes hasta 2048x2048.
- Dos tarjetas (perfil `p150x2`, por defecto): dos p150a en malla 1x2, con paralelismo tensorial en el DiT y decoder VAE dividido por filas. Procesado de tamaños hasta 2048x2048 y relaciones hasta 6:1 (3072x512, 512x3072).
- VRAM estimada para inferencia: no disponible.
- GPUs consumer recomendadas (RTX 4090, etc.): no disponible; el bundle está orientado a aceleradores Tenstorrent Blackhole, no a GPU de usuario.
- Opciones de despliegue: tt-model-manager v6 (`tt-model pull` / `tt-model serve`) y vLLM-Omni para la API de imágenes compatible con OpenAI. No se mencionan vLLM estándar, llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo se reporta que los LoRAs de lanzamiento no añaden coste por imagen, y que cambiar el conjunto de LoRAs por petición implica 13-16 s de re-fusión y re-subida medidos en una p150.

## Comparativa con modelos similares

No disponible.

## Limitaciones y advertencias

- Licencia: FLUX Kommunity License. Permite uso no comercial y, para usuarios cualificados (`Qualifying Users`) bajo su límite de ingresos, salida comercial; debe revisarse antes de cualquier otro uso. Los pesos del modelo base están gated en la página de Hugging Face y requieren aceptar la licencia con la cuenta que los descargue.
- El repositorio no contiene pesos; su utilidad depende del modelo base `black-forest-labs/flux-3-image-klein` y del acuerdo de licencia correspondiente.
- Requiere hardware Tenstorrent Blackhole (una o dos p150a); no es ejecutable directamente sobre GPU convencional según la información disponible.
- Tamaños de salida restringidos: lados múltiplos de 16; en una sola tarjeta el máximo probado es 2048x2048, en dos hasta relaciones 6:1.
- Edición: las referencias se recortan y rellenan según las reglas de BFL (una referencia bajo 4 MP; varias, cada una bajo 1 MP), por lo que detalles finos podrían no conservarse.
- LoRAs no soportados: LoKr, LoHa, DoRA, LoRAs de convolución y checkpoints completos (se rechazan con mensaje); los LoRAs de text encoder se omiten con aviso.
- Cambiar el conjunto de LoRAs entre peticiones introduce una penalización de 13-16 s en una p150, lo que puede afectar la latencia en flujos interactivos.
- Por defecto, el prompt no se reescala; si el modelo se entrenó con captions completos, enviar prompts cortos puede degradar la calidad hasta configurar `FLUX3_PROMPT_URL` con un servidor compatible con OpenAI y un modelo con visión para ediciones.
- Sesgos conocidos y riesgo de alucinación a nivel de imagen: no disponibles.
- Idiomas soportados: no disponible.

## Enlaces

- [Repositorio Hugging Face: mando2222/flux3-klein-tt](https://huggingface.co/mando2222/flux3-klein-tt)
- [Modelo base: black-forest-labs/flux-3-image-klein](https://huggingface.co/black-forest-labs/flux-3-image-klein)
- [Licencia FLUX Kommunity](https://huggingface.co/black-forest-labs/flux-3-image-klein/blob/main/LICENSE.md)
- [Text encoder: Qwen/Qwen3-VL-4B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct)
