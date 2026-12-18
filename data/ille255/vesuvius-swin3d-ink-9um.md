# ille255/vesuvius-swin3d-ink-9um

## Resumen

`ille255/vesuvius-swin3d-ink-9um` es un conjunto de pesos (checkpoints de PyTorch, solo pesos, sin estado de optimizador) para un modelo híbrido 3D-Swin U-Net denominado `Swin3DStem2DUNet` (`vesuvius_swin_3d_stem_2d`), orientado a la detección de tinta en volúmenes de papiro del Vesuvius Challenge a resolución de 9 µm. Lo publica el usuario `ille255` bajo licencia MIT y está diseñado como reemplazo directo (*drop-in replacement*) de `Local3DStem2DUNet` (`vesuvius_unet_3d_stem_2d`) dentro del repositorio `ScrollPrize/villa`, con un incremento de apenas +2,21 M de parámetros (aproximadamente un +6 % sobre el backbone base).

El modelo se entrena exclusivamente con el corpus oficial `scrollprize/ink_9um` (29 representaciones repartidas en 4 rollos: `0139`, `1667`, `0814` y `Paris4`), sin segmentos externos, y todo el entrenamiento se realizó en una única GPU RTX 4060 Ti de 16 GB. La relevancia actual radica en que introduce un backbone híbrido Swin 3D + U-Net 2D evaluado con un protocolo de ablación estricto (LOSO sobre `Paris4` y un banco de 8 benchmarks `inkbench` con bootstrap pareado de 2.000 remuestreos), lo que permite medir de forma rigurosa la ganancia frente al backbone U-Net 3D convencional.

El autor enmarca explícitamente la publicación como un backbone de reemplazo directo y un benchmark de ablación, no como una afirmación de superar a `Reader V3` de forma autónoma, ya que `Reader V3` emplea 99 segmentos de 8 rollos y un presupuesto de entrenamiento 5 veces mayor en la etapa de 384 px.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida 3D-Swin + U-Net 2D (`Swin3DStem2DUNet`, identificador `vesuvius_swin_3d_stem_2d`) |
| Parametros totales | +2,21 M sobre el backbone base `Local3DStem2DUNet` (+6 %); total absoluto no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión 3D, no de lenguaje); ventana de entrada por parche: 128×128 y 384×384 px |
| Tipos de cuantizacion | No disponible (checkpoints `.pth` en precisión de entrenamiento, sin versiones cuantizadas publicadas) |
| Idiomas soportados | No aplica (modelo de visión, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pth`, solo pesos; 147,2 MB por checkpoint; repo de 0,5 GB) |

## Arquitectura y entrenamiento

La arquitectura es un híbrido que combina un *stem* Swin Transformer 3D con una U-Net 2D, pensado para procesar volúmenes de tomografía del papiro y predecir la probabilidad de tinta por vóxel/píxel. Se integra como *backbone* en `ScrollPrize/villa` mediante el PR `ScrollPrize/villa#3047` (rama `feat/hybrid-swin-3d2d-ink`, 6 ficheros, con `432 passed, 8 skipped` en `tests/ink_detection`). El entrenamiento se realizó con AdamW (learning rate 1e-3 con decaimiento coseno hasta 0 en los checkpoints de 128 px, y 5e-5 hasta 0 en la etapa de 384 px) sobre el corpus oficial `scrollprize/ink_9um`, con 29 representaciones de 4 rollos y sin datos externos.

Se publican tres checkpoints con esquemas de entrenamiento distintos: uno de 128×128 con validación LOSO estricta sobre `Paris4` (21 representaciones, 3 rollos, 30k iteraciones de optimizador), uno de 128×128 con los 4 rollos completos (35k iteraciones) y un checkpoint primario de 384×384 entrenado de forma progresiva (`128 → 256 (30k×4) → 384 (20k×2)`). Se realizó además una ablación de negativos duros (`neg_ft_v1`, no publicada como primaria) con 1.481 parches puramente en blanco y una prueba de control de orientación (eje Z invertido) para verificar que el modelo no depende de la orientación del volumen.

## Capacidades

- Detección de tinta sobre volúmenes de tomografía de papiro a resolución de 9 µm.
- Segmentación densa por píxel/vóxel con salida de probabilidad (mapa de tinta), evaluable con ROC-AUC, PR-AUC, F0.5 y balanced accuracy.
- Procesamiento de parches 3D con contexto volumétrico (eje Z) mediante el *stem* Swin 3D, lo que permite explotar la continuidad entre capas del rollo.
- Funciona como *backbone* de reemplazo directo en el pipeline `ScrollPrize/villa` sin cambios en la interfaz de `Local3DStem2DUNet`.
- Compatible con plugins de `inkbench` para evaluación reproducible con bootstrap pareado.
- Capacidad de generalización entre rollos evaluada mediante LOSO (dejar un rollo fuera) y control de orientación Z.
- No dispone de capacidades de generación de texto, tool calling, agentes, visión natural ni multilingüismo: es un modelo puramente de visión 3D especializada.

## Casos de uso

- Segmentación de tinta en el Vesuvius Challenge: el modelo se usa dentro de `ScrollPrize/villa` como *backbone* de detección de tinta sobre volúmenes de tomografía a 9 µm, sustituyendo a `Local3DStem2DUNet` sin modificar el resto del pipeline, gracias a su interfaz compatible.
- Investigación en lectura de papiros carbonizados: permite obtener mapas de probabilidad de tinta en rollos no vistos (`Paris4`, `PHerc0841`, `PHerc1447`) para alimentar etapas posteriores de reconstrucción de superficie y lectura.
- Evaluación comparativa de arquitecturas: el checkpoint de 384 px sirve como referencia reproducible en `inkbench` (17/17 frente a `ink9_s42` y 14/17 significativos), útil para comparar futuros backbones bajo el mismo protocolo.
- Ablación de esquemas de entrenamiento: los tres checkpoints publicados (LOSO, 4 rollos a 128 px y progresivo a 384 px) permiten estudiar el efecto de la resolución, el número de rollos y el presupuesto de iteraciones sobre la generalización.
- Detección en dominios de imagen distintos (IR, máscaras humanas): el modelo se ha evaluado en benchmarks como `p0343p_ir` (cámara infrarroja) y `hp8 human_near2mm_exact`, donde alcanza 0,697 y 0,917 de ROC-AUC respectivamente, lo que lo hace útil en pipelines con modalidades heterogéneas.
- Control de calidad de etiquetado humano: al compararse contra máscaras humanas (`human_sup_compat`, `human_union_compat`), puede emplearse para priorizar regiones donde el etiquetado humano y la predicción discrepan.
- Ensamblado con otros modelos: los resultados publicados muestran que el ensemble `ens_v3_swin384` mejora a `Reader V3` en algunos benchmarks (`p1447` 0,811→0,817; `p0343p_ir` 0,774→0,809), por lo que puede integrarse como miembro de un ensemble en producción de lectura.

## Benchmarks y rendimiento

Resultados de la validación LOSO estricta sobre `Paris4` (89,13 M píxeles válidos, `seed=42`, `eff_bs=64`):

| Modelo / esquema | `Paris4` ROC-AUC | PR-AUC | F0.5@0.5 | BalAcc | In-Domain ROC-AUC |
|---|---:|---:|---:|---:|---:|
| `Arm 0` SGD 0.01 (10k piloto) | 0,6378 | 0,4077 | 0,4055 | 0,5795 | 0,8775 |
| `Arm 0` AdamW 1e-3 (10k piloto) | 0,6779 | 0,4762 | 0,4634 | 0,6080 | 0,8760 |
| `Arm 3` Swin3D + AdamW (10k piloto) | 0,7132 | 0,5204 | 0,5094 | 0,6356 | 0,9037 |
| `Arm 0` AdamW 1e-3 (30k control) | 0,6613 | 0,4553 | 0,4475 | 0,5973 | 0,8937 |
| **`Arm 3` Swin3D + AdamW (30k)** | **0,7025 (+0,0412)** | **0,5001** | **0,4926** | **0,6250** | **0,8976** |

Resultados en el banco `inkbench` (8 benchmarks, bootstrap pareado de 2.000 remuestreos):

| Benchmark | Protocolo | `ink9_s42` | `Swin 128` | `Swin 384` | `384 vs ink9_s42` | `Reader V3` | `ens_v3_swin128` | `ens_v3_swin384` |
|---|---|---:|---:|---:|---|---:|---:|---:|
| `p0841` | `human_sup_compat` | 0,740 | 0,774 | **0,806** | +0,067 sig | 0,868 | 0,854 | 0,855 |
| `p0009b` | `human_union_compat` | 0,805 | 0,867 | **0,899** | +0,094 sig | 0,949 | 0,944 | 0,942 |
| `p0139_native` | `native78_exact` | 0,850 | **0,879** | 0,866 | +0,016 sig | 0,975 | 0,958 | 0,931 |
| `p0139_blank` | `auc78_w047` | 0,767 | 0,816 | **0,832** | +0,065 sig | 0,925 | 0,871 | 0,911 |
| `p0139_blank` | `fa80_exact` (↓) | 0,450 | **0,373** | 0,386 | -0,064 (ns) | **0,050** | 0,102 | 0,145 |
| `p1447` | `hf_mask` | 0,697 | 0,729 | **0,761** | +0,064 sig | 0,811 | 0,811 | **0,817** |
| `p0343p_ir` | `ir_camera` | 0,623 | 0,693 | **0,697** | +0,074 (ns) | 0,774 | 0,806 | **0,809** |
| `hp8` | `hp_exact` | 0,044 | **0,090** | 0,074 | +0,030 sig | 0,139 | **0,145** | 0,127 |
| `hp8` | `human_near2mm_exact` | 0,885 | 0,907 | **0,917** | +0,032 sig | 0,893 | 0,916 | **0,922** |
| `v2_heldout` | `map_exact` | 0,371 | 0,294 | **0,419** | +0,048 sig | 0,988 | 0,891 | 0,839 |

Píxeles acumulados vistos durante el entrenamiento: `ink9_s42` 78,64 B px; `Swin 128` 36,70 B px (47 %); `Swin 384` 50,46 B px (64 %); `Reader V3` 29,49 B px solo en la etapa de 384 px, además de `Reader v2` 41,94 B px y 30k pasos a 256 px. Se verificaron 12 de 13 comprobaciones de reproducción publicadas localmente; la única discrepancia fue `ink9_s42 fa80_nieuwlaar` (0,2690 publicado frente a 0,2305 local).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento completo se realizó en una única RTX 4060 Ti de 16 GB, por lo que la inferencia en parches de 128×128 y 384×384 cabe holgadamente en 16 GB.
- GPU recomendadas: RTX 4060 Ti 16 GB (validada para entrenamiento), RTX 4090, A100, H100 para entrenamiento o inferencia a mayor escala.
- Cabe en GPU de consumo: sí, en RTX 4060 Ti 16 GB y superiores; los checkpoints pesan 147,2 MB cada uno.
- Opciones de despliegue: PyTorch nativo e integración en `ScrollPrize/villa`; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión 3D).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución / contexto | Rendimiento (`p0841` / `p1447`) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Swin3DStem2DUNet` (este) | +2,21 M sobre base | 128×128 y 384×384 | 0,806 / 0,761 | MIT | Hugging Face (`ille255/vesuvius-swin3d-ink-9um`) |
| `Local3DStem2DUNet` (`Arm 0`, base) | base (sin +6 %) | 128×128 | 0,6613 (LOSO `Paris4`) / no disponible | MIT (en `ScrollPrize/villa`) | Repositorio `ScrollPrize/villa` |
| `ink9_s42` | no disponible | 128×128 | 0,740 / 0,697 | no disponible | Referencia de `inkbench` |
| `Reader V3` | no disponible | 384×384 (con etapas previas) | 0,868 / 0,811 | no disponible | Referencia de `inkbench` |

## Limitaciones y advertencias

- El autor indica explícitamente que esta publicación no pretende superar a `Reader V3` de forma autónoma; `Reader V3` usa 99 segmentos de 8 rollos y 5 veces más presupuesto en la etapa de 384 px.
- El checkpoint primario de 384 px muestra una convergencia a largo plazo no verificada: la `val_loss` en línea fue 0,5308 a 5k, 0,5218 a 10k y 0,5243 a 15k, sin confirmación más allá de ese horizonte.
- La ablación de negativos duros (`neg_ft_v1`) mejoró `p0841 human_union` (0,783→0,792) pero dejó `fa80_exact` plano (0,386→0,389) y empeoró `v2_heldout map_exact` (0,419→0,379).
- Sensibilidad a la orientación: con el eje Z invertido, `swin3d_384_final` cae de 0,697 a 0,455 en `p0343p_ir`, lo que indica dependencia de la orientación del volumen.
- Entrenado solo con 4 rollos y 29 representaciones del corpus oficial; la generalización a rollos fuera de esa distribución está limitada (LOSO `Paris4` ROC-AUC 0,7025).
- Los checkpoints son solo pesos (sin estado de optimizador ni scheduler), por lo que no permiten reanudar el entrenamiento tal cual.
- Riesgo de falsos positivos en zonas en blanco: `fa80_exact` en `p0139_blank` es 0,386 (frente a 0,050 de `Reader V3`), y en `hp8 hp_exact` solo alcanza 0,074.
- Licencia MIT: permite uso comercial, pero el modelo es de visión 3D especializada y no debe interpretarse como un modelo de propósito general.

## Enlaces

- Hugging Face: https://huggingface.co/ille255/vesuvius-swin3d-ink-9um
- Repositorio `ScrollPrize/villa`: https://github.com/ScrollPrize/villa
- Pull request de arquitectura: https://github.com/ScrollPrize/villa/pull/3047
- Corpus de entrenamiento: https://huggingface.co/scrollprize/ink_9um
- Referencia de issue relacionada: https://github.com/ScrollPrize/villa/issues/1867
- Fichero de digests: `SHA256SUMS.txt` en el repositorio del modelo
