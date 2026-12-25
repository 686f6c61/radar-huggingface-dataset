# Hero422/qwen3.8-27b-exl3-v2-rad

## Resumen

Qwen3.8-27B EXL3-V2 es una familia de cuantizaciones mixtas de precisión del modelo Qwen3.8-27B, publicada por el usuario Hero422 en Hugging Face. No es un modelo nuevo, sino un conjunto de 16 contenedores en formato `.rad` (motor de inferencia radiance) que cubren desde 1,50 hasta 9,00 bits por peso (bpw), cada uno con una asignación distinta de anchuras de bit por tensor. El modelo base tiene 26.895.998.464 parámetros (unos 27B) y la cuantización se hizo con códigos trellis EXL3 y calibración sobre los Hessianos publicados del reto de cuantización `StillDeadcode/qwen3.8-27b-quant-challenge`.

La relevancia de esta publicación es metodológica: en lugar de aplicar una única precisión uniforme, se usa un modelo de sensibilidad por grupo y profundidad junto con un solver exacto de programación dinámica sobre "buckets" de bytes para elegir, tensor a tensor, la anchura de bits que minimiza la divergencia KL a un tamaño de fichero objetivo. Según el autor, esto produce entre un 10% y un 31% menos de KLD que la escalera EXL3 de turboderp al mismo tamaño, y entre un 11% y un 37% menos por encima de 5,5 bpw, con resultados a la par de IQR-V3 entre 2,5 y 4,5 bpw.

El repo ocupa 258,9 GB en total porque contiene todas las variantes en un solo lugar; el usuario descarga solo el fichero de su tamaño objetivo. Es texto puro: no incluye torre de visión ni drafter especulativo (DFlash2), ambos previstos para una futura EXL3-V3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura `qwen35_exl3` en radiance); cuantización mixta EXL3 con códigos trellis |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 trellis de 1 a 8 bits por peso, con mezcla por tensor; 16 puntos: 1,50 / 1,75 / 2,00 / 2,50 / 3,00 / 3,50 / 4,00 / 4,50 / 5,00 / 5,50 / 6,00 / 6,50 / 7,00 / 7,50 / 8,00 / 9,00 bpw |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | Contenedores `.rad` del motor radiance (librería `radiance`, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, un transformer denso de ~27B parámetros. Esta publicación no entrena el modelo: lo cuantiza. Para cada tensor lineal se generaron cuantizaciones EXL3 propias en K = 1…8 bits por peso usando el cuantizador de exllamav3 (LDLQ sobre el trellis, codebook `mul1`) y los Hessianos de calibración publicados por el reto. A partir de 5 bits se incorporaron también tensores publicados por turboderp cuando medían mejor: 6 de 337 tensores en 3,50 bpw, 104 en 5,50 bpw, 52 en 6,00 bpw, 11 en 6,50 bpw, 4 en 7,00 bpw, 42 en 8,00 bpw y 2 en 9,00 bpw (este último además conserva 33 tensores en bf16).

La asignación de bits por tensor se resuelve con un modelo de sensibilidad que aproxima el error por tensor como tr(ΔW H ΔWᵀ), escalado por una sensibilidad ajustada por grupo y profundidad con compuestos de error a lo largo de la red. El solver es una programación dinámica exacta sobre buckets de bytes que minimiza el KLD predicho al tamaño objetivo. Las mezclas candidatas se midieron, reajustaron y buscaron en unas 1.450 evaluaciones (más de 800 de ellas mezclas completas), y la elección final por tamaño se hizo sobre datos reservados. El embedding usa un codebook de Lloyd bajo una rotación de Hadamard de 128 puntos (bf16 en 8,00 y 9,00 bpw); la cabeza de salida usa K2–K8 propio, salvo el head de 5 bits de turboderp en 3,50 bpw.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3.8-27B; no se documentan capacidades específicas adicionales en la model card.
- Modelo solo de texto: no incluye torre de visión ni drafter especulativo DFlash2 (planificados para EXL3-V3).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada (depende del modelo base, no se detalla aquí).
- Capacidades multilingües: no disponibles (el campo de idiomas del repo está vacío).
- No se mencionan modos de pensamiento ni etiquetas think en la documentación.

## Casos de uso

- Despliegue en GPU de consumo: las variantes de 2,50 a 4,50 bpw (entre 7,81 y 14,09 GiB) permiten ejecutar un modelo de ~27B en tarjetas de 12–24 GB con pérdida de calidad controlada; la de 3,00 bpw (9,39 GiB) es un punto de equilibrio razonable para una RTX 4090.
- Evaluación de métodos de cuantización: el repo sirve como referencia reproducible para comparar mezclas por tensor frente a escaleras uniformes, con KLD y top-1 publicados para cada tamaño.
- Servidores de inferencia con presupuesto de memoria fijo: se elige el fichero cuyo bpw encaje en la VRAM disponible y se obtiene la mínima KLD alcanzable a ese tamaño según el solver del autor.
- Investigación sobre asignación de precisión: los datos de sensibilidad por grupo y profundidad y el solver de programación dinámica son directamente reutilizables para estudiar cuantización mixta en otros modelos densos.
- Benchmarking de motores: útil para comparar el rendimiento de radiance con plugins `qc-exl3-ladder` frente a otros motores (los kernels f16 de activación son los mismos que en EXL3-V1; IQR-V3 usa GEMMs int8 más rápidos).
- Producción con requisitos de licencia permisiva: al ser apache-2.0, puede integrarse en pipelines comerciales sin restricciones de licencia, siempre que se acepte la dependencia de radiance 1.13.0.
- Puntos de investigación: las variantes de 1,50 y 1,75 bpw (4,68 y 5,44 GiB) son útiles para estudiar el límite de compresión, aunque el propio autor advierte de que el modelo no es utilizable en la práctica a esos tamaños.

## Benchmarks y rendimiento

Los datos publicados son de la leaderboard privada del reto (595 documentos, 1,05M posiciones puntuadas, KV en bf16), con fecha de puntuación 2026-11-01.

| Tamaño (bpw) | Fichero (GiB) | bpw real | KLD | Top-1 |
|---|---|---|---|---|
| 1,50 | 4,68 | 1,494 | 0,51233 | 73,4% |
| 1,75 | 5,44 | 1,738 | 0,29688 | 79,4% |
| 2,00 | 6,22 | 1,988 | 0,16439 | 84,9% |
| 2,50 | 7,81 | 2,494 | 0,06660 | 90,2% |
| 3,00 | 9,39 | 2,999 | 0,03063 | 93,6% |
| 3,50 | 10,95 | 3,498 | 0,01712 | 95,4% |
| 4,00 | 12,52 | 3,998 | 0,00828 | 96,7% |
| 4,50 | 14,09 | 4,500 | 0,00480 | 97,6% |
| 5,00 | 15,65 | 5,000 | 0,00256 | 98,2% |
| 5,50 | 17,20 | 5,492 | 0,00153 | 98,6% |
| 6,00 | 18,73 | 5,981 | 0,000914 | 99,0% |
| 6,50 | 20,34 | 6,495 | 0,000602 | 99,2% |
| 7,00 | 21,92 | 7,001 | 0,000450 | 99,3% |
| 7,50 | 22,91 | 7,316 | 0,000393 | 99,3% |
| 8,00 | 25,05 | 8,001 | 0,000341 | 99,4% |
| 9,00 | 28,18 | 9,001 | 0,000283 | 99,4% |

Comparación al mismo tamaño con IQR-V3 y EXL3-V1 (turboderp):

| Tamaño | EXL3-V2 | IQR-V3 | V2 vs IQR-V3 | EXL3-V1 | V2 vs V1 |
|---|---|---|---|---|---|
| 1,75 | 0,297 | — | — | 0,41 | -28% |
| 2,00 | 0,164 | — | — | 0,226 | -27% |
| 2,50 | 0,0666 | 0,0656 | +2% | 0,0902 | -26% |
| 3,00 | 0,0306 | 0,0318 | -4% | 0,0444 | -31% |
| 3,50 | 0,0171 | 0,0163 | +5% | 0,0247 | -31% |
| 4,00 | 0,00828 | 0,00896 | -8% | 0,0109 | -24% |
| 4,50 | 0,0048 | 0,00488 | -2% | 0,00549 | -13% |
| 5,00 | 0,00256 | 0,00269 | -5% | 0,00286 | -10% |
| 5,50 | 0,00153 | 0,00172 | -11% | 0,00173 | -11% |
| 6,00 | 0,000914 | 0,00113 | -19% | 0,00108 | -15% |
| 6,50 | 0,000602 | 0,000842 | -28% | — | — |
| 7,00 | 0,00045 | 0,0007 | -36% | — | — |
| 7,50 | 0,000393 | 0,000621 | -37% | — | — |
| 8,00 | 0,000341 | 0,000479 | -29% | — | — |

Los competidores están interpolados a los tamaños de EXL3-V2 (KLD lineal en log respecto a bpw). El autor considera empate cualquier diferencia inferior al 5%. No hay resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del fichero más la memoria de activaciones y caché KV. Desde 4,68 GiB (1,50 bpw) hasta 28,18 GiB (9,00 bpw).
- GPU recomendadas: no documentadas por el autor. Por tamaño, las variantes de 2,50–3,50 bpw (7,81–10,95 GiB) caben en GPUs consumer de 12–16 GB; las de 4,00–5,00 bpw (12,52–15,65 GiB) encajan en 16–24 GB; a partir de 6,00 bpw (18,73 GiB) se necesitan 24 GB o más, y las de 8,00–9,00 bpw (25,05–28,18 GiB) superan los 24 GB.
- Cabe en GPU consumer: sí, hasta aproximadamente 6,00 bpw en tarjetas de 24 GB, y hasta 3,50–4,00 bpw en tarjetas de 12–16 GB.
- Opciones de despliegue: exclusivamente el motor radiance 1.13.0 con los plugins `qc-exl3-ladder` (arquitectura `qwen35_exl3`, kernels `exl3_dense` / `exl3r4d`, gather `embed_tq`). No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.rad` no es GGUF ni safetensors.
- Latencia y throughput: no disponibles. El autor indica que los kernels usan activaciones f16 (los mismos que EXL3-V1) y que la velocidad es el foco de EXL3-V3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD (3,00 bpw) | Licencia | Formato / motor |
|---|---|---|---|---|---|
| Qwen3.8-27B EXL3-V2 (este) | ~27B | No disponible | 0,0306 | apache-2.0 | `.rad` / radiance |
| Qwen3.8-27B EXL3-V1 (turboderp) | ~27B | No disponible | 0,0444 | apache-2.0 | `.rad` / radiance |
| Qwen3.8-27B IQR-V3 | ~27B | No disponible | 0,0318 | No disponible | No disponible |
| Qwen3.8-27B (bf16 base) | ~27B | No disponible | Referencia | apache-2.0 | safetensors |

EXL3-V2 gana a EXL3-V1 en todos los tamaños comparados (entre un 10% y un 31% menos de KLD) y a IQR-V3 entre 4,00 y 8,00 bpw (hasta un 37%), con empate entre 2,50 y 3,50 bpw. IQR-V3 tiene la ventaja de usar GEMMs int8 más rápidos, mientras que EXL3-V2 mantiene los kernels f16 de EXL3-V1.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay evaluación de sesgos en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la model card; el KLD y el top-1 de la leaderboard son las únicas métricas de fidelidad frente al bf16.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados en el repo.
- Restricciones de licencia: apache-2.0, permisiva para uso comercial, pero las licencias del modelo base y de los tensores de terceros (turboderp) deberían verificarse por separado.
- Dependencia fuerte de un motor concreto: requiere radiance 1.13.0 y plugins `qc-exl3-ladder`; no hay ruta de despliegue estándar (GGUF, safetensors, vLLM).
- Las variantes de 1,50 y 1,75 bpw son puntos de investigación y el autor las declara no utilizables en la práctica.
- El repositorio completo pesa 258,9 GB; hay que descargar solo el fichero del tamaño deseado.
- Sin visión ni drafter especulativo: no apto para tareas multimodales ni para decodificación especulativa con DFlash2.
- Los resultados de la leaderboard provienen de un corpus privado del reto, no de benchmarks públicos estándar, y la elección final de mezclas se hizo sobre una partición reservada del corpus de calibración.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hero422/qwen3.8-27b-exl3-v2-rad
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Plugins `qc-exl3-ladder`: https://codeberg.org/StillDeadcode/radiance/pulls/292
- EXL3-V1 (escalera de turboderp): https://huggingface.co/Hero422/qwen3.8-27b-exl3-turboderp-ladder
- Dataset del reto de cuantización: https://huggingface.co/datasets/StillDeadcode/qwen3.8-27b-quant-challenge
