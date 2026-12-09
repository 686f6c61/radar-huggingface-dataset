# hermitdave/FLUX.2-klein-9B-MLX-RCO-4.5bpw

## Resumen

FLUX.2-klein-9B-MLX-RCO-4.5bpw es una cuantizacion mixta en formato MLX del modelo de generacion de imagenes black-forest-labs/FLUX.2-klein-9B, publicado por el usuario hermitdave. No se trata de un modelo nuevo, sino de un empaquetado optimizado para Apple Silicon que reduce el peso del checkpoint original de aproximadamente 30 GiB en BF16 a unos 10,4 GiB, manteniendo el transformer DiT completo de 9B parametros (no la variante destilada). El objetivo es hacer viable la inferencia de FLUX.2 en equipos con memoria unificada limitada, como Macs con 16 o 24 GB de RAM.

La cuantizacion emplea el asignador RCO (mixed-precision por tensor) sobre el DiT, un encoder de texto a 6 bits y un VAE propio guardado con la herramienta real `save_model` de mflux. El pack esta disenado para cargarse tanto en mflux como en MLX-Serve, y se distribuye con licencia Apache 2.0. Es un artefacto de nicho, orientado a desarrolladores que ya trabajan con el ecosistema MLX y quieren ejecutar FLUX.2 localmente sin renunciar al modelo completo.

La relevancia actual radica en que FLUX.2-klein-9B es un modelo de difusion de ultima generacion para text-to-image, y esta cuantizacion demuestra que es posible comprimirlo agresivamente con perdida de fidelidad medible y acotada, documentada con metricas PSNR y LPIPS frente al pipeline BF16 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) para text-to-image, con encoder de texto y VAE |
| Parametros totales | 9B (modelo base completo, no destilado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | DiT: affine group 64, 32-bit scales, pool RCO 4.5-bit (~4.95 bpw efectivos con globales BF16); encoder de texto: 6-bit affine group 64 (~6.5 bpw); VAE: BF16 con 8 lineales mid-block a 4-bit (~16 bpw) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en layout de pack de mflux (MLX) |

## Arquitectura y entrenamiento

El modelo base FLUX.2-klein-9B es un transformer de difusion (DiT) de 9B parametros para generacion de imagenes a partir de texto, acompanado de un encoder de texto y un VAE. Esta publicacion no entrena el modelo, sino que aplica una cuantizacion de precision mixta sobre el checkpoint BF16 original. El DiT se cuantiza con el asignador RCO (budget DP sobre una base de datos de error RTN en streaming, con relMSE por tensor a varios anchos de bit y grupo 64), apuntando a un pool de 4,5 bits; la asignacion resultante es mixta y conserva globales y embeddings en BF16, alcanzando ~4,95 bpw efectivos. El encoder de texto se cuantiza a 6 bits affine (grupo 64) y el VAE se genera con la funcion real `save_model` de mflux sobre la base BF16 con `quantize=4`, produciendo 266 claves (8 lineales mid-block cuantizadas, 116 en BF16).

No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si hubo RLHF o DPO, ya que la model card de esta cuantizacion no lo detalla. La innovacion tecnica destacable es el pipeline de cuantizacion RCO de hermitdave (repositorio rco-mlx) y el empaquetado dual-runtime: el VAE propio carga tanto en mflux como en MLX-Serve, con una puerta de empaquetado que mide 39,22 dB de PSNR entre ambos runtimes a 1024x1024 con seed 42.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) a 1024x1024 y 512x512.
- Modelo completo de 9B parametros, no la variante destilada, lo que conserva la calidad del checkpoint original dentro de los limites de la cuantizacion.
- Inferencia local en Apple Silicon mediante MLX (mflux y MLX-Serve).
- Compatibilidad con el backend FLUX de MLX-Serve, fijado a 1024x1024.
- Control de semilla para reproducibilidad (seed 42 en los ejemplos).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking; es exclusivamente text-to-image.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Generacion de imagenes en local en Macs con memoria unificada limitada: el pack de ~10,4 GiB permite ejecutar FLUX.2-klein-9B en equipos donde el checkpoint BF16 de ~30 GiB no cabria, usando mflux con el comando `mflux-generate-flux2`.
- Prototipado rapido de pipelines text-to-image: desarrolladores que evaluan FLUX.2 antes de comprometerse con infraestructura GPU pueden validar prompts y parametros en un portatil Apple Silicon.
- Servicio de generacion de imagenes via API local: MLX-Serve expone `POST /v1/images/generations` sobre el directorio registrado con `POST /v1/load-model`, adecuado para demos y entornos de desarrollo sin GPU dedicada.
- Generacion de assets para pruebas de UI/UX: creacion de imagenes de relleno reproducibles (seed fija) a 512x512 o 1024x1024 para maquetas y tests automatizados.
- Investigacion sobre cuantizacion de modelos de difusion: el pack incluye datos de fidelidad (PSNR/LPIPS) y notas de asignacion RCO (`rco_allocation.json`, `RESTAMP_NOTE.md`), util para estudiar el impacto de la precision mixta en DiT.
- Evaluacion comparativa de runtimes MLX: la puerta dual-runtime (39,22 dB entre mflux y MLX-Serve) sirve para validar la portabilidad de packs cuantizados entre motores de inferencia.

## Benchmarks y rendimiento

Fidelidad medida frente al pipeline BF16 con el mismo prompt y seed (42), 4 pasos, sobre 100 prompts de DiffusionDB disjuntos del calibrado:

| Arm | PSNR vs BF16 (512², n=100) | LPIPS (512²) |
|---|---|---|
| u4te6 (este pack) | 19,03 dB | 0,2165 |
| u4bf (mismo DiT, encoder BF16) | 19,42 dB | 0,2010 |
| mlx-community 4-bit | 16,73 dB | 0,3035 |
| mlx-community 6-bit | 24,31 dB | 0,0895 |

A 1024² sobre un subconjunto de 10 prompts:

| Arm | PSNR vs BF16 |
|---|---|
| u6te6 (pack hermano de 6 bits) | 18,03 dB |
| u4bf | 16,73 dB |

Puerta de empaquetado dual-runtime (mflux 1024² de referencia vs MLX-Serve sobre el mismo directorio, mismo VAE):

| Pack | PSNR | Resultado |
|---|---|---|
| u4te6 | 39,22 dB | PASS |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, al tratarse de un modelo de imagen.

## Requisitos de hardware

- VRAM/memoria estimada: ~10,4 GiB para el pack completo (DiT 5,23 GiB, encoder de texto 4,92 GiB, VAE 0,15 GiB, metadatos 0,08 GiB), frente a ~30 GiB del BF16.
- Hardware objetivo: Apple Silicon con MLX; se requiere memoria unificada suficiente para el pack mas el overhead de inferencia (orientativo: 16 GB o mas).
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el formato es MLX y esta pensado para silicio Apple; no se documenta soporte CUDA.
- Despliegue: mflux (`mflux-generate-flux2`) y MLX-Serve (endpoints `/v1/load-model` y `/v1/images/generations`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| FLUX.2-klein-9B-MLX-RCO-4.5bpw (este) | 9B | No disponible | MLX safetensors | Apache 2.0 | ~10,4 GiB, PSNR 19,03 dB a 512² |
| mlx-community flux2-klein-9b-4bit | 9B | No disponible | MLX | No disponible | PSNR 16,73 dB, LPIPS 0,3035 |
| mlx-community flux2-klein-9b-8bit | 9B | No disponible | MLX | No disponible | PSNR 24,31 dB, LPIPS 0,0895 |
| black-forest-labs/FLUX.2-klein-9B (BF16) | 9B | No disponible | safetensors | Apache 2.0 | ~30 GiB, referencia de fidelidad |

## Limitaciones y advertencias

- Compresion con perdida: la cuantizacion introduce degradacion medible (PSNR 19,03 dB a 512² frente a BF16), inferior a la de un pack de 6 bits pero superior a la de un 4-bit estandar.
- Solo text-to-image: no soporta otras modalidades ni tareas.
- Las cifras de fidelidad son de una sola semilla (42) y un schedule de 4 pasos; el subconjunto a 1024² es de solo 10 prompts, por lo que la senal principal es la tabla de 100 prompts a 512².
- El VAE es propio (generado con `save_model` de mflux), no el comunitario; aunque la puerta de empaquetado lo valida, difiere del VAE de referencia.
- Dependencia del ecosistema MLX: no es portable a CUDA ni a otros runtimes sin conversion.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base black-forest-labs/FLUX.2-klein-9B.
- Riesgo de sesgos y alucinacion visual inherente al modelo base; no se documentan mitigaciones especificas en esta cuantizacion.
- Idiomas soportados no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/hermitdave/FLUX.2-klein-9B-MLX-RCO-4.5bpw
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-9B
- Pipeline de cuantizacion rco-mlx: https://github.com/hermitdave/rco-mlx
- Runtime mflux: https://github.com/mflux-community/mflux
- Packs de comparacion mlx-community: https://huggingface.co/mlx-community
