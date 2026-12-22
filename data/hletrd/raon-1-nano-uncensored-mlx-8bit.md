# hletrd/Raon-1-nano-Uncensored-MLX-8bit

## Resumen

Raon-1-nano-Uncensored-MLX-8bit es una cuantizacion en 8 bits para MLX de KRAFTON/Raon-1-nano, un modelo de generacion de texto afinado para conversacion en coreano e ingles. Lo publica el usuario hletrd y aplica un proceso de "abliteration" (eliminacion de direcciones de rechazo en los pesos) para reducir las negativas del modelo base, manteniendo el checkpoint en formato MLX para su uso con la libreria `mlx-lm` en hardware Apple Silicon.

La ficha tecnica del autor reporta que la cuantizacion 8-bit conserva fidelidad frente al BF16 original (KL de 0,0062 en Wiki y top-1 del 94,83%) y que la version sin censura apenas pierde capacidad en tareas estandar: MMLU cae 0,04 puntos porcentuales y GSM8K 0,53 pp respecto al modelo base. La tasa de rechazo en HarmBench-200 baja al 1,0% y en Alpaca-100 al 0,0%, frente a un comportamiento estandar en el modelo original.

Es relevante porque ofrece una alternativa local, sin dependencia de la nube, para desarrolladores que necesitan un modelo conversacional pequeno en coreano e ingles con menos restricciones de rechazo, aunque con las advertencias de seguridad y licencia que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura del modelo base KRAFTON/Raon-1-nano; no se detalla en la informacion disponible) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado y no debe inferirse del tamano de los pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (los benchmarks se evaluaron con `max_len=8192`) |
| Tipos de cuantizacion | 8-bit MLX (safetensors cuantizados para `mlx-lm`) |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX cuantizado 8-bit); tamano del repo 3,4 GB |

## Arquitectura y entrenamiento

El modelo es un finetune del checkpoint KRAFTON/Raon-1-nano, del que no se detalla la arquitectura interna en la informacion disponible. La version publicada aqui es una cuantizacion 8-bit para MLX, "abliterated" para eliminar el comportamiento de rechazo, y se entrega sin el bloque MTP (multi-token prediction) del modelo original. El proceso de abliteracion se aplica sobre los pesos BF16 del modelo base y luego se cuantiza a 8 bits.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF, DPO u otras tecnicas de alineamiento. La ficha del autor documenta la fidelidad de la cuantizacion con metricas KL y top-1 frente al BF16 original, y la comparativa de capacidad frente al modelo base en `lm-evaluation-harness` con decodificacion greedy y modo "thinking off".

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento de proposito general y respuesta a instrucciones (evaluado con IFEval).
- Resolucion de problemas matematicos (evaluado con GSM8K).
- Conocimiento general (evaluado con MMLU y ARC-Challenge).
- Comprension de sentido comun (evaluado con HellaSwag).
- Modo "thinking" opcional, desactivable mediante `--chat-template-config '{"enable_thinking": false}'`.
- Comportamiento "uncensored": baja tasa de rechazo en prompts sensibles (HarmBench-200: 1,0%; Alpaca-100: 0,0%).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o multimodalidad: no disponibles.

## Casos de uso

- Asistente conversacional local en macOS con Apple Silicon: el modelo esta en formato MLX y se ejecuta con `mlx-lm` sin GPU dedicada, lo que permite desplegar un chatbot en un portatil Mac.
- Generacion de texto en coreano e ingles para aplicaciones bilingues: el modelo cubre ambos idiomas y puede usarse para redaccion, resumen o reescritura en esos dos idiomas.
- Investigacion sobre alineamiento y seguridad: la version abliterated permite estudiar el comportamiento del modelo sin las capas de rechazo, comparando contra el modelo base en tareas de seguridad.
- Evaluacion de cuantizacion: el checkpoint sirve como referencia para medir la perdida de calidad de la cuantizacion 8-bit MLX frente a BF16 en tareas estandar.
- Generacion de codigo y matematicas de proposito general: con GSM8K en 54,13% (strict) y 75,21% (flex), es adecuado para tareas simples de resolucion de problemas, no para razonamiento matematico avanzado.
- Prototipado de aplicaciones conversacionales sin coste de API: al ser Apache 2.0 y ejecutarse en local, permite iterar sin dependencias de servicios externos.
- Pipeline de generacion de contenido con requisitos de baja censura: util para casos donde el filtrado del modelo base resulta demasiado restrictivo, siempre que se apliquen controles de seguridad propios.

## Benchmarks y rendimiento

Fidelidad de la cuantizacion 8-bit MLX frente al BF16 original:

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Answers | HB / Alp |
|---|---:|---|---|---|---|---:|
| MLX 8-bit | 3,36 GB | 0,006216 / 94,83% | 0,016426 / 93,84% | 0,007997 / 95,27% | 6/7 (BF16: 6/7) | 1,0% / 0,0% |

Comparativa de capacidad frente al modelo base (BF16, `lm-evaluation-harness`, greedy, thinking off, `max_len=8192`):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 60,03% | 59,99% | -0,04 pp |
| GSM8K (5-shot) | Strict / Flex | 54,66% / 75,21% | 54,13% / 75,21% | -0,53 / +0,00 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 54,18% | 53,67% | -0,51 pp |
| HellaSwag (10-shot) | Acc (norm) | 68,30% | 68,11% | -0,19 pp |
| IFEval (0-shot) | Prompt / Inst strict | 77,82% / 83,81% | 75,60% / 82,97% | -2,22 / -0,84 pp |

## Requisitos de hardware

- VRAM estimada: el repo ocupa 3,4 GB en 8-bit; en Apple Silicon el modelo se carga en memoria unificada, por lo que se recomienda al menos 8 GB de RAM unificada.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con soporte MLX; no esta pensado para CUDA.
- Cabe en consumer GPU: no aplica en el sentido habitual; al ser MLX, el destino es Apple Silicon, no GPU NVIDIA.
- Opciones de despliegue: `mlx-lm` (libreria oficial de MLX), `mlx_lm.generate` como comando de linea. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Raon-1-nano-Uncensored-MLX-8bit | no disponible | no disponible | MMLU 59,99%; GSM8K 54,13% (strict) | Apache 2.0 | MLX, 8-bit |
| KRAFTON/Raon-1-nano (base) | no disponible | no disponible | MMLU 60,03%; GSM8K 54,66% (strict) | Apache 2.0 | BF16 |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible es frente al modelo base KRAFTON/Raon-1-nano, con perdidas de 0,04 a 2,22 puntos porcentuales segun la tarea. No se proporcionan datos de modelos alternativos de tamano o tarea comparable.

## Limitaciones y advertencias

- El modelo es "uncensored" y "abliterated": presenta tasas de rechazo muy bajas (1,0% en HarmBench-200, 0,0% en Alpaca-100), lo que implica un riesgo elevado de generar contenido inapropiado o danino si no se aplican filtros externos.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de factualidad; como modelo pequeno, es esperable un riesgo relevante en tareas de conocimiento.
- Cobertura de idiomas limitada a coreano e ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- La cuantizacion 8-bit introduce una perdida medible frente al BF16 (KL de 0,0062 a 0,0164 segun el conjunto), pequena pero no nula.
- El modelo se entrega sin el bloque MTP del original, por lo que no dispone de decodificacion especulativa multi-token.
- Licencia Apache 2.0: permite uso comercial, pero el autor del finetune no ofrece garantias sobre el comportamiento del modelo abliterated en produccion.
- Requiere hardware Apple Silicon y `mlx-lm`; no es portable a CUDA sin reconversion.
- El recuento de parametros no esta verificado y no debe usarse el tamano del repo para inferir el numero de parametros.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- BENCHMARKS.md: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- Grafica KL: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-8bit/resolve/main/accuracy-kl-dark.png
- Grafica top-1: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-8bit/resolve/main/accuracy-top1-dark.png
