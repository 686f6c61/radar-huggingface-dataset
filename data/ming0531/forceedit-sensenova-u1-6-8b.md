# ming0531/ForceEdit-SenseNova-U1.6-8B

## Resumen

ForceEdit para SenseNova-U1.6-8B-MoT es un adaptador LoRA de rango 16 (194 MB) que se aplica sobre el modelo base `sensenova/SenseNova-U1.6-8B-MoT`, un editor de imagen unificado con arquitectura Mixture-of-Transformers (MoT) y sin VAE (pixel-patch). Lo desarrolla ming0531 y se distribuye bajo licencia Apache 2.0 con pesos en safetensors para la librería `diffusers`.

El adaptador implementa Debiased Self-Forcing (DSF), una técnica orientada a eliminar la deriva de color acumulada y el colapso visual que aparecen al re-codificar en espacio de píxeles en ediciones multi-turno. Según la model card, reduce el LPIPS de LME-15 un 93 % (0,1118 → 0,0079), aumenta el PSNR en +17,7 dB (21,92 → 39,62 dB) y mantiene CLIP-I de 0,9618 tras 200 turnos, con 681 ms por turno y 33,5 GiB de VRAM.

Es relevante porque aborda un problema práctico de los editores de imagen sin VAE: la degradación acumulativa en cadenas largas de edición, donde los métodos estándar (Emu Edit, VAE-LFA, FreqEdit) pierden calidad de forma progresiva.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT) sin VAE, con rectified flow y adaptador LoRA de rango 16 |
| Parámetros totales | 8B en el modelo base (SenseNova-U1.6-8B-MoT); el adaptador LoRA ocupa 194 MB |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`pytorch_lora_weights.safetensors` + `lora_meta.json`) |

## Arquitectura y entrenamiento

El modelo base es un editor de imagen pixel-patch con arquitectura MoT y sin VAE, lo que implica que la imagen se procesa directamente en espacio de píxeles mediante re-codificación por parches. El adaptador ForceEdit es un LoRA de rango 16 entrenado con Debiased Self-Forcing (DSF), una técnica que corrige el sesgo acumulado que surge al re-codificar píxeles en cada turno de edición.

La model card indica que el adaptador debe usarse siempre con re-codificación en modo `pixel` y con PAB en espacio de píxeles (`scripts/train_sensenova.py` y `forceedit/pab.py` del repositorio de GitHub). Se recomienda apilarlo con el LoRA oficial de 8 pasos (`SenseNova-U1.6-8B-MoT-LoRA-8step-v1.0.safetensors`) y aplicar una escala DSF de 1,00. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Edición de imagen multi-turno en espacio de píxeles sin VAE.
- Cadenas largas de edición: la model card reporta estabilidad hasta 200 turnos con CLIP-I de 0,9618.
- Integración con el LoRA oficial de 8 pasos para inferencia rápida (681 ms por turno).
- Compatibilidad con la librería `diffusers` y pipeline `image-to-image`.
- Soporte de PAB (pixel-space PAB) para reducir deriva acumulada.
- No se dispone de información sobre tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Edición iterativa de producto en comercio electrónico: cadenas de 20-200 ajustes sucesivos (color, fondo, iluminación) sobre una misma imagen sin deriva de color acumulada, gracias a la reducción del 93 % en LPIPS reportada.
- Retoque fotográfico por lotes en pipelines de diseño: aplicar el LoRA sobre SenseNova-U1.6-8B-MoT con re-codificación en píxeles y 8 pasos para mantener 681 ms por turno en producción.
- Herramientas de edición conversacional: integración en interfaces donde el usuario encadena instrucciones ("cambia el fondo", "quita el objeto", "ajusta el tono") y el modelo mantiene coherencia visual en turnos largos.
- Generación de variantes controladas en marketing: partir de una imagen base y producir variantes con PSNR alto (39,62 dB en LME-15) para conservar fidelidad respecto al original.
- Restauración y limpieza de imágenes con múltiples pasos: usar el adaptador para evitar el colapso visual que sufren los métodos comparados (Vanilla, VAE-LFA, FreqEdit) en cadenas largas.
- Investigación en edición de imagen sin VAE: el adaptador sirve como referencia reproducible para estudiar el efecto de DSF y PAB en espacio de píxeles, con código y paper públicos.
- Demo interactiva en ZeroGPU Space: probar el pipeline completo (modelo base + LoRA de 8 pasos + ForceEdit) sin infraestructura propia.

## Benchmarks y rendimiento

Resultados reportados en la model card para SenseNova-U1.6-8B-MoT con 8 pasos y re-codificación en píxeles:

| Método | LME-15 PSNR ↑ | LME-15 LPIPS ↓ | LME-15 ΔE ↓ | T200 LPIPS ↓ | T200 CLIP-I ↑ | T200 DINO ↓ | VLM Q/P ↑ | Latencia |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Vanilla | 21,92 | 0,1118 | 8,15 | 0,7615 | 0,4457 | 0,9555 | — | 626 ms |
| Emu Edit (CVPR24) | 25,29 | 0,0570 | 3,42 | 0,4547 | 0,3563 | — | 1,75 / — | 621 ms |
| VAE-LFA* (pixel EMA) | 20,81 | 0,1266 | 9,92 | 0,7552 | 0,4440 | — | 1,75 / — | 607 ms |
| FreqEdit (CVPR26) | 22,49 | 0,1078 | 7,68 | 0,7736 | 0,4476 | — | 1,75 / — | 622 ms |
| DSF only | 31,86 | 0,0343 | 2,94 | — | — | — | — | 620 ms |
| PAB only (train-free) | 31,12 | 0,0215 | 2,19 | — | — | — | — | 685 ms |
| ForceEdit (propuesto) | 39,62 | 0,0079 | 1,10 | 0,0634 | 0,9618 | 0,1907 | 5,00 / 4,00 | 681 ms |

## Requisitos de hardware

- VRAM reportada en la model card: 33,5 GiB en el escenario de 200 turnos con 681 ms por turno.
- El adaptador LoRA ocupa 194 MB; el modelo base SenseNova-U1.6-8B-MoT de 8B requiere memoria adicional no detallada.
- GPU recomendadas: no disponible en la información proporcionada. Por el consumo de 33,5 GiB, no cabe en GPUs de consumo de 24 GB en la configuración reportada.
- Opciones de despliegue: `diffusers` (pipeline `image-to-image`), con scripts de entrenamiento e inferencia en el repositorio de GitHub (`scripts/train_sensenova.py`, `forceedit/pab.py`).
- Demo pública en ZeroGPU Space de Hugging Face.
- Latencia: 681 ms por turno; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (LME-15 PSNR / LPIPS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ForceEdit (SenseNova-U1.6-8B-MoT) | 8B base + LoRA 194 MB | No disponible | 39,62 dB / 0,0079 | Apache 2.0 | Hugging Face + GitHub + Space |
| Emu Edit (CVPR24) | No disponible | No disponible | 25,29 dB / 0,0570 | No disponible | Referencia en paper |
| FreqEdit (CVPR26) | No disponible | No disponible | 22,49 dB / 0,1078 | No disponible | Referencia en paper |
| VAE-LFA (pixel EMA) | No disponible | No disponible | 20,81 dB / 0,1266 | No disponible | Referencia en paper |

## Limitaciones y advertencias

- Requiere ejecutarse bajo re-codificación en modo `pixel` y con PAB en espacio de píxeles; no funciona igual fuera de ese pipeline.
- Está diseñado para apilarse con el LoRA oficial de 8 pasos; el uso con otras configuraciones no está documentado.
- La VRAM de 33,5 GiB limita el despliegue a GPUs de gama alta o entornos con memoria suficiente.
- El modelo base es un editor de imagen; no se documentan capacidades de texto, código, razonamiento ni tool calling.
- No se detallan sesgos conocidos ni riesgos de alucinación específicos en la model card.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base SenseNova-U1.6-8B-MoT y del LoRA oficial de 8 pasos.
- Los benchmarks reportados son del propio autor; no se han verificado de forma independiente en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ming0531/ForceEdit-SenseNova-U1.6-8B
- Modelo base: https://huggingface.co/sensenova/SenseNova-U1.6-8B-MoT
- LoRA oficial de 8 pasos: https://huggingface.co/sensenova/SenseNova-U1.6-8B-MoT-LoRAs
- Paper (arXiv 2612.16323): https://arxiv.org/abs/2612.16323
- Página del proyecto: https://ming053l.github.io/ForceEdit/
- Demo en Hugging Face Space: https://huggingface.co/spaces/ming0531/ForceEdit
- Colección ForceEdit: https://huggingface.co/collections/ming0531/forceedit-6b1a75d1be8386b11617dc6f
- Repositorio GitHub: https://github.com/ming053l/ForceEdit
- Model Zoo ForceEdit: https://huggingface.co/ming0531/ForceEdit
