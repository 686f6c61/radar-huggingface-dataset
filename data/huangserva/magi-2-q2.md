# huangserva/MAGI-2-Q2

## Resumen

MAGI-2-Q2 es una cuantizacion experimental de 2 bits de los expertos enrutados del modelo de generacion de video y audio MAGI-2, desarrollado por sand-ai y redistribuido por el usuario huangserva. El modelo original es un transformer de tipo mixture-of-experts (MoE) orientado a text-to-video con generacion de audio sincronizado; esta variante reduce el peso del modelo principal de 965 GB a aproximadamente 135 GB (134,78 GB, repartidos en 41 ficheros safetensors) para hacer posible la inferencia en una unica GPU consumer de 48 GB de VRAM con 128 GB de RAM.

La cuantizacion se aplica exclusivamente a las 36 capas de expertos enrutados (16 cabezas por capa, 256 expertos por cabeza), mientras que el resto de tensores mantiene la precision heredada de la cuantizacion INT4-ConvRot de mesmertech. El formato resultante es propietario y requiere un motor parcheado sobre el wrapper de ComfyUI de MAGI-2 para poder ejecutarse. La motivacion principal es evitar la lectura continua de shards desde disco durante el muestreo, algo critico en modelos de este tamano.

El modelo se distribuye bajo la MAGI Model Community License v1.0, que restringe el uso a fines no comerciales y prohibe el entrenamiento de otros modelos con los pesos o las salidas sin autorizacion escrita. A fecha de creacion del repositorio, los pesos seguian en proceso de subida y no se habian publicado metricas de calidad objetivas mas alla de una comparativa visual con las variantes 4bit y 1bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE); 36 capas de expertos enrutados, 16 cabezas por capa, 256 expertos por cabeza |
| Parametros totales | No disponible (el modelo base se almacena en 965 GB en BF16, lo que sugiere del orden de cientos de miles de millones de parametros, pero no se indica el conteo exacto) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 2 bits en expertos enrutados; tensores restantes en INT4-ConvRot con tensores de mayor precision; existen variantes 4bit y 1bit del mismo autor (la 1bit sin pesos publicados) |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | magi-model-community-license (MAGI Model Community License v1.0, solo uso no comercial) |
| Formato de pesos | safetensors (41 shards, indice `model.safetensors.index.json`, ficheros de checksum `.sha256` y `SHA256SUMS`); cuantizacion Q2 en formato propio con cabecera estandar |
| Tamano en disco | 134.778.731.872 bytes (aprox. 134,78 GB / 125,52 GiB) |
| Pipeline | text-to-video (con generacion de audio) |
| Dependencias externas | Text encoder Qwen3.5-27B (Q4_K_M), decoder de video MAGI-2-TurboVAED, decoder de audio εar-VAE 44 kHz, VAE opcional Wan2.2 para primer frame |

## Arquitectura y entrenamiento

MAGI-2 es un modelo de difusion para generacion de video con audio integrado, estructurado como transformer MoE. La variante Q2 mantiene intacta la arquitectura del modelo base sand-ai/MAGI-2 y solo altera la precision de almacenamiento de un subconjunto de pesos: las 36 capas de expertos enrutados se cuantizan a 2 bits mediante un esquema propio (fichero `quant/viterbi.cu`, compilado para `sm_89`), mientras que el resto de tensores reutiliza la cuantizacion INT4-ConvRot publicada por mesmertech. No se describe en la informacion disponible el dataset de entrenamiento, el numero de tokens, el uso de RLHF o DPO, ni innovaciones de decodificacion especulativa.

El proceso de cuantizacion es reversible: el repositorio incluye scripts (`quant/pack.py`, `viterbi.cu`) para regenerar la version Q2 a partir de los snapshots BF16 de sand-ai/MAGI-2 y de la version INT4-ConvRot de mesmertech. No se realiza calibracion durante el empaquetado y la salida no replica bit a bit la cabecera original. Para la generacion de texto condicionante se emplea Qwen3.5-27B en GGUF Q4_K_M como text encoder, lo que significa que el modelo no contiene el codificador de lenguaje dentro de los shards cuantizados.

En cuanto a rendimiento medido, el autor reporta una ejecucion completa en una RTX 4090 de 48 GiB (Ryzen 9 9950X, 123,46 GiB de RAM): generacion de video 848x480, 16 pasos, 12,5 fps, 65 frames, audio estereo a 44,1 kHz. El arranque en frio tardó 1.243,376 s (771,616 s de carga y verificacion desde disco mecanico), y tras precalentamiento la fase de muestreo tardo 407,205 s, la decodificacion 3,366 s y el empaquetado 0,677 s (411,248 s en total). El pico de VRAM fue de 42,81 GiB en PyTorch y el uso maximo de memoria del grupo de procesos de 89,5 GiB.

## Capacidades

- Generacion de video a partir de texto (text-to-video) con resolucion configurable, en la prueba publicada 848x480 y 65 frames a 12,5 fps.
- Generacion de audio sincronizado con el video, con salida estereo a 44,1 kHz mediante el decoder εar-VAE.
- Soporte multilingue de prompts en chino e ingles.
- Capacidad de generacion por lotes: el script `render.sh --jobs batch.json` codifica todos los prompts, carga el modelo una vez y ejecuta multiples inferencias con semillas configurable.
- Inferencia en una sola GPU con pesos residentes en VRAM y RAM de forma persistente, evitando relecturas de shards durante el muestreo.
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision de entrada, ni generacion de imagen-a-video (aunque se menciona la reserva de Wan2.2 VAE para primer frame, no se ha validado).

## Casos de uso

- Generacion de clips cortos de producto o prototipado creativo en local: el modelo permite producir videos de 5 segundos aproximadamente con audio en una estacion de trabajo con 48 GB de VRAM, sin depender de servicios en la nube, gracias a que los pesos quedan residentes en VRAM y RAM.
- Investigacion academica no comercial sobre cuantizacion extrema de modelos MoE de video: la disponibilidad de scripts de reempaquetado (`quant/pack.py`, `viterbi.cu`) permite reproducir el proceso desde BF16 e investigar el impacto de 2 bits en calidad generativa.
- Generacion por lotes de variaciones a partir de una misma plantilla de prompt: el sistema de jobs permite codificar multiples prompts y ejecutarlos en una sola carga de modelo, util para exploracion creativa con diferentes semillas.
- Evaluacion comparativa de esquemas de cuantizacion: el autor proporciona referencias 4bit y 1bit con la misma semilla y prompt, lo que sirve como punto de partida para estudios de degradacion de calidad.
- Prototipado de pipelines con ComfyUI: la dependencia de ComfyUI-MAGI2Wrapper indica que el modelo esta pensado para integrarse en flujos visuales de generacion, lo que facilita su uso en demos tecnicas.
- Demostraciones tecnicas de generacion multimodal video+audio en conferencias o articulos: aunque la licencia prohibe uso comercial y hosting gratuito sin autorizacion, el uso no comercial interno y la investigacion estan permitidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evidencia de calidad es una comparativa visual subjetiva del autor entre las variantes 4bit, 2bit y 1bit sobre un mismo prompt ("夜市炒面", semilla 42, frames 0, 14, 20, 30, 46 y 62), donde se indica que la variable 2bit "颠锅时面条会鼓成球" y el chef cambia de posicion y apariencia respecto a la 4bit. No se midieron metricas objetivas como FVD, CLIP score, precision de dialogo o sincronia labial.

| Metrica | Este modelo | 4bit (referencia) | 1bit (sin pesos) |
|---|---|---|---|
| Evaluacion objetiva | No disponible | No disponible | No disponible |
| Comparativa visual subjetiva | Degradacion perceptible en面条 y composicion | Referencia | Solo coloraciones sin estructura |
| Semilla | 42 | 42 | 42 |

## Requisitos de hardware

- VRAM: 48 GiB de RTX 4090 segun la prueba publicada; el autor indica que funciona en una unica 4090 de 48 GB junto con 128 GB de RAM. El autor menciona una cantidad residual de memoria disponible (6,13 GiB minima del sistema) y una configuracion de 24 GiB no verificada.
- Memoria del sistema: minimo 97 GiB disponibles antes del arranque; el script limita el grupo de procesos a 94 GiB y deshabilita el swap.
- GPU recomendadas: RTX 4090 de 48 GiB (unica configuracion validada). No se ha verificado multi-GPU ni otras GPUs.
- Compatibilidad con GPU consumer: si, en el modelo 4090 de 48 GiB, que es una variante modificada; no se ha verificado en 4090 de 24 GiB o inferiores.
- Software y drivers: CUDA 13.0, Linux x86-64, Python 3.12, PyTorch 2.13.0, cgroup v2 y systemd con gestor de usuario disponible.
- Opciones de despliegue: scripts `render.sh` sobre el backend parcheado de ComfyUI-MAGI2Wrapper; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de difusion de video de este tipo).
- Almacenamiento: se recomienda disco rapido porque la carga inicial tardo 771,616 s desde un disco mecanico; sin embargo, el modelo residente no relee shards durante el muestreo.
- Latencia y throughput: tras precalentamiento, 411,248 s para un video de 65 frames 848x480 con audio; arranque en frio de 1.243,376 s.
- Espacio en disco: 134,78 GB para el modelo principal, mas aproximadamente 18 GB de pesos auxiliares (text encoder, VAE de video, VAE de audio) y espacio adicional para la salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| huangserva/MAGI-2-Q2 | No disponible | No disponible | 2 bits expertos MoE + INT4ConvRot | MAGI Model Community License (no comercial) | Hugging Face, pesos en proceso de subida | Reduccion de 965 GB a ~135 GB |
| sand-ai/MAGI-2 | No disponible | No disponible | BF16 (965 GB) | MAGI Model Community License | Hugging Face | Base oficial |
| mesmertech/MAGI-2-INT4-ConvRot | No disponible | No disponible | INT4ConvRot | No disponible | Hugging Face | Base de la cuantizacion Q2 |
| Wan-AI/Wan2.2-TI2V-5B | 5B | No disponible | No disponible | No disponible | Hugging Face | Modelo alternativo text/image-to-video, usado como VAE opcional |
| Qwen3.5-27B (text encoder) | 27B | No disponible | GGUF Q4_K_M | No disponible en esta ficha | Hugging Face | No es un modelo de video, solo condicionante |

No se dispone de datos de rendimiento cuantitativo para establecer una comparativa objetiva con alternativas; las comparaciones deben hacerse experimentalmente.

## Limitaciones y advertencias

- Sesgos: no se han publicado analisis de sesgos para este modelo ni para su base.
- Riesgo de alucinacion y artefactos visuales: el autor indica explicitamente degradaciones en la variable 2bit (por ejemplo, "面条会鼓成球" y desplazamiento y cambio de apariencia del cocinero). La variante 1bit es inutilizable para generacion realista segun la prueba del autor.
- Evaluacion insuficiente: solo se ha probado un prompt en una configuracion; no se han medido calidad de dialogo, sincronia labial ni otros temas.
- Contexto e idiomas: solo se listan chino e ingles; el modelo base puede soportar mas, pero no se ha documentado.
- Licencia restrictiva: MAGI Model Community License v1.0 prohibe el uso comercial, incluido el hosting gratuito de inferencia y el uso interno en organizaciones con animo de lucro sin autorizacion escrita. Tambien prohibe entrenar modelos derivados con los pesos o las salidas sin autorizacion expresa. La unica excepcion es la redistribucion no comercial de derivados basados en pesos MAGI-2 (seccion V.2).
- Formato propietario: los pesos no cargan con safetensors estandar; requieren `engine.patch` sobre ComfyUI-MAGI2Wrapper en un commit concreto.
- Estado incompleto de la publicacion: en el momento de redactar esta ficha, los pesos seguian en proceso de subida ("41 片到齐前请先不要下载"), por lo que la descarga puede fallar o estar incompleta.
- Restricciones tecnicas: requiere hardware especifico (RTX 4090 48 GiB, 97 GiB de RAM libre, CUDA 13.0, cgroup v2, systemd); no se ha probado en otros sistemas operativos, GPUs ni configuraciones multi-GPU.
- Pesos auxiliares no incluidos: el text encoder, los VAE de video y audio y el VAE de Wan2.2 se descargan por separado y deben cumplirse sus respectivas licencias.
- Reproducibilidad: el reempaquetado desde BF16 con los scripts publicados no ha sido verificado a fondo por el autor, y las cabeceras y hashes pueden diferir.

## Enlaces

- Hugging Face: https://huggingface.co/huangserva/MAGI-2-Q2
- Snapshot y comprobaciones: https://huggingface.co/huangserva/MAGI-2-Q2/tree/main
- Codigo e instrucciones de instalacion: https://github.com/huangserva/MAGI-2-Q2
- Modelo base MAGI-2: https://huggingface.co/sand-ai/MAGI-2
- Cuantizacion INT4-ConvRot base: https://huggingface.co/mesmertech/MAGI-2-INT4-ConvRot
- Compositor de codigo upstream: https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper (commit 4ce06d8a6962b66ae15bd92aca74572e2e00354a)
- Text encoder Qwen3.5-27B GGUF: https://huggingface.co/unsloth/Qwen3.5-27B-GGUF
- Text encoder Qwen3.5-27B (tokenizer): https://huggingface.co/Qwen/Qwen3.5-27B/tree/81a287ca484a5e71148f5beb7f367bb5286d70f9
- Decoder de video: https://huggingface.co/sand-ai/MAGI-2-TurboVAED
- Decoder de audio: https://huggingface.co/earlab/EAR_VAE/blob/main/pretrained_weight/ear_vae_44k.pyt
- VAE de primer frame (opcional): https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B/blob/main/Wan2.2_VAE.pth
- Licencia: https://huggingface.co/huangserva/MAGI-2-Q2/blob/main/LICENSE
- Cambios y condiciones de distribucion: https://huggingface.co/huangserva/MAGI-2-Q2/blob/main/CHANGES.md
- Aviso legal: https://huggingface.co/huangserva/MAGI-2-Q2/blob/main/NOTICE
- Video de muestra: https://huggingface.co/huangserva/MAGI-2-Q2/resolve/main/assets/nightmarket-q2.mp4
- Comparativa visual 4bit/2bit/1bit: https://huggingface.co/huangserva/MAGI-2-Q2/blob/main/assets/nightmarket-4-2-1.jpg
