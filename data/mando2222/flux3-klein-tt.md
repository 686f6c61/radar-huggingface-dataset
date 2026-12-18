# mando2222/flux3-klein-tt

## Resumen

`mando2222/flux3-klein-tt` es un paquete de despliegue ("thin bundle") para `tt-model-manager` v6 que sirve el modelo de generacion de imagenes texto-a-imagen `black-forest-labs/flux-3-image-klein` sobre dos tarjetas Tenstorrent Blackhole p150a. No contiene pesos: solo codigo y un lanzador que ejecuta el text encoder, el DiT y el decodificador VAE dentro del stack `ttnn` de Tenstorrent, exponiendo la API de imagenes compatible con OpenAI de vLLM-Omni en el puerto 20000.

El interes practico es que permite ejecutar un modelo de difusion de ultima generacion sobre aceleradores no-GPU (ASIC Tenstorrent), con latencias medidas de 1,35 s por imagen a 512x512 y 4,6 s a 1024x1024 con un caption de 80 tokens, incluyendo el coste del text encoder, los 16 pasos de muestreo y el VAE. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0,0 GB coherente con que solo aloja codigo.

El modelo base es un FLUX 3 Klein de 16 pasos, sin CFG, con un text encoder Qwen3-VL-4B (torre de texto, capas 1-32) y un DiT compuesto por 5 bloques por modo y 28 bloques conjuntos. La licencia es la FLUX Kommunity License, que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) con bloques per-mode y joint; text encoder Qwen3-VL-4B (torre de texto, capas 1-32); VAE decoder FLUX.2 |
| Parametros totales | no disponible (el repo no incluye pesos; los parametros del checkpoint base no se detallan) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible (prompts de caption completo; el ejemplo de referencia usa un caption de 80 tokens) |
| Tipos de cuantizacion | no disponible (la ruta on-device menciona conversion a uint8 para pixeles, no cuantizacion de pesos) |
| Idiomas soportados | no disponible |
| Licencia | FLUX Kommunity License (`flux-kommunity-license`, etiqueta `other`); text encoder Qwen3-VL-4B bajo Apache-2.0 |
| Formato de pesos | no disponible (bundle "thin": solo codigo y lanzador, sin pesos) |
| Pipeline | text-to-image |
| Hardware objetivo | 2x Tenstorrent Blackhole p150a (malla 1x2) |
| Pasos de muestreo | 16 (flow-map Euler, sin CFG, alpha de schedule 6.93) |
| Resoluciones soportadas | 512x512 y 1024x1024 (medidas en la model card) |

## Arquitectura y entrenamiento

El pipeline se reparte en tres componentes ejecutados en `ttnn`. El text encoder es la torre de texto de Qwen3-VL-4B (capas 1-32), replicada en ambas tarjetas y mantenida residente en memoria. El DiT consta de 5 bloques per-mode mas 28 bloques joint, con paralelismo tensorial sobre una malla 1x2: se dividen cabezas de atencion y MLP, con un `all_reduce` por bloque. El muestreo usa 16 pasos Euler de flow-map sin classifier-free guidance, con latentes en fp32 que permanecen en dispositivo y actualizacion Euler en `ttnn`. La modulacion se precalcula por schedule (MLPs de timestep una vez por schedule) y la modulacion por token de los bloques joint se construye en dispositivo en cada paso. El VAE aplica denormalizacion bn, unpatchify, decodificador FLUX.2 y conversion a pixeles en dispositivo.

El host solo tokeniza el prompt, genera el ruido con semilla mediante torch (subido una vez, de modo que las semillas reproducen el sampler de referencia) y lee la imagen finalizada. Hay rutas de velocidad activadas por defecto y conmutables para biseccion: `FLUX3_MM_FIDELITY` (hifi2), `FLUX3_MINIMAL_MATMUL` (1), `FLUX3_FUSE_ELTWISE` (1), `FLUX3_FUSED_ROPE` (1), `FLUX3_SDPA_CHUNK` (256). Las rutas on-device (`FLUX3_DEVICE_TEXT`, `FLUX3_ROPE_CACHE`, `FLUX3_DEVICE_MODS`, `FLUX3_DEVICE_LATENTS`, `FLUX3_DEVICE_PREDECODE`, `FLUX3_DEVICE_UINT8`) producen latentes e imagenes bit-identicas a la ruta host con semilla 0 a 512x512 y 1024x1024.

No se proporcionan datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible. Si se indica que FLUX 3 Klein esta entrenado con captions de escena completos y que Black Forest Labs ejecuta un upsampler de prompt de 9B (`flux-3-image-klein-pup`) en cada peticion, que este bundle no implementa todavia.

## Capacidades

- Generacion de imagenes texto-a-imagen a 512x512 y 1024x1024 mediante API compatible con OpenAI (`/v1/images/generations`).
- Sampler determinista por semilla: el ruido se dibuja con torch y se sube una vez, reproduciendo el sampler de referencia.
- Muestreo de 16 pasos fijos (los pasos solicitados se ignoran salvo con `FLUX3_HONOR_STEPS=1`).
- Ejecucion completa en dispositivo: text encoder, DiT, modulacion, latentes, pre-decode VAE y conversion a uint8.
- Perfilado por peticion con `FLUX3_PROFILE=1` (tabla de tiempos por paso).
- No soporta imagenes de referencia (edicion) ni bounding boxes.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues declaradas (es un pipeline text-to-image).
- No incluye el upsampler de prompt de 9B del modelo base; los prompts cortos producen imagenes genericas.

## Casos de uso

- Generacion de imagenes en infraestructura Tenstorrent: el bundle permite servir FLUX 3 Klein sobre dos Blackhole p150a sin GPU, con 1,35 s por imagen a 512x512 y 4,6 s a 1024x1024 en caliente, adecuado para entornos con aceleradores Tenstorrent ya desplegados.
- Prototipado de pipelines texto-a-imagen con API OpenAI-compatible: el endpoint `/v1/images/generations` en `localhost:20000` permite sustituir un cliente OpenAI existente sin reescribir el codigo de integracion.
- Evaluacion de rendimiento de compiladores y kernels `ttnn`: las rutas conmutables (`FLUX3_MM_FIDELITY`, `FLUX3_MINIMAL_MATMUL`, `FLUX3_FUSE_ELTWISE`, `FLUX3_FUSED_ROPE`, `FLUX3_SDPA_CHUNK`) y `FLUX3_PROFILE=1` permiten biseccionar y medir el impacto de cada optimizacion por paso.
- Reproducibilidad de muestreo: al fijar la semilla y subir el ruido una sola vez, se pueden reproducir exactamente imagenes de referencia para comparar rutas host frente a on-device (bit-identicas con semilla 0).
- Generacion de ilustraciones y conceptos con captions detallados: el modelo responde a captions de escena completos (medio y estilo, escena, iluminacion y camara, sujetos con colores y posicion), por lo que encaja en flujos donde un LLM previo expande el prompt.
- Pruebas de integracion continua de bundles de modelo: el arranque tarda unos 40 s y la primera peticion a un tamano nuevo compila kernels (unos 23 s a 1024x1024), datos utiles para dimensionar jobs de CI que validen el bundle.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (FID, CLIP score, etc.) en la informacion disponible. Si se publican tiempos de inferencia medidos en dos p150a con un caption de 80 tokens:

| Tamano | Text encoder | 16 pasos DiT | VAE | Total |
|---|---|---|---|---|
| 512x512 | 0,01 s | 1,1 s | 0,2 s | 1,35 s |
| 1024x1024 | 0,01 s | 3,7 s | 0,9 s | 4,6 s |

La revision anterior, con trabajo de host por paso, tardaba 1,9 s y 6,0 s respectivamente. Bajo peticiones encadenadas las tarjetas bajan su reloj de IA de 1350 a unos 1000-1100 MHz, con un paso de DiT de unos 230 ms frente a los 200 ms cuando el trabajo de host dejaba huecos. La carga inicial tarda unos 40 s y la primera peticion a un tamano nuevo compila kernels (unos 23 s a 1024x1024).

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta sobre ASIC Tenstorrent, no sobre GPU. No se detalla el consumo de memoria de las p150a.
- GPU recomendadas: ninguna; el bundle esta escrito para `ttnn` y dos Blackhole p150a con malla `FLUX3_MESH=1x2`.
- No cabe en GPU de consumo: no hay ruta CUDA/ROCm en este repositorio.
- Despliegue: `tt-model pull mando2222/flux3-klein-tt` y `tt-model serve mando2222/flux3-klein-tt`, con API OpenAI-compatible de vLLM-Omni en el puerto 20000. No se mencionan vLLM estandar, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1,35 s por imagen a 512x512 y 4,6 s a 1024x1024 en caliente; carga de unos 40 s; compilacion de kernels de unos 23 s la primera vez a 1024x1024. No se publica throughput agregado.

## Comparativa con modelos similares

No se dispone de datos comparativos de rendimiento de FLUX 3 Klein frente a otros modelos de difusion en la informacion proporcionada. A continuacion se comparan solo los aspectos estructurales disponibles:

| Modelo | Tipo | Contexto / pasos | Licencia | Disponibilidad |
|---|---|---|---|---|
| flux3-klein-tt (este repo) | Bundle de despliegue para Tenstorrent Blackhole 2x p150a | 16 pasos, sin CFG; resoluciones 512 y 1024 | FLUX Kommunity License (uso no comercial; comercial solo para Qualifying Users bajo limite de ingresos) | Repo publico en HF, sin pesos (0,0 GB) |
| black-forest-labs/flux-3-image-klein | Modelo base texto-a-imagen | 16 pasos; upsampler de prompt de 9B incluido en el servicio del autor | FLUX Kommunity License | Pesos con acceso restringido (gated) |
| Qwen/Qwen3-VL-4B-Instruct | Modelo multimodal (text encoder del pipeline) | no disponible | Apache-2.0 | Publico en HF |

## Limitaciones y advertencias

- Licencia restrictiva: la FLUX Kommunity License permite uso no comercial y salida comercial solo para Qualifying Users bajo su limite de ingresos; hay que leerla antes de cualquier otro uso.
- Pesos con acceso restringido: el repositorio no incluye pesos; es necesario aceptar la licencia en la pagina del modelo base con la cuenta de Hugging Face que los descargue.
- Solo texto-a-imagen: no hay soporte de imagenes de referencia (edicion) ni de bounding boxes.
- Sin upsampler de prompt: a diferencia del servicio de Black Forest Labs, el bundle no ejecuta el upsampler de 9B; los prompts cortos producen imagenes genericas y se recomienda enviar captions completos o expandirlos con un LLM.
- Pasos fijos: los pasos solicitados se ignoran salvo `FLUX3_HONOR_STEPS=1`, porque Klein es un modelo de 16 pasos.
- Arranque y compilacion: unos 40 s de carga y unos 23 s de compilacion de kernels la primera peticion a un tamano nuevo a 1024x1024; no es adecuado para cold starts frecuentes.
- Rendimiento sensible a la carga: bajo peticiones encadenadas el reloj de IA baja a 1000-1100 MHz y el paso de DiT pasa de unos 200 ms a unos 230 ms.
- Sin datos de sesgos, alucinacion, idiomas soportados ni calidad de imagen en la informacion disponible.
- Repositorio sin traccion: 0 descargas y 0 likes, creado el 2026-12-17; no hay evidencia de mantenimiento ni de comunidad.

## Enlaces

- Repositorio del bundle: https://huggingface.co/mando2222/flux3-klein-tt
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-image-klein
- Licencia del modelo base: https://huggingface.co/black-forest-labs/flux-3-image-klein/blob/main/LICENSE.md
- Upsampler de prompt: https://huggingface.co/black-forest-labs/flux-3-image-klein-pup
- Text encoder: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
