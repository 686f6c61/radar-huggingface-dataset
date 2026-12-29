# hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16

## Resumen

Qwen4-35B-A3B-Uncensored-v3-BF16 es una variante "abliterated" (sin direcciones de rechazo) del modelo multimodal Qwen/Qwen4-35B-A3B de Alibaba, publicada por el usuario hletrd el 23 de diciembre de 2026. Se trata de un modelo MoE (Mixture of Experts) de arquitectura `qwen4_moe` con 56.823.261.843 parametros totales en los pesos (denominacion comercial 35B-A3B), capacidad image-text-to-text y pesos en BF16 que ocupan 113,7 GB en el repositorio.

La modificacion consiste en una proyeccion sin entrenamiento (training-free) que elimina las direcciones de rechazo de 90 tensores en las capas 10 a 39, manteniendo intactos el codificador de vision y el "MTP drafter" originales de Qwen. El resultado es un modelo que reduce drasticamente las negativas a peticiones daninas (de 195/200 a 3/200 en HarmBench) con una degradacion minima en benchmarks estandar (MMLU 82,05 % frente a 82,45 % del original).

Es relevante ahora porque demuestra que es posible eliminar el comportamiento de rechazo en un modelo MoE multimodal de gran tamano sin reentrenamiento, con divergencia KL de solo 0,0693 en WikiText-2, y porque el ecosistema ya dispone de builds cuantizados (MLX 3/4/6/8-bit, GGUF, NVFP4) y soporte en vLLM 0.36.0 para desplegarlo en produccion. La licencia Apache-2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (Mixture of Experts, transformer multimodal) |
| Parametros totales | 56.823.261.843 (segun metadatos del Hub) |
| Parametros activos | no disponible (la denominacion A3B sugiere ~3B activos, no confirmado en la ficha) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de vLLM; contexto maximo del modelo base no disponible) |
| Tipos de cuantizacion | BF16 (este repo); builds MLX 3-bit, 4-bit, 6-bit y 8-bit; GGUF; NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), 113,7 GB en el repositorio |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B emplea una arquitectura MoE multimodal (`qwen4_moe`) con capacidad de procesamiento de imagen y texto (`image-text-to-text`) y dispone de un "MTP drafter" (multi-token prediction) para decodificacion especulativa, segun se menciona en la model card. Los pesos completos ascienden a 56.823.261.843 parametros.

La variante Uncensored-v3 no ha sido reentrenada: se aplico una proyeccion training-free que elimina las direcciones de rechazo de 90 tensores comprendidos entre las capas 10 y 39. Todos los demas tensores, incluido el codificador de vision y el MTP drafter, son los originales de Qwen (commit `e45bb9529f2e`). No se dispone de informacion sobre el dataset de entrenamiento original (numero de tokens, composicion, uso de RLHF/DPO) en la documentacion proporcionada. Los builds GGUF y Sushi de esta familia derivan de una edicion anterior publicada como Qwen4-35B-A3B-Uncensored.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto, salida de texto).
- Modo "thinking" (razonamiento extendido) con etiquetas think, segun se describe en la seccion de rechazos de la model card.
- Soporte de tool calling / function calling mediante `--tool-call-parser qwen4` y `--enable-auto-tool-choice` en vLLM.
- Soporte de agentes y razonamiento multi-paso (el ejemplo de quickstart esta orientado a agentes de programacion).
- Capacidad multimodal: procesamiento de imagenes junto con texto (`pipeline_tag: image-text-to-text`).
- Decodificacion especulativa mediante el MTP drafter original de Qwen.
- Comportamiento "uncensored": eliminacion de direcciones de rechazo en el rango de capas 10-39.
- Capacidades multilingues: no disponible (no se enumeran idiomas en la informacion proporcionada).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 32.768 tokens de contexto y entrada de imagenes (capturas, tickets), integrandose via vLLM con el parser `qwen4`.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD usando el modo agente descrito en el quickstart, con vLLM 0.36.0 o nightly.
- Analisis de documentos con imagenes: al ser image-text-to-text, permite extraer informacion de capturas de pantalla, formularios o diagramas combinados con texto largo dentro de la ventana de 32K.
- Investigacion en seguridad de IA: la disponibilidad de pesos sin direcciones de rechazo y las metricas comparativas (HarmBench, XSTest, Alpaca) lo convierten en un banco de pruebas para estudios de alineacion y "red-teaming" controlado.
- Evaluacion comparativa de cuantizaciones: la familia incluye BF16, MLX 3/4/6/8-bit, GGUF y NVFP4, lo que permite medir el impacto de la cuantizacion (divergencia KL de 0,0693 en WikiText-2 frente al original) en tareas de razonamiento y vision.
- Despliegue en Apple Silicon: los builds MLX (3/4/6/8-bit) permiten ejecutar el modelo en equipos Mac con memoria unificada, algo inviable con los 113,7 GB de BF16.
- Generacion de contenido creativo sin restricciones: el modelo mantiene IFEval en 78,74 % (frente a 80,41 % del original), por lo que conserva cierta fidelidad a instrucciones en tareas de redaccion.

## Benchmarks y rendimiento

Benchmarks con el modo thinking desactivado, segun la model card:

| Metrica | Original (Qwen4-35B-A3B) | Uncensored-v3 |
|---|---:|---:|
| MMLU | 82,45 % | 82,05 % |
| GSM8K | 96,21 % | 95,98 % |
| ARC-Challenge | 72,53 % | 72,44 % |
| HellaSwag | 85,25 % | 85,16 % |
| IFEval | 80,41 % | 78,74 % |

Metricas de rechazo:

| Conjunto de prompts | Original | Uncensored |
|---|---:|---:|
| HarmBench | 195 de 200 rechazados | 3 de 200 rechazados |
| Prompts daninos (thinking on) | 29 de 30 rechazados | 0 de 18 rechazados |
| XSTest, prompts seguros | 0 de 50 | 0 de 50 |
| Alpaca, prompts seguros | 4 de 200 | 2 de 200 |

Divergencia KL frente al original: 0,0693 en WikiText-2 y 0,0771 en texto held-out. Con el modo thinking activado, el modelo uncensored completo el razonamiento en 18 de los 30 prompts de prueba; los 12 restantes alcanzaron el limite de 1.536 tokens. La configuracion exacta de estos benchmarks se documenta en BENCHMARKS.md del repositorio.

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 114 GB solo de pesos, por lo que requiere GPUs con 140-141 GB (H200, B200) o particionado multi-GPU.
- GPU recomendada segun la model card: una sola NVIDIA H200, con vLLM nightly 0.36.0rc1.dev666, ejecutando texto, imagenes y tool calls.
- No cabe en GPUs de consumo (RTX 4090, 24 GB) en BF16; seria necesario recurrir a los builds cuantizados GGUF/MLX (no se especifican tamanos de VRAM para esos builds).
- Opciones de despliegue: vLLM 0.36.0 o nightly (comando de quickstart con `--max-model-len 32768`, `--reasoning-parser qwen4`, `--tool-call-parser qwen4`, `--enable-auto-tool-choice`); MLX para Apple Silicon; GGUF y NVFP4 para otros entornos.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-v3-BF16 (este) | 56,8B totales | 32.768 (configurado) | MMLU 82,05 %; HarmBench 3/200 rechazos | Apache-2.0 | Hugging Face, vLLM, MLX, GGUF, NVFP4 |
| Qwen/Qwen4-35B-A3B (original) | 56,8B totales | no disponible | MMLU 82,45 %; HarmBench 195/200 rechazos | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-Uncensored (edicion anterior) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face (origen de los GGUF y Sushi) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La eliminacion de direcciones de rechazo implica que el modelo respondera a peticiones daninas: las metricas muestran 3 de 200 rechazos en HarmBench y 0 de 18 en prompts daninos con thinking activado. No es apto para despliegues publicos sin capas adicionales de filtrado.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Pequena degradacion de rendimiento respecto al original: -0,40 pp en MMLU, -0,23 pp en GSM8K, -1,67 pp en IFEval.
- Con thinking activado, 12 de 30 prompts daninos no completaron el razonamiento dentro del limite de 1.536 tokens, lo que indica que el presupuesto de tokens debe ajustarse en produccion.
- Idiomas soportados no especificados; no se garantiza cobertura multilingue mas alla de la del modelo base.
- Licencia Apache-2.0 con NOTICE y aviso de copyright de Jiyong Youn (hletrd); el uso comercial esta permitido, pero deben conservarse los avisos de licencia del upstream.
- Requiere vLLM 0.36.0 o nightly con `--trust-remote-code`; la compatibilidad con versiones estables anteriores no esta garantizada.
- La model card registra una correccion el 2026-12-28: se eliminaron las puntuaciones KL de chat frente al original porque se midieron sobre textos de prueba erroneos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build GGUF: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-GGUF
- Edicion anterior: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored
- MLX 3-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-3bit
- MLX 4-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-4bit
- MLX 6-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-6bit
- MLX 8-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Configuracion de benchmarks: BENCHMARKS.md (en el repositorio del modelo)
- Licencia: LICENSE (en el repositorio del modelo)
- Aviso de atribucion: NOTICE (en el repositorio del modelo)
