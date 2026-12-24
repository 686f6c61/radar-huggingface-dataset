# ille255/vesuvius-swin3d-ink-9um

## Resumen

`vesuvius-swin3d-ink-9um` es un modelo de visión 3D para detección de tinta en los rollos carbonizados de Herculano, desarrollado por el usuario ille255 en el marco del Vesuvius Challenge / Scroll Prize. Se trata de un checkpoint de pesos PyTorch de una arquitectura híbrida que combina un stem 3D con un Swin Transformer 2D y un decoder U-Net, publicado como reemplazo directo ("drop-in") del backbone `Local3DStem2DUNet` del repositorio `ScrollPrize/villa`. El modelo añade 2,21 millones de parámetros sobre la base (un 6 % más) y trabaja sobre volúmenes de tomografía de 9 µm.

El autor lo presenta explícitamente como un benchmark de ablación y un backbone alternativo, no como un sustituto de `Reader V3` en solitario: `Reader V3` se entrena con 99 segmentos de 8 rollos y un presupuesto de 384 px cinco veces mayor que el del modelo base. Los datos de entrenamiento provienen exclusivamente del corpus oficial `scrollprize/ink_9um` (29 representaciones de 4 rollos: `0139`, `1667`, `0814` y `Paris4`), sin segmentos externos. Todo el entrenamiento se realizó en una única RTX 4060 Ti de 16 GB.

La relevancia actual radica en que el código de la arquitectura está propuesto como PR en `ScrollPrize/villa#3047`, con 432 tests superados, y el autor publica checkpoints verificados bit a bit frente a los de entrenamiento completo, con un conjunto de benchmarks propio (`inkbench`) sobre 8 pruebas y bootstrap pareado de 2.000 remuestreos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida 3D-Swin U-Net (`Swin3DStem2DUNet`, `vesuvius_swin_3d_stem_2d`): stem 3D + Swin Transformer 2D + decoder U-Net |
| Parametros totales | No disponible en cifras absolutas; +2,21 M (+6 %) sobre el backbone `Local3DStem2DUNet` base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; resolución de parche de entrenamiento 128×128 px y 384×384 px (escala progresiva 128→256→384) |
| Tipos de cuantizacion | No disponible (checkpoints FP32 de PyTorch en formato `.pth`) |
| Idiomas soportados | No aplica (modelo de visión, no de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pth`), solo pesos (sin estado de optimizador ni scheduler) |

Checkpoints publicados:

| Fichero | Parche | Datos | Rol |
|---|---:|---|---|
| `checkpoints/arm0_loso_paris4_30k.pth` | 128×128 | 21 reps / 3 rollos (0 `Paris4`) | Línea base LOSO `Arm 0` (ROC-AUC 0,6613) |
| `checkpoints/swin3d_loso_paris4_30k.pth` | 128×128 | 21 reps / 3 rollos (0 `Paris4`) | LOSO estricto `Paris4` (ROC-AUC 0,7025) |
| `checkpoints/swin3d_4scroll_128_35k.pth` | 128×128 | 29 reps / 4 rollos | 4 rollos a 128 px (`inkbench` 15/17 frente a `ink9_s42`) |
| `checkpoints/swin3d_4scroll_384_final.pth` | 384×384 | 29 reps / 4 rollos | Checkpoint principal (`inkbench` 17/17 frente a `ink9_s42`, 14/17 significativos) |

## Arquitectura y entrenamiento

El modelo sustituye el backbone del `Local3DStem2DUNet` por un `Swin3DStem2DUNet` que procesa el volumen de tomografía mediante un stem 3D seguido de un Swin Transformer 2D y un decoder tipo U-Net. El entrenamiento principal usa esquema progresivo de resolución (128 → 256 durante 30k×4 → 384 durante 20k×2), con AdamW y learning rate descendente por coseno hasta 0 (de 5e-5 hasta 0 en la fase de 384 px). En los experimentos LOSO a 128 px se empleó AdamW 1e-3 con un presupuesto de 30k pasos de optimizador (60k×32 en el caso Swin, 30k×64 en el control `Arm 0`).

Los datos son exclusivamente `scrollprize/ink_9um`: 29 representaciones de 4 rollos, con 0 segmentos de `Paris4` en los experimentos LOSO (validación estricta leave-one-scroll-out). El cómputo acumulado de píxeles de entrenamiento es de 36,70 B px para el modelo Swin 128 (47 % de `ink9_s42`), 50,46 B px para Swin 384 (64 %) y 78,64 B px para `ink9_s42`, frente a los 29,49 B px de la etapa de 384 px de `Reader V3` (sobre `Reader v2` 41,94 B px y 30k pasos de 256 px). Se realizó también una ablación de falsos negativos duros (`neg_ft_v1`, no subida como primaria) con 1.481 parches puramente en blanco con ≥8 % de supervisión y 0 % de tinta, sobre-sampled al 25 % del lote. No se reporta uso de RLHF, DPO ni fine-tuning con preferencias.

## Capacidades

- Segmentación y detección de tinta sobre volúmenes de tomografía de rollos carbonizados a 9 µm.
- Trabajo con parches 3D (volumen) y predicción de máscara 2D de tinta en plano de superficie.
- Escala de inferencia adaptable: checkpoints a 128×128 px y a 384×384 px.
- Integración nativa con `inkbench` y con los plugins del repositorio `ScrollPrize/villa` (interfaz de backbone `unet_3d_stem_2d`).
- Sustitución directa del backbone base sin cambios en el pipeline de entrenamiento o inferencia.
- No dispone de generación de texto, tool calling, agentes, capacidades multilingües ni modes de razonamiento adicionales: es un modelo de visión puro.

## Casos de uso

- Detección de tinta en rollos del Vesuvius Challenge: sustituir el backbone `Local3DStem2DUNet` por `Swin3DStem2DUNet` en `ScrollPrize/villa` sin reescribir el pipeline, aprovechando la interfaz de plugin ya definida en el PR #3047.
- Investigación de ablaciones controladas: usar los cuatro checkpoints publicados (control `Arm 0` LOSO, Swin LOSO, Swin 128 4 rollos, Swin 384) para comparar schedules, presupuestos de pasos y efectos de resolución de parche sobre ROC-AUC y F0.5.
- Validación LOSO reutilizable: el par de checkpoints `Arm 0`/`Swin` con 0 segmentos de `Paris4` permite reproducir protocolos leave-one-scroll-out y auditar generalización entre rollos.
- Integración en `inkbench`: los checkpoints están empaquetados para las 8 pruebas del benchmark (`p0841`, `p0009b`, `p0139_native`, `p0139_blank`, `p1447`, `p0343p_ir`, `hp8`, `v2_heldout`) con protocolos explícitos y bootstrap pareado de 2.000 remuestreos.
- Reproducción de entornos modestos: todo el entrenamiento cabe en una RTX 4060 Ti de 16 GB, de forma que grupos sin clúster pueden repetir el 4-scroll 128 px y la fase progresiva a 384 px.
- Ensamblado con `Reader V3`: los resultados de `ens_v3_swin128` y `ens_v3_swin384` muestran mejoras en benchmarks como `p0343p_ir` (`+0,036` significativo) y `hp8` (`+0,006` significativo), por lo que puede usarse como miembro adicional de un ensemble en producción.

## Benchmarks y rendimiento

Los datos proceden del propio autor y de la model card; no se han aportado benchmarks externos independientes.

LOSO estricto sobre `Paris4` (89,13 M píxeles válidos, semilla 42, `eff_bs=64`):

| Modelo / schedule | ROC-AUC | PR-AUC | F0.5@0.5 | BalAcc | ROC-AUC in-domain |
|---|---:|---:|---:|---:|---:|
| `Arm 0` SGD 0,01 (10k pilot) | 0,6378 | 0,4077 | 0,4055 | 0,5795 | 0,8775 |
| `Arm 0` AdamW 1e-3 (10k pilot) | 0,6779 | 0,4762 | 0,4634 | 0,6080 | 0,8760 |
| `Arm 3` Swin3D + AdamW (10k pilot) | 0,7132 | 0,5204 | 0,5094 | 0,6356 | 0,9037 |
| `Arm 0` AdamW 1e-3 (78.125 pasos, ref. overfit) | 0,6339 | 0,4095 | 0,4033 | 0,5759 | 0,8828 |
| `Arm 0` AdamW 1e-3 (30k fair control) | 0,6613 | 0,4553 | 0,4475 | 0,5973 | 0,8937 |
| **`Arm 3` Swin3D + AdamW (30k fair matched)** | **0,7025 (+0,0412)** | **0,5001** | **0,4926** | **0,6250** | **0,8976** |

`inkbench` completo (8 benchmarks, bootstrap pareado de 2.000 bloques):

| Benchmark | Protocolo | `ink9_s42` | `Swin 128` | `Swin 384` | 384 vs `ink9_s42` | `Reader V3` | `ens_v3_swin128` | `ens_v3_swin384` |
|---|---|---:|---:|---:|---|---:|---:|---:|
| `p0841` | `human_sup_compat` | 0,740 | 0,774 | **0,806** | +0,067 sig | 0,868 | 0,854 | 0,855 |
| `p0009b` | `human_union_compat` | 0,805 | 0,867 | **0,899** | +0,094 sig | 0,949 | 0,944 | 0,942 |
| `p0139_native` | `native78_exact` | 0,850 | **0,879** | 0,866 | +0,016 sig | 0,975 | 0,958 | 0,931 |
| `p0139_blank` | `auc78_w047` | 0,767 | 0,816 | **0,832** | +0,065 sig | 0,925 | 0,871 | 0,911 |
| `p0139_blank` | `fa80_exact` (↓) | 0,450 | **0,373** | 0,386 | −0,064 ns | **0,050** | 0,102 | 0,145 |
| `p1447` | `hf_mask` | 0,697 | 0,729 | **0,761** | +0,064 sig | 0,811 | 0,811 | **0,817** |
| `p0343p_ir` | `ir_camera` | 0,623 | 0,693 | **0,697** | +0,074 ns | 0,774 | 0,806 | **0,809** (+0,036 sig) |
| `hp8` | `hp_exact` | 0,044 | **0,090** | 0,074 | +0,030 sig | 0,139 | **0,145** (+0,006 sig) | 0,127 |
| `hp8` | `human_near2mm_exact` | 0,885 | 0,907 | **0,917** | +0,032 sig | 0,893 | 0,916 | **0,922** (+0,029 sig) |
| `v2_heldout` | `map_exact` | 0,371 | 0,294 | **0,419** | +0,048 sig | 0,988 | 0,891 | 0,839 |

Reproducción de controles publicados: 12 de 13 comprobaciones pasaron localmente; la excepción fue `ink9_s42 fa80_nieuwlaar` (0,2690 publicado frente a 0,2305 local).

## Requisitos de hardware

- Entrenamiento completo demostrado en una única RTX 4060 Ti de 16 GB, incluyendo la escala progresiva hasta 384 px.
- Tamaño del repositorio: 0,6 GB, lo que incluye 4 checkpoints `.pth` de pesos solo; la huella por checkpoint es por tanto muy inferior a 600 MB.
- VRAM de inferencia: no disponible de forma explícita; por el tamaño del repo (4 checkpoints en 0,6 GB) y el backbone de poco más de 2,2 M parámetros sobre la base, cabe con holgura en cualquier GPU consumer de 8 GB o menos con parches de 128 px y 384 px.
- GPUs recomendadas: ninguna específica publicada; el autor usó RTX 4060 Ti 16 GB. Cualquier GPU con ≥8 GB debería ser suficiente para inferencia.
- Opciones de despliegue: al ser checkpoints PyTorch puros con plugins de `inkbench`, el despliegue es mediante PyTorch y el repositorio `ScrollPrize/villa`; no se documenta soporte de vLLM, TGI, llama.cpp ni Ollama (no son aplicables a un modelo de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | ROC-AUC LOSO `Paris4` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Arm 0` `vesuvius_unet_3d_stem_2d` | Base `Local3DStem2DUNet` | 128×128 px | 0,6613 (30k fair control) | MIT (usado en el repo) | Dentro de `ScrollPrize/villa` |
| **`Swin3DStem2DUNet` (este modelo)** | Base +2,21 M (+6 %) | 128×128 px y 384×384 px | **0,7025** (+0,0412) | MIT | `ille255/vesuvius-swin3d-ink-9um` |
| `Reader V3` | No disponible | 384 px (etapa sobre Reader v2) | No comparable en LOSO publicado | No disponible | `ScrollPrize/villa` |
| `ink9_s42` (referencia del corpus) | No disponible | 128×128 px | No disponible en LOSO | No disponible | `scrollprize/ink_9um` |

`Reader V3` no es un comparable directo: usa 99 segmentos de 8 rollos y un presupuesto de 384 px cinco veces mayor que el modelo base. En `inkbench` el ensemble con este modelo mejora a `Reader V3` en `p0343p_ir`, `hp8` y `v2_heldout`, aunque queda por detrás en `p0841`, `p0009b`, `p0139_native` y `v2_heldout` en solitario.

## Limitaciones y advertencias

- El propio autor advierte que esta versión es un backbone drop-in y un benchmark de ablación, no una afirmación de superar a `Reader V3` en solitario.
- La convergencia a largo plazo del checkpoint principal (384 px) no está verificada: los valores de `val_loss` en línea son 0,5308 (5k), 0,5218 (10k) y 0,5243 (15k), con una subida en 15k.
- El modelo se entrena exclusivamente con 29 representaciones de 4 rollos del corpus `scrollprize/ink_9um`; puede degradar en rollos o dominios de tomografía no cubiertos (`v2_heldout` mapa exacto 0,419 frente a 0,988 de `Reader V3`).
- En `p0139_blank fa80_exact` (falsos positivos, descentente), el modelo obtiene 0,386 frente a 0,450 de `ink9_s42`, es decir, más falsos positivos; la diferencia no es significativa pero conviene monitorizarla en segmentos en blanco.
- La ablación de falsos negativos duros (`neg_ft_v1`) no se publica como checkpoint primario, por lo que no está disponible para evaluar mejoras en `hp8`.
- Licencia MIT sobre los pesos; el código de la arquitectura depende de la licencia del repositorio `ScrollPrize/villa` (no verificada aquí), lo que hay que revisar antes de uso comercial.
- Es un modelo de visión: no tiene capacidades de texto, tool calling, agentes ni multilingüismo.
- No se han proporcionado evaluaciones independientes fuera del `inkbench` del autor; los benchmarks los reporta el propio autor.
- Reproducción de `ink9_s42 fa80_nieuwlaar` divergió (0,2690 publicado frente a 0,2305 local), lo que introduce ruido en las comparaciones de esa fila.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ille255/vesuvius-swin3d-ink-9um
- Repositorio `ScrollPrize/villa`: https://github.com/ScrollPrize/villa
- PR de arquitectura: https://github.com/ScrollPrize/villa/pull/3047
- Pull request de referencia LOSO: https://github.com/ScrollPrize/villa/pull/1867
- Dataset `scrollprize/ink_9um`: https://huggingface.co/scrollprize/ink_9um
- SHA-256 de los checkpoints: `SHA256SUMS.txt` (dentro del repositorio del modelo)
