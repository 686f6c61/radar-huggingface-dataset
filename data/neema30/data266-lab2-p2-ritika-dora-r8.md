# neema30/data266-lab2-p2-ritika-dora-r8

## Resumen

Este repositorio contiene un adaptador DoRA (Weight-Decomposed Low-Rank Adaptation) de rango 8 entrenado sobre el UNet de Stable Diffusion 1.5 para generación de imágenes texto-a-imagen en el estilo de la franquicia Pokemon. Lo desarrolla Ritika Neema (usuario `neema30`) en el contexto de la asignatura DATA 266, Laboratorio 2, Equipo 05. No es un modelo completo, sino un conjunto de pesos delta que debe combinarse con el checkpoint base `stable-diffusion-v1-5/stable-diffusion-v1-5` mediante la librería PEFT.

El adaptador modifica únicamente las proyecciones de atención del UNet (`to_q`, `to_k`, `to_v`, `to_out.0`), con 1.694.208 parámetros entrenables. Se entrena sobre el dataset `reach-vb/pokemon-blip-captions` durante 1200 pasos a resolución 512x512. Es relevante como ejemplo reproducible de ajuste fino eficiente en parámetros (PEFT) sobre modelos de difusión, con métricas de calidad publicadas (KID, CLIP score, LPIPS) y un coste de entrenamiento inferior a una GPU-hora en una A100 de 40 GB.

Su alcance es deliberadamente limitado: dominio estrecho (estilo Pokemon), licencia no comercial por herencia del dataset y ausencia de evaluación fuera de dominio. Es una pieza educativa y de experimentación, no un modelo de producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador DoRA (LoRA con descomposición de magnitud y dirección) sobre UNet de Stable Diffusion 1.5 (difusión latente, transformer convolucional) |
| Parametros totales | 1.694.208 parametros entrenables en el adaptador (el modelo base SD 1.5 no se incluye en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; condicionamiento por prompt de texto CLIP, límite estándar de 77 tokens en SD 1.5) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión completa del adaptador; el modelo base admite fp16/fp32) |
| Idiomas soportados | no disponible (los prompts dependen del text encoder CLIP de SD 1.5, predominantemente inglés) |
| Licencia | creativeml-openrail-m (con restricción adicional: dataset CC BY-NC-SA 4.0, solo uso no comercial) |
| Formato de pesos | safetensors (`adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador aplica DoRA, una variante de LoRA que descompone la actualización de pesos en un componente de magnitud y otro de dirección, lo que en la práctica mejora la estabilidad y la calidad del ajuste frente a LoRA estándar con el mismo rango. Se configura con `peft.LoraConfig(r=8, lora_alpha=8, target_modules=['to_q', 'to_k', 'to_v', 'to_out.0'], use_dora=True)` y se inyecta en el UNet mediante `pipe.unet.add_adapter(config)`, cargando después el estado con `set_peft_model_state_dict`. El text encoder y el VAE de SD 1.5 permanecen congelados.

El entrenamiento usa el dataset `reach-vb/pokemon-blip-captions` con captions generadas por BLIP, a resolución 512, semilla de entrenamiento y de partición 266, optimizador AdamW con learning rate 0.0001, 1200 pasos y batch efectivo de 4 (batch 2 con 2 pasos de acumulación). El coste medido es de 2,62 GB de memoria pico en una NVIDIA A100-SXM4-40GB y 21,62 minutos (0,3604 GPU-horas). No se documenta uso de RLHF, DPO ni decodificación especulativa; se trata de un ajuste supervisado por difusión estándar.

## Capacidades

- Generación de imágenes texto-a-imagen condicionada por prompt, especializada en el estilo visual de Pokemon.
- Ajuste fino eficiente en parámetros: solo 1,69 M de parámetros entrenables sobre un UNet de aproximadamente 860 M.
- Composición con el ecosistema Diffusers y PEFT: carga y descarga del adaptador sin duplicar el modelo base.
- Reproducibilidad documentada: semillas, hiperparámetros y métricas de evaluación publicadas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No dispone de capacidades de visión, audio ni comprensión de imágenes de entrada.
- Capacidad multilingüe no evaluada; el condicionamiento depende del text encoder CLIP de SD 1.5, orientado a inglés.

## Casos de uso

- Experimentación docente en PEFT: reproducción del laboratorio con los hiperparámetros y semillas publicados para estudiar el efecto del rango DoRA y del learning rate en la calidad de generación.
- Generación de arte conceptual de estilo Pokemon: producción de ilustraciones de criaturas ficticias para prototipos de juegos, maquetas o material didáctico sin fines comerciales.
- Aumento de datos sintéticos: generación de variaciones de imágenes con estética Pokemon para entrenar clasificadores o detectores en entornos de investigación.
- Comparativa de métodos de ajuste: uso como referencia para contrastar DoRA frente a LoRA estándar o ajuste completo en el mismo dataset y presupuesto de cómputo.
- Pruebas de pipelines de difusión: validación de flujos de carga de adaptadores con Diffusers y PEFT en entornos de CI para código de generación de imágenes.
- Estudio de sesgo de dominio: análisis de cómo un adaptador de bajo rango desplaza la distribución de salida hacia un estilo concreto y degrada el rendimiento fuera de dominio.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KID frente al split de test (prompts en dominio) | 0,04834 +/- 0,0053 |
| CLIP score (20 prompts x 2 semillas) | 0,313 |
| LPIPS entre semillas | 0,7344 |
| Memoria pico de entrenamiento | 2,62 GB (A100-SXM4-40GB) |
| Tiempo de entrenamiento | 21,62 min (0,3604 GPU-horas) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de generación de imágenes. Tampoco se ofrecen comparaciones con otros adaptadores en la model card.

## Requisitos de hardware

- VRAM para inferencia: el adaptador añade un coste despreciable; el grueso corresponde a SD 1.5 en fp16, en torno a 4-6 GB incluyendo UNet, VAE y text encoder.
- Entrenamiento verificado con 2,62 GB de pico en una NVIDIA A100-SXM4-40GB; el margen sugiere que cabe en GPUs consumer con 8 GB o más.
- GPU recomendadas: A100 o H100 para entrenamiento por lotes; RTX 3090, RTX 4090 o RTX 3060 de 12 GB para inferencia y ajuste fino ligero.
- Cabe en GPUs consumer: sí, con 8-12 GB de VRAM en fp16 para inferencia.
- Despliegue: Diffusers con PEFT (`add_adapter` + `set_peft_model_state_dict`); también es posible exportar a otros runners que soporten LoRA sobre SD 1.5, aunque DoRA requiere soporte específico.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (DoRA r8 sobre SD 1.5) | 1,69 M entrenables | no aplica | KID 0,048; CLIP 0,313 | creativeml-openrail-m + no comercial | Hugging Face |
| LoRA estándar sobre SD 1.5 (mismo dataset) | no disponible | no aplica | no disponible | depende del autor | no disponible |
| Stable Diffusion 1.5 base | ~860 M (UNet) | no aplica | no disponible | creativeml-openrail-m | Hugging Face |
| Stable Diffusion 2.1 base | ~865 M (UNet) | no aplica | no disponible | creativeml-openrail-m | Hugging Face |

No se dispone de datos comparativos publicados para adaptadores equivalentes en la información proporcionada; la comparación con LoRA estándar y con los checkpoints base se limita a parámetros y licencia.

## Limitaciones y advertencias

- Sesgo de dominio marcado hacia el estilo artístico Pokemon; el rendimiento cae con prompts fuera de dominio.
- Riesgo de alucinación visual: anatomías incoherentes, texto ilegible y artefactos propios de SD 1.5, no corregidos por el adaptador.
- Restricción de licencia: el dataset de entrenamiento es CC BY-NC-SA 4.0, por lo que el uso comercial queda prohibido aunque la licencia del adaptador sea CreativeML OpenRAIL-M.
- Sin evaluación multilingüe; los prompts en castellano pueden degradar la fidelidad respecto al inglés.
- Ventana de condicionamiento limitada por CLIP a 77 tokens, lo que restringe prompts largos y detallados.
- Repositorio de 0,0 GB: los pesos pueden no estar materializados o el tamaño reportado es incompleto; conviene verificar la descarga antes de usarlo en producción.
- Sin métricas de evaluación fuera de dominio ni comparativas con alternativas, lo que impide estimar su calidad relativa.
- Los resultados se filtraron con el safety checker de Stable Diffusion; no se documentan auditorías adicionales de sesgo o contenido.

## Enlaces

- Hugging Face: https://huggingface.co/neema30/data266-lab2-p2-ritika-dora-r8
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset: https://huggingface.co/datasets/reach-vb/pokemon-blip-captions
- PEFT (implementación de DoRA): https://github.com/huggingface/peft
- Diffusers: https://github.com/huggingface/diffusers
