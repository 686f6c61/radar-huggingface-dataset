# lite-infer/flux.2-klein-4b-nunchaku-lite-int4_r32-bnb4-text-encoder

## Resumen

Este repositorio contiene una conversión cuantizada del modelo de generación de imágenes FLUX.2-klein-4B de Black Forest Labs, publicada por el usuario lite-infer. Se trata de un checkpoint cargable directamente con Diffusers que aplica cuantización INT4 mediante SVDQ (descomposición en valores singulares con cuantización) sobre el transformer, más un codificador de texto en 4 bits NF4 vía BitsAndBytes. El objetivo es reducir drásticamente los requisitos de memoria frente al modelo denso en bf16, manteniendo una calidad de imagen cercana.

El modelo resuelve un problema práctico: el FLUX.2-klein-4B original en bf16 ocupa cerca de 20 GiB de VRAM en inferencia, lo que lo excluye de muchas GPUs de consumo. Esta build lo reduce a unos 10 GiB, a costa de aumentar la latencia en GPUs Blackwell que disponen de tensor cores FP4 nativos. Está pensada específicamente para hardware Turing, Ampere y Ada, donde el formato NVFP4 alternativo no puede ejecutarse.

La relevancia actual radica en que permite desplegar un modelo de difusión de última generación en GPUs de gama media-alta con 12-16 GB, sin necesidad de parches de grafo en tiempo de ejecución ni paquetes adicionales más allá del kernel remoto de Hugging Face. El repositorio tiene 5,2 GB y registra un volumen de descargas todavía bajo (29), lo que sugiere una adopción incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (FLUX.2-klein) con cuantización SVDQ INT4 en el transformer y codificador de texto NF4 |
| Parametros totales | 2.022.084.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 SVDQ (group size 64, rank 32, 100 objetivos SVDQ, 3 objetivos AWQ W4A16); text encoder BitsAndBytes 4-bit NF4 con cómputo bf16; seis lineales externos en bf16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (Diffusers) |

## Arquitectura y entrenamiento

El modelo base es FLUX.2-klein-4B, un transformer de difusión para texto-a-imagen. Sobre él se aplica una cuantización post-entrenamiento con la herramienta diffuse-compressor, que combina SVDQ (aproximación de bajo rango con cuantización de los factores) y AWQ para las capas lineales. Concretamente, el transformer usa `quant_method: nunchaku_lite`, con grupo de 64, rango 32 y 100 objetivos SVDQ, más 3 objetivos AWQ W4A16. Las proyecciones QKV no están fusionadas, lo que sacrifica velocidad a cambio de cargarse a través del grafo estándar de Diffusers.

La calibración se realizó con 128 prompts a 4 pasos y resolución 1024x1024. Seis lineales externos (embedders, `norm_out.linear` y `proj_out`) permanecen en bf16 para preservar estabilidad numérica, y el codificador de texto se cuantiza a 4 bits NF4 con cómputo en bf16. No se documenta en la información disponible el proceso de entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de imágenes texto-a-imagen a 1024x1024 con 4 pasos de inferencia y `guidance_scale` de 1.0.
- Carga directa mediante `Flux2KleinPipeline.from_pretrained` sin parches de grafo en tiempo de ejecución.
- Compatibilidad con el ecosistema Diffusers y con el paquete `kernels` de Hugging Face para el kernel remoto.
- Cuantización híbrida: transformer INT4 SVDQ más codificador de texto NF4, lo que reduce el espacio en disco y en VRAM.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión de entrada, audio ni modo de razonamiento explícito.

## Casos de uso

- Generación de ilustraciones en estaciones de trabajo con GPU de 12-16 GB: al reducir el pico de VRAM a unos 10 GiB, permite ejecutar FLUX.2-klein-4B en tarjetas como RTX 4070 Ti o RTX 4080 sin offload a CPU.
- Prototipado rápido de pipelines de imagen en portátiles con GPU Turing o Ampere: la carga vía `from_pretrained` estándar evita configurar parches de grafo y facilita la integración en notebooks.
- Servicios de generación de imágenes por lotes en GPUs Ada (L4, L40S): al ser INT4 el formato adecuado para estas arquitecturas, se obtiene el máximo aprovechamiento del hardware sin recurrir a NVFP4.
- Pruebas A/B de calidad frente al modelo denso: el repositorio incluye una comparación de salidas con MAE de 55,52 y RMSE de 72,18, útil para validar si la pérdida de fidelidad es aceptable en un flujo creativo.
- Generación de assets para videojuegos o marketing en entornos con presupuesto de VRAM ajustado: los 4 pasos de inferencia reducen el coste por imagen frente a schedulers de 20-50 pasos.
- Investigación en cuantización de modelos de difusión: sirve como referencia reproducible de SVDQ con rango 32 y grupo 64 sobre un transformer de 2.000 millones de parámetros.

## Benchmarks y rendimiento

| Checkpoint | Latencia | VRAM maxima |
|---|---:|---:|
| Este repo (Nunchaku Lite INT4 r32 + BNB4 text encoder) | 4,93 s (desv. 0,02 s) | 9,96 GiB |
| Nunchaku Lite NVFP4 r32 + BNB4 text encoder | 1,52 s (desv. 0,00 s) | 10,07 GiB |
| FLUX.2 Klein 4B denso bf16 | 2,31 s (desv. 0,01 s) | 19,89 GiB |

Medido en NVIDIA RTX PRO 4000 Blackwell, con un calentamiento y tres ejecuciones medidas, todo residente en GPU sin offload. La latencia cubre la llamada completa al pipeline y la VRAM es el pico de uso del dispositivo. La comparación de salidas frente al denso arroja MAE de 55,52 y RMSE de 72,18 (frente a 52,94 y 69,64 del build NVFP4).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9,96 GiB de pico con el pipeline completo residente en GPU.
- GPU recomendadas: NVIDIA RTX PRO 4000 Blackwell (medición oficial), RTX 4080/4090, L4, L40S, A10, A100. Requiere Turing o superior.
- Hopper no está soportado según la model card.
- Cabe en GPUs de consumo con 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4080). En tarjetas de 8 GB requeriría offload y no está documentado.
- Opciones de despliegue: Diffusers con el cuantizador `nunchaku_lite`, paquete `kernels` de Hugging Face y la variable `DIFFUSERS_TRUST_REMOTE_KERNELS=true`.
- Latencia: 4,93 s por imagen a 1024x1024 y 4 pasos en RTX PRO 4000 Blackwell. En GPUs Ada o Ampere la latencia no está documentada y probablemente sea mayor.

## Comparativa con modelos similares

| Modelo | Parametros | VRAM pico | Latencia (4 pasos, 1024x1024) | Licencia | Formato |
|---|---:|---:|---:|---|---|
| Este repo (INT4 r32 + BNB4) | 2,02 B | 9,96 GiB | 4,93 s | apache-2.0 | safetensors |
| Nunchaku Lite NVFP4 r32 + BNB4 | no disponible | 10,07 GiB | 1,52 s | apache-2.0 | safetensors |
| FLUX.2 Klein 4B denso bf16 | no disponible | 19,89 GiB | 2,31 s | apache-2.0 | safetensors |

No se dispone en la información proporcionada de comparaciones con otros modelos de la misma categoría (por ejemplo, versiones cuantizadas de FLUX.1 o de modelos de difusión alternativos).

## Limitaciones y advertencias

- La latencia es 2,13 veces superior a la del modelo denso en Blackwell, porque ese hardware tiene tensor cores FP4 que solo aprovecha el build NVFP4. En Blackwell conviene usar la variante NVFP4.
- No soporta Hopper; requiere Turing o superior y descarta explícitamente esta arquitectura.
- Las proyecciones QKV no están fusionadas, lo que penaliza la velocidad frente a otras builds.
- La fidelidad de imagen no es idéntica al denso: MAE de 55,52 y RMSE de 72,18 frente a la referencia bf16.
- Requiere el paquete `kernels` y una build de Diffusers con el cuantizador `nunchaku_lite`, además de `DIFFUSERS_TRUST_REMOTE_KERNELS=true`, lo que implica ejecutar código remoto.
- No se documentan sesgos, idiomas soportados ni riesgos específicos de alucinación visual en la información disponible.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base FLUX.2-klein-4B de Black Forest Labs.
- El volumen de descargas (29) y la ausencia de likes sugieren poca validación comunitaria; conviene evaluar la calidad en el caso de uso concreto antes de producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lite-infer/flux.2-klein-4b-nunchaku-lite-int4_r32-bnb4-text-encoder
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Herramienta de cuantización diffuse-compressor: https://github.com/rootonchair/diffuse-compressor
