# IteraCompute/IteraCoder-4B-Adaptive-NVFP4

## Resumen

IteraCoder-4B-Adaptive-NVFP4 es una compilacion cuantizada en NVFP4 (4 bits, W4A16) del modelo IteraCoder-4B-Adaptive, desarrollado por IteraCompute. Se trata de un modelo de 4.660 millones de parametros, construido sobre la arquitectura Qwen3.5, orientado a generacion de codigo, uso de herramientas (tool calling) y agentes de ingenieria de software (swe-agent), con razonamiento adaptativo mediante etiquetas think. Esta version concreta aplica cuantizacion de precision mixta con `compressed-tensors` para reducir la huella de memoria un 55,0% respecto al checkpoint BF16 original (de 8,68 GiB a 3,91 GiB).

El modelo es multimodal (pipeline image-text-to-text), con una torre de vision de 24 bloques ViT y un modulo de decodificacion especulativa (MTP) que se mantienen intactos en BF16 nativo. La cuantizacion emplea `group_size=16` con escalas FP8-E4M3 y escalas globales cofusionadas para vLLM, alcanzando un SQNR medio de 20,456 dB. Esta pensado para despliegue en GPUs NVIDIA Blackwell (RTX 5060 Ti, 5070, 5080, 5090, B200) con 8 GB o mas de VRAM.

La relevancia actual radica en que ofrece capacidades de agente de codigo con razonamiento adaptativo en un formato de 4 bits que cabe en GPUs de consumo, manteniendo proteccion BF16 nativa en los subsistemas mas sensibles (vision, puertas recurrentes DeltaNet, embeddings y normas). Su licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3.5 con atencion Gated-DeltaNet recurrente, torre de vision ViT de 24 bloques y modulo MTP de decodificacion especulativa |
| Parametros totales | 4.659.865.088 (4,66 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16), `group_size=16`, escalas FP8-E4M3, escalas globales cofusionadas para vLLM; 1.138 tensores, 1 shard safetensors |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors); tamano del repo 4,2 GB; checkpoint 3,91 GiB |

## Arquitectura y entrenamiento

El modelo base es IteraCoder-4B-Adaptive, construido sobre la arquitectura Qwen3.5. Combina atencion estandar con capas recurrentes Gated-DeltaNet (cuyas puertas `in_proj_a/b`, `conv1d`, `A_log` y `dt_bias` se preservan en BF16 nativo en esta cuantizacion) y un modulo MTP de decodificacion especulativa de 15 tensores, tambien en BF16. La torre de vision consta de 24 bloques ViT (297 tensores `model.visual.*`), mantenidos intactos en BF16 (2,04 GiB en total de pesos nativos). La cuantizacion NVFP4 solo afecta a las capas lineales (1,87 GiB cuantizados), con un SQNR medio de 20,456 dB y registro por capa en `quantization-run.json`.

El entrenamiento del modelo base se realizo sobre el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO, que segun su nombre combina SFT (supervised fine-tuning) con ORPO (optimized relative preference optimization). No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion detallada del dataset. La innovacion destacable es el razonamiento adaptativo: el modelo ajusta la longitud del razonamiento interno (etiquetas think) segun la tarea, logrando una reduccion del 15,6% global en tokens de razonamiento y del 32,6% en tareas de un solo paso (modo fast), con una mejora de precision en fast del 57,1% al 85,7% y una latencia 1,12x mas rapida.

## Capacidades

- Generacion de texto y razonamiento con modo adaptativo (etiquetas think de longitud variable segun la complejidad de la tarea).
- Generacion y edicion de codigo, orientada a tareas de ingenieria de software (swe-agent).
- Uso de herramientas y function calling (100,0% en la tarea de tool-use del benchmark de 36 tareas).
- Razonamiento multi-paso y comportamiento agentico.
- Capacidades multimodales de entrada imagen-texto (torre ViT de 24 bloques).
- Decodificacion especulativa mediante modulo MTP para acelerar la inferencia.
- Soporte multilingue limitado a ingles y chino.
- Razonamiento adaptativo con modos fast y profundo segun la tarea.

## Casos de uso

- Agente de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD para resolver issues, generar parches y ejecutar tool calling, gracias a su 100% en tool-use y su orientacion a swe-agent.
- Asistente de programacion en IDE: con 4,66 B de parametros y cuantizacion NVFP4, cabe en una GPU de 8 GB, permitiendo autocompletado y generacion de funciones con baja latencia (1,12x mas rapido gracias al razonamiento adaptativo).
- Automatizacion de revision de codigo: el modo fast de razonamiento reduce un 32,6% los tokens en tareas de un solo paso, adecuado para clasificar y comentar diffs de forma eficiente.
- Agente multimodal de soporte tecnico: la torre de vision permite interpretar capturas de pantalla o diagramas junto con texto para diagnosticar errores en entornos de desarrollo.
- Despliegue en estaciones de trabajo con GPU Blackwell de consumo: al ocupar 3,91 GiB, permite ejecutar el modelo junto con otros servicios en una RTX 5060 Ti o 5070 de 8 GB.
- Generacion de codigo en ingles y chino: util para equipos con documentacion o bases de codigo en ambos idiomas, unico par de idiomas soportado.
- Prototipado de agentes con decodificacion especulativa: el modulo MTP preservado en BF16 permite acelerar la generacion en entornos vLLM sobre Blackwell.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card del autor y corresponden a un benchmark determinista de 36 tareas con `max_new_tokens=512`, comparando el modelo base con Qwen3.5-4B. No se aportan resultados de MMLU, HumanEval o GSM8K.

| Metrica | IteraCoder-4B-Adaptive | Qwen3.5-4B (base) | Diferencia |
|---|---|---|---|
| Pass@1 global (36 tareas) | 52,8% | 41,7% | +11,1 pp |
| Tool-use | 100,0% | no disponible | no disponible |
| Precision modo fast | 85,7% | 57,1% (antes del ajuste) | +28,6 pp |
| Reduccion de tokens de razonamiento (global) | -15,6% | referencia | no disponible |
| Reduccion de tokens en tareas fast | -32,6% | referencia | no disponible |
| Aceleracion de latencia | 1,12x | referencia | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: 3,91 GiB de pesos en NVFP4; con overhead de activaciones y cache KV, se recomienda un minimo de 8 GB de VRAM.
- GPU recomendadas: NVIDIA Blackwell (RTX 5060 Ti, 5070, 5080, 5090, B200) por el soporte nativo de NVFP4; el modelo esta disenado para vLLM sobre Blackwell.
- Cabe en GPU de consumo: si, en RTX 5060 Ti de 8 GB o superiores de la familia Blackwell.
- Opciones de despliegue: vLLM (con soporte `compressed-tensors` y escalas globales cofusionadas); no se indica soporte para llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no se publican cifras absolutas de tokens por segundo; solo la aceleracion relativa de 1,12x frente al modelo base sin razonamiento adaptativo.
- Para GPUs no Blackwell o AMD ROCm, el autor recomienda la variante MXFP4 (3,80 GiB, SQNR 18,974 dB), compatible con RTX 30/40, Hopper Marlin y ROCm.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | SQNR / Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| IteraCoder-4B-Adaptive-NVFP4 | 4,66 B | no disponible | NVFP4 (W4A16) | 20,456 dB; 52,8% Pass@1 | Apache 2.0 | Hugging Face, vLLM Blackwell |
| IteraCoder-4B-Adaptive-MXFP4 | 4,66 B | no disponible | MXFP4 (W4A16) | 18,974 dB; mismas capacidades | Apache 2.0 | Hugging Face, vLLM, ROCm, RTX 30/40 |
| IteraCoder-4B-Adaptive (BF16) | 4,66 B | no disponible | BF16 | referencia (sin cuantizar) | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (base) | no disponible | no disponible | BF16 | 41,7% Pass@1 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; no se garantiza un rendimiento adecuado en castellano.
- La cuantizacion NVFP4 introduce perdida de fidelidad (SQNR medio de 20,456 dB); aunque se preservan en BF16 los subsistemas sensibles, las capas lineales cuantizadas pueden degradar tareas de precision.
- Requiere hardware NVIDIA Blackwell para aprovechar NVFP4; en GPUs anteriores el rendimiento o la compatibilidad pueden verse comprometidos (el autor sugiere MXFP4 en ese caso).
- Riesgo de alucinacion inherente a modelos de 4,66 B, especialmente en razonamiento complejo o codigo de dominio especifico.
- El benchmark de 36 tareas es determinista y con `max_new_tokens=512`; no cubre escenarios de contexto largo ni tareas fuera de codigo y agentes.
- No se dispone de informacion sobre la longitud de contexto maxima, lo que limita la planificacion de despliegues con documentos extensos.
- El uso comercial esta permitido por la licencia Apache 2.0, pero conviene verificar las condiciones del modelo base y del dataset de entrenamiento.
- El modelo tiene un volumen bajo de descargas (41) y 0 likes en el momento de la ficha, lo que reduce la validacion comunitaria disponible.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-4B-Adaptive-NVFP4
- Modelo base BF16: https://huggingface.co/IteraCompute/IteraCoder-4B-Adaptive
- Variante MXFP4: https://huggingface.co/IteraCompute/IteraCoder-4B-Adaptive-MXFP4
- Coleccion de la familia IteraCoder: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-release-family-08b-2b-4b-6b18fca94c0b2c3f98c28deb
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Sitio del autor (modelos): https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
