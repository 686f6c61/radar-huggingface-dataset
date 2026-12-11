# AndreBurnt/stos-9um-3d-ink

## Resumen

Lift9 es una familia de pesos fine-tuneados para detección de tinta en tomografías 3D de papiros carbonizados de Herculano, construida sobre el modelo base `scrollprize/stos` del Vesuvius Challenge. El autor, AndreBurnt, publica dos variantes (`v8b` y `v11a`) entrenadas a resolución nativa de 9 µm, diseñadas como reemplazo directo ("drop-in") del checkpoint original en el pipeline `ScrollPrize/villa` `stos.infer` sin necesidad de modificar código ni pasar flags de espaciado.

El modelo resuelve un problema muy concreto: la detección de tinta en volúmenes de CT de papiros enrollados, donde la señal es extremadamente débil y el ruido de la superficie complica la lectura. Los pesos se distribuyen en formato `.pt` (PyTorch), con unos 102 MB por fichero, y están pensados para integrarse en flujos de inferencia existentes del Vesuvius Challenge.

La relevancia actual radica en que el autor reporta mejoras estadísticamente significativas frente al `stos` base en scrolls no vistos durante el entrenamiento (`PHerc0841` y `PHerc1447`), validadas con bootstrap pareado de 2.000 remuestreos sobre bloques de 64³. La licencia es MIT y el organizador del Vesuvius Challenge confirmó la elegibilidad de los datos de destilación y las etiquetas empleadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la de `scrollprize/stos`; pesos `.pt` de PyTorch) |
| Parametros totales | no disponible (fichero de pesos de 102.391.873 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de visión 3D sobre volúmenes CT, no LM) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch); dos formatos: drop-in para `villa` `stos.infer` y formato evaluador Lift9 |

## Arquitectura y entrenamiento

No se detalla en la información disponible la arquitectura interna del modelo base `scrollprize/stos`, más allá de que se trata de un modelo de visión 3D aplicado a volúmenes de tomografía computerizada de papiros. Los pesos publicados son fine-tunes a resolución nativa de 9 µm; el autor indica que los 52 tensores `film.2.weight` están a cero, lo que elimina la necesidad de pasar un flag de espaciado en la inferencia. Se publican dos variantes: `v8b` (entrenada con dos scrolls, Tier-2, replay y rank) y `v11a` (tres scrolls, añadiendo `PHerc0009B`). Los checkpoints corresponden a pesos EMA (media móvil exponencial).

El protocolo de evaluación es el "256³ Blend Protocol" oficial del Vesuvius Challenge, con bootstrap pareado de 2.000 remuestreos sobre bloques de 64³. Los datos de destilación a 2,4 µm y las etiquetas `reader-v2-labels` (MIT) fueron confirmados como elegibles por los organizadores del Vesuvius Challenge el 2026-12-10. No se especifican en la información proporcionada el número de tokens, la composición exacta del dataset ni si hubo etapas de RLHF/DPO (no aplicables a este tipo de modelo).

## Capacidades

- Detección de tinta en volúmenes 3D de CT de papiros carbonizados a resolución nativa de 9 µm.
- Inferencia drop-in en el pipeline `ScrollPrize/villa` `stos.infer`, compatible con `--bbox`, `--tifxyz` y `--max-ram-gb` (PR #2887).
- Salida en formato `pred.ome.zarr` (OME-Zarr) para visualización y análisis.
- Evaluación bit-exacta respecto al evaluador Lift9 (`max |diff| = 0.0`).
- Generalización a scrolls no vistos (`PHerc0841`, `PHerc1447`) con mejoras estadísticamente significativas frente al `stos` base.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de visión 3D especializado, no un modelo de lenguaje.

## Casos de uso

- Lectura de papiros de Herculano: aplicar `stos_9um_v8b_ema.pt` sobre volúmenes Zarr a 9 µm para obtener máscaras de tinta en regiones enrolladas, sustituyendo el checkpoint base en `stos.infer` sin cambios de código.
- Investigación en el Vesuvius Challenge: usar `v11a` como variante de tres scrolls para comparar generalización cross-scroll en `PHerc1447` (mejora de +2,4 puntos, Holm p = 0,018).
- Replicación de benchmarks: los 34 JSON de bootstrap pareado del repositorio de GitHub permiten reproducir las comparaciones frente al `stos` base con el protocolo oficial de 256³.
- Integración en pipelines de virtual unwrapping: combinar la salida `pred.ome.zarr` con lectores de superficie 2D (referencia `reader-v2` con 0,836 en `PHerc1447`) para flujos de lectura completos.
- Evaluación de nuevas técnicas de destilación: servir como punto de partida para fine-tunes a resoluciones alternativas (2,4 µm, 9 µm) sobre el mismo esqueleto `stos`.
- Docencia y divulgación: las figuras `track_a_v8b_hero_plate.png` y `track_a_cross_scroll_plate.png` (1920×1080) ilustran la comparación cualitativa entre `stos` y `v8b` en geometría 3D nativa (ρ > 0,99).

## Benchmarks y rendimiento

Protocolo oficial 256³ Blend, bootstrap pareado de 2.000 remuestreos sobre bloques de 64³:

| Scroll | Modelo | band-max | between-core |
|---|---|---:|---:|
| `PHerc0841` (60.213 pts, 706 bloques) | `stos-25.57m` (base) | 0,5453 | 0,5374 |
| `PHerc0841` | `v8b` (principal) | 0,5821 (+3,7 [-0,1; +7,6], p = 0,029) | 0,6184 (+8,1 [+2,3; +13,9], p = 0,002) |
| `PHerc0841` | `v11a` (3 scrolls) | 0,5873 (+4,2 [-0,2; +8,6], p = 0,0295) | 0,6158 (+7,8 [+1,9; +13,9], p = 0,0055) |
| `PHerc1447` (w058 + w060, 443.226 pts) | `stos` (base) | 0,523 | no disponible |
| `PHerc1447` | `v8b` | 0,537 (p = 0,0625) | no disponible |
| `PHerc1447` | `v11a` | 0,547 (+2,4, Holm p = 0,018) | no disponible |

Referencia adicional: lector de superficie 2D `reader-v2` sobre `PHerc1447` = 0,836 (métrica no directamente comparable con la detección 3D).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el checkpoint pesa ~102 MB, por lo que el modelo cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: no especificadas; cualquier GPU con soporte PyTorch y suficiente memoria para el volumen de entrada (los volúmenes CT a 9 µm pueden ser grandes).
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060 o superiores, aunque el cuello de botella será la memoria del volumen, no los pesos.
- Opciones de despliegue: `ScrollPrize/villa` `stos.infer` (pipeline oficial), con soporte para `--max-ram-gb` (PR #2887) para limitar el uso de RAM en volúmenes grandes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lift9 `v8b` / `v11a` | no disponible (~102 MB pesos) | no aplica | 9 µm nativa | MIT | Hugging Face + GitHub |
| `scrollprize/stos` (base) | no disponible | no aplica | no disponible | no disponible | Hugging Face (`scrollprize`) |
| `reader-v2` (lector 2D) | no disponible | no aplica | superficie 2D | MIT (etiquetas) | Vesuvius Challenge |

## Limitaciones y advertencias

- Modelo especializado en un único dominio (detección de tinta en CT de papiros); no es un modelo de lenguaje y no debe evaluarse con métricas tipo MMLU o HumanEval.
- Los resultados de mejora en `PHerc1447` para `v8b` no alcanzan significación estadística estricta (p = 0,0625); solo `v11a` la alcanza (Holm p = 0,018).
- La comparación con el lector 2D (`reader-v2`, 0,836) indica que la detección 3D sigue por debajo del estado del arte en lectura de superficie; los valores no son directamente comparables.
- El modelo depende del ecosistema `ScrollPrize/villa`; cambios en la API de `stos.infer` o en el PR #2887 podrían romper la compatibilidad drop-in.
- La información disponible no detalla sesgos, riesgos de alucinación (no aplicables en sentido estricto) ni limitaciones de idioma.
- Licencia MIT permite uso comercial, pero conviene verificar la elegibilidad de los datos de entrenamiento en contextos distintos al Vesuvius Challenge.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/AndreBurnt/stos-9um-3d-ink
- Repositorio GitHub (código, scripts, Dockerfile, 34 JSON de bootstrap): https://github.com/andreBurnt/stos-9um-3d-ink
- Modelo base: `scrollprize/stos` (Hugging Face)
- Pipeline de inferencia: `ScrollPrize/villa` (`stos.infer`)
- PR #2887 (`--max-ram-gb`): no disponible URL directa en la información proporcionada
