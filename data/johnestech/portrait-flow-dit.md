# johnestech/portrait-flow-dit

## Resumen

PortraitFlow-DiT es un modelo de difusion de tipo Diffusion Transformer (DiT) desarrollado por el usuario johnestech, entrenado desde cero en PyTorch para la generacion text-to-image de retratos humanos a 512x512. Se trata de un modelo compacto de aproximadamente 162 millones de parametros con arquitectura DiT-B/2 personalizada, disenado especificamente para el dominio de retratos, no como un modelo generativo de proposito general.

El modelo emplea un objetivo de Rectified Flow con prediccion de velocidad, muestreo de timesteps logit-normal y una etapa de REPA (Representation Alignment) basada en DINOv2 con annealing HASTE. La condicion textual se inyecta mediante cross-attention con flan-t5-large y AdaLN-Zero con SigLIP-2. Se entreno sobre 110.000 retratos combinando el dataset ffhq512-caption con imagenes sinteticas de FLUX.1 SFHQ-T2I.

Su relevancia radica en ser un ejemplo reproducible y ligero de pipeline DiT completo (VAE de 16 canales de FLUX.1, condicionamiento dual, REPA) con licencia MIT, lo que permite estudiar o adaptar la arquitectura sin restricciones de uso comercial. No obstante, el modelo tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026, por lo que su validacion externa es practicamente inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT-B/2 personalizado, 12 bloques, dim=768, 12 cabezas) |
| Parametros totales | ~162M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (condicionamiento textual via flan-t5-large, principalmente ingles) |
| Licencia | MIT |
| Formato de pesos | PyTorch (libreria pytorch; repo de 0.3 GB) |

## Arquitectura y entrenamiento

El backbone es un `PortraitDiT` propio con 12 bloques, dimension 768, 12 cabezas de atencion, MLP SwiGLU de dimension 2048, AdaLN-Zero, QK-RMSNorm, RoPE axial 2D y cross-attention. El objetivo de entrenamiento es prediccion de velocidad de Rectified Flow con muestreo de timesteps logit-normal, complementado con REPA de etapa 1 usando DINOv2 con annealing HASTE. El VAE es el de `diffusers/FLUX.1-vae` (16 canales, factor f8). El condicionamiento textual combina `google/flan-t5-large` via cross-attention y `google/siglip2-base-patch16-256` via AdaLN-Zero.

El entrenamiento se realizo sobre 110.000 retratos: 68.000 de `Ryan-sjtu/ffhq512-caption` y 42.000 generados con FLUX.1 SFHQ-T2I. No se detalla el numero total de tokens, la composicion exacta del dataset ni si hubo fases de RLHF o DPO (poco habitual en modelos de difusion). Tampoco se especifica el numero de pasos de entrenamiento, el batch size ni el hardware utilizado.

## Capacidades

- Generacion text-to-image de retratos humanos a resolucion 512x512.
- Condicionamiento textual en ingles mediante flan-t5-large y SigLIP-2.
- Generacion con muestreo Heun de 28 pasos y guia APG con w=5.0 (configuracion reportada en benchmarks).
- Especializacion en dominio de retratos (rostros humanos), no generacion general.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues mas alla del condicionamiento textual en ingles.
- No se documentan modos especiales como thinking mode, vision de entrada ni audio.

## Casos de uso

- Generacion de avatares sinteticos para perfiles de usuario: el modelo produce retratos 512x512 a partir de una descripcion textual, adecuado para prototipos de aplicaciones que necesitan avatares diversos sin depender de bancos de imagenes.
- Aumento de datos para entrenamiento de modelos de reconocimiento facial: al generar retratos controlados por texto, se pueden crear variaciones de iluminacion, edad o expresion para ampliar datasets de investigacion.
- Investigacion academica sobre arquitecturas DiT: el codigo y los pesos permiten reproducir y modificar un pipeline completo (Rectified Flow, REPA, VAE FLUX, condicionamiento dual) con un coste computacional bajo (162M parametros).
- Pruebas de concepto de pipelines text-to-image en entornos con recursos limitados: al ser un modelo de 0.3 GB, cabe en GPUs consumer y permite iterar rapidamente sobre diseno de arquitectura.
- Generacion de placeholders visuales en maquetas de producto: para wireframes o demos que requieren retratos de relleno sin preocupaciones de derechos de imagen.
- Fine-tuning sobre dominios especificos de retrato (por ejemplo, retratos medicos o historicos) gracias a la licencia MIT y al tamano reducido del modelo.

## Benchmarks y rendimiento

El autor reporta resultados en 4.000 retratos held-out a 512px, con muestreo Heun de 28 pasos y APG w=5.0:

| Split | Muestras | FID | FD-DINOv2 | SigLIP-2 |
|---|---|---|---|---|
| val_ffhq | 2.000 | 19.00 | 204.53 | 0.143 |
| val_sfhq | 2.000 | 19.43 | 142.88 | 0.152 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 162M parametros en fp32 (~0.65 GB de pesos) mas el VAE de FLUX.1 y los encoders de texto (flan-t5-large ~780M y SigLIP-2 base), el pico de memoria en inferencia probablemente se situa en el rango de 4-8 GB, aunque no hay dato confirmado.
- GPU recomendadas: no especificadas por el autor; por tamano, cualquier GPU consumer moderna (RTX 3060 12 GB o superior) deberia poder ejecutarlo.
- Cabe en GPU consumer: si, previsiblemente en GPUs con 8 GB o mas, condicionado por el VAE y los encoders.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (es un modelo de difusion, no un LLM). El repo usa PyTorch y `diffusers` para el VAE; el backbone `PortraitDiT` es personalizado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PortraitFlow-DiT | ~162M | 512x512 | DiT especializado en retratos | MIT | Hugging Face (0 descargas) |
| SD 1.5 | ~860M (UNet) | 512x512 | Difusion general text-to-image | CreativeML OpenRAIL-M | Ampliamente disponible |
| SDXL | ~2.6B (UNet) | 1024x1024 | Difusion general text-to-image | CreativeML OpenRAIL++-M | Ampliamente disponible |
| PixArt-Sigma | ~600M | 1024x1024 | DiT general text-to-image | OpenRAIL++ | Disponible |

La comparativa se basa en caracteristicas publicas conocidas de esos modelos; no hay benchmarks cruzados en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo muy poco validado: 0 descargas y 0 likes en Hugging Face, creado en diciembre de 2026; no hay evidencia de uso en produccion ni revision por terceros.
- Dominio restringido a retratos humanos: no es un modelo generativo general y su rendimiento fuera de ese dominio no esta documentado.
- Sesgos conocidos: no disponibles; al entrenarse con FFHQ y SFHQ, es previsible que herede sesgos demograficos de esos datasets (no confirmado por el autor).
- Riesgo de alucinacion visual y artefactos: no se documentan analisis cualitativos ni tasas de fallo.
- Limitaciones de idioma: el condicionamiento textual usa flan-t5-large, con sesgo hacia ingles; no se documenta soporte multilingue.
- Restricciones de licencia: MIT permite uso comercial, pero el VAE de FLUX.1 y los encoders (flan-t5-large, SigLIP-2) tienen sus propias licencias que deben revisarse por separado antes de uso comercial.
- Caveat para produccion: no hay informacion sobre cuantizacion, optimizacion de inferencia, ni latencias medidas; el pipeline depende de pesos externos (VAE, encoders) que no forman parte del repo de 0.3 GB.

## Enlaces

- Hugging Face: https://huggingface.co/johnestech/portrait-flow-dit
- Dataset: https://huggingface.co/datasets/Ryan-sjtu/ffhq512-caption
- VAE: https://huggingface.co/diffusers/FLUX.1-vae
- Encoder textual: https://huggingface.co/google/flan-t5-large
- Encoder visual: https://huggingface.co/google/siglip2-base-patch16-256
