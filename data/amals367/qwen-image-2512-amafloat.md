# AmaLS367/Qwen-Image-2512-AmaFloat

## Resumen

Qwen-Image-2512-AmaFloat es un repack sin pérdida (lossless) del transformer de difusión del modelo Qwen/Qwen-Image-2512, publicado por el usuario AmaLS367 bajo el formato propietario AmaFloat. No se trata de un modelo nuevo ni de un fine-tune en el sentido habitual: los pesos son bit a bit idénticos a los del transformer original en BF16, pero almacenados en archivos `.amaf` que reducen el tamaño en disco de 40,861 GB a 27,540 GB (un 32,60 % menos, 13,321 GB ahorrados). El pipeline declarado es text-to-image y la licencia es Apache-2.0, heredada del modelo base.

Su relevancia es logística más que algorítmica: permite descargar y almacenar el transformer de un modelo de generación de imágenes de gran tamaño ocupando aproximadamente un tercio menos de espacio, a cambio de un paso adicional de descompresión mediante la CLI de AmaFloat antes de poder usar los pesos en Diffusers. El repositorio ocupa 27,5 GB e incluye 1.933 tensores verificados contra los SHA-256 de origen. No se han publicado datos de arquitectura, número de parámetros, benchmarks de calidad de imagen ni requisitos de VRAM en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (diffusion transformer) del modelo base Qwen/Qwen-Image-2512; detalles internos no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica: repack sin perdida en BF16 (sin conversion a menor precision) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Archivos `.amaf` (formato propietario AmaFloat, archivos CLI); se restauran a `.safetensors` mediante la CLI `amafloat` |

Datos adicionales del repositorio: 9 archivos de pesos originales comprimidos a 27,540 GB (GB decimales, excluyendo ficheros de configuración), 1.933 tensores verificados, tamaño de repo 27,5 GB, creado el 2026-12-20, 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo es un repack del transformer de difusión de Qwen/Qwen-Image-2512, es decir, únicamente la parte de transformer del pipeline; el scheduler, el VAE, los codificadores de texto, los tokenizadores y la configuración del pipeline deben obtenerse de la release upstream de Qwen. No se ha realizado ningún entrenamiento ni fine-tune: el autor indica explícitamente que solo cambió el formato de almacenamiento y que los bits de cada tensor coinciden con los del shard original.

La innovación técnica es el formato AmaFloat, una compresión sin pérdida orientada a pesos BF16 que reduce el tamaño en un 32,60 %. La verificación se documenta en `manifest.json` (revisiones, recuentos de bytes y hashes) y mediante `amafloat verify`, que decodifica cada tensor y compara sus bits con la fuente. No se proporcionan datos sobre el dataset de entrenamiento original, el número de tokens, el uso de RLHF/DPO ni detalles internos de la arquitectura del transformer.

## Capacidades

- Generación de imágenes a partir de texto (pipeline text-to-image), heredada del modelo base Qwen/Qwen-Image-2512.
- Almacenamiento comprimido sin pérdida de los pesos del transformer, con verificación bit a bit frente al original.
- Restauración a `.safetensors` mediante la CLI `amafloat decompress` para su uso en Diffusers.
- No incluye VAE, text encoder, tokenizadores ni scheduler: deben descargarse por separado de la release upstream.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo específicas en la información disponible.
- No se documentan modos especiales (thinking, visión, audio) en la información disponible.

## Casos de uso

- Almacenamiento y distribución de pesos en entornos con espacio limitado: el repack reduce el transformer de 40,861 GB a 27,540 GB, lo que facilita alojar el modelo en discos o cachés de CI con cuota ajustada.
- Descarga en redes con ancho de banda limitado: se ahorran 13,321 GB por descarga, útil para equipos que replican el modelo en varios nodos.
- Archivado a largo plazo de pesos de referencia: al ser sin pérdida y verificado por SHA-256, sirve como copia fiel del transformer original en menos espacio.
- Pipelines de investigación que comparan formatos de compresión de pesos BF16: permite medir el coste de descompresión frente al ahorro de almacenamiento.
- Integración en flujos Diffusers tras restauración: una vez descomprimido a `.safetensors`, el directorio `restored/transformer` sustituye al transformer original en el pipeline de Qwen-Image-2512.
- Reproducibilidad de experimentos: los hashes de `manifest.json` permiten auditar que los pesos restaurados coinciden con la revisión upstream concreta.
- No es adecuado para carga directa en ComfyUI ni como checkpoint `.amaf.safetensors`: el autor indica que los `.amaf` son archivos CLI, no pesos Diffusers directamente cargables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se ejecutaron pruebas de velocidad de inferencia, calidad de imagen ni VRAM para este repack.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: los pesos deben restaurarse primero con la CLI `amafloat` (Rust, `cargo build --locked --release -p amafloat-cli`) y después usarse en Diffusers con el scheduler, VAE, text encoder y tokenizadores de la release upstream. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de difusión).
- Latencia y throughput: no disponibles.
- Espacio en disco: 27,540 GB para el repack comprimido más el espacio necesario para los `.safetensors` restaurados (el original ocupa 40,861 GB).

## Comparativa con modelos similares

| Modelo | Formato | Tamano en disco | Perdida | Licencia | Carga directa |
|---|---|---|---|---|---|
| Qwen-Image-2512-AmaFloat (este) | `.amaf` (CLI AmaFloat) | 27,540 GB | Sin perdida (BF16) | Apache-2.0 | No, requiere descompresion |
| Qwen/Qwen-Image-2512 (transformer original) | `.safetensors` | 40,861 GB | No aplica | Apache-2.0 | Si, en Diffusers |
| Otros repacks o cuantizaciones del mismo transformer | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es frente al transformer original de Qwen/Qwen-Image-2512: mismo contenido bit a bit, 32,60 % menos de tamaño, a cambio de un paso de descompresión y de la dependencia de la CLI AmaFloat. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: solo contiene el transformer; sin VAE, text encoder, tokenizadores y scheduler de la release upstream no puede ejecutar inferencia.
- Los archivos `.amaf` no son cargables directamente por Diffusers ni por ComfyUI; requieren la CLI `amafloat` construida desde la revisión indicada.
- El formato AmaFloat es propietario y poco extendido (0 descargas y 0 likes en el momento de la consulta), lo que implica riesgo de mantenimiento y de soporte a largo plazo.
- No se han publicado evaluaciones de calidad de imagen, latencia ni VRAM para este repack.
- El pipeline de restauración depende de comandos concretos (`sha256sum -c SHA256SUMS`, bucle de `amafloat decompress`); un error en el proceso puede dejar el directorio `restored/transformer` incompleto.
- Sesgos conocidos y riesgo de alucinación del modelo base: no disponibles en la información proporcionada; se remite a la model card upstream de Qwen/Qwen-Image-2512.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial, pero los pesos originales son de Qwen y el autor remite a la card upstream para uso previsto y limitaciones.
- Idiomas soportados: no disponibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AmaLS367/Qwen-Image-2512-AmaFloat
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2512
- Transformer upstream (revision concreta): https://huggingface.co/Qwen/Qwen-Image-2512/tree/25468b98e3276ca6700de15c6628e51b7de54a26/transformer
- Release upstream (scheduler, VAE, text encoder, tokenizadores): https://huggingface.co/Qwen/Qwen-Image-2512/tree/25468b98e3276ca6700de15c6628e51b7de54a26
- CLI AmaFloat (GitHub): https://github.com/AmaLS367/AmaFloat/tree/f047fce191ed0249bb2e16947fcce000d09f635f
- Manifest de verificacion: https://huggingface.co/AmaLS367/Qwen-Image-2512-AmaFloat/blob/main/manifest.json
