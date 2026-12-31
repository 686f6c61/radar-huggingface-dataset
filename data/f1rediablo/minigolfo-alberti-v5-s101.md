# f1rediablo/minigolfo-alberti-v5-s101

## Resumen

alberti-v5 s101 es un modelo de lenguaje causal de arquitectura híbrida y experimental, publicado por el usuario f1rediablo bajo licencia Apache 2.0. Forma parte de la familia Parámetro Minigolfo y se etiqueta como spanislm, con vocación de modelar principalmente castellano y otras lenguas del Estado español (catalán, gallego y euskera). Cuenta con 808,17 millones de parámetros totales y 59,50 millones activos, lo que lo sitúa en la categoría de modelos pequeños con dispersión MoE.

Su relevancia técnica reside en la combinación de innovaciones poco habituales: un residual de cuatro flujos mHC con normalización de Birkhoff-Sinkhorn, un transformer de anchura variable (`><-former`, arXiv:2606.18246) que reduce las capas medias a `d=384`, y una MoE piramidal de 64 expertos con enrutado `top-2/top-3/top-4` según la capa. El autor reporta un resultado oficial de 0,9553 BPB ponderado en la evaluación `spanislm_bpb_heldout` v1.2, medido en FP32 con `max_length=1000` y `prefix_token_id=1`.

El modelo se entrenó de forma estricta bajo la regla Minigolfo: 1,655 vueltas secuenciales sin barajar sobre las primeras 500.000 filas del shard 0 (`827,648 M` tokens, con `filas_repetidas = 327.648`), dentro de `2,9549e17` FLOPs causales, con una auditoría declarada como honesta usando `use_grouped_mm=False`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal transformer híbrido: residual 4-stream mHC (Birkhoff-Sinkhorn, S=4, 6 iteraciones) + Variable-Width `><-former` + MoE-64 Apical-Piramidal en 18/18 capas + memoria léxica/morfológica y módulos Engram |
| Parametros totales | 808,17 M |
| Parametros activos | 59,50 M |
| Longitud de contexto | Inferencia en evaluación a `max_length=1000`; no se documenta una ventana de contexto nominal mayor |
| Tipos de cuantizacion | No disponible (el autor solo documenta evaluación en FP32 y entrenamiento con `F.grouped_mm` en BF16) |
| Idiomas soportados | Evaluado en ES, CA, GL y EU (castellano, catalán, gallego y euskera) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 16,2 GB) |

Detalles adicionales de arquitectura: `d=512` en las capas borde (0 a 3 y 14 a 17) y `d=384` en las 10 capas medias (4 a 13); MoE con `top-2 × 256` (`shared=384`) en L0-L3, `top-3 × 320` (`shared=448`) en L4-L11 y `top-4 × 384` (`shared=576`) en L12-L17; Spline-KAN C1 de 7 nudos; memoria `lex_v6` de `10×393k×96`, `PLE-48`, `mid-inject` y 3 `EngramModule` de `6×98k×32` con signo `±1`.

## Arquitectura y entrenamiento

El tronco combina tres piezas. Primero, un residual multi-flujo mHC de cuatro estados con mezcla doblemente estocástica por subcapa y norma espectral acotada a 1, calculada mediante seis iteraciones de Birkhoff-Sinkhorn. Segundo, el `><-former` de anchura variable: las capas intermedias proyectan a `d=384`, y los 128 canales inactivos atraviesan el residual mHC sin proyecciones adicionales, lo que reduce los parámetros activos de 64,6 M a 59,5 M y libera presupuesto computacional para 62,7 M de tokens extra dentro del límite de `3e17` FLOPs. Tercero, una MoE de 64 expertos con configuración piramidal creciente en profundidad, implementada sobre `F.grouped_mm` BF16 3D nativo y con `wRouter` balanceado por idioma desde el paso 0.

A eso se suman componentes de memoria léxica y morfológica: `MorphEmbed + MoS-Morph (48)`, doble profundidad ROSA (`16g` y L9 canónico), `CausalDeltaReadoutV2` con `W_write`, un puntero de cuatro cabezas (tres de copia y una de inducción `j+1`) y seis ramas de sufijo, todo orientado a una recuperación de tipo `CopyAbstain` en 11 ramas.

El entrenamiento siguió la regla Minigolfo: 1,655 vueltas en orden secuencial puro sobre las primeras 500.000 filas del shard 0 sin barajar, con `827,648 M` tokens y `327.648` filas repetidas, todo dentro de un presupuesto de `2,9549e17` FLOPs causales. No se documenta en la información disponible el uso de RLHF, DPO ni procesos de alineación preferencial.

## Capacidades

- Generación de texto causal y modelado de lenguaje en castellano, catalán, gallego y euskera.
- Modelado morfológico reforzado mediante `MorphEmbed`, `MoS-Morph` y recuperación léxica (`lex_v6`, `PLE-48`, `EngramModule`), con atención especial a la morfología de lenguas con flexión rica.
- Mecanismos de copia e inducción: puntero de cuatro cabezas (tres de copia y una de inducción `j+1`) y ramas de sufijo para tareas de continuación y copia controlada.
- `CopyAbstain`: 11 ramas de recuperación orientadas a copiar o abstenerse, útil en contextos donde no se debe inventar información.
- Enrutado MoE condicional por idioma (`wRouter` balanceado por idioma desde el paso 0).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Corrección morfológica y ortográfica en castellano: el modelo integra `MorphEmbed` y `MoS-Morph` de 48 componentes, lo que permite detectar y proponer correcciones de flexión verbal, concordancia de género y número en editores o correctores integrados.
- Modelado de euskera con flexión rica: el euskera es la lengua con mayor BPB de la evaluación (1,0830), pero dispone de tablas de memoria hash ampliadas y doble profundidad ROSA, adecuadas para normalización de formas verbales y lematización en flujos de NLP para las administraciones vascas.
- Generación asistida en catalán y gallego para redacción oficial: el modelo supera al Transformer MoE+Engram uniforme en la ablación declarada (`−15,6 mBPB` a 50 PF), lo que lo hace utilizable en borradores de textos administrativos comparables.
- Detección de abstención en respuestas: las 11 ramas `CopyAbstain` permiten un comportamiento conservador en sistemas donde conviene que el modelo decline responder si no tiene evidencia, útil en asistentes documentales internos.
- Completado de texto en corpus de investigación: el autor publica los parámetros de entrenamiento (1,655 vueltas, shards, FLOPs auditados) y la evaluación congelada, lo que permite reproducir experimentos de scaling a pequeña escala.
- Estudio de arquitecturas eficientes: el `><-former` de anchura variable y el residual mHC son adecuados como punto de partida para investigación académica sobre reducción de parámetros activos sin pérdida proporcional de calidad.
- Prototipado de modelos de contexto largo en castellano: aunque la evaluación es a `max_length=1000`, el diseño `4-stream mHC` y la MoE piramidal son susceptibles de extensión experimental a ventanas mayores por parte de equipos de investigación.

## Benchmarks y rendimiento

Resultados oficiales de `spanislm_bpb_heldout` v1.2, `lm-eval 0.4.13`, FP32, `prefix_token_id=1`:

| Corte | ES | CA | GL | EU | BPB ponderado | vs `alberti-v4` |
|---|---:|---:|---:|---:|---:|---:|
| `ck_010` | 1,0521 | 1,1744 | 1,2280 | 1,3403 | 1,1694 | −12,9 mBPB |
| `ck_025` | 0,9525 | 1,0514 | 1,1083 | 1,2035 | 1,0536 | −5,5 mBPB |
| `ck_050` | 0,9069 | 0,9954 | 1,0528 | 1,1389 | 1,0002 | −1,7 mBPB |
| `ck_075` | 0,8842 | 0,9643 | 1,0227 | 1,1041 | 0,9719 | +0,6 mBPB |
| `ck_100` | 0,8721 | 0,9453 | 1,0041 | 1,0830 | 0,9553 | +1,9 mBPB |

Ablación declarada: el tronco `4-stream mHC + ><-former + Apical MoE` obtiene `−15,6 mBPB` frente a un Transformer MoE+Engram uniforme a 50 PF sin cabezales `O(T^2)`.

Observación del autor: en la primera época sobre datos frescos (`ck_010` a `ck_050`) el modelo supera claramente a `alberti-v4`; en la segunda época repetida sobre las 500.000 filas se produce un cruce a favor de `alberti-v4`, atribuido a sobre-memorización en euskera de las tablas hash ampliadas (393k/98k) y a un menor beneficio de repetir filas con centro `d=384` sin U-Net skips.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: en torno a 3,2 GB solo de pesos (808,17 M × 4 bytes); con overhead de activaciones y cabezales suele necesitar 4-5 GB. No hay datos de cuantización publicados.
- GPU recomendadas: cualquier GPU con ≥8 GB (RTX 3060 Ti, RTX 4070, RTX 4090) puede alojar el modelo en FP32. Para BF16 conviene una RTX 3060 o superior con ≥6 GB.
- Cabe sin problema en GPU de consumo: RTX 4060/4070/4090, Radeon RX 7800 XT, Apple Silicon con ≥16 GB unificada.
- Opciones de despliegue: al no haber versiones GGUF ni cuantizadas publicadas, el camino natural es `transformers` con safetensors; `vLLM` y `TGI` podrían requerir implementación específica de la arquitectura `><-former` y los módulos MoE piramidales, algo no documentado. `llama.cpp`/Ollama no tienen soporte conocido.
- Latencia y throughput: no disponibles; el autor no publica mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| `f1rediablo/minigolfo-alberti-v5-s101` | 808,17 M | 59,50 M | 1000 (evaluación) | Apache 2.0 | Hugging Face, 0 descargas |
| `alberti-v4` (referencia citada por el autor) | No disponible | No disponible | No disponible | No disponible | Citado como línea base en la model card |
| Transformer MoE+Engram uniforme (ablación del autor) | No disponible | No disponible | No disponible | No disponible | Solo ablación interna |

No se dispone de datos públicos de benchmarks estándar (MMLU, HumanEval, GSM8K) para ninguno de estos tres, por lo que la comparación se limita a BPB ponderado en `spanislm_bpb_heldout` y a parámetros. No se han identificado en la información disponible alternativas externas de categoría comparable con licencia abierta y evaluación equivalente en las cuatro lenguas.

## Limitaciones y advertencias

- Marco experimental: el modelo se entrenó bajo una regla interna ("Regla Minigolfo") y una evaluación propietaria (`spanislm_bpb_heldout`), por lo que sus métricas no son directamente comparables con benchmarks estándar de la comunidad.
- Sobre-memorización en segunda época: el propio autor atribuye el cruce desfavorable frente a `alberti-v4` en `ck_075` y `ck_100` a memorización de tablas hash ampliadas en euskera, lo que sugiere riesgo de memorizacián literal en dominios cercanos a los datos de entrenamiento.
- Ventana efectiva corta: la evaluación se hace a `max_length=1000` y no se documenta una ventana nominal mayor; no debe asumirse capacidad de contexto largo en producción.
- Idiomas: la model card no declara cobertura fuera de ES, CA, GL y EU; el comportamiento en inglés u otros idiomas es desconocido.
- Riesgo de alucinación: sin RLHF ni DPO documentados, no hay alineación preferencial; las ramas `CopyAbstain` mitigan parcialmente este riesgo, pero no sustituyen a un filtro downstream.
- Cero tracción pública: 0 descargas, 0 likes y creado/actualizado el mismo día; no hay evidencia de uso en producción ni de validación independiente.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; conviene verificar el cumplimiento si se redistribuye como servicio.
- Implementación: la arquitectura `><-former` + mHC + MoE piramidal con `F.grouped_mm` no es estándar en los servidores de inferencia más extendidos, lo que puede dificultar el despliegue sin portar el modelo a vLLM o llama.cpp.
- Tamaño del repo: 16,2 GB para 808 M parámetros sugiere que el repo incluye múltiples checkpoints u otros artefactos además de los pesos finales; conviene inspeccionar el contenido antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/f1rediablo/minigolfo-alberti-v5-s101
- Paper referenciado (arquitectura `><-former`): arXiv:2606.18246
- Perfil del autor en Hugging Face: https://huggingface.co/f1rediablo
- Repositorio de evaluación citado (`spanislm_bpb_heldout` v1.2): no disponible como enlace
- `lm-eval` 0.4.13 (herramienta de evaluación): https://github.com/EleutherAI/lm-evaluation-harness
