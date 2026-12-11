# ming0531/ForceEdit-Fibo-2.0-edit-turbo

## Resumen

ForceEdit-Fibo-2.0-edit-turbo es un adaptador LoRA de rango 16 orientado a edicion de imagen multi-turno, publicado por el autor ming0531 sobre el modelo base briaai/Fibo-2.0-edit-turbo de BRIA. No es un modelo generativo completo, sino un peso adicional de aproximadamente 50 MB (repositorio de 0,1 GB) que se carga sobre el DiT latente de 4 pasos de Fibo-2.0-edit-turbo mediante la libreria diffusers. Su proposito es corregir la deriva acumulativa que sufren los editores de imagen iterativos cuando se encadenan muchas ediciones sobre la misma imagen.

El adaptador implementa la tecnica Debiased Self-Forcing (DSF) descrita en el articulo ForceEdit: Scaling Multi-Turn Image Editing to 1,000 Turns (arXiv:2612.16323), combinada con Progressive Anchor Blending (PAB) en el codigo de inferencia. Segun la model card, reduce el LPIPS de la prueba LME-15 en un 94 por ciento (de 0,0332 a 0,0020) y eleva el PSNR en 14,7 dB (de 28,83 a 43,49 dB) respecto al modelo base sin adaptador, manteniendo calidad estable hasta 200 turnos consecutivos de edicion.

Es relevante ahora porque los flujos de edicion conversacional de imagen (estilo "sigue editando esta foto") degradan rapidamente la fidelidad tras varias iteraciones. ForceEdit propone una solucion ligera, entrenada solo sobre el espacio latente y compatible con re-codificacion en pixeles, que se puede aplicar a un backbone ya existente sin reentrenar el modelo completo. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 16 sobre DiT latente (Latent DiT, 4 pasos, rectified flow) del modelo base Fibo-2.0-edit-turbo |
| Parametros totales | no disponible (adaptador de ~50 MB; los parametros del modelo base no se detallan en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (edicion multi-turno validada hasta 200 turnos) |
| Tipos de cuantizacion | no disponible (pesos LoRA en safetensors; se puede combinar con las cuantizaciones del modelo base, no documentadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | pytorch_lora_weights.safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo base Fibo-2.0-edit-turbo es un Diffusion Transformer (DiT) que opera en espacio latente con formulacion rectified flow y un sampler destilado de 4 pasos. Sobre el se aplica un adaptador LoRA de rango 16 (aproximadamente 50 MB) entrenado con la tecnica Debiased Self-Forcing (DSF), que consiste en entrenar el adaptador simulando cadenas de edicion autoregresivas para que el modelo aprenda a corregir la deriva acumulada en lugar de amplificarla. El adaptador se puede usar con dos modos de paso entre turnos: re-codificacion en pixeles (pixel re-encoding) o paso cerrado solo en latente (latent-only).

En inferencia se combina con Progressive Anchor Blending (PAB), un mecanismo sin entrenamiento (train-free) implementado en forceedit/pab.py del repositorio GitHub, que mezcla progresivamente la imagen original como ancla para preservar la identidad y la estructura a lo largo de muchos turnos. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO; esa informacion no esta disponible. El articulo asociado (arXiv:2612.16323) se cita como referencia tecnica completa.

## Capacidades

- Edicion de imagen multi-turno: mantiene la coherencia de la imagen a lo largo de cadenas largas de ediciones iterativas, con pruebas documentadas hasta 200 turnos.
- Edicion guiada por instrucciones en lenguaje natural sobre una imagen de entrada (pipeline image-to-image).
- Preservacion de identidad y estructura: el anclaje progresivo (PAB) reduce la deriva de color, textura y contenido respecto al original.
- Inferencia rapida: 4 pasos de muestreo, con una latencia reportada de 1.299 ms por turno.
- Dos modos de encadenamiento: re-codificacion en pixeles y paso cerrado solo en latente.
- Compatibilidad con diffusers: se carga como pesos LoRA sobre el modelo base.
- No se documentan capacidades de tool calling, agentes, vision adicional, audio ni modo de razonamiento explicito; no estan disponibles.

## Casos de uso

- Edicion fotografica conversacional: un usuario refina una foto paso a paso ("cambia el fondo", "ajusta la luz", "elimina el objeto") y el adaptador evita que la imagen se degrade o derive tras decenas de instrucciones, gracias a la estabilidad medida en 200 turnos.
- Herramientas de retoque en produccion: integrado en un editor web o de escritorio sobre Fibo-2.0-edit-turbo, permite sesiones largas de edicion con latencia de aproximadamente 1,3 s por turno, adecuada para uso interactivo.
- Generacion de variaciones consistentes de producto: en catalogos de e-commerce, aplicar cambios sucesivos de fondo, color o encuadre manteniendo la identidad del producto, con CLIP-I de 0,9976 en la prueba de 200 turnos.
- Previsualizacion de diseno grafico iterativa: disenadores que modifican un mockup muchas veces seguidas conservan la composicion original gracias al anclaje progresivo, reduciendo el retrabajo manual.
- Edicion de imagenes para marketing y redes sociales: cadenas de ajustes de estilo, recorte y color sobre una misma pieza sin perder fidelidad respecto al original (PSNR de 43,49 dB en LME-15).
- Investigacion en edicion iterativa: el adaptador sirve como referencia reproducible (pesos abiertos, codigo en GitHub y demo en Spaces) para comparar tecnicas de estabilizacion multi-turno frente a lineas base como Emu Edit, VAE-LFA o FreqEdit.
- Prototipado rapido en pipelines de difusion: al ser un LoRA pequeno, se puede intercambiar y escalar (escala recomendada 1,00) dentro de flujos existentes basados en diffusers sin reentrenar el backbone.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre briaai/Fibo-2.0-edit-turbo con 4 pasos y re-codificacion en pixeles:

| Metodo | LME-15 PSNR ↑ | LME-15 LPIPS ↓ | LME-15 ΔE ↓ | T200 LPIPS ↓ | T200 CLIP-I ↑ | T200 DINO ↓ | VLM Q/P ↑ | Latencia |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Vanilla | 28,83 | 0,0332 | 4,13 | 0,6870 | 0,4353 | 0,9209 | — | 1.139 ms |
| Emu Edit (CVPR24) | 32,70 | 0,0167 | 1,24 | 0,3679 | 0,6141 | — | 3,75 / — | 987 ms |
| VAE-LFA (2026.05.07) | 30,11 | 0,0401 | 4,64 | 0,7216 | 0,4411 | — | 2,00 / — | 985 ms |
| FreqEdit (CVPR26) | 29,40 | 0,0305 | 3,92 | 0,7586 | 0,4121 | — | 1,75 / — | 985 ms |
| DSF only | 34,37 | 0,0109 | 2,39 | — | — | — | — | 1.163 ms |
| PAB only (train-free) | 38,28 | 0,0068 | 1,55 | — | — | — | — | 1.287 ms |
| ForceEdit (Ours) | 43,49 | 0,0020 | 0,98 | 0,0005 | 0,9976 | 0,2045 | 5,00 / 4,00 | 1.299 ms |

## Requisitos de hardware

- VRAM reportada en la model card: 24,5 GiB para la configuracion de inferencia evaluada (modelo base en 4 pasos mas el adaptador y PAB).
- El adaptador LoRA en si ocupa aproximadamente 50 MB; el grueso del consumo corresponde al backbone Fibo-2.0-edit-turbo.
- Con 24,5 GiB, encaja en GPU profesionales como A100 (40/80 GB) y H100, y en consumer de gama alta con 24 GB (RTX 3090, RTX 4090); en GPUs de 16 GB o menos no esta confirmado y requeriria cuantizacion del modelo base, no documentada.
- Despliegue mediante diffusers (carga de pytorch_lora_weights.safetensors sobre el modelo base) y el codigo de forceedit/pab.py del repositorio GitHub; no se documentan integraciones con vLLM, TGI, llama.cpp ni Ollama (no aplicables a un modelo de difusion de imagen).
- Latencia reportada: 1.299 ms por turno en la configuracion evaluada; el throughput no se especifica.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / turnos | LME-15 PSNR | T200 LPIPS | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| ForceEdit (este) | LoRA r16 sobre DiT latente | ~50 MB de adaptador | 200 turnos validados | 43,49 | 0,0005 | Apache 2.0 | Hugging Face, GitHub, demo |
| Emu Edit (CVPR24) | Editor de imagen | no disponible | no disponible | 32,70 | 0,3679 | no disponible | referencia de investigacion |
| VAE-LFA (2026.05.07) | Editor de imagen | no disponible | no disponible | 30,11 | 0,7216 | no disponible | referencia de investigacion |
| FreqEdit (CVPR26) | Editor de imagen | no disponible | no disponible | 29,40 | 0,7586 | no disponible | referencia de investigacion |
| Fibo-2.0-edit-turbo (vanilla) | DiT latente 4 pasos | no disponible | no disponible | 28,83 | 0,6870 | no disponible en esta ficha | Hugging Face (briaai) |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo base briaai/Fibo-2.0-edit-turbo y, para obtener los resultados reportados, el codigo de Progressive Anchor Blending (forceedit/pab.py); sin PAB el rendimiento cae (PSNR 34,37 con DSF solo).
- Los benchmarks proceden de la propia model card del autor; no hay validacion independiente en la informacion disponible.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede introducir o eliminar elementos no solicitados, especialmente en ediciones semanticamente ambiguas.
- Sesgos: no se documentan evaluaciones de sesgo; al heredar el backbone, puede reproducir sesgos de sus datos de entrenamiento (no disponibles).
- Idiomas: no se especifica el soporte multilingue de las instrucciones de edicion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso en produccion.
- La licencia Apache 2.0 cubre el adaptador; conviene verificar la licencia del modelo base Fibo-2.0-edit-turbo antes de uso comercial.
- Consumo de 24,5 GiB de VRAM: deja fuera GPUs consumer de 16 GB o menos sin cuantizacion adicional no documentada.
- La fecha de creacion del repositorio (2026-12-11) y la referencia arXiv son las indicadas en la informacion proporcionada; no se ha verificado su contenido.

## Enlaces

- Hugging Face: https://huggingface.co/ming0531/ForceEdit-Fibo-2.0-edit-turbo
- Modelo base: https://huggingface.co/briaai/Fibo-2.0-edit-turbo
- Articulo: https://arxiv.org/abs/2612.16323
- Pagina del proyecto: https://ming053l.github.io/ForceEdit/
- Demo en Spaces: https://huggingface.co/spaces/ming0531/ForceEdit
- Coleccion ForceEdit: https://huggingface.co/collections/ming0531/forceedit-6b1a75d1be8386b11617dc6f
- Repositorio de codigo: https://github.com/ming053l/ForceEdit
- Model Zoo (11 backbones): https://huggingface.co/ming0531/ForceEdit
