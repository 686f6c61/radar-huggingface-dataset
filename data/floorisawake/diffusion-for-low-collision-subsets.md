# FloorIsAwake/diffusion-for-low-collision-subsets

## Resumen

`SmallJumpDiffusion` es un generador compacto de subconjuntos de enteros con baja colisión, publicado por el autor independiente FloorIsAwake bajo el identificador `FloorIsAwake/diffusion-for-low-collision-subsets`. No es un modelo de lenguaje: es un artefacto de investigación que implementa una difusión discreta enmascarada (masked-unmasking) sobre una convolución residual 1D, condicionada por una presión de colisión calculada mediante triple-correlación FFT de orden `O(M log M)`. Su tarea concreta es muestrear subconjuntos `A` de `{1, ..., 512}` con cardinalidad fija `J = 48` que minimicen un objetivo compuesto de colisiones aditivas (cuádruplas `a + b = c + d` y progresiones aritméticas de 3 términos).

El modelo acompaña al artículo técnico *When Does Diffusion Amortize Combinatorial Subset Design? A Mathematical Analysis and Empirical Audit of Low-Collision Integer Subsets*, y su propósito declarado es servir como auditoría empírica reproducible sobre si la difusión amortiza realmente el diseño combinatorio de subconjuntos. Los checkpoints empaquetados son reentrenamientos reproducibles (semilla `202612`, 120 subconjuntos profesor SA-1200, 400 pasos AdamW), no los pesos del run exploratorio original, que no se guardaron.

Es relevante ahora como caso de estudio negativo: el propio autor documenta que, para `(M, J)` fijos, reutilizar el mejor subconjunto profesor cacheado (energía `1656.16`) domina estrictamente al muestreo generativo, y que una heurística FFT-Greedy de 0 parámetros alcanza menor energía (`1669.92` frente a `1743.73`) con menor latencia. El modelo tiene 70.945 parámetros en su checkpoint fiel y 70.705 en la ablación deduplicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Convolución residual 1D con difusión discreta enmascarada (masked-unmasking), condicionada por canales de presión FFT |
| Parametros totales | 70.945 (`fft_mode="both"`, 6 canales de entrada); 70.705 (`fft_mode="single"`, 5 canales) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; opera sobre tensores de longitud `M = 512` con cardinalidad fija `J = 48` |
| Tipos de cuantizacion | No disponible (checkpoints en precisión nativa) |
| Idiomas soportados | No aplica (modelo no lingüístico) |
| Licencia | No disponible |
| Formato de pesos | `safetensors` (PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional residual 1D que implementa un proceso de difusión discreta de tipo masked-unmasking: el modelo parte de un subconjunto completamente enmascarado y va desenmascarando posiciones de forma iterativa (16 pasos en la configuración de evaluación, temperatura `0.6`). La condición de entrada son canales de presión de colisión derivados de triple-correlación FFT: `sum_p` y `diff_p` en el modo `"both"` (6 canales de entrada), o un único canal en el modo `"single"` (5 canales), que el autor introduce como ablación de deduplicación.

El objetivo de entrenamiento minimiza una energía compuesta `E(A) = C_tot(A) + 120 * (E[X²]/E[X]² - 1) + 80 * (E[X]/M - 0.5)²`, donde `C_tot(A) = 3 * Q_4(A) + 2 * T_3(A)` agrega cuádruplas aditivas y progresiones aritméticas de 3 términos. El entrenamiento usó 120 subconjuntos profesor generados con recocido simulado (SA-1200) y 400 pasos de AdamW con semilla `202612`. No se documenta uso de RLHF ni DPO (no aplica al dominio). La innovación técnica destacable es el uso de la triple-correlación FFT como señal de condicionamiento, aunque la propia auditoría señala que los dos canales FFT (`sum_p`, `diff_p`) son algebraicamente idénticos, lo que motiva el checkpoint de ablación de un solo canal.

## Capacidades

- Muestreo de subconjuntos de enteros `A ⊂ {1, ..., 512}` con cardinalidad fija `J = 48`.
- Generación por lotes (`batch_size`) de subconjuntos únicos, con `24/24` muestras únicas y `0` coincidencias exactas con el conjunto de entrenamiento en la evaluación reportada.
- Condicionamiento por presión de colisión FFT en dos modos: `"both"` (6 canales) y `"single"` (5 canales, deduplicado).
- Control de pasos de difusión y temperatura en inferencia (`steps`, `temp`).
- Puntuación exacta de colisiones mediante el script `example_inference.py`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso en lenguaje natural, visión, audio ni capacidades multilingües.
- No dispone de modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Auditoría metodológica de difusión combinatoria: usar el checkpoint como referencia reproducible para contrastar si un generador de difusión supera a heurísticas clásicas en el mismo objetivo `(M, J)`, gracias a los checksums y métricas empaquetadas.
- Investigación en conjuntos de Sidon y combinatoria aditiva: el modelo produce candidatos de baja colisión para estudiar cuádruplas aditivas y progresiones aritméticas en `{1, ..., 512}`.
- Docencia y reproducción de experimentos: el repositorio incluye `model.py`, `config.json`, `metrics.json` y `PROVENANCE.md`, lo que permite reproducir el entrenamiento y la evaluación en un entorno mínimo con `torch`, `numpy`, `safetensors` y `huggingface-hub`.
- Generación de líneas base para benchmarking de optimización discreta: el modelo sirve como baseline generativo frente a recocido simulado (SA-1200) y FFT-Greedy en estudios comparativos.
- Estudio de ablaciones de condicionamiento: comparar los checkpoints `"both"` y `"single"` permite medir el efecto de eliminar un canal FFT redundante (energía `1743.73` frente a `1727.43` en la auditoría multi-semilla).
- Prototipado de pipelines de muestreo por lotes en GPU: con latencias de `0.2342 ms/tabla` a `B=24` en el checkpoint de 2 FFT, es viable integrarlo en barridos experimentales de muchos lotes.

## Benchmarks y rendimiento

Evaluado a `M = 512`, `J = 48`, `steps = 16`, `temp = 0.6`:

| Método | `total_4cyc` medio | Energía compuesta media | Notas |
|---|---:|---:|---|
| Run original reportado (`n=24`) | 1681.29 | 1737.99 | Sin checkpoint guardado |
| Reentrenamiento fiel 2-FFT (`n=24`) | 1668.96 ± 21.5 (SD) | 1726.79 ± 20.31 (SD) | 24/24 únicos, 0 coincidencias exactas |
| Auditoría multi-semilla 2-FFT (3 semillas, `n=72`) | 1688.96 | 1743.73 ± 10.66 (IC 95%) | GPU `B=24`: 0.2342 ms/tabla; `B=1`: 4.6098 ms |
| Auditoría multi-semilla 1-FFT dedup (3 semillas, `n=72`) | 1668.46 | 1727.43 ± 7.32 (IC 95%) | GPU `B=24`: 0.2423 ms/tabla |
| Aleatorio uniforme (`n=72`) | 2406.31 | 2445.80 ± 33.51 (IC 95%) | Esperanza analítica: 2388.48 cuádruplas |
| Profesor SA-1200 Python CPU (`n=72`) | 1643.60 | 1700.10 ± 4.33 (IC 95%) | CPU `B=24`: 51.15 ms/tabla |
| SA-1200 C99 `-O3` 1 núcleo (`n=72`) | 1646.88 | 1703.09 ± 4.31 (IC 95%) | CPU `B=24`: 0.185 ms/tabla; `B=1`: 0.179 ms |
| FFT-Greedy GPU 0 parámetros (`n=72`) | 1610.93 | 1669.92 ± 5.58 (IC 95%) | GPU `B=24`: 0.1072 ms/tabla |
| Mejor subconjunto profesor cacheado (`n=72`) | 1600.00 | 1656.16 ± 0.80 (IC 95%) | Coste marginal cero si basta un subconjunto |

## Requisitos de hardware

- VRAM estimada: mínima, inferior a 1 GB; el modelo tiene 70.945 parámetros y el repositorio completo ocupa 0.0 GB.
- GPU recomendadas: cualquier GPU con soporte CUDA para PyTorch; los benchmarks del autor se ejecutaron en GPU sin especificar modelo.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU sin problemas.
- Opciones de despliegue: carga directa con `torch` + `safetensors` mediante `model.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia y throughput reportados: GPU `B=24` a `0.2342 ms/tabla` (2-FFT) y `0.2423 ms/tabla` (1-FFT); GPU `B=1` a `4.6098 ms`; SA-1200 en C99 `-O3` a `0.185 ms/tabla` en CPU de 1 núcleo.

## Comparativa con modelos similares

| Método | Parámetros | Entrenamiento | Energía compuesta | Latencia GPU `B=24` | Licencia |
|---|---|---:|---:|---:|---|
| `SmallJumpDiffusion` 2-FFT | 70.945 | 400 pasos AdamW | 1743.73 ± 10.66 | 0.2342 ms/tabla | No disponible |
| `SmallJumpDiffusion` 1-FFT | 70.705 | 400 pasos AdamW | 1727.43 ± 7.32 | 0.2423 ms/tabla | No disponible |
| FFT-Greedy | 0 | Ninguno | 1669.92 ± 5.58 | 0.1072 ms/tabla | No disponible |
| SA-1200 (C99 `-O3`) | 0 | Ninguno (heurística) | 1703.09 ± 4.31 | 0.185 ms/tabla (CPU) | No disponible |

## Limitaciones y advertencias

- El propio autor documenta que, para `(M, J)` fijos, reutilizar el mejor subconjunto profesor cacheado (energía `1656.16`) domina estrictamente al muestreo generativo; el modelo no aporta ventaja cuando basta un único subconjunto.
- Los dos canales FFT (`sum_p`, `diff_p`) son algebraicamente idénticos, lo que introduce redundancia en el condicionamiento del checkpoint principal.
- La heurística FFT-Greedy de 0 parámetros supera al modelo en energía (`1669.92` frente a `1743.73`) y en latencia (`0.1072` frente a `0.2342 ms/tabla`), sin necesidad de datos de entrenamiento.
- Los pesos empaquetados son reentrenamientos reproducibles, no los del run exploratorio original; las métricas originales y las del reentrenamiento se reportan por separado.
- El modelo está restringido a `M = 512` y `J = 48`; no se documenta generalización a otros valores de `M` o `J`.
- Licencia no disponible: no se puede confirmar el uso comercial.
- No es un modelo de lenguaje: no soporta generación de texto, código, visión ni tool calling, y no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero el muestreo puede producir subconjuntos con energía superior a la de las alternativas deterministas, como reflejan las desviaciones estándar reportadas.

## Enlaces

- Hugging Face: https://huggingface.co/FloorIsAwake/diffusion-for-low-collision-subsets
- Artículo técnico (PDF): https://github.com/FloorIsGround/research-papers/blob/main/papers/diffusion-for-low-collision-subsets/paper/main.pdf
- Código y suite de reproducción: https://github.com/FloorIsGround/research-papers/tree/main/papers/diffusion-for-low-collision-subsets
- Colección de artículos de investigación: https://github.com/FloorIsGround/research-papers
