# AmaLS367/Z-Image-Turbo-AmaFloat

## Resumen

Z-Image-Turbo-AmaFloat es un repack sin perdidas del transformer de difusion de Tongyi-MAI/Z-Image-Turbo, publicado por el usuario AmaLS367. No es un modelo nuevo ni un finetune: los pesos son identicos bit a bit a los del lanzamiento FP32 original de Tongyi-MAI (verificados por SHA-256), y solo cambia el formato de almacenamiento. El repositorio redistribuye exclusivamente el transformer en archivos `.amaf` de 8,303 GB, frente a los 24,620 GB de los tres shards originales, lo que supone una reduccion del 66,28 % y un ahorro de 16,317 GB en descarga y disco.

El objetivo es resolver un problema practico de despliegue: el transformer FP32 ocupa 23,19 GiB de VRAM al cargarse, mientras que con AmaFloat el incremento es de 8,38 GiB y el pico durante la generacion baja de 29,75 GiB a 14,94 GiB (49,8 % menos), con un coste del 3,1 % en tiempo por imagen. La compresion es sin perdidas porque el formato almacena los valores BF16 rellenados a FP32 sin conservar los bits de relleno redundantes.

Es relevante ahora porque permite ejecutar el pipeline completo de Z-Image-Turbo en GPUs de 16-24 GB de VRAM con salida identica a la del baseline FP32, algo que el release original no permite en hardware de consumo. La contrapartida es que el formato `.amaf` requiere el CLI `amafloat` y no es cargable directamente por Diffusers ni ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DIT) para text-to-image; arquitectura interna del modelo base no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible como cuantizacion; el formato AmaFloat es una compresion sin perdidas de pesos FP32 con valores BF16 rellenados |
| Idiomas soportados | no disponible (modelo text-to-image; el prompt se codifica con el text encoder del pipeline upstream) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.amaf` (contenedor propio del CLI `amafloat`) para el transformer; el resto del pipeline (VAE, scheduler, text encoder, tokenizers) se descarga del repo upstream en safetensors |

## Arquitectura y entrenamiento

El modelo base, Tongyi-MAI/Z-Image-Turbo, es un modelo de difusion text-to-image de la familia Z-Image de Tongyi-MAI, con un transformer de difusion como componente principal. Este repositorio solo incluye ese transformer, empaquetado en tres archivos `.amaf` que contienen 521 tensores verificados. No se proporcionan datos sobre el numero de parametros, la composicion del dataset de entrenamiento, el numero de tokens de imagen-texto ni si se aplico RLHF o DPO.

La innovacion tecnica del repo es el formato AmaFloat: un esquema de almacenamiento sin perdidas que representa pesos originalmente FP32 cuyo contenido significativo es BF16, eliminando los 16 bits bajos redundantes. El proceso de carga requiere descomprimir a safetensors mediante el CLI e importar los tensores resultantes en un transformer de Diffusers; las reproducciones se ejecutaron con `amafloat.compress(transformer)` antes de mover los parametros a CUDA, decodificando pesos en FP32 bajo demanda. Los archivos `.amaf` no se cargan nunca directamente en VRAM. La verificacion incluyo comparacion bit a bit frente a los shards originales y el manifiesto con revisiones y hashes esta en `manifest.json`.

## Capacidades

- Generacion de imagenes text-to-image mediante el pipeline de Z-Image-Turbo (scheduler, VAE y text encoder descargados del repo upstream).
- Salida determinista e identica bit a bit al baseline FP32 original para las mismas semillas, segun la verificacion incluida.
- Generacion con classifier-free guidance desactivado en el benchmark oficial (9 pasos, 1024 x 1024, batch 1).
- Uso en pipelines Diffusers 0.37.0 con PyTorch 2.8.0; requiere integracion manual del transformer restaurado.
- No soporta tool calling, agentes, vision ni audio: el artefacto es exclusivamente un repack de pesos de un componente de generacion de imagenes.
- Capacidades multilingues: no disponibles; dependen del text encoder del pipeline upstream, no de este repositorio.

## Casos de uso

- Despliegue en GPUs de 16-24 GB: el pico de 14,94 GiB durante la generacion en el benchmark (L40S, 1024 x 1024, 9 pasos) permite ejecutar el pipeline completo en tarjetas consumer de gama alta, cosa inviable con los 29,75 GiB del baseline FP32.
- Distribucion de pesos en entornos con limites de ancho de banda: el ahorro de 16,317 GB por instalacion reduce el coste de descarga en granjas de inferencia y repositorios internos.
- Archivado y control de versiones de modelos: la compresion sin perdidas permite almacenar el transformer en un 33,8 % del espacio original manteniendo capacidad de restauracion exacta con verificacion SHA-256.
- Inferencia de imagen con requisitos de reproducibilidad: al ser identica bit a bit al baseline, sirve para auditar resultados o comparar con un despliegue FP32 existente sin cambiar las salidas.
- Prototipado en estaciones de trabajo con una sola GPU: el incremento de 8,38 GiB al cargar el transformer deja margen para VAE, text encoder y cache del asignador en una tarjeta de 24 GB.
- Integracion en pipelines de investigacion sobre difusion: el formato permite recomprimir el transformer en carga y decodificar pesos bajo demanda, lo que facilita experimentar con el espacio de memoria sin modificar los pesos originales.

## Benchmarks y rendimiento

Datos del benchmark publicado por el autor sobre NVIDIA L40S 48 GB (1024 x 1024, batch 1, 9 pasos, CFG desactivado, dos semillas 42 y 43 tras tres pasos de calentamiento, VRAM muestreada con NVML cada 5 ms):

| Metrica | FP32 original | AmaFloat |
|---|---:|---:|
| VRAM del transformer al cargar | 23,19 GiB | 8,38 GiB |
| Pico de VRAM durante la generacion | 29,75 GiB | 14,94 GiB |
| Forward medio del transformer | 1914,6 ms | 1978,1 ms |
| Tiempo medio por imagen | 17,46 s | 17,99 s |

Reduccion de pico de VRAM del 49,8 % y penalizacion de tiempo del 3,1 %. Las imagenes generadas con ambas configuraciones coincidieron bit a bit (SHA-256) para las dos semillas. No se han publicado resultados de benchmarks de calidad (FID, CLIP score u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 8,38 GiB de incremento al cargar el transformer comprimido y 14,94 GiB de pico medido en generacion a 1024 x 1024, 9 pasos y batch 1.
- GPU medidas: NVIDIA L40S 48 GB con PyTorch 2.8.0+cu128 y Diffusers 0.37.0.
- GPU recomendadas: cualquier tarjeta con 16 GB o mas de VRAM para el pipeline completo; con 24 GB (RTX 4090, RTX 3090, L4 con menos margen) el pico de 14,94 GiB deja espacio para el resto de componentes.
- Cabe en GPU consumer: si, en tarjetas de 16 GB en adelante, segun las cifras del benchmark; no hay datos publicados para inferiores a 16 GB.
- Despliegue: el transformer debe restaurarse con el CLI `amafloat` (`cargo build --locked --release -p amafloat-cli`) y usarse con Diffusers; no es cargable por vLLM, llama.cpp, Ollama, TGI ni ComfyUI por el formato `.amaf`.
- Latencia y throughput: 17,99 s por imagen a 1024 x 1024 y 9 pasos en L40S; 1978,1 ms por forward del transformer. No hay datos de throughput en batch mayorme ni de otras GPUs.

## Comparativa con modelos similares

No se dispone de datos de otros repacks comprimidos del mismo modelo en la informacion proporcionada. La comparacion natural es con el release upstream del que deriva:

| Criterio | Z-Image-Turbo (FP32 original) | Z-Image-Turbo-AmaFloat |
|---|---|---|
| Contenido | Pipeline completo (transformer, VAE, scheduler, text encoder) | Solo transformer |
| Tamano del transformer | 24,620 GB | 8,303 GB |
| Pico de VRAM en generacion (L40S, 1024, 9 pasos) | 29,75 GiB | 14,94 GiB |
| Tiempo por imagen | 17,46 s | 17,99 s |
| Formato de pesos | safetensors | `.amaf` (CLI requerido) |
| Licencia | Apache-2.0 | Apache-2.0 |
| Salida | Baseline | Identica bit a bit al baseline |

No se han encontrado alternativas comparables de terceros en la informacion disponible.

## Limitaciones y advertencias

- Los archivos `.amaf` no son checkpoints de ComfyUI (`.amaf.safetensors`) ni pesos cargables directamente por Diffusers; cualquier uso exige el CLI `amafloat` compilado desde la revision `f047fce`.
- El repositorio no incluye VAE, scheduler, text encoder, tokenizers ni configuracion del pipeline: hay que descargarlos del release upstream y sustituir solo el directorio `transformer`.
- El proceso de carga es mas lento por la descompresion previa y la decodificacion en FP32 bajo demanda; el tiempo por imagen aumenta un 3,1 % en el benchmark.
- No hay datos publicados sobre sesgos, calidad de generacion, idiomas soportados ni rendimiento fuera de la configuracion medida (1024 x 1024, 9 pasos, CFG desactivado).
- El modelo es de agosto de 2026 en adelante en su revision base; el repo tiene 0 descargas y 0 likes, por lo que no existe validacion comunitaria independiente del repack.
- La licencia Apache-2.0 se hereda del upstream; el repack no anade restricciones, pero conviene revisar la model card de Tongyi-MAI para los usos previstos y limitaciones del modelo base.
- Solo se ha verificado la equivalencia bit a bit en el hardware y versiones citados (PyTorch 2.8.0+cu128, Diffusers 0.37.0); otras combinaciones no estan contrastadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AmaLS367/Z-Image-Turbo-AmaFloat
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Revision upstream citada: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo/tree/f332072aa78be7aecdf3ee76d5c247082da564a6
- Directorio del transformer upstream: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo/tree/f332072aa78be7aecdf3ee76d5c247082da564a6/transformer
- Repositorio del CLI AmaFloat (revision f047fce): https://github.com/AmaLS367/AmaFloat/tree/f047fce191ed0249bb2e16947fcce000d09f635f
- Crate amafloat-torch: https://github.com/AmaLS367/AmaFloat/tree/f047fce191ed0249bb2e16947fcce000d09f635f/crates/amafloat-torch
- Manifiesto de verificacion: https://huggingface.co/AmaLS367/Z-Image-Turbo-AmaFloat/blob/main/manifest.json
