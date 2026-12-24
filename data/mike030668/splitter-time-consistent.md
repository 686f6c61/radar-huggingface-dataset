# Mike030668/splitter-time-consistent

## Resumen

`Mike030668/splitter-time-consistent` (checkpoint `scratch_42`) es un modelo de investigación para generación de vídeo en espacio latente, desarrollado por el usuario Mike030668. Implementa la arquitectura Splitter V3c, un modelo de dinámica latente de 6,29 millones de parámetros que opera sobre latentes de Kandinsky 2.2 (dimensión 1280) para predecir trayectorias temporales de 31 pasos a partir de un latente ancla y estados ocultos de texto.

El modelo se entrena exclusivamente desde inicialización aleatoria sobre un dataset sintético propio (Splitter3D-Physics, 8 plantillas de referencia), sin utilizar vídeo natural. Su relevancia es estrictamente académica: sirve como referencia reproducible y como línea base negativa en el estudio de dinámicas latentes temporales, ya que sus propios resultados empíricos muestran que no supera a un control estático trivial (`Hold`) en la métrica SmoothL1.

No es un modelo listo para producción: el repositorio publica solo el checkpoint `scratch_42` (Apache-2.0), y la decodificación end-to-end a vídeo requiere descargar por separado los pesos de Kandinsky 2.2 Prior y Decoder.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Splitter V3c (modelo de dinámica latente, sin RoPE) |
| Parámetros totales | 6.288.129 |
| Parámetros activos | 5.958.912 en `mode="local"` (329.217 inactivos sin entrenar en `anchor_direction_head` y `hybrid_gate`) |
| Longitud de contexto | no disponible (opera sobre latentes de 1280 dimensiones y 77 tokens de texto) |
| Tipos de cuantización | no disponible (solo FP32 verificado con paridad 80/80) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

Splitter V3c es un modelo de dinámica latente con `d_model=256` y 6.288.129 parámetros totales, de los cuales 5.958.912 están activos en modo local. No emplea RoPE. El modelo consume un latente ancla (`anchor_latent`, shape `(1, 1280)`) y estados ocultos de texto (`text_hidden_states`, shape `(1, 77, 1280)`) y produce una trayectoria latente de `(31, 1280)` mediante rollouts de N pasos (`rollout_v3c_n_steps`). Se verificó paridad exacta de state-dict FP32 (80/80 claves, diferencia 0.0) frente a `arm_scratch_s42_u1024.pt`.

El entrenamiento de `scratch_42` se realizó estrictamente desde inicialización aleatoria sobre el dataset sintético Splitter3D-Physics (`S3P TRAIN`, `Fit80`), compuesto por 8 plantillas de referencia generadas por el autor. No se emplearon vídeos naturales. Los checkpoints `frozen_a42` (linaje TRAIN364/TGIF) y `ft_42` no se publican y permanecen retenidos internamente a la espera de autorización de redistribución de TGIF. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Generación de trayectorias latentes temporales de 31 pasos sobre latentes de Kandinsky 2.2 (dimensión 1280).
- Condicionamiento por texto mediante estados ocultos de 77 tokens × 1280 dimensiones.
- Rollout configurable en número de pasos (`n_steps`) y parámetro `alpha`.
- Integración con la cadena Kandinsky 2.2 Prior + Decoder para decodificación a vídeo (requiere pesos externos).
- Capacidad de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Investigación en dinámicas latentes: el modelo permite reproducir experimentos de predicción temporal en espacio latente con paridad exacta de pesos, útil para validar metodologías de evaluación de modelos de vídeo.
- Línea base negativa en benchmarks de generación de vídeo: su resultado SmoothL1 de 0.051451 frente al control estático `Hold` (0.035077) lo convierte en una referencia útil para demostrar que una métrica o arquitectura no aporta ganancia real.
- Estudio de no-rigidez en movimiento 3D: los rollouts de `colored_cube` (0/3 movimiento rígido 3D, repintado no rígido de la cara amarilla a rojo) sirven para analizar fallos de consistencia temporal en modelos latentes.
- Prototipado de pipelines de vídeo con Kandinsky 2.2: permite experimentar con la integración Prior–Splitter–Decoder en entornos de investigación con `.[gpu]` instalado.
- Docencia y formación: ejemplo mínimo (6,3 M de parámetros) para explicar modelos de dinámica latente y evaluación con controles estáticos.
- Reproducibilidad científica: el repositorio incluye recibos de paridad SHA256 y galería de GIFs nativos con controles Static/Hold, adecuado para auditorías de resultados.

## Benchmarks y rendimiento

| Benchmark | Métrica | scratch_42 | Frozen A42 | Hold (control estático) |
|---|---|---|---|---|
| T060-B1 (Probe40, prefix_warm_k30) | SmoothL1 beta=1.0 (menor mejor) | 0.051451 | 0.126308 | 0.035077 |

Semillas individuales de Scratch: 0.045964, 0.051451, 0.051998. En 0 de 6 ejecuciones entrenadas el modelo supera a `Hold`. En salida visual `T061-B` (`alpha=1.0`, `seed=8599`): `colored_cube` muestra cambio de píxel (3/3) pero 0/3 de movimiento rígido 3D; `patterned_sphere` se clasifica como `AMBIGUOUS` en movimiento aparente.

## Requisitos de hardware

- El checkpoint pesa 0,0 GB en el repositorio (6,3 M de parámetros en FP32 ≈ 25 MB), por lo que cabe en CPU y en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el smoke check del autor se ejecuta en CPU con tensores aleatorios.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos unos cientos de MB libres.
- Despliegue: instalación vía `pip install "git+https://github.com/Mike030668/splitter-time-consistent.git"` y API custom (`SplitterV3cModel.from_pretrained`, no `AutoModel`). Para decodificación a vídeo se requiere `.[gpu]` y los pesos de Kandinsky 2.2 Prior y Decoder.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de dinámica latente con las mismas características (6,3 M de parámetros, condicionamiento Kandinsky 2.2, entrenamiento sintético). El propio autor compara únicamente contra sus variantes internas `Frozen A42` y `FT`, no publicadas.

## Limitaciones y advertencias

- El modelo no supera al control estático `Hold` en la métrica principal (0.051451 frente a 0.035077), lo que indica ausencia de ganancia predictiva real.
- Los rollouts visuales no muestran movimiento rígido 3D consistente (`colored_cube`: 0/3; `patterned_sphere`: ambiguo).
- Solo se publica `scratch_42`; `frozen_a42` y `ft_42` no son descargables.
- Entrenado exclusivamente con datos sintéticos (8 plantillas), sin vídeo natural: no generaliza a dominios reales.
- El smoke check del autor usa tensores aleatorios y no constituye decodificación end-to-end de texto a vídeo.
- Requiere descargar pesos externos de Kandinsky 2.2 (Prior y Decoder) con commits fijados para funcionar de extremo a extremo.
- Licencia Apache-2.0 permite uso comercial del checkpoint, pero el código fuente del repositorio GitHub se distribuye bajo MIT y el dataset bajo CC BY 4.0 / MIT; verificar compatibilidad en producción.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Idiomas soportados: no disponibles; el condicionamiento textual depende de los estados ocultos de Kandinsky 2.2.

## Enlaces

- Hugging Face: https://huggingface.co/Mike030668/splitter-time-consistent
- Código fuente y documentación (MIT): https://github.com/Mike030668/splitter-time-consistent
- Dataset sintético Splitter3D-Physics: https://huggingface.co/datasets/Mike030668/splitter3d-physics
- Galería visual (GIFs nativos y controles Static/Hold): https://github.com/Mike030668/splitter-time-consistent/blob/master/docs/visual_gallery.md
- Kandinsky 2.2 Prior (commit fijado): https://huggingface.co/kandinsky-community/kandinsky-2-2-prior/tree/9fc51ad5732afc5d031724219d22e6c42179c5a8
- Kandinsky 2.2 Decoder (commit fijado): https://huggingface.co/kandinsky-community/kandinsky-2-2-decoder/tree/9ae140d347fed8ce6e8bb3005dcc1f48543bb8e3
