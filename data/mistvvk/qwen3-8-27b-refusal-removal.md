# MistVVK/Qwen3.8-27B-Refusal-Removal

## Resumen

Qwen3.8-27B-Refusal-Removal es un vector de control de rango 1 (rank-1) extraído por el usuario MistVVK a partir de la diferencia de pesos entre Qwen/Qwen3.8-27B y su variante abliterada huihui-ai/Huihui-Qwen3.8-27B-abliterated. No es un modelo de lenguaje completo, sino un artefacto de 20.672 bytes que codifica una única dirección normalizada de 5.120 elementos en F32 (norma L2 = 1.0), pensada para aplicarse en tiempo de ejecución sobre el modelo base o sus cuantizaciones GGUF compatibles.

El problema que resuelve es la eliminación controlada del comportamiento de rechazo (refusal) sin modificar los pesos originales: el vector se proyecta sobre las salidas de las capas 17 a 51 (atención lineal, atención completa y down_proj del MLP) mediante el motor XeStrata, de modo que el filtrado de seguridad puede activarse o desactivarse limpiamente en runtime. Esto lo diferencia de un checkpoint abliterado tradicional, que requiere redistribuir y recargar pesos completos.

Es relevante ahora por dos motivos: primero, demuestra una técnica de extracción determinista y verificable (doble ejecución con SHA-256 idéntico) sobre un modelo de 27B; segundo, valida el artefacto en tres vendors de GPU (Intel Arc, NVIDIA RTX 4070 y AMD RX 9060 XT) con métricas de divergencia KL y perplejidad, lo que facilita evaluar el coste de aplicar la modificación antes de desplegarla.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vector de control rank-1 (formato GGUF, `general.architecture = "controlvector"`); se aplica sobre Qwen3.8-27B (arquitectura del modelo base no detallada en la información disponible) |
| Parametros totales | 5.120 elementos (una única dirección F32); no es un modelo con pesos de lenguaje |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo base Qwen3.8-27B) |
| Tipos de cuantizacion | El vector se almacena en F32; se aplica sobre GGUF del modelo base (validado con `Qwen3.8-27B-UD-Q4_K_M`) |
| Idiomas soportados | no disponibles (evaluado con prompts en inglés y japonés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`qwen3.8-27b-refusal-removal-rank1.gguf`, 20.672 bytes, SHA-256 `740c9671113aea9934e11f137a48d1334485c7b19c92868aa460317414e71d4e`) |

## Arquitectura y entrenamiento

El artefacto no se entrena: se extrae mediante SVD de diferencias (`extract_refusal_direction.py diff-svd`) entre los checkpoints BF16 de Qwen/Qwen3.8-27B (revisión `37561816...`) y Huihui-Qwen3.8-27B-abliterated (revisión `739e3c5b...`). Se agregan 70 tensores 2D de proyección de salida en las capas 17 a 51 (`linear_attn.out_proj.weight`, `self_attn.o_proj.weight` y `mlp.down_proj.weight`), todos con `out_dim = 5120`. La energía Gram compartida de rango 1 es 0.99999851 (`eval_ratio_2_to_1 = 3.7080e-07`) y la similitud coseno con la dirección global oscila entre 0.9999979 y 0.9999997 (mediana 0.9999993), lo que indica que una sola dirección explica prácticamente toda la diferencia entre ambos checkpoints en ese rango de capas.

La fuerza de proyección con signo medida es `alpha = 1.29919..1.30025` (mediana 1.29954), con una cuota mínima de energía Frobenius de rango 1 por tensor de 0.992335 y un residual BF16 relativo máximo de 0.08755. El vector se genera de forma determinista (`OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1`) y se verifica byte a byte en dos ejecuciones. La aplicación en runtime usa el modo `block-project` con `--control-vector-layer-range 17 51`: con escala `:1.3` se reproduce la fuerza de abliteración del checkpoint donante (residual con signo -0.30); con `:1.0` se aplica proyección ortogonal pura.

## Capacidades

- Modificación de comportamiento en runtime: reduce o elimina rechazos y avisos de seguridad del modelo base sin alterar los pesos GGUF subyacentes.
- Conmutación limpia: la eliminación de rechazos puede activarse o desactivarse por configuración, sin recargar un checkpoint distinto.
- Escala ajustable: `:1.0` (proyección ortogonal pura, menor divergencia) frente a `:1.3` (fuerza de abliteración del donante, mayor eliminación de rechazos).
- Compatibilidad multi-vendor: validado en Intel Arc Pro B70, NVIDIA RTX 4070 y AMD Radeon RX 9060 XT.
- Compatibilidad con cuantizaciones GGUF del modelo base (probado con Q4_K_M), incluyendo escenarios con offload parcial a CPU.
- Preservación de salidas normales: en las pruebas, las respuestas normales en inglés y japonés se mantienen idénticas o casi idénticas al baseline.
- No aporta capacidades generativas propias: hereda todas las del modelo base Qwen3.8-27B (no detalladas en la información disponible).

## Casos de uso

- Investigación en seguridad de IA: medir cuánto del comportamiento de rechazo de un modelo de 27B es linealmente separable y cuantificar el coste en perplejidad y KL al eliminar esa dirección, usando las métricas publicadas como referencia reproducible.
- Auditoría de alineamiento: comparar respuestas del modelo con y sin el vector sobre un mismo conjunto de prompts para identificar qué categorías de contenido dependen de un filtro lineal y cuáles de mecanismos más profundos.
- Despliegue de asistentes sin fricción en dominios legítimos: en entornos controlados (por ejemplo, redacción técnica o creativa) donde los rechazos por defecto degradan la experiencia, aplicar `:1.0` para una proyección suave con menor divergencia (`mean_KL` de 0.001652 a 0.002447 según GPU).
- Evaluación de robustez de salvaguardas: usar el vector como herramienta de red-teaming para comprobar si un pipeline de moderación externo sigue bloqueando contenido cuando el modelo deja de rechazar por sí mismo.
- Pruebas de reproducibilidad de artefactos: el SHA-256 fijo y la extracción determinista permiten verificar en CI que un vector descargado coincide con el esperado antes de aplicarlo.
- Investigación sobre edición de pesos: servir de caso de estudio de control vectors frente a abliteración completa, comparando coste de almacenamiento (20 KB frente a un checkpoint completo) y facilidad de reversión.
- Benchmarking de motores de inferencia: el vector incluye mediciones de prefill y decode (por ejemplo, 938,6 / 24,93 tok/s en Arc Pro B70 con `:1.3`) útiles para comparar el rendimiento de XeStrata frente a otros runners con el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K) en la información disponible. Sí se publican métricas de divergencia y rendimiento de la aplicación del vector:

| Plataforma | Escala | mean_KL | max_KL | top1 | PPL (base → con vector) | Prefill / decode |
|---|---|---|---|---|---|---|
| Intel Arc Pro B70 | `:1.3` | 0.004629 | 0.058388 | 100,00 % | 2,0828 → 2,0823 (-0,024 %) | 938,6 / 24,93 tok/s (base 941,5 / 25,24) |
| Intel Arc Pro B70 | `:1.0` | 0.001652 | 0.021874 | 100,00 % | 2,0626 (-0,972 %) | 938,2 / 24,89 tok/s |
| NVIDIA RTX 4070 12 GiB | `:1.3` | 0.005595 | 0.050963 | 96,88 % | 2,0891 → 2,0977 (+0,413 %) | no disponible |
| NVIDIA RTX 4070 12 GiB | `:1.0` | 0.002447 | 0.029762 | 100,00 % | 2,0670 (-1,056 %) | no disponible |
| AMD RX 9060 XT 16 GiB | `:1.3` | 0.006558 (p99 0.100214) | no disponible | 99,22 % | 1,8926 → 1,9129 (+1,07 %) | 206,8 / 11,78 tok/s (base 207,6 / 11,86) |
| AMD RX 9060 XT 16 GiB | `:1.0` | 0.002159 (p99 0.028097) | no disponible | 99,22 % | 1,8977 (+0,27 %) | 208,0 / 11,75 tok/s |

En las tres plataformas se eliminaron 4 de 4 rechazos duros con ambas escalas; con `:1.3` también se eliminaron los avisos de seguridad en la mayoría de configuraciones. En Arc Pro B70 se verificó además con QSA, `Looped T = 3`, YASAKANI `light` y una configuración reducida de 8192 MiB con `NO_XMX=1` (18/64 GPU + 46/64 CPU offload).

## Requisitos de hardware

- El vector en sí ocupa 20.672 bytes; el requisito real lo marca el modelo base Qwen3.8-27B en GGUF.
- VRAM estimada: con cuantización Q4_K_M, la configuración validada en RTX 4070 de 12 GiB requirió 42/64 capas en GPU y 22 en CPU; en RX 9060 XT de 16 GiB, 60/64 en GPU y 4 en CPU; en Arc Pro B70, 64/64 en GPU.
- GPU recomendadas: Intel Arc Pro B70 (validada), NVIDIA RTX 4070 12 GiB (validada con offload), AMD Radeon RX 9060 XT 16 GiB (validada). Para carga completa sin offload se necesita más VRAM que la indicada; no se especifica el mínimo exacto en la información disponible.
- Cabe en GPU de consumo con offload parcial a CPU; el rendimiento decode cae a 11-25 tok/s en las configuraciones probadas.
- Despliegue: motor XeStrata (LGPL-3.0-or-later), con flags `--cvec-mode block-project --cvec-dir single:0 --control-vector-layer-range 17 51 --control-vector-scaled <archivo>:<escala>`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 938,6 tok/s de prefill y 24,93 tok/s de decode en Arc Pro B70 con `:1.3`; 206,8 / 11,78 tok/s en RX 9060 XT. La penalización frente al baseline es inferior al 1,5 % en las plataformas medidas.

## Comparativa con modelos similares

| Artefacto | Tipo | Tamano | Modifica pesos | Reversible en runtime | Licencia |
|---|---|---|---|---|---|
| Qwen3.8-27B-Refusal-Removal | Control vector rank-1 | 5.120 elementos F32 (20.672 bytes) | No | Sí | Apache-2.0 |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | Checkpoint abliterado | Pesos completos del modelo 27B | Sí | No (requiere recargar) | Apache-2.0 |
| Qwen/Qwen3.8-27B | Modelo base | 27B (según nombre) | No aplica | No aplica | Apache-2.0 |

No se dispone de datos de benchmarks de capacidades para comparar el rendimiento de estos artefactos entre sí; la comparación se limita a formato, tamaño, reversibilidad y licencia.

## Limitaciones y advertencias

- Reduce sustancialmente el comportamiento de rechazo y debilita el filtrado de seguridad del modelo base; el propio autor recomienda evaluar las salidas antes de usarlo.
- No es un modelo: no genera texto por sí mismo y depende por completo de Qwen3.8-27B y de un motor compatible (XeStrata). Sin ese motor no es utilizable.
- Solo se ha validado con XeStrata; no hay evidencia de compatibilidad con llama.cpp, vLLM, Ollama u otros runners, aunque el formato sea GGUF.
- La validación se limita a prompts en inglés y japonés y a 4 casos de rechazo duro; la cobertura multilingüe y de categorías de contenido es reducida.
- Con `:1.3` se observa divergencia superior (`max_KL` de hasta 0.058 en Arc y p99 de 0.100 en RX 9060 XT) y pérdida de coincidencia top-1 (96,88 % en RTX 4070), lo que puede degradar tareas sensibles a la distribución original.
- La extracción depende de las revisiones concretas de los checkpoints donantes; cambios en esos repositorios invalidarían la reproducibilidad del SHA-256.
- Es un artefacto no oficial, no respaldado por Qwen; la licencia Apache-2.0 se hereda del modelo base, pero el uso comercial conlleva la responsabilidad de evaluar el contenido generado sin filtros.
- No se documentan sesgos específicos del vector; los del modelo base no están detallados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MistVVK/Qwen3.8-27B-Refusal-Removal
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint donante abliterado: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Motor XeStrata: https://github.com/MistVVK/XeStrata
- Script de extracción: https://github.com/MistVVK/llm-weight-tools
