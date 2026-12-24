# AmaLS367/FLUX.2-klein-4B-AmaFloat

## Resumen

FLUX.2-klein-4B-AmaFloat es un repack sin perdida (lossless) del transformer de difusion del modelo FLUX.2-klein-4B de Black Forest Labs, publicado por AmaLS367. El modelo original es un modelo de texto a imagen de arquitectura de transformer de difusion con 4.000 millones de parametros; este repositorio no modifica los pesos, sino solo su formato de almacenamiento, pasando de un archivo de 7,751 GB en BF16 a un archivo `.amaf` de 5,225 GB (un 32,59 % menos). Se trata de un unico archivo de pesos que contiene 169 tensores verificados bit a bit frente al lanzamiento original.

El problema que resuelve es el coste de almacenamiento y descarga de los pesos del transformer de difusion: ahorra 2,526 GB por copia, manteniendo exactitud bit a bit respecto a la fuente BF16 y sin aplicar cuantizacion de menor precision. La relevancia es practica para entornos con ancho de banda o almacenamiento limitados, y para reducir el uso de VRAM en inferencia si se usa junto con la herramienta `amafloat-torch`. El repositorio tiene 0 descargas y 1 like en el momento de la consulta, con fecha de actualizacion del 23 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (diffusion transformer), base FLUX.2-klein-4B |
| Parametros totales | 4B (segun el identificador del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el benchmark usa 512 tokens de texto) |
| Tipos de cuantizacion | Precision nativa BF16 sin cuantizacion; el archivo estan almacenado con compresion sin perdida en formato `.amaf` |
| Idiomas soportados | no disponible (prompts de texto a imagen; no se detalla cobertura de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | Archivo `.amaf` (archivo de CLI de AmaFloat); al restaurar se obtienen `.safetensors` en BF16 |

## Arquitectura y entrenamiento

El modelo base, `black-forest-labs/FLUX.2-klein-4B`, es un transformer de difusion para generacion de imagenes a partir de texto. Este repositorio no aporta informacion sobre el entrenamiento del modelo original: no se detallan numero de tokens, composicion del dataset ni si se empleo RLHF, DPO o refinamiento posterior. El modelo base es de 4.000 millones de parametros y la inferencia de referencia se ejecuta en BF16/FP16.

La innovacion de este repositorio es exclusivamente de almacenamiento: AmaFloat comprime los 169 tensores de pesos verificados sin perdida y los empaqueta en un archivo `.amaf`. La descompresion requiere la CLI `amafloat` compilada desde una revision concreta del repositorio (cargo build --locked --release -p amafloat-cli). Los archivos `.amaf` no son checkpoints `.amaf.safetensors` de ComfyUI ni pesos directamente cargables por Diffusers; una vez restaurados a `.safetensors`, se usan en lugar del directorio original `transformer` del modelo base. El ahorro de VRAM documentado (26,4 % en el transformer residente) requiere `amafloat-torch`, que decodifica en GPU; solo restaurar el archivo `.amaf` no proporciona ese ahorro.

## Capacidades

- Generacion de imagenes a partir de texto (pipeline `text-to-image`), con el transformer de difusion de FLUX.2-klein-4B.
- No se documentan capacidades de generacion de texto, codigo, matematicas ni vision por parte de este modelo.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento de multiples pasos.
- Capacidades multilingues: no disponible.
- Capacidad especial: compresion sin perdida de pesos con verificacion bit a bit de 169 tensores frente al lanzamiento original BF16.

## Casos de uso

- Reduccion del almacenamiento en registries y copias de modelos: permite guardar el transformer de FLUX.2-klein-4B en 5,225 GB en lugar de 7,751 GB, ahorrando 2,526 GB por copia, con restauracion exacta bit a bit antes de inferir.
- Descarga en entornos con ancho de banda limitado: el archivo `.amaf` reduce la transferencia en un 32,59 % respecto al BF16 original, manteniendo la misma calidad de pesos tras la descompresion.
- Generacion de imagenes de 1024×1024 con requisitos de VRAM reducidos: con `amafloat-torch`, el transformer residente en T4 pasa de 7,22 GiB a 5,32 GiB (un 26,4 % menos), lo que facilita usarlo en GPUs con menos memoria.
- Verificacion de integridad de artefactos: el repositorio incluye `SHA256SUMS` y `manifest.json` con hashes y tamanos por shard, util en pipelines de distribucion de modelos que requieren trazabilidad.
- Investigacion de formatos de compresion de pesos: sirve de referencia para comparar tiempos de decodificacion frente a ahorros de memoria (en T4, +5,6 % de tiempo a 1024×1024 y +16,3 % a 512×512 en FP16).
- Reproduccion de resultados de benchmark: incluye scripts y mediciones brutas (`benchmarks/klein-T4.json` y `benchmarks/klein-T4-FP16.json`) para validar el rendimiento en Tesla T4 con PyTorch 2.14.1+cu130 y Diffusers 0.43.0.
- Uso en entornos de produccion de imagen donde no se permite degradar precision: al mantener BF16 bit a bit, se puede sustituir el transformer original sin cambiar el pipeline de generacion una vez restaurado.

## Benchmarks y rendimiento

Los datos publicados se refieren exclusivamente al transformer de difusion en una NVIDIA Tesla T4 (Google Colab), batch 1, entradas sinteticas fijas, 512 tokens de texto y sin offload a CPU. No son tiempos de generacion end-to-end ni evaluaciones de calidad de imagen.

| Prueba | Denso (baseline) | AmaFloat | Diferencia |
|---|---:|---:|---:|
| FP16, 512×512, tiempo por forward | 585,1 ms | 680,5 ms | +16,3 % |
| FP16, 1024×1024, tiempo por forward | 2.360,5 ms | 2.492,2 ms | +5,6 % |
| VRAM BF16 residente antes de entradas | 7,22 GiB | 5,32 GiB | -26,4 % |
| VRAM BF16 pico, 512×512 | 7,90 GiB | 6,00 GiB | -24,1 % |
| VRAM BF16 pico, 1024×1024 | 12,07 GiB | 10,17 GiB | -15,8 % |

Los tensores de salida coincidieron bit a bit con el baseline en ambas resoluciones y dentro de cada precision evaluada. Las mediciones se realizaron alternando variantes en orden ABBA, con 4 calentamientos y 20 pasadas cronometradas por variante y resolucion. No hay datos de benchmarks de calidad de imagen (FID, CLIP score) ni de tareas estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM del transformer en BF16: 7,22 GiB residente con el baseline y 5,32 GiB con AmaFloat (medido en T4, batch 1, 512 tokens de texto, sin offload).
- VRAM pico del transformer en BF16: 7,90 GiB (512×512) y 12,07 GiB (1024×1024) con el baseline; 6,00 GiB y 10,17 GiB con AmaFloat. No incluye el contexto CUDA ni la cache del allocator, y corresponde solo al transformer, no al pipeline completo (VAE, text encoder y scheduler aparte).
- GPU probada: NVIDIA Tesla T4 (Google Colab). No hay datos publicados para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo siempre que se disponga de memoria suficiente para el transformer y el resto del pipeline; no se proporcionan cifras concretas para modelos de consumo.
- Opciones de despliegue: la unica ruta documentada es restaurar con la CLI `amafloat` a `.safetensors` y usar esos pesos en Diffusers 0.43.0 (o en el pipeline del modelo base). No se documenta compatibilidad directa con vLLM, llama.cpp, Ollama ni TGI; los archivos `.amaf` no son cargables directamente por Diffusers ni por ComfyUI. `amafloat-torch` es necesario para el ahorro de VRAM en GPU.
- Latencia medida en T4: 680,5 ms por forward en FP16 a 512×512 y 2.492,2 ms a 1024×1024 (AmaFloat). No se publica throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLUX.2-klein-4B-AmaFloat (este repo) | 4B | no disponible | Torres FP16 en T4 y reduccion del 26,4 % de VRAM residente en BF16 frente al base | Apache-2.0 | Hugging Face, requiere compilar la CLI AmaFloat |
| black-forest-labs/FLUX.2-klein-4B (original) | 4B | no disponible | Baseline de referencia del repositorio (7,22 GiB residente BF16, 2.360,5 ms a 1024×1024) | Apache-2.0 | Hugging Face, carga directa en Diffusers |
| Otras alternativas de texto a imagen de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de calidad de imagen ni de otros modelos de texto a imagen en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio solo contiene el transformer de difusion. Es obligatorio obtener el scheduler, VAE, text encoder(s), tokenizers y configuracion del pipeline desde el lanzamiento upstream del modelo base.
- Los archivos `.amaf` no son pesos cargables directamente por Diffusers ni por ComfyUI. Se requiere la CLI `amafloat` compilada desde la revision concreta indicada en la model card para descomprimirlos a `.safetensors`.
- El ahorro de VRAM del 26,4 % solo se obtiene con `amafloat-torch`. Restaurar el archivo `.amaf` en disco no reduce la memoria en GPU.
- El proceso de decodificacion anade tiempo: +5,6 % a 1024×1024 y +16,3 % a 512×512 en FP16 en T4. No hay datos de latencia en otras GPU.
- Los benchmarks publicados cubren solo el transformer en T4 con entradas sinteticas y 512 tokens de texto; no miden calidad de imagen ni rendimiento end-to-end.
- Las limitaciones y sesgos propios del modelo generativo de imagenes deben consultarse en la model card upstream de FLUX.2-klein-4B; en la informacion disponible no se detallan.
- Licencia Apache-2.0 declarada en este repositorio; los pesos originales pertenecen a Black Forest Labs y solo se ha cambiado el formato de almacenamiento.
- Repositorio con 0 descargas y 1 like, actualizado el 23 de diciembre de 2026; puede carecer de validacion de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AmaLS367/FLUX.2-klein-4B-AmaFloat
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Revision del transformer upstream referida en la model card: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B/tree/e7b7dc27f91deacad38e78976d1f2b499d76a294
- Repositorio GitHub de AmaFloat (CLI): https://github.com/AmaLS367/AmaFloat/tree/f047fce191ed0249bb2e16947fcce000d09f635f
- `amafloat-torch`: https://github.com/AmaLS367/AmaFloat/tree/de3ff7e2ba8fb3ee31f016352aaff637d1fc44cf/crates/amafloat-torch
