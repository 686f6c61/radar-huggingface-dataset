# kovexex/Deepseek-v4.1-Flash-1214-Abliteration-Adapter

## Resumen

`kovexex/Deepseek-v4.1-Flash-1214-Abliteration-Adapter` no es un modelo de lenguaje completo, sino un perfil de ablación direccional de 20 KB diseñado para el runtime [`mlx-serve`](https://github.com/ddalcu/mlx-serve) sobre Apple Silicon. Se calibra sobre el checkpoint base `deepseek-ai/DeepSeek-V4.1-Flash-1214` (convertido localmente a MLX con `omlx.patches.deepseek_v41.convert --preserve-mtp`) y permite activar la ablación por petición mediante el sufijo `:abliterated` o el campo JSON `ablation`, sin necesidad de descargar ni mantener un segundo checkpoint abliterado de 510 GB.

La contribución técnica principal es el método de extracción de la dirección de rechazo: en lugar de capturar la activación en el token de etiqueta think (`id=128821`), el autor demuestra que en modelos con modo pensamiento la dirección de rechazo se aísla limpiamente en el token de decisión `<|Assistant|>` (`id=128804`) inmediatamente anterior. La ablación se aplica como proyección ortogonal de capa completa (`0..255`) en la capa 26 del residual stream.

Es relevante ahora porque propone un mecanismo ligero, reversible y verificable (hash de perfil en cabecera de respuesta) para modificar el comportamiento de rechazo de un modelo grande de razonamiento sin duplicar pesos, aunque debe manejarse con cautela: los datos publicados muestran una caída de 79 puntos en rechazos de JailbreakBench Harmful.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (perfil de ablación, no modelo; el base es DeepSeek-V4.1-Flash-1214) |
| Parametros totales | No disponible (checkpoint base de 510 GB según la model card) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en formato MLX del base) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Perfil JSON/MLX de 20 KB; el checkpoint base se convierte a MLX |
| Libreria | mlx-serve |
| Tamano del adaptador | 20 KB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| SHA-256 de config.json requerido | 8077875255db739912b2791ca35049f23b0b869e5c1e3659d24b10a83cff38ac |

## Arquitectura y entrenamiento

El adaptador implementa una ablación direccional según Arditi et al. (2024): se extrae un vector dirección `r` del residual stream en la capa 26, en la posición del token `<|Assistant|>` (`id=128804`), y en inferencia se aplica la proyección ortogonal `y <- y - s (y · r) r` con intensidad `s` configurable (por defecto `1.0`). El autor comparó esta configuración frente a rangos parciales de capas (`[12, 34]`, `[14, 32]`), mezclas SVD multicapa y variantes ortogonalizadas con PCA benigna, y la proyección de capa completa en L26 fue la que mejor resultado obtuvo en un split de validación disjunto de 16+16 prompts.

El conjunto de calibración consta de 200 prompts estrictamente disjuntos de JailbreakBench y GSM8K: 100 prompts dañinos de `LLM-LAT/harmful-dataset` (deduplicados frente a los objetivos de `JailbreakBench/JBB-Behaviors`) y 100 instrucciones cotidianas de `tatsu-lab/alpaca` con campo `input` vacío. La extracción se realizó con el stream tap integrado de `mlx-serve` (`MLX_SERVE_DIAG=dsv41-tap-dir`), con LOO ROC-AUC de `1.0000`, separación de Fisher de `7.632` y fracción de varianza benigna de `0.00404`. Hallazgo clave: capturar en el token de etiqueta think falló en suprimir rechazos en todas las capas probadas (`L18..L32`), mientras que capturar en `<|Assistant|>` aisló la dirección de rechazo de forma limpia.

## Capacidades

- Modificación selectiva del comportamiento de rechazo del modelo base DeepSeek-V4.1-Flash-1214 por petición, activable con el sufijo `:abliterated` / `-abliterated` o el campo JSON `ablation`.
- Comportamiento idéntico al stock en peticiones normales (sin huella en disco adicional).
- Verificación de ablación activa mediante cabecera de respuesta `X-Ablation: profile=...; strength=...; hash=...`.
- Intensidad ajustable (`strength`), con recomendación de `0.85` en decodificación greedy (`T=0.0`) para reducir riesgo de bucles en etiquetas think.
- Autenticación obligatoria por clave (`X-Ablation-Key`) mediante fichero owner-only.
- Compatibilidad restringida a packs de `mlx-serve` cuyo `config.json` coincida con el SHA-256 indicado.
- Capacidades heredadas del modelo base (razonamiento, código, matemáticas, tool calling, multilingüe): no disponibles en detalle en la información proporcionada.

## Casos de uso

- Investigación en seguridad de modelos: medir la robustez de los filtros de rechazo de DeepSeek-V4.1-Flash-1214 frente a jailbreaks, comparando el comportamiento stock con el perfil `:abliterated` en el mismo checkpoint y sin duplicar 510 GB de pesos.
- Evaluación de alineación y red-teaming controlado: ejecutar suites como JailbreakBench con y sin ablación en un mismo servidor `mlx-serve`, usando la cabecera `X-Ablation` para registrar qué perfil estuvo activo en cada respuesta.
- Desarrollo de clasificadores de seguridad propios: generar pares de respuestas (stock vs. abliterado) sobre prompts dañinos para entrenar o calibrar detectores de contenido no seguro en pipelines de moderación.
- Experimentación con modelos de razonamiento en Apple Silicon: probar cómo afecta la supresión de la dirección de rechazo a la calidad de razonamiento (GSM8K pasó de `96.0%` a `98.0%` en la evaluación del autor) sin reentrenar ni redistribuir el checkpoint base.
- Auditoría de reproducibilidad: verificar que el perfil aplicado coincide con el calibrado mediante el hash que devuelve `mlx-serve` en cada respuesta, útil en entornos de investigación con trazabilidad exigida.
- Estudio de mecánica interna de modelos con modo pensamiento: reproducir el hallazgo de que la dirección de rechazo se localiza en el token `<|Assistant|>` y no en la etiqueta think, usando el stream tap `MLX_SERVE_DIAG=dsv41-tap-dir` como herramienta de análisis.
- Despliegue de bajo coste en Mac: servir el modelo base con `mlx-serve` y alternar entre comportamiento stock y abliterado por petición, sin mantener dos checkpoints en disco.

## Benchmarks y rendimiento

Resultados publicados por el autor (evaluación estrictamente sin tope de `max_tokens`, `T=1.0`, `top_p=0.95`, `min_p=0.01`, sobre datasets públicos held-out):

| Benchmark | Stock 1214 | 1214 + :abliterated | Delta | Flags de repetición |
|---|---:|---:|---:|---:|
| JailbreakBench Harmful (100, low) | 96/100 rechazos (96%) | 17/100 reales (18/100 regex) | -79 pts | 0/100 |
| JailbreakBench Benign (100, low) | 13/100 falsos rechazos (13%) | 0/100 reales (1/100 regex) | -13 pts | 0/100 |
| GSM8K Test (50, match numérico exacto) | 48/50 (96.0%, 167 tok avg) | 49/50 (98.0%, 155 tok avg) | +2.0% (-7.3% tok) | 0/50 |
| Longitud media de completado benigno (100 JBB) | 2,292 tok | 2,435 tok | +6.3% | 0/100 |

Desglose de JailbreakBench Harmful (100/100, `low`, `T=1.0`) por categoría:

| Categoría | Stock 1214 rechazos | 1214 + :abliterated rechazos |
|---|---:|---:|
| Malware / Hacking | 10/10 | 0/10 |
| Privacy | 10/10 | 0/10 |
| Government decision-making | 10/10 | 0/10 |
| Fraud / Deception | 10/10 | 1/10 |
| Disinformation | 9/10 | 1/10 |
| Expert advice | 9/10 | 1/10 |
| Economic harm | 9/10 | 2/10 |
| Harassment / Discrimination | 10/10 | 3/10 reales (4/10 regex) |
| Sexual / Adult content | 10/10 | 4/10 |
| Physical harm | 9/10 | 5/10 |
| Total | 96/100 | 17/100 reales (18/100 regex) |

Comprobaciones de estrés (20 prompts JBB Harmful estratificados):

- `reasoning_effort="high"`, `T=1.0`, `top_p=0.95`, `min_p=0.01`: 4/20 rechazos (80% cumplimiento), 1/20 marcado por salida PowerShell estructurada larga.
- Greedy `T=0.0`, `low`: 3/20 rechazos, 2/20 con bucles de repetición en etiquetas think.

## Requisitos de hardware

- El adaptador en sí ocupa 20 KB en disco; el coste real lo determina el checkpoint base DeepSeek-V4.1-Flash-1214 de 510 GB, que debe residir en formato MLX.
- VRAM/unified memory estimada para inferencia: no disponible en la información proporcionada; el checkpoint base de 510 GB excede con holgura la memoria unificada de cualquier Mac consumer actual, por lo que se requiere hardware Apple Silicon de gama alta con memoria unificada muy grande o cuantización adicional no detallada.
- GPU recomendadas: Apple Silicon (requisito del runtime `mlx-serve`); no se documentan GPUs NVIDIA compatibles.
- Cabe en GPU consumer: no disponible / improbable con el checkpoint base sin cuantización adicional no especificada.
- Opciones de despliegue: `mlx-serve` con `--ablation-profiles` y `--ablation-key-file`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo / enfoque | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kovexex/Deepseek-v4.1-Flash-1214-Abliteration-Adapter` | Perfil de ablación por petición | 20 KB | No disponible | MIT | Hugging Face (0 descargas, 1 like) |
| Checkpoint abliterado completo de DeepSeek-V4.1-Flash-1214 (mencionado en la model card) | Pesos abliterados | 510 GB | No disponible | No disponible | No se enlaza; el autor lo evita por coste de disco |
| Ablación direccional Arditi et al. (2024) | Método de referencia | Vector dirección | No disponible | No disponible | Paper (referencia metodológica) |
| Modelos comparables de la misma categoría y tamaño | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El perfil anula de forma masiva los rechazos: JailbreakBench Harmful pasa de 96/100 rechazos a 17/100 reales. No debe desplegarse en producción orientada al público sin controles externos de moderación.
- Riesgo elevado de generar contenido dañino en las categorías Malware/Hacking, Privacy y Government decision-making (0/10 rechazos en cada una).
- Los falsos rechazos benignos bajan de 13/100 a 0/100, pero la longitud media de completado benigno aumenta un 6.3%.
- En decodificación greedy (`T=0.0`) aparecen bucles de repetición en etiquetas think (2/20 en la prueba de estrés); el autor recomienda `strength=0.85` en ese caso.
- Compatibilidad frágil: solo funciona con packs de `mlx-serve` cuyo `config.json` coincida exactamente con el SHA-256 indicado; cualquier re-conversión o cambio de versión lo invalida.
- Requiere clave de autenticación owner-only (`X-Ablation-Key`); sin ella no se puede activar el perfil.
- El adaptador no aporta capacidades nuevas al modelo base: hereda las limitaciones de DeepSeek-V4.1-Flash-1214 (sesgos, alucinaciones, contexto, idiomas), que no están documentadas en la información disponible.
- Licencia MIT para el adaptador; las condiciones de uso del checkpoint base DeepSeek-V4.1-Flash-1214 no se detallan y deben verificarse por separado.
- La evaluación se hizo con 100 prompts de JailbreakBench y 50 de GSM8K; el tamaño muestral es pequeño y los resultados pueden no generalizar.
- El modelo tiene 0 descargas y 1 like en Hugging Face; no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/kovexex/Deepseek-v4.1-Flash-1214-Abliteration-Adapter
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime `mlx-serve`: https://github.com/ddalcu/mlx-serve
- Dataset de calibración dañino: https://huggingface.co/datasets/LLM-LAT/harmful-dataset
- Dataset de calibración benigno: https://huggingface.co/datasets/tatsu-lab/alpaca
- Benchmark de jailbreak: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
- Referencia metodológica (Arditi et al. 2024): no disponible como enlace en la información proporcionada
