# brosnanyuen/clef-flash-titanvul-iq8r

## Resumen

`brosnanyuen/clef-flash-titanvul-iq8r` es un contenedor cuantizado en formato Radiance (`.rad`) del modelo `brosnanyuen/clef-flash-titanvul-bf16`, un clasificador de vulnerabilidades en código derivado de `Cloudflare/clef-flash` mediante un ajuste LoRA (r=16, α=32) sobre el conjunto TitanVul. El objetivo es puntuar funciones de código y emitir una probabilidad de que sean vulnerables, orientado a pipelines de análisis de seguridad estática.

La cuantización aplicada es IQ8R (int8 rotado con transformada de Hadamard `fwht128`, una escala u8 por cada 256 de K bajo una escala bf16 por fila), con `lm_head` en int8 sin rotar (grupo 128), y manteniendo en bf16 las proyecciones del delta-net (`in_proj_a`/`in_proj_b`), las normas, los embeddings y la torre de visión. El proceso es round-to-nearest con búsqueda de escala y sin datos de calibración, por lo que no hay sobreajuste específico al dataset en el cuantizador.

El modelo es relevante porque demuestra que la cuantización a int8 rotado de un clasificador de vulnerabilidades basado en un modelo de decisión (arquitectura Qwen3.5) mantiene el rendimiento dentro del margen de ruido: ΔMCC de −0.0024 frente a la versión bf16 en BenchVul (n=2,099), con un peso en disco de 10.9 GB y 8.3 GiB de pesos cargados en una sola GPU R9700.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3.5 (delta-net, con torre de visión en bf16); archivo servido con `--arch qwen35` |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1024 tokens (max-len de entrenamiento/evaluación; trunca el 27 % de las muestras) |
| Tipos de cuantización | IQ8R: int8 rotado con Hadamard `fwht128`, escala u8 por cada 256 de K bajo escala bf16 por fila; `lm_head` int8 sin rotar (grupo 128); proyecciones delta-net, normas, embeddings y torre de visión en bf16 |
| Idiomas soportados | `code`, `en` |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor Radiance `.rad` (10.9 GB en el repo) |

## Arquitectura y entrenamiento

El modelo parte de `Cloudflare/clef-flash` y se ajusta con un LoRA de rango 16 y α=32 (`brosnanyuen/clef-flash-titanvul-lora`) sobre el split completo de TitanVul, con 65,802 pares de entrenamiento, y se evalúa sobre BenchVul. La arquitectura del trunk corresponde a la familia Qwen3.5, con bloques delta-net cuyas proyecciones `in_proj_a`/`in_proj_b` se conservan en bf16 durante la cuantización, igual que las normas, los embeddings y la torre de visión.

La cuantización se realizó con `rad-convert` usando `--arch qwen35`, `--recipe recipe.txt` y `--set quantization_config.quant_method=w8a8 --set quantization_config.fmt=fwht128`. No se usó calibración: el ajuste de escalas es round-to-nearest con búsqueda de escala, lo que evita sesgos específicos del dataset. No se indica el número total de tokens de entrenamiento del preentrenamiento base ni si hubo RLHF o DPO; esos datos no están disponibles en la información proporcionada.

## Capacidades

- Clasificación binaria de vulnerabilidad en funciones de código: salida de probabilidad `p(vulnerable)` mediante softmax sobre los logprobs de los tokens `Yes` (9175) y `No` (2665).
- Generación de texto en inglés y código, con plantilla de chat propia de clef (`<|im_start|>system …`).
- Puntuación por likelihood two-way (sí/no) usando el scorer de Radiance.
- Soporte de completions de un solo token con `logprobs` entero para extraer la probabilidad de la clase.
- Capacidad de visión heredada del modelo base (torre de visión en bf16), aunque no se documenta su uso en la tarea de vulnerabilidades.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la información proporcionada.

## Casos de uso

- Análisis de seguridad en CI/CD: integrar el endpoint `/v1/completions` del servidor Radiance en un paso de revisión que puntúe cada función modificada en un pull request y bloquee el merge si `p(vulnerable)` supera un umbral MCC-óptimo. El modelo está entrenado específicamente para esta tarea y la cuantización IQ8R permite servirlo en una GPU consumer con 8.3 GiB de pesos.
- Triaje de hallazgos de SAST: usar la probabilidad del modelo como segunda opinión para priorizar alertas de analizadores estáticos, reduciendo falsos positivos antes de la revisión manual. La evaluación en BenchVul con ROC-AUC 0.8850 y PR-AUC 0.8838 respalda este uso como filtro de ranking.
- Revisión de código de terceros y dependencias: puntuar funciones de librerías externas antes de incorporarlas a un proyecto, usando el mismo pipeline de scoring por lotes (2,099 muestras en 132 s en una R9700).
- Auditoría de código heredado: procesar repositorios completos en lotes con el scorer de Radiance y generar un informe ordenado por `p(vulnerable)`, aprovechando que el modelo no necesita calibración específica y generaliza sobre el formato de prompt de clef.
- Investigación en detección de vulnerabilidades: usar el contenedor como baseline reproducible en BenchVul (n=2,099) para comparar métodos de cuantización o ajuste, dado que el autor publica las métricas exactas y el recetario de cuantización (`recipe.txt`).
- Despliegue en entornos con GPU AMD: el contenedor está pensado para ROCm y `gfx1201` (R9700), por lo que encaja en infraestructura AMD donde no hay CUDA, sirviendo el modelo con el servidor Radiance y `ROCR_VISIBLE_DEVICES`.
- Evaluación de modelos de decisión: usar la ruta Yes/No como sonda para estudiar el comportamiento de `clef-flash` como clasificador, aunque el autor advierte que es un uso off-label para un modelo de decisión.

## Benchmarks y rendimiento

Resultados en BenchVul, n = 2,099, scoring two-way Yes/No con el scorer de Radiance:

| Condición | MCC | Accuracy | F1 | ROC-AUC | PR-AUC |
|---|---:|---:|---:|---:|---:|
| Radiance bf16 container | 0.6629 | 0.8313 | 0.8293 | 0.8855 | 0.8840 |
| Radiance IQ8R (este repo) | 0.6605 | 0.8299 | 0.8334 | 0.8850 | 0.8838 |
| Δ vs bf16 | −0.0024 | −0.0014 | +0.0041 | −0.0005 | −0.0002 |

Referencias adicionales del autor en el mismo benchmark: el bf16 fusionado puntuado con PyTorch (`brosnanyuen/clef-flash-titanvul-bf16`) obtiene MCC 0.6356, diferencia atribuida al motor (Radiance frente a PyTorch) y no a la precisión. `gemma-4-12B` obtiene MCC 0.7181 con Radiance y 0.7065 con PyTorch en las mismas 2,099 muestras.

Rendimiento medido en una R9700: carga de 31.2 GiB por tarjeta (8.3 GiB de pesos más pool de KV), tiempo de carga de 84 s y 132 s para puntuar las 2,099 muestras completas.

## Requisitos de hardware

- VRAM estimada: 31.2 GiB por tarjeta en la configuración medida (8.3 GiB de pesos más pool de KV).
- GPU recomendadas: AMD Radeon R9700 (gfx1201) con ROCm, entorno para el que está construido el contenedor (`ROCR_VISIBLE_DEVICES`).
- GPU consumer: los pesos (8.3 GiB) caben en GPUs de 12-16 GB, pero la configuración servida con pool de KV requiere 31.2 GiB, por lo que no cabe en una consumer de 24 GB con esa configuración; no se documentan configuraciones reducidas.
- Opciones de despliegue: servidor Radiance (`radiance --config radiance.yaml`), con endpoint compatible con `/v1/completions`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para el formato `.rad`.
- Latencia y throughput: 132 s para 2,099 muestras (aproximadamente 16 muestras por segundo) en una R9700; carga inicial de 84 s.
- Restricción de cuantización: no existe contenedor IQ4 para esta arquitectura; `qwen35_w8a8` y `clef` solo sirven bf16, block-FP8 o int8 rotado, y un trunk de 4 bits se rechaza en tiempo de declaración.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MCC en BenchVul | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clef-flash-titanvul-iq8r (este) | no disponible | 1024 | 0.6605 (Radiance) | Apache 2.0 | Contenedor `.rad`, servidor Radiance |
| clef-flash-titanvul-bf16 | no disponible | 1024 | 0.6629 (Radiance) / 0.6356 (PyTorch) | Apache 2.0 | Contenedor Radiance y pesos bf16 |
| gemma-4-12B-titanvul | 12B (según nombre) | no disponible | 0.7181 (Radiance) / 0.7065 (PyTorch) | no disponible | Contenedor Radiance (IQ8R e IQ4 disponibles) |

El modelo base `Cloudflare/clef-flash` no tiene métricas de BenchVul publicadas en la información disponible, al no estar ajustado para la tarea.

## Limitaciones y advertencias

- Entrenamiento con una sola semilla (42), por lo que la varianza entre ejecuciones no está caracterizada.
- El umbral de decisión se ajustó sobre el conjunto de evaluación en el scorer de Hugging Face; el scorer de Radiance usa también un umbral óptimo de MCC, lo que puede inflar ligeramente las métricas reportadas.
- `clef-flash` es un modelo de decisión y la ruta Yes/No de lenguaje es off-label para él, según advierte el propio autor.
- La longitud máxima de 1024 tokens trunca el 27 % de las muestras de BenchVul, lo que limita la evaluación en funciones largas.
- La arquitectura `clef` no se usa en este contenedor porque su plugin sirve la API de decisión JointSchemaHead (`/v1/systemone`) y rechaza un `lm_head` cuantizado; para usar esa API haría falta un contenedor bf16 o fp8 con `--arch clef`.
- El formato `.rad` y el servidor Radiance son específicos del ecosistema del autor; no hay soporte documentado en vLLM, llama.cpp u Ollama, lo que limita la portabilidad.
- El prompt debe usar el tokenizador y la plantilla de chat de clef, no los de gemma; un formato incorrecto invalida la puntuación.
- No hay contenedor IQ4 para esta arquitectura, por lo que no se puede reducir el peso por debajo de int8 rotado.
- No se documentan sesgos conocidos ni riesgos específicos de alucinación más allá de los propios de un clasificador binario; al ser una tarea de clasificación, el riesgo principal es el error de clasificación (falsos positivos y negativos) en código fuera de la distribución de TitanVul.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `Cloudflare/clef-flash` y del dataset TitanVul, no detalladas en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/brosnanyuen/clef-flash-titanvul-iq8r
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Adaptador LoRA: https://huggingface.co/brosnanyuen/clef-flash-titanvul-lora
- Versión bf16: https://huggingface.co/brosnanyuen/clef-flash-titanvul-bf16
- Contenedor IQ8R de gemma-4-12B: https://huggingface.co/brosnanyuen/gemma-4-12B-titanvul-iq8r
