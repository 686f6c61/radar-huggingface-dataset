# AmaLS367/Qwen-Image-2512-AmaFloat

## Resumen

Qwen-Image-2512-AmaFloat es un reempaquetado sin perdida del transformer de difusion de Qwen/Qwen-Image-2512, publicado por el usuario AmaLS367. No se trata de un modelo nuevo ni de un fine-tune en sentido estricto: los pesos son bit a bit identicos a los del release BF16 original, pero se almacenan en un formato propietario llamado AmaFloat que reduce el peso en disco de 40,861 GB a 27,540 GB (un 32,60 % menos, 13,321 GB ahorrados en 9 ficheros de pesos y 1.933 tensores verificados con SHA-256).

El modelo subyacente es un diffusion transformer text-to-image de la familia Qwen-Image, con pipeline `text-to-image` y pesos en BF16. La relevancia de esta publicacion es de infraestructura: demuestra una compresion sin perdida aplicada a un transformer de difusion grande, con un intercambio medible de VRAM por latencia en una NVIDIA L40S de 48 GB (23,8 % menos de VRAM pico, 23,9 % mas de tiempo por imagen).

Es importante senalar que este repositorio no incluye el pipeline completo: solo contiene el transformer. El scheduler, el VAE, el text encoder, los tokenizadores y la configuracion del pipeline deben obtenerse del release upstream de Qwen. Ademas, los archivos `.amaf` no son checkpoints cargables directamente por Diffusers ni por ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (transformer de difusion), pesos en BF16 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no aplica cuantizacion: reempaquetado sin perdida en formato AmaFloat (`.amaf`) a partir de BF16; no se aplico conversion a menor precision |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.amaf` (archivos CLI de AmaFloat, 9 ficheros) que se descomprimen a `.safetensors`; el repo ocupa 27,5 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde al transformer de difusion de Qwen/Qwen-Image-2512, mantenido sin cambios por AmaLS367. El unico cambio es el formato de almacenamiento: los 9 shards originales en BF16 (40,861 GB) se comprimen sin perdida a 9 archivos `.amaf` (27,540 GB), con 1.933 tensores verificados mediante decodificacion completa y comparacion bit a bit contra el origen. Cada shard fuente se valido contra su SHA-256 upstream, y el manifiesto (`manifest.json`) registra revisiones, tamanos en bytes y hashes.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos pertenecen a la model card upstream de Qwen/Qwen-Image-2512 y no se detallan en este repositorio. Tampoco se documentan innovaciones de inferencia como decodificacion especulativa o atencion lineal. La innovacion tecnica destacable es el propio codec AmaFloat: los pesos se decodifican bajo demanda en BF16 al cargarlos en GPU mediante `amafloat.compress(transformer)`, y los archivos `.amaf` no se cargan directamente en VRAM.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) mediante un pipeline de difusion con transformer.
- Salida identica bit a bit a la del modelo BF16 original, verificada por SHA-256 en dos semillas distintas (42 y 43).
- Ejecucion con classifier-free guidance desactivado en el benchmark publicado; no se documenta el comportamiento con guidance activo.
- Reproducibilidad verificable: sumas SHA-256 por shard, manifiesto de revisiones y utilidad `amafloat verify`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada, audio ni modo de pensamiento.
- Capacidades multilingues: no disponible (el campo de idiomas del repositorio figura como no disponible).

## Casos de uso

- Despliegue en GPU con VRAM limitada: en una L40S de 48 GB, el pico de VRAM durante la generacion baja de 44,28 GiB a 33,76 GiB, lo que permite ejecutar el pipeline en tarjetas donde el BF16 original no cabe con margen.
- Distribucion y almacenamiento de pesos: el ahorro de 13,321 GB en descarga y disco es relevante para equipos que replican el modelo en varios nodos o lo archivan en registros internos.
- Reproduccion de resultados cientificos: al ser una compresion sin perdida, permite regenerar exactamente las mismas imagenes que el release BF16, util en evaluaciones comparativas y auditorias.
- Pipelines de investigacion sobre difusion: sirve como base para experimentos que requieren el transformer exacto de Qwen-Image-2512 pero con menor huella en disco y en VRAM.
- Integracion en entornos con presupuesto de memoria ajustado: combinado con la descarga bajo demanda de pesos en BF16, encaja en servidores donde se prioriza el pico de memoria sobre el tiempo por imagen.
- Validacion de codecs de compresion: el repositorio y su CLI permiten comprobar la fidelidad bit a bit de un codec sobre un transformer de difusion de gran tamano, como caso de prueba para herramientas de compresion de pesos.

## Benchmarks y rendimiento

Los datos publicados corresponden a un benchmark de inferencia propio en NVIDIA L40S de 48 GB, a 1024 x 1024, batch 1, 50 pasos, sin classifier-free guidance, dos ejecuciones por configuracion (semillas 42 y 43) tras tres pasos de calentamiento. El prompt fue "A red fox on a snowy mountain, soft morning light, photograph". Los tiempos incluyen la decodificacion del VAE y excluyen carga, compresion y codificacion del prompt. La VRAM se muestreo con NVML cada 5 ms. Entorno: PyTorch 2.8.0+cu128, Diffusers 0.37.0 y amafloat-torch en el commit f047fce.

| Metrica | BF16 original | AmaFloat |
|---|---:|---:|
| VRAM del transformer (incremento al cargar) | 38,05 GiB | 27,53 GiB |
| VRAM pico del dispositivo durante la generacion | 44,28 GiB | 33,76 GiB |
| Forward medio del transformer | 457,3 ms | 568,9 ms |
| Tiempo medio por imagen | 23,13 s | 28,65 s |

| Metrica derivada | Valor |
|---|---:|
| Reduccion de VRAM pico | 23,8 % |
| Incremento de tiempo por imagen | 23,9 % |
| Reduccion de peso en disco | 32,60 % (40,861 GB a 27,540 GB) |
| Fidelidad de salida | identica bit a bit (SHA-256) en las dos semillas |

No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score, MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM pico medida en el benchmark: 33,76 GiB con AmaFloat frente a 44,28 GiB con BF16, a 1024 x 1024, batch 1 y 50 pasos, incluyendo VAE, contexto CUDA y cache del allocator. El incremento de VRAM al cargar el transformer es de 27,53 GiB.
- GPU de referencia del benchmark: NVIDIA L40S de 48 GB. Por el pico de 33,76 GiB, tambien cabe en tarjetas de 40 GB (A100 40 GB) y en H100 de 80 GB con margen amplio; en consumer GPU de 24 GB no cabe con esta configuracion segun los datos disponibles.
- Los archivos `.amaf` no se cargan directamente en VRAM: se decodifican bajo demanda en BF16 mediante `amafloat.compress(transformer)`.
- Opciones de despliegue: Diffusers 0.37.0 con PyTorch 2.8.0+cu128 y la libreria amafloat-torch; la restauracion a `.safetensors` se hace con la CLI de AmaFloat (`cargo build --locked --release -p amafloat-cli`). No se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni ComfyUI (se indica explicitamente que los `.amaf` no son checkpoints `.amaf.safetensors` de ComfyUI).
- Latencia y throughput: 568,9 ms por forward del transformer y 28,65 s por imagen con AmaFloat, frente a 457,3 ms y 23,13 s con BF16, en las condiciones descritas. No se publica throughput agregado ni latencias para otros tamanos o pasos.

## Comparativa con modelos similares

| Modelo | Tipo de release | Peso en disco | VRAM pico de generacion | Tiempo por imagen | Licencia |
|---|---|---:|---:|---:|---|
| Qwen/Qwen-Image-2512 (BF16, transformer) | Original | 40,861 GB | 44,28 GiB | 23,13 s | Apache-2.0 |
| AmaLS367/Qwen-Image-2512-AmaFloat | Reempaquetado sin perdida (`.amaf`) | 27,540 GB | 33,76 GiB | 28,65 s | Apache-2.0 |
| Otros modelos text-to-image comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa solo puede establecerse de forma fiable frente al modelo base, ya que la informacion disponible no incluye datos de otros modelos de la misma categoria. La diferencia clave es de formato: mismo resultado bit a bit, un 32,60 % menos de almacenamiento y un 23,8 % menos de VRAM pico, a cambio de un 23,9 % mas de tiempo por imagen.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el repositorio delega en la model card upstream de Qwen/Qwen-Image-2512 para uso previsto y limitaciones.
- Riesgo de alucinacion en imagenes: no se publican evaluaciones de fidelidad semantica ni de adherencia al prompt en esta ficha; la verificacion bit a bit solo garantiza equivalencia con el modelo base, no calidad.
- El repositorio solo contiene el transformer: faltan scheduler, VAE, text encoder, tokenizadores y configuracion del pipeline, que deben descargarse del release upstream.
- Los archivos `.amaf` no son cargables directamente por Diffusers ni por ComfyUI; requieren la CLI de AmaFloat en la revision f047fce para descomprimirse a `.safetensors`.
- El flujo de restauracion exige verificar `SHA256SUMS` y usar la CLI compilada con `cargo build --locked --release -p amafloat-cli`; sin ese paso los pesos no estan disponibles en un formato estandar.
- La dependencia de amafloat-torch y del decodificado bajo demanda en BF16 implica penalizacion de latencia (+23,9 % por imagen en el benchmark) y un stack menos maduro que Diffusers estandar.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base es de Qwen y el autor recuerda consultar la model card upstream para uso previsto y limitaciones.
- El repositorio registra 0 descargas y 0 likes en la informacion disponible, por lo que no hay validacion independiente de la comunidad.
- No se dispone de datos sobre idiomas soportados, tamano en parametros ni contexto, lo que limita la evaluacion de su idoneidad fuera del caso text-to-image.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmaLS367/Qwen-Image-2512-AmaFloat
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2512
- Revision upstream del transformer: https://huggingface.co/Qwen/Qwen-Image-2512/tree/25468b98e3276ca6700de15c6628e51b7de54a26/transformer
- Repositorio AmaFloat (revision f047fce): https://github.com/AmaLS367/AmaFloat/tree/f047fce191ed0249bb2e16947fcce000d09f635f
- Modulo amafloat-torch: https://github.com/AmaLS367/AmaFloat/tree/f047fce191ed0249bb2e16947fcce000d09f635f/crates/amafloat-torch
