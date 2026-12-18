# Mike030668/splitter-time-consistent

## Resumen

`Mike030668/splitter-time-consistent` es un checkpoint de investigación (`scratch_42`, versión `v3.0.0`) que implementa un operador temporal latente sin decoder, entrenado desde inicialización aleatoria dentro del espacio latente congelado del prior de imagen de Kandinsky 2.2 (R^1280). Lo publica el usuario Mike030668 bajo el marco que denomina Operator Field Learning (OFL), con el objetivo de aprender dinámicas temporales latentes mediante incrementos locales escalados por paso (Δ_t = h · r_t).

El modelo es deliberadamente pequeño: 6.288.129 parámetros totales (5.958.912 activos) con `d_model=256`, sin RoPE y con un state dict de 80 claves. No emplea la API `transformers.AutoModel`, sino una arquitectura PyTorch propia (`SplitterV3cModel`) distribuida en un repositorio de GitHub separado.

Su relevancia es estrictamente científica: el propio autor documenta que el checkpoint no supera al baseline trivial de movimiento cero (`Hold`, 0.035077 frente a 0.051451 en el endpoint recursivo principal) y que la transferencia generativa en escenarios prompt-específicos es limitada. Es, por tanto, un artefacto de investigación reproducible, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Operador temporal latente sin decoder (`SplitterV3cModel`), sin RoPE, sobre espacio latente del prior de Kandinsky 2.2 (R^1280) |
| Parametros totales | 6.288.129 |
| Parametros activos | 5.958.912 (329.217 inactivos y no entrenados en `anchor_direction_head` y `hybrid_gate`) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | No disponibles (modelo de generación de vídeo/latentes, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (state dict de 80 claves) |

## Arquitectura y entrenamiento

`SplitterV3c` es un operador temporal latente decoder-free que opera sobre el espacio latente R^1280 del prior de Kandinsky 2.2 congelado. Aprende incrementos locales escalados por paso (Δ_t = h · r_t), de modo que h = 0 implica estructuralmente Δ_t = 0 para salidas de tasa finita. El modelo tiene `d_model=256`, no usa RoPE y contiene cabezas `anchor_direction_head` y `hybrid_gate` que permanecen inactivas y sin entrenar en este checkpoint.

El entrenamiento parte de inicialización aleatoria (`T060-B1`, `seed=42`, `u1024`) con pérdida SmoothL1 (`beta=1.0`) y se realiza exclusivamente sobre datos sintéticos generados por el autor (`Splitter3D-Physics`, `S3P TRAIN`, `Fit80`). No hay datos de vídeo natural en la línea de entrenamiento de `scratch_42`; los candidatos `frozen_a42` y `ft_42`, que sí derivan de la línea TGIF (`TRAIN364`), están retenidos internamente a la espera de permisos de redistribución. La paridad tensorial verificada frente al `.pt` original es de 80/80 claves con `max_abs_diff = 0.0`, según `PARITY_AND_SHA256_RECEIPT.json`.

## Capacidades

- Generación de dinámicas temporales latentes en el espacio del prior de Kandinsky 2.2, no generación de texto ni de imagen directa.
- Decodificación opcional a vídeo/imagen requiriendo por separado `kandinsky-community/kandinsky-2-2-prior` y `kandinsky-community/kandinsky-2-2-decoder`.
- Incrementos locales escalados por paso con identidad estructural en h = 0.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no aplica (modelo no textual).
- Capacidades especiales: modo de evaluación recursivo (`prefix_warm_k30`, `ord 1 -> 31`) sobre grupos `Probe40`; rúbrica de 7 ejes `0–4` (`T058`) usada en evaluación cualitativa.

## Casos de uso

- Investigación reproducible en dinámicas latentes: el checkpoint sirve como punto de partida para replicar los experimentos `T060-B1` y comparar contra el baseline `Hold` con la métrica group-macro SmoothL1 (`beta=1.0`).
- Estudio de operadores temporales decoder-free: permite analizar si un operador de 6,3 M de parámetros puede modelar incrementos locales en un espacio latente congelado de 1280 dimensiones sin arquitectura transformer completa.
- Evaluación de transferencia prompt-específica: los escenarios `sphere_translate`, `sphere_interact`, `patterned_sphere` y `colored_cube` de `T061`/`T061-B` sirven como banco de pruebas controlado para medir hasta dónde llega la transferencia generativa.
- Baseline académico para comparativas de vídeo-generación latente: al estar bajo Apache-2.0 y con paridad tensorial documentada, puede citarse como referencia negativa o punto de partida en publicaciones.
- Auditoría de linaje de datos: el repositorio documenta explícitamente qué checkpoints provienen de datos sintéticos (`scratch_42`) y cuáles quedan retenidos por procedencia TGIF, lo que lo hace útil como ejemplo de trazabilidad en datasets de vídeo.
- Prototipado de pipelines de decodificación con Kandinsky 2.2: integrable en scripts que carguen prior y decoder por separado para inspeccionar latentes generados por el operador.

## Benchmarks y rendimiento

| Metrica | scratch_42 | Frozen A42 | Hold (baseline) |
|---|---|---|---|
| `prefix_warm_k30`, `ord 1 -> 31`, 8 grupos `Probe40`, group-macro SmoothL1 (`beta=1.0`) | 0.051451 (rango 3-seed Scratch: 0.045964–0.051998) | 0.126308 | 0.035077 |
| Runs entrenados que superan a `Hold` | 0/6 | — | — |
| `T061` `sphere_translate` (traslación izquierda-derecha solicitada) | 0/3 brazos neuronales lo logran | — | — |
| `T061` `sphere_interact` (evaluación sparse 6 frames) | 0/3 brazos neuronales | — | — |
| `T061-B` `patterned_sphere` (rúbrica 7 ejes 0–4) | 2/3 con movimiento aparente ambiguo (incluye `scratch_42`), 1/3 sin movimiento rígido | — | — |
| `T061-B` `colored_cube` | 3/3 sin movimiento rígido aparente según un único evaluador; preservación aproximada de silueta/borde con repintado no rígido amarillo→rojo | — | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, FVD, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamaño (6,3 M de parámetros en safetensors, repo de 0,0 GB), el operador en sí cabe holgadamente en cualquier GPU consumer, pero la decodificación opcional con Kandinsky 2.2 prior y decoder requiere VRAM adicional no especificada.
- GPU recomendadas: no disponibles. El operador es lo bastante pequeño para ejecutarse en CPU o en cualquier GPU con unos pocos GB; el cuello de botella está en los modelos Kandinsky 2.2 externos.
- Cabe en consumer GPU: sí para el operador `SplitterV3cModel`; para el pipeline completo con prior y decoder, no se especifica.
- Opciones de despliegue: carga mediante `huggingface_hub.snapshot_download` y la API propia `splitter_tc.SplitterV3cModel.from_pretrained`. No es compatible con `transformers.AutoModel`, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no referencia modelos comparables de la misma categoría (operadores temporales latentes decoder-free sobre espacios latentes de difusión) y no se dispone de datos de terceros en la información proporcionada. El único punto de comparación documentado es el baseline trivial `Hold` (movimiento cero) y el candidato interno `Frozen A42`, ambos del mismo autor.

## Limitaciones y advertencias

- No demuestra superioridad sobre el baseline trivial `Hold`: 0.051451 frente a 0.035077 en el endpoint recursivo principal, con 0/6 runs entrenados que lo superen.
- Transferencia generativa limitada en escenarios prompt-específicos: `T061` y `T061-B` muestran 0/3 brazos neuronales logrando la traslación solicitada y ausencia de movimiento rígido aparente en `colored_cube` según un único evaluador.
- La identidad estructural en h = 0 (Δ_t = 0) no garantiza estabilidad recursiva en bucle cerrado multi-paso.
- Los pesos de Kandinsky 2.2 (prior y decoder) no están incluidos en el repositorio y deben descargarse por separado; sin ellos no hay decodificación a imagen/vídeo.
- Los candidatos `frozen_a42` y `ft_42` no se publican por procedencia TGIF pendiente de permisos; no deben asumirse disponibles.
- La paridad tensorial verificada (0.0 en 80/80 claves) no equivale a equivalencia conductual completa entre entornos.
- Licencia Apache-2.0 permite uso comercial del checkpoint, pero el pipeline completo depende de las licencias de los modelos Kandinsky 2.2 externos (también Apache-2.0 según la model card, aunque conviene verificarlo en sus repositorios).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin mantenimiento comunitario demostrado.
- No compatible con `transformers.AutoModel`, lo que limita su integración en stacks estándar.

## Enlaces

- Hugging Face: https://huggingface.co/Mike030668/splitter-time-consistent
- Repositorio de código (`splitter_tc`, v3.0.0): https://github.com/Mike030668/splitter-time-consistent
- Prior de Kandinsky 2.2 (dependencia opcional): https://huggingface.co/kandinsky-community/kandinsky-2-2-prior (commit `9fc51ad5732afc5d031724219d22e6c42179c5a8`)
- Decoder de Kandinsky 2.2 (dependencia opcional): https://huggingface.co/kandinsky-community/kandinsky-2-2-decoder (commit `9ae140d347fed8ce6e8bb3005dcc1f48543bb8e3`)
- Recibo de paridad y SHA-256: `PARITY_AND_SHA256_RECEIPT.json` (referenciado en la model card, no se proporciona URL directa)
