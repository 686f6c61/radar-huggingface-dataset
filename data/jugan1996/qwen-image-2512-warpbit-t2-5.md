# Jugan1996/Qwen-Image-2512-WarpBit-T2.5

## Resumen

Qwen-Image-2512-WarpBit-T2.5 es un checkpoint pre-cuantizado del modelo de difusion texto-a-imagen Qwen-Image-2512 de Alibaba, publicado por el usuario Jugan1996 sobre la tecnologia WarpBit v0.2 de Lishu-Technologies. El modelo base es un transformer de difusion de 20 000 millones de parametros (MMDiT, 38,06 GiB en BF16) y este checkpoint lo comprime hasta 7,30 GiB mediante una cuantizacion de 2,50 bits con trellis NLFSR de 1024 estados y anclajes de trayectoria DiT_X10.

La relevancia practica es clara: reduce el peso del transformer un 80,8 % y permite ejecutar denoising a 1024x1024 en una unica GPU de consumo de 8 GB con cero offload de bloques a CPU, algo inviable con el modelo original, que requiere mas de 40 GB de VRAM. El autor reporta una similitud coseno de 0,9960 en el paso fino de denoising (t=0,05) frente al BF16 original.

El modelo esta disponible en diffusers y ComfyUI, con soporte para prompt en ingles y chino, y se distribuye bajo licencia Apache-2.0 para los pesos, aunque el runtime WarpBit tiene licencia AGPL-3.0 con opcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MMDiT (transformer de difusion multimodal) sobre Qwen-Image-2512 |
| Parametros totales | 20 000 millones (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2,50 bits (T2.5-1024S-X10) con anclajes en 4,125 bits (H4) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 (pesos); runtime WarpBit AGPL-3.0 + comercial |
| Formato de pesos | diffusers (checkpoint pre-cuantizado, 7,30 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen-Image-2512 es un transformer de difusion de 20 000 millones de parametros con backbone MMDiT (multimodal diffusion transformer) y 60 bloques de atencion cruzada conjunta entre modalidades. Este checkpoint no reentrena el modelo, sino que aplica cuantizacion post-entrenamiento con WarpBit v0.2: un trellis NLFSR de 1024 estados y cero tablas de busqueda (Zero-LUT) que alcanza el 98,3 % del limite de Shannon con una eficiencia de codificacion de 2,50 bits por peso.

La innovacion tecnica destacable es la cirugia del bloque 0: el autor detecta un pico de 400x en el canal unico `silu(temb)` dentro de `transformer_blocks.0.img_mod.1` que generaba rejillas de piel de 16x16 pixeles. Proteger ese bloque con +78 MiB (0,28 % del total) eleva la similitud coseno en t=0,05 de 0,462 a 0,9960 y reduce el ratio FFT de rejilla facial de 1,02x a 0,83x. Ademas, las 60 salidas de atencion cruzada y los anclajes de bloque tempranos y tardios se promueven a 4,125 bits (H4). No se documentan datos de entrenamiento ni procesos de RLHF/DPO en la informacion disponible.

## Capacidades

- Generacion de imagenes texto-a-imagen a 1024x1024 con 45 pasos de denoising.
- Preservacion de detalle fino en rostros y piel tras la cuantizacion (sin rejillas de 16x16).
- Soporte bilingue de prompts en ingles y chino.
- Integracion con diffusers y ComfyUI (soporte Windows sin compilacion).
- Ejecucion con cero offload de bloques a CPU en GPUs de 8 GB.
- Compatibilidad con el ecosistema Qwen-Image para pipelines de imagen.
- No se documentan capacidades de tool calling, agentes, vision de entrada ni audio.

## Casos de uso

- Generacion de imagenes en estaciones de trabajo con GPU de 8 GB: el checkpoint de 7,30 GiB permite denoising a 1024x1024 en una RTX 3060 de 12 GB con pico de 8,06 GiB, habilitando creacion de imagenes local sin servicios en la nube.
- Prototipado rapido de pipelines texto-a-imagen: al integrarse en diffusers, se puede iterar sobre prompts y parametros de muestreo en un portatil con GPU de consumo.
- Produccion en ComfyUI: el soporte sin compilacion en Windows permite desplegar flujos de trabajo de generacion de imagenes en equipos de diseno sin infraestructura dedicada.
- Investigacion sobre cuantizacion extrema: sirve como referencia reproducible para estudiar el impacto de 2,50 bits en la calidad de difusion y comparar con el BF16 original.
- Generacion de imagenes bilingues en mercados hispanohablantes y chinos: los prompts en chino e ingles cubren casos de contenido localizado.
- Reduccion de costes de inferencia: el menor uso de VRAM permite mayor densidad de instancias por GPU en entornos de serving, aunque el throughput concreto no esta documentado.

## Benchmarks y rendimiento

| Metrica | BF16 original | WarpBit-H4 (12 GB) | WarpBit v0.2 T2.5-X10 (este repo) |
|---|---|---|---|
| Tamano del transformer | 38,06 GiB | 9,95 GiB (-73,9 %) | 7,30 GiB (-80,8 %) |
| VRAM pico denoise 1024x1024 | OOM (necesita 40 GB+) | 10,70 GiB | 8,06 GiB (cero offload) |
| Similitud coseno paso fino (t=0,05) | 1,0000 | 0,9969 | 0,9960 |
| Ratio FFT rejilla facial 16 px | baseline | 1,02x | 0,83x (sin rejilla) |
| Eficiencia de codificacion | — | 4,125 b/w | 2,50 b/w -> 14,80 dB (98,3 % Shannon) |

Medido en una unica RTX 3060 de 12 GB. No se han publicado resultados de benchmarks estandar (FID, CLIP score, MMLU, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 8,06 GiB de pico para denoising a 1024x1024; el transformer pesa 7,30 GiB.
- GPU recomendadas: RTX 3060 12 GB (verificada), RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, A100, H100.
- Cabe en GPU de consumo de 8 GB con cero offload; en GPUs de 8 GB estrictos conviene monitorizar el pico de 8,06 GiB.
- Opciones de despliegue: diffusers (script `run_qwen_image_12gb.py`), ComfyUI en Windows sin compilacion, runtime WarpBit con kernels CUDA.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM pico 1024x1024 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2512-WarpBit-T2.5 | 20 000 M (2,50 bits) | no disponible | 8,06 GiB | Apache-2.0 (pesos) | Hugging Face, ModelScope |
| Qwen-Image-2512 (BF16) | 20 000 M | no disponible | 40 GB+ (OOM en 12 GB) | Apache-2.0 | Hugging Face |
| WarpBit-H4 (12 GB tier) | 20 000 M (4,125 bits) | no disponible | 10,70 GiB | Apache-2.0 (pesos) | Hugging Face |

No se dispone de datos de otros modelos texto-a-imagen comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,50 bits introduce una perdida de fidelidad medible: similitud coseno de 0,9960 frente a 1,0000 del BF16, con posible degradacion en detalles finos no capturados por la metrica.
- El runtime WarpBit esta bajo AGPL-3.0; su uso en productos propietarios o servicios API requiere licencia comercial de Lishu-Technologies.
- Solo soporta prompts en ingles y chino; no se documenta soporte de otros idiomas.
- No se documentan sesgos conocidos ni tasas de alucinacion visual, pero al derivar de Qwen-Image-2512 hereda los sesgos del dataset original, no publicado en esta ficha.
- El checkpoint requiere el modelo base Qwen-Image-2512 para funcionar (script con `--base-dir`), por lo que no es autocontenido.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de los benchmarks reportados por el autor.
- Riesgo de artefactos de rejilla en casos no cubiertos por la cirugia del bloque 0; el autor solo documenta la correccion de la rejilla facial de 16x16.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/Qwen-Image-2512-WarpBit-T2.5
- ModelScope: https://modelscope.cn/models/jugan96/Qwen-Image-2512-WarpBit-T2.5
- Repositorio WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2512
