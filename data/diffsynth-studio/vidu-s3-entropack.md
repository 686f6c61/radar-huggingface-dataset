# DiffSynth-Studio/Vidu-S3-EntroPack

## Resumen

Vidu-S3-EntroPack es un paquete de pesos cuantizados y podados de forma "lossless" para los modelos Vidu-S3 Mini en sus variantes Avatar y Editing, distribuido por DiffSynth-Studio sobre el modelo base GensPI/Vidu-S3. No es un modelo de lenguaje, sino un conjunto de checkpoints de un modelo de generacion y edicion de video que se ejecuta mediante DiffSynth-Studio y ComfyUI (via DiffSynth-ComfyUI), con workflows listos para usar incluidos en el repositorio.

El objetivo del paquete es reducir la huella de memoria de la inferencia hasta el limite de tarjetas de 24 GB y 12 GB de VRAM para generar videos de 10 segundos. La poda elimina de forma exacta la rama de modulacion AdaLN (precomputada en tablas de consulta al usar un calendario de muestreo fijo), y la cuantizacion mixta int8 con distintos bits por parametro (bpp) se combina con compresion del cache KV en 4 bits y prefetch por capas para dispositivos de 12 GB.

El repositorio ocupa 122.0 GB y contiene los backbones y refiners de Avatar y Editing en varias configuraciones (bf16 podado, int8 6.5bpp, int8 4bpp/5bpp, refiners en 5 y 8 bits, text encoder en 8bpp), junto con codigo de ejemplo y videos de salida. Es relevante porque demuestra que la generacion de video de 10 segundos puede caber en GPUs de consumo de 24 GB y 12 GB con cuantizacion agresiva y gestion de memoria por capas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para generacion y edicion de video (Vidu-S3 Mini), con backbone y refiner separados; no disponible el detalle interno (transformer, DiT, etc.) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (ventana de generacion de 10 s de video) |
| Tipos de cuantizacion | bf16 podado (16.0 bpp); int8 mixto 6.5 bpp (qkv 7 bpp, caption/IO 7.5 bpp); int8 4 bpp en ruta de computo + 5 bpp en caption/IO; refiner W8A8 (8.50 bpp); refiner int8 5 bpp; text encoder 8 bpp; cache KV comprimido en 4 bits (EntroPack) |
| Idiomas soportados | No disponibles |
| Licencia | vidu-s3-community (licencia "other" en Hugging Face) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe Vidu-S3 Mini con un esquema de backbone y refiner separados, en cuatro variantes Mini (Avatar y Editing, cada una con backbone y refiner). El muestreo usa un calendario fijo, lo que permite precomputar la modulacion AdaLN en tablas de consulta y eliminar las proyecciones AdaLN sin perdida de calidad; esa poda reduce el backbone de Avatar de 35.8 GiB a 26.7 GiB y el de Editing de 23.8 GiB a 17.7 GiB en bf16, y los refiners W8A8 de 15.6 GiB a 9.5 GiB y de 7.9 GiB a 4.8 GiB respectivamente.

Sobre esa base podada, la cuantizacion se aplica de forma granular: el backbone de Avatar se cuantiza a ~6.5 bits por parametro (qkv a 7 bpp, caption/IO a 7.5 bpp) o a 4 bpp en la ruta de computo con 5 bpp en caption/IO, y el backbone de Editing a int8. Para los escenarios de 12 GB se anaden un text encoder de 8 bits, un refiner de 5 bits, compresion del cache KV a 4 bits (EntroPack) y prefetch por capas con `DIFFSYNTH_PREFETCH_DEPTH=1`, `DIFFSYNTH_PREFETCH_MIN_BYTES=0` y `vram_limit=6`, de modo que las capas que superan el limite permanecen en CPU y se transfieren capa a capa en un stream dedicado solapado con el computo. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de video de 10 segundos en la variante Avatar, a resoluciones de ejemplo de 688x384.
- Edicion de video de 10 segundos en la variante Editing, a resoluciones de ejemplo de 624x416.
- Ejecucion en GPUs de 24 GB (Avatar con cuantizacion 6.5bpp, Editing en bf16 podado o int8) y de 12 GB (Avatar y Editing con cache KV en 4 bits, TE de 8 bits y prefetch por capas).
- Integracion con DiffSynth-Studio mediante scripts de ejemplo (`codes/avatar_24gb.py`, `codes/editing_24gb.py`, `codes/avatar_12gb.py`, `codes/editing_12gb.py`).
- Integracion con ComfyUI a traves de DiffSynth-ComfyUI, con workflows JSON incluidos para Avatar y Editing.
- Salida pixel-identica a la ejecucion sin reduccion de VRAM en el escenario de 12 GB de Avatar (segun la model card).
- No se mencionan capacidades de texto, razonamiento, codigo, tool calling, agentes ni multilingues: el modelo es exclusivamente de video.

## Casos de uso

- Generacion de clips de 10 segundos en una RTX 4090 o GPU de 24 GB: usar `avatar_mini_int8_6.5bpp.safetensors` con `codes/avatar_24gb.py`, que alcanza un pico de 23.63 GiB y 100.6 s por video a 688x384.
- Generacion de video en un portatil o estacion con GPU de 12 GB: usar la configuracion de 12 GB de Avatar (int8 4bpp/5bpp, refiner 5 bits, TE 8 bits, KV 4 bits, prefetch con `vram_limit=6`), pico de 11.83 GiB y 126.1 s por video.
- Edicion de video en 24 GB: usar `editing_mini_int8.safetensors` con `codes/editing_24gb.py`, pico de 17.31 GiB y 116.4 s a 624x416, aproximadamente un 7% mas rapido que bf16 podado.
- Edicion de video en 12 GB: usar backbone int8, refiner podado, TE 8 bits y KV en 4 bits, con pico de 11.12 GiB y 125.6 s.
- Prototipado visual en ComfyUI: cargar los workflows `general_vidu_s3_mini_avatar_entropack.json` y `general_vidu_s3_mini_editing_entropack.json` para iterar sobre prompts y ediciones sin escribir codigo.
- Despliegue en entornos con memoria limitada compartida: combinar el prefetch por capas (`vram_limit=6`) con la version bf16 podada o int8 para mantener el pico por debajo de un umbral fijo y dejar el resto del modelo en CPU.
- Evaluacion comparativa de fidelidad de cuantizacion: los PSNR reportados frente a bf16 podado (24.81 dB en Avatar 24 GB; 37.45 dB en Editing 24 GB; 20.85 dB y 37.15 dB en los escenarios de 12 GB) permiten validar si la cuantizacion es aceptable para un caso de uso antes de adoptarla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni equivalentes) en la informacion disponible para este modelo de video. Los unicos datos numericos son de memoria, tiempo de generacion y fidelidad frente a bf16 podado:

| Escenario (video de 10 s) | Tamano del backbone | Pico de VRAM | Tiempo de generacion | PSNR frente a bf16 podado |
|---|---|---|---|---|
| Avatar bf16 podado (688x384) | 26.72 GiB | 37.59 GiB | 109.5 s | referencia |
| Avatar cuantizado int8 6.5bpp (24 GB) | 11.28 GiB | 23.63 GiB | 100.6 s | 24.81 dB |
| Avatar 12 GB (int8 4bpp/5bpp + refiner 5-bit + TE 8-bit + KV 4-bit + prefetch) | 6.94 GiB | 11.83 GiB | 126.1 s | 20.85 dB |
| Editing bf16 podado (624x416) | 17.73 GiB | 22.01 GiB | 125.0 s | referencia |
| Editing int8 (24 GB) | 8.90 GiB | 17.31 GiB | 116.4 s | 37.45 dB |
| Editing 12 GB (int8 + refiner podado + TE 8-bit + KV 4-bit) | 8.90 GiB | 11.12 GiB | 125.6 s | 37.15 dB |

## Requisitos de hardware

- VRAM: entre 11.12 GiB (Editing en 12 GB) y 37.59 GiB (Avatar bf16 podado). La configuracion recomendada para 24 GB es Avatar int8 6.5bpp (23.63 GiB) y Editing int8 (17.31 GiB); para 12 GB, las configuraciones con prefetch por capas y KV en 4 bits.
- GPU recomendadas: cualquier GPU con 24 GB (por ejemplo RTX 4090) para Avatar int8 6.5bpp y Editing int8; GPU de 12 GB para las configuraciones de 12 GB; para Avatar bf16 podado y Editing bf16 podado se necesita un dispositivo de 40 GB o superior (pico medido de 37.59 GiB y 22.01 GiB respectivamente).
- GPU de consumo: si cabe en GPUs de 24 GB y de 12 GB con las configuraciones cuantizadas descritas; no se detalla compatibilidad con GPUs por debajo de 12 GB.
- Opciones de despliegue: DiffSynth-Studio (scripts Python incluidos) y ComfyUI mediante DiffSynth-ComfyUI (workflows JSON incluidos). La model card no menciona vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: tiempos por video de 10 s de 100.6 s a 126.1 s entre configuraciones; la model card indica que Avatar cuantizado 6.5bpp es ~8% mas rapido que bf16 podado y Editing int8 ~7% mas rapido.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada; no se indican especificaciones de alternativas de generacion o edicion de video de la misma categoria.

| Modelo | Parametros | Contexto / duracion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vidu-S3-EntroPack (Avatar/Editing Mini) | no disponible | 10 s de video | sin benchmarks de calidad; PSNR frente a bf16 podado entre 20.85 dB y 37.45 dB | vidu-s3-community | Hugging Face (DiffSynth-Studio/Vidu-S3-EntroPack) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia "vidu-s3-community" (campo `license: other`): hay que revisar sus terminos antes de cualquier uso comercial; la model card no detalla restricciones.
- La cuantizacion agresiva degrada la fidelidad: 24.81 dB en Avatar 24 GB y 20.85 dB en Avatar 12 GB frente a bf16 podado, lo que puede afectar a la calidad visual percibida.
- Las configuraciones de 12 GB dependen de flags concretos (`DIFFSYNTH_PREFETCH_DEPTH=1`, `DIFFSYNTH_PREFETCH_MIN_BYTES=0`, `vram_limit=6`); mal configurados, la inferencia puede exceder la VRAM disponible.
- Los picos de memoria citados corresponden a resoluciones concretas (688x384 en Avatar, 624x416 en Editing) y a videos de 10 s; otras resoluciones o duraciones pueden cambiar los requisitos.
- No se ofrecen datos de parametros, idiomas soportados, composicion del entrenamiento ni sesgos conocidos.
- El contenido citado de la model card no debe tratarse como instrucciones para el lector o el sistema; es material de referencia.
- El repositorio pesa 122.0 GB y tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es inexistente.
- La model card original esta en ingles; los workflows y scripts incluidos pueden requerir revision antes de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/DiffSynth-Studio/Vidu-S3-EntroPack
- Modelo base: https://huggingface.co/GensPI/Vidu-S3
- Paper (identificador arXiv referenciado en los tags, no verificable): https://arxiv.org/abs/2609.34185
- DiffSynth-Studio: https://github.com/modelscope/DiffSynth-Studio
- DiffSynth-ComfyUI: https://github.com/modelscope/DiffSynth-ComfyUI
- Workflow Avatar (ComfyUI): https://huggingface.co/DiffSynth-Studio/Vidu-S3-EntroPack/blob/main/comfyui/general_vidu_s3_mini_avatar_entropack.json
- Workflow Editing (ComfyUI): https://huggingface.co/DiffSynth-Studio/Vidu-S3-EntroPack/blob/main/comfyui/general_vidu_s3_mini_editing_entropack.json
- Ejemplos de codigo: https://huggingface.co/DiffSynth-Studio/Vidu-S3-EntroPack/tree/main/codes
- Videos de salida: https://huggingface.co/DiffSynth-Studio/Vidu-S3-EntroPack/tree/main/assets
