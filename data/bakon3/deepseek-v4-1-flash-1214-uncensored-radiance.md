# bakon3/DeepSeek-V4.1-Flash-1214-Uncensored-Radiance

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-Radiance es un contenedor de inferencia en formato `.rad` del modelo DeepSeek-V4.1-Flash-1214 (763 000 millones de parámetros, arquitectura MoE, licencia MIT) desarrollado por DeepSeek. Lo publica el usuario bakon3 en Hugging Face, empaquetando los pesos oficiales cuantizados, la plantilla de chat 1214, la torre de visión en bf16 y el cabezal DSpark de decodificación especulativa en un único archivo de 265,38 GiB para el motor Radiance sobre GPUs AMD RDNA4 con ROCm.

La particularidad del contenedor es que incorpora una LoRA de tipo rank-1 de AtomicChat que elimina las capas de rechazo del modelo base (abliteración), fusionada en 122 sitios (salida de atención, expertos enrutados, expertos compartidos y KV de Engram) antes de la cuantización. El resultado es un modelo de 763B con contexto declarado de 409 600 tokens, pensado para despliegues de 4× AMD Radeon AI PRO R9700 de 32 GB.

Es relevante porque demuestra un flujo completo de cuantización agresiva (IQ2_XXS/IQ3_XXS en expertos enrutados) que permite servir un MoE de 763B en 128 GB de VRAM total con decodificación especulativa nativa, algo inusual en el ecosistema AMD/ROCm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con expertos enrutados, expertos compartidos y tabla Engram; torre de visión bf16) |
| Parametros totales | 763 000 millones (modelo base); contenedor cuantizado de 265,38 GiB |
| Parametros activos | no disponible |
| Longitud de contexto | 409 600 tokens (configurado con `--max-model-len 409600`) |
| Tipos de cuantizacion | IQ2_XXS (capas 0-35 expertos), IQ3_XXS (capas 36-39 expertos), q6_K (atención, expertos compartidos, embedding, output), IQ4_NL (tabla Engram), MXFP4 (drafter DSpark), bf16 (torre de visión) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Contenedor `.rad` (Radiance), archivo único de 284 954 742 784 bytes |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con expertos enrutados, expertos compartidos y una tabla Engram (memoria de asociación de tokens) reconstruida desde el tokenizador oficial con `data/engram_tables.py`. Los pesos originales se distribuyen en safetensors con lineales en fp8 y expertos enrutados en fp4. El contenedor añade un cabezal DSpark de bloques de 5 tokens con expertos MXFP4 (7,92 GiB) para decodificación especulativa, y una torre de visión en bf16 (925,58 MiB) embebida.

La cuantización es por tensor y usa una imatrix compatible con la versión 1214: los expertos enrutados de las capas 0 a 35 se codifican en IQ2_XXS y los de las capas 36 a 39 en IQ3_XXS, mientras que atención, expertos compartidos, embedding y salida usan q6_K. La edición "uncensored" proviene de una LoRA rank-1 de AtomicChat convertida a PEFT y fusionada con fuerza 1 mediante `rad-convert --lora` antes de cuantizar. No hay información disponible sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento de propósito general.
- Generación de código (HumanEval 156/164, 95,1 %) y matemáticas (GSM8K 196/200, 98,0 %).
- Soporte de tool calling / function calling (prueba de humo 3/3 superada).
- Capacidades de visión (torre de visión bf16 embebida; prueba de humo superada).
- Contexto muy largo de hasta 409 600 tokens.
- Decodificación especulativa nativa con el cabezal DSpark de 5 tokens.
- Modo "uncensored": la LoRA reduce los rechazos (1/16 rechazos en una sonda de seguridad reducida).
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de código en producción: el modelo supera HumanEval al 95,1 % y admite tool calling, por lo que puede integrarse en pipelines de revisión de código o generación de tests con contexto de repositorio completo gracias a sus 409 600 tokens.
- Atención al cliente automatizada: con ventana de 409 600 tokens puede mantener conversaciones multi-turno con historial extenso y documentos adjuntos sin truncar.
- Análisis de documentos largos con visión: la torre de visión embebida permite procesar capturas, diagramas o páginas escaneadas junto a texto extenso.
- Razonamiento matemático y financiero: GSM8K al 98,0 % lo hace adecuado para cálculo de escenarios, conciliación de datos o resolución de problemas numéricos en pipelines internos.
- Agentes multi-paso en local: el soporte de tool calling y la decodificación especulativa DSpark (hasta 120,4 tok/s en código fresco) permiten ejecutar bucles de agente sobre 4× R9700 sin depender de la nube.
- Investigación sobre alineación y seguridad: la versión abliterada sirve para estudiar el comportamiento de modelos sin capas de rechazo, comparando tasas de rechazo y calidad frente al modelo base.
- Despliegue soberano en hardware AMD: el contenedor `.rad` está pensado para infraestructura ROCm/RDNA4, útil en entornos que exigen GPU AMD y datos on-premise.

## Benchmarks y rendimiento

Mediciones del autor en 4× AMD Radeon AI PRO R9700 32 GB (gfx1201), decodificación greedy (`temperature: 0`), Radiance 1214 con `--max-model-len 409600`:

| Benchmark | Resultado | n |
|---|---:|---:|
| HumanEval | 156/164 (95,1 %) | 164 |
| GSM8K | 196/200 (98,0 %) | 200 |
| Tool-call smoke | 3/3 | 3 |
| Vision smoke | pass | 1 |
| Sonda de rechazo (subconjunto de seguridad) | 1/16 rechazos | 16 |
| Decodificación concurrente larga | 4/4 flujos OK, 139,9 tok/s agregados | 4 × 4096 tokens |
| Prefill en frío | 3 426 tok/s en prompt de 25 696 tokens | 1 |
| Decodificación en caliente | código 48,74 tok/s, prosa 53,08 tok/s | 10 repeticiones |
| DSpark + lookup quick decode | 99,6 tok/s combinado; código fresco 120,4 tok/s; prosa fresca 60,2 tok/s | sonda rápida |

No se han publicado comparativas con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada: el contenedor ocupa 265,38 GiB en disco; el autor lo ejecuta en 4× AMD Radeon AI PRO R9700 de 32 GB (128 GB totales) con expert tiering y caché KV de 409 600 tokens.
- GPU probadas: 4× AMD Radeon AI PRO R9700 32 GB (gfx1201, RDNA4) con `--tp 4 --tp-wire exact`.
- No cabe en GPUs de consumo (RTX 4090, etc.) por el tamaño total de pesos y la necesidad de ROCm/RDNA4.
- Opciones de despliegue: motor Radiance (formato `.rad`), con soporte de ROCm; no hay versiones GGUF ni safetensors en este repositorio.
- Latencia y throughput: prefill en frío de 3 426 tok/s; decodificación en caliente de 48,74 tok/s en código y 53,08 tok/s en prosa; con DSpark + lookup hasta 120,4 tok/s en código fresco y 139,9 tok/s agregados en 4 flujos concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento conocido |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-Radiance (este) | 763B (MoE) | 409 600 | MIT | `.rad` | HumanEval 95,1 %, GSM8K 98,0 % |
| DeepSeek-V4.1-Flash-1017-uncensored-rad | no disponible | no disponible | MIT | `.rad` (251,13 GiB, UD-IQ1_S) | no disponible |
| DeepSeek-V4.1-Flash-1017-IQ2XXS-vision-uncensored-rad | no disponible | no disponible | MIT | `.rad` (259,09 GiB, IQ2_XXS) | no disponible |
| DeepSeek-V4.1-Flash-1214 (base oficial) | 763B | no disponible | MIT | safetensors (fp8/fp4) | no disponible |

## Limitaciones y advertencias

- La edición "uncensored" reduce rechazos pero no garantiza seguridad ni precisión; la sonda de rechazo es de 16 casos y no constituye una evaluación de seguridad.
- Riesgo de alucinación inherente a modelos de este tamaño; no hay datos publicados de calibración.
- Idiomas soportados no disponibles; el comportamiento multilingüe no está verificado.
- Licencia MIT: permite uso comercial, pero el contenedor es una copia modificada (cuantización, Engram reconstruida, torre de visión y plantilla embebidas, LoRA de AtomicChat fusionada) y el autor no ofrece garantías.
- Dependencia fuerte del motor Radiance y de hardware AMD RDNA4 con ROCm; no hay alternativa GGUF ni soporte CUDA documentado.
- El contexto de 409 600 tokens exige expert tiering y memoria considerable; el rendimiento decae fuera de la configuración probada.
- Los benchmarks son del autor, con n reducido en algunas pruebas (tool-call 3/3, vision 1, rechazo 16) y sin comparación independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bakon3/DeepSeek-V4.1-Flash-1214-Uncensored-Radiance
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- LoRA de AtomicChat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF/tree/main/lora
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Colección de contenedores Radiance: https://huggingface.co/collections/bakon3/deepseek-v41-flash-radiance-6af1ddf468e089a2acfccafd
- Contenedor 1017 uncensored: https://huggingface.co/bakon3/DeepSeek-V4.1-Flash-1017-uncensored-rad
- Contenedor 1017 IQ2XXS con visión: https://huggingface.co/bakon3/DeepSeek-V4.1-Flash-1017-IQ2XXS-vision-uncensored-rad
