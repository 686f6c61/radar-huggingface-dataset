# ming0531/ForceEdit-flux-3-image-klein

## Resumen

ForceEdit-flux-3-image-klein es un adaptador LoRA de rango 16 (32 MB) para el modelo de edicion de imagen `black-forest-labs/flux-3-image-klein`. Lo desarrolla ming0531 (Chia-Ming Lee y colaboradores) y aborda un problema concreto de la edicion multi-turno: la degradacion acumulativa de la imagen a lo largo de muchos turnos de edicion. La tecnica propuesta, Debiased Self-Forcing (DSF), se aplica como LoRA sobre el backbone Latent MMDiT de 5,6B parametros del modelo base, que opera a 16 pasos de muestreo.

El resultado principal es una reduccion del 89% en LPIPS a 15 turnos (de 0,0496 a 0,0055) y una mejora de +13,1 dB en PSNR (de 26,94 a 40,02 dB), ademas de mantener calidad en pruebas de estres de 200 turnos con CLIP-I de 0,8962. El adaptador se combina con Progressive Anchor Blending (PAB), un componente sin entrenamiento incluido en el repositorio de codigo.

Es relevante porque la edicion iterativa de imagenes es un caso de uso creciente en flujos de diseno y postproduccion, y la mayoria de los modelos de difusion no estan disenados para mantener la fidelidad tras decenas de ediciones encadenadas. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16) sobre backbone Latent MMDiT (rectified flow) |
| Parametros totales | 5,6B en el modelo base; adaptador LoRA de 32 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; ventana de turnos evaluada hasta 200) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (prompts de edicion; el modelo base acepta texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | `pytorch_lora_weights.safetensors` (LoRA sobre diffusers) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `flux-3-image-klein`, un modelo de difusion con backbone Latent MMDiT de 5,6B parametros y formulacion rectified flow, que genera en 16 pasos. El LoRA es de rango 16 y ocupa 32 MB, lo que permite cargarlo sobre el modelo base sin duplicar pesos. La innovacion central es Debiased Self-Forcing (DSF): una estrategia de entrenamiento que corrige el sesgo acumulado cuando el modelo se alimenta de sus propias salidas en ediciones encadenadas (self-forcing), evitando la deriva progresiva de la imagen.

El pipeline se completa con Progressive Anchor Blending (PAB), un mecanismo sin entrenamiento que ancla progresivamente la imagen editada a la referencia original para frenar la degradacion. El modelo soporta dos modos de paso de informacion entre turnos: re-codificacion en pixeles (`pixel`) y paso cerrado solo en latentes (`latent`). Para inferencia se recomienda escala de LoRA 1,00, 16 pasos y `vae_dtype=float32`. No se detalla en la informacion disponible el volumen ni la composicion del dataset de entrenamiento.

## Capacidades

- Edicion de imagen multi-turno: mantiene la identidad y fidelidad de la imagen a lo largo de decenas o cientos de ediciones encadenadas.
- Edicion guiada por texto sobre imagen de entrada (pipeline image-to-image).
- Estabilidad a largo plazo: evaluado en pruebas de estres de 200 turnos con CLIP-I de 0,8962.
- Dos modos de propagacion entre turnos: re-codificacion en pixeles y paso solo en latentes.
- Integracion con Progressive Anchor Blending para control adicional de la deriva.
- Compatible con el ecosistema diffusers como adaptador LoRA sobre el modelo base.
- No se documentan capacidades de tool calling, agentes, vision comprensiva ni audio.

## Casos de uso

- Edicion iterativa en diseno grafico: un disenador aplica decenas de cambios sucesivos (color, composicion, objetos) sobre una misma imagen sin que se degrade, gracias a la reduccion del 89% en LPIPS a 15 turnos.
- Postproduccion fotografica por lotes: encadenar ajustes de estilo, iluminacion y retoque sobre una foto base manteniendo PSNR alto (40,02 dB a 15 turnos) para conservar detalle.
- Flujos de trabajo conversacionales de imagen: un asistente que recibe ordenes de edicion sucesivas del usuario y las aplica sobre la misma imagen, aprovechando el modo solo-latentes para evitar re-codificaciones costosas.
- Prototipado de variantes de producto: partir de un render base y generar variaciones controladas (materiales, colores, angulos) en cadena sin perder la referencia original.
- Iteracion en pipelines de generacion aumentada: usar el adaptador como paso de refinamiento multi-turno dentro de un pipeline diffusers existente sobre flux-3-image-klein.
- Investigacion en edicion de imagen: banco de pruebas reproducible para estudiar la deriva acumulativa y comparar tecnicas de anclaje, con codigo y pesos publicos bajo Apache 2.0.

## Benchmarks y rendimiento

Resultados sobre `black-forest-labs/flux-3-image-klein` a 16 pasos con re-codificacion en pixeles:

| Metodo | LME-15 PSNR ↑ | LME-15 LPIPS ↓ | LME-15 ΔE ↓ | T200 LPIPS ↓ | T200 CLIP-I ↑ | T200 DINO ↓ | VLM Q/P ↑ | Latencia |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Vanilla | 26,94 | 0,0496 | 4,70 | 1,0610 | 0,3948 | 1,0041 | — | 1.951 ms |
| Emu Edit (CVPR24) | 30,22 | 0,0337 | 1,78 | 0,4618 | 0,5478 | — | 2,00 / — | 1.982 ms |
| VAE-LFA (2026.05.07) | 29,33 | 0,0489 | 4,63 | 1,0814 | 0,4297 | — | 2,50 / — | 1.962 ms |
| FreqEdit (CVPR26) | 27,50 | 0,0511 | 4,55 | 0,9982 | 0,3776 | — | 1,00 / — | 1.963 ms |
| DSF only | 28,63 | 0,0341 | 4,48 | — | — | — | — | 2.075 ms |
| PAB only (train-free) | 36,25 | 0,0131 | 2,03 | — | — | — | — | 2.242 ms |
| **ForceEdit (Ours)** | **40,02** | **0,0055** | **1,38** | **0,1082** | **0,8962** | **0,1782** | **5,00 / 4,75** | **2.353 ms** |

## Requisitos de hardware

- VRAM: 19,9 GiB medidos en la configuracion de referencia (16 pasos, `vae_dtype=float32`).
- El adaptador en si ocupa 32 MB; el grueso del consumo corresponde al modelo base de 5,6B.
- GPU recomendadas: no se especifican modelos concretos; 19,9 GiB excede la VRAM de GPUs de consumo de 16 GB y encaja en tarjetas de 24 GB (RTX 4090, A10G 24GB) o superiores (A100, H100).
- Cabe en GPU de consumo de 24 GB; en tarjetas de 12-16 GB requeriria reduccion de precision o tecnicas de offloading no documentadas.
- Despliegue: via diffusers cargando `pytorch_lora_weights.safetensors` sobre el modelo base; el repositorio de codigo aporta `forceedit/pab.py` para el anclaje progresivo.
- Latencia: 2.353 ms por turno en la configuracion medida (frente a 1.951 ms del modelo base sin adaptador). No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/turnos | LME-15 PSNR | LME-15 LPIPS | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ForceEdit (este) | 5,6B base + LoRA 32 MB | hasta 200 turnos | 40,02 | 0,0055 | Apache 2.0 | Hugging Face + GitHub |
| Emu Edit (CVPR24) | no disponible | no disponible | 30,22 | 0,0337 | no disponible | no disponible en esta ficha |
| VAE-LFA | no disponible | no disponible | 29,33 | 0,0489 | no disponible | no disponible en esta ficha |
| FreqEdit (CVPR26) | no disponible | no disponible | 27,50 | 0,0511 | no disponible | no disponible en esta ficha |

## Limitaciones y advertencias

- Depende del modelo base `flux-3-image-klein`; no funciona de forma autonoma y hereda sus limitaciones y requisitos de licencia.
- El rendimiento medido corresponde a la configuracion exacta (16 pasos, escala LoRA 1,00, `vae_dtype=float32`); otros ajustes pueden degradar los resultados.
- El mejor resultado requiere combinar el LoRA con PAB (codigo externo en GitHub); el LoRA por si solo (DSF only) rinde notablemente peor (PSNR 28,63 frente a 40,02).
- Consumo de 19,9 GiB de VRAM limita el despliegue en GPUs de consumo de gama media.
- No se documentan sesgos, cobertura idiomatica de los prompts ni tasas de alucinacion visual.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; ecosistema de validacion externa limitado.
- La licencia Apache 2.0 cubre el adaptador; conviene verificar los terminos del modelo base para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ming0531/ForceEdit-flux-3-image-klein
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-image-klein
- Paper (arXiv): https://arxiv.org/abs/2612.16323
- Pagina del proyecto: https://ming053l.github.io/ForceEdit/
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ming0531/ForceEdit
- Coleccion ForceEdit: https://huggingface.co/collections/ming0531/forceedit-6b1a75d1be8386b11617dc6f
- Model zoo (11 backbones): https://huggingface.co/ming0531/ForceEdit
- Codigo en GitHub: https://github.com/ming053l/ForceEdit
