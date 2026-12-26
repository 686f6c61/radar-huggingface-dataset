# LeeXiangNO1/atlas-ink-3d

## Resumen

TriGeoInk3D v2 es un conjunto de pesos y modelos de detección de tinta 3D para el Vesuvius Challenge, la competición de lectura de rollos de papiro carbonizados de Herculano mediante tomografía de sincrotrón. Lo publica el usuario LeeXiangNO1 bajo licencia MIT y comprende tanto los modelos de inferencia (red de topología, lectores volumétricos y lectores planos) como volúmenes Zarr OME-NGFF listos para su visualización en VC3D. El lanzamiento incluye además informes de verificación, manifiestos SHA-256 y un registro de auditoría de regiones de entrenamiento.

El paquete se organiza en torno a tres modos de inferencia (`peel`, `dual` y `trigeo`), con una arquitectura de dos etapas: un modelo de topología y valles entre láminas (`atlas_topo_net_v1.safetensors`) y varios lectores de tinta. El lector limpio principal, `atlas_reader_v5_mit_v2.pth`, es un `VolumetricReader + AutoFocus(16)` de 21 capas y 29,02 M de parámetros entrenado desde cero sin pesos con licencia CC-BY-NC. El modelo ha sido renombrado desde `AtlasInk3D` para evitar confusión con los modelos `atlas` / `atlas-mini` de Qual.

Es relevante ahora porque el autor reporta resultados en el benchmark `eval_p0` de 20 recortes reservados que superan a la referencia privada `v2.8` en las métricas de lockbox ciego (`ROC 0.8402` frente a `0.7431`) manteniendo una tasa de falsos positivos nula en la región en blanco `PHerc0800_blank`, todo con pesos 100 % MIT y sin mallas externas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: red de topología 3D (`atlas_topo_net_v1`) + lector volumétrico 21 capas con `AutoFocus(16)` (`atlas_reader_v5_mit_v2.pth`); lectores planos de paridad de máscara de peel en 5 linajes |
| Parámetros totales | 29,02 M en el lector limpio principal; no disponible para el resto de componentes |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada basada en recortes 3D de `256³` voxeles (máximo local `<= 2,50 mm`) |
| Tipos de cuantización | no disponible; pesos en precisión nativa (safetensors / PyTorch `.pth`) |
| Idiomas soportados | no aplica (modelo de visión 3D, no de lenguaje); se evalúa sobre letras griegas en rollos de Herculano |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`atlas_topo_net_v1.safetensors`), PyTorch `.pth` (lectores), OME-NGFF v0.4 Zarr `uint8` (volúmenes 3D) |

## Arquitectura y entrenamiento

El sistema combina una fase de segmentación geométrica y una fase de lectura de tinta. La primera, `atlas_topo_net_v1`, modela la topología de las láminas de papiro y los valles entre ellas, con el objetivo de aislar correctamente las superficies antes de leer la tinta. La segunda emplea `atlas_reader_v5_mit_v2.pth`, un lector volumétrico de 21 capas con `AutoFocus(16)` (29,02 M de parámetros) que consume los recortes 3D y produce mapas de probabilidad de tinta. Adicionalmente se distribuyen cinco lectores planos de paridad de máscara de peel (`m6_raw`, `w2_m4pu_ep02`, `w2_arg_ep02`, `w2_rv3_ep08`, `w2_v4pu_ep04`) que corresponden a otros tantos linajes de entrenamiento.

Según la model card, el entrenamiento cumple restricciones estrictas de procedencia: solo regiones locales `<= 2,50 mm` con recortes `256³`, sin mallas externas, sin usar el tercio superior reservado para entrenamiento GP, sin escaneos secundarios, sin fugas de evaluación y sin checkpoints privados (`sf3`/`v2.8`) ni de terceros con licencia CC-BY-NC. El archivo `training_regions.csv` documenta 605 filas de auditoría de regiones. Se reporta además una verificación de localidad frente a mutaciones del exterior con `max |u8_diff| = 0`. No se especifican en la información disponible el número total de tokens o vóxeles de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de refuerzo o preferencia como RLHF o DPO.

## Capacidades

- Detección de tinta en volúmenes 3D de tomografía de sincrotrón de rollos de papiro carbonizados.
- Segmentación de topología: separación de láminas y localización de valles entre hojas de papiro.
- Lectura de caracteres griegos sobre superficies ya segmentadas (evaluado sobre `PHerc0211` con `ROC 0.9973` y correlación de Pearson `0,9013` frente al oráculo `reader-v4`).
- Tres modos de inferencia: `peel`, `dual` (dos ramas) y `trigeo` (configuración principal, de tres geometrías más Vol3D).
- Inferencia local con ventana máxima de `2,50 mm` (`256³` vóxeles), sin dependencias de mallas externas.
- Exportación de volúmenes de tinta en OME-NGFF v0.4 Zarr `uint8` de `384³` (volúmenes ya incluidos para `PHerc0211` y `PHerc1447 w058`).
- Sin soporte de *tool calling*, agentes, visión 2D genérica, audio ni generación de texto: el modelo es específico de visión 3D científica.

## Casos de uso

- Lectura de rollos del Vesuvius Challenge: aplicar los modos `peel`, `dual` o `trigeo` sobre recortes `256³` de los escaneos de sincrotrón para generar mapas de probabilidad de tinta antes de entrenar o evaluar clasificadores de caracteres.
- Integración en pipelines de VC3D: consumir los Zarr OME-NGFF `uint8` de `384³` exportados por el modelo para visualizar y anotar segmentos de texto griego sin reentrenar lectores propios.
- Reproducción de resultados con pesos abiertos: emplear los lectores MIT y el `configs/trigeo_ink_3d_v2.json` para replicar el benchmark `eval_p0` de 20 recortes reservados y verificar las métricas reportadas contra la referencia privada `v2.8`.
- Investigación sobre segmentación de láminas: usar `atlas_topo_net_v1.safetensors` como modelo independiente para separar hojas de papiro y localizar valles entre ellas en volúmenes de tomografía de cualquier colección.
- Validación de procedencia de datos: utilizar `training_regions.csv` (605 filas), `WEIGHTS_SHA256_MANIFEST.json` y `THIRD_PARTY_NOTICES.md` para auditar que un pipeline de entrenamiento no ha tocado las regiones reservadas del tercio superior ni escaneos secundarios.
- Docencia y formación en visión 3D científica: emplear el repo de 4,4 GB con pesos, configuraciones y volúmenes de ejemplo (`PHerc0211_lower23`, `PHerc1447_lower23`) para enseñar detección de tinta 3D y el formato OME-NGFF sin depender de pesos con licencia CC-BY-NC.
- Desarrollo de lectores de tinta alternativos: partir de los lectores planos de los cinco linajes (`m6_raw`, `w2_m4pu_ep02`, `w2_arg_ep02`, `w2_rv3_ep08`, `w2_v4pu_ep04`) para comparar estrategias de *peel mask parity* bajo licencia MIT.

## Benchmarks y rendimiento

Resultados reportados en el benchmark `eval_p0` sobre 20 recortes reservados (métricas ROC / PR):

| Método | Pesos privados / CC-BY-NC | Legacy 7-Seg (ROC / PR) | Blind Lockbox 12 (ROC / PR) | Exact `d0` (ROC / PR) | `bleed35` ↓ | `PHerc0800_blank` (máx. / >0,35 %) ↓ |
|---|:---:|---:|---:|---:|---:|---:|
| `v2.8` Stock Reference (`verso_flip=True`) | Sí | 0,8753 / 0,8977 | 0,7431 / 0,7280 | 0,7412 / 0,7273 | 0,788 | 0,256 / 0,0000 % |
| `v2.8` Fixed Upper Bound (`S0_NoVersoFlip`) | Sí | 0,8753 / 0,8977 | 0,7855 / 0,7814 | 0,7830 / 0,7800 | 0,788 | 0,256 / 0,0000 % |
| `yupengtang/vesuvius-3d-ink` | No (MIT `argus-v3`) | 0,8531 / 0,8824 | 0,7965 / 0,8004 | 0,7954 / 0,7984 | 0,938 | 0,948 / 12,4685 % |
| `TriGeoInk3D v1` | No (100 % MIT) | 0,8840 / 0,9060 | 0,8049 / 0,7988 | 0,8037 / 0,7987 | 0,769 | 0,259 / 0,0000 % |
| `TriGeoInk3D v2 --mode peel` | No (100 % MIT) | 0,8864 / 0,9087 | 0,8122 / 0,8102 | 0,8113 / 0,8098 | 0,763 | 0,329 / 0,0000 % |
| `TriGeoInk3D v2 --mode dual` | No (100 % MIT) | 0,8833 / 0,9039 | 0,8381 / 0,8354 | 0,8379 / 0,8351 | 0,838 | 0,312 / 0,0000 % |
| `TriGeoInk3D v2 --mode trigeo` (principal) | No (100 % MIT) | 0,8824 / 0,9029 | 0,8402 / 0,8349 | 0,8398 / 0,8349 | 0,837 | 0,321 / 0,0000 % |

Evaluación ciega sobre el rollo no visto `PHerc0211` (letras griegas, cero píxeles de entrenamiento, sin entrada de malla), contra el oráculo `reader-v4` en `20261028201525-crop1711-lines123-v9` (`z=[7744, 8128)`, `valid = 91,3 %`):

| Modelo | ROC | PR | Pearson r | Spearman ρ |
|---|---:|---:|---:|---:|
| `TriGeoInk3D v1` | 0,9965 | 0,9968 | 0,8939 | 0,8544 |
| `TriGeoInk3D v2` | 0,9973 | 0,9973 | 0,9013 | 0,8670 |

No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K u equivalentes) en la información disponible.

## Requisitos de hardware

No disponible en la información proporcionada para la mayoría de apartados. Se detalla lo que sí consta:

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas (A100, H100, RTX 4090, etc.): no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI; el stack declarado es PyTorch (tag `pytorch`), con configuraciones portables en `configs/trigeo_ink_3d_v2.json`.
- Latencia y throughput estimados: no disponible.
- Tamaño del repositorio en Hugging Face: 4,4 GB, por lo que conviene reservar espacio en disco suficiente para los pesos, los dos volúmenes Zarr `384³` y los informes de verificación.

## Comparativa con modelos similares

| Modelo | Licencia | Parámetros | Contexto / entrada | ROC (Lockbox 12) | PR (Lockbox 12) | Disponibilidad |
|---|---|---:|---|---:|---:|---|
| `TriGeoInk3D v2 --mode trigeo` | MIT | 29,02 M (lector principal) | `256³` vóxeles, local `<= 2,50 mm` | 0,8402 | 0,8349 | Público en Hugging Face |
| `TriGeoInk3D v2 --mode peel` | MIT | 29,02 M (lector principal) | `256³` vóxeles, local `<= 2,50 mm` | 0,8122 | 0,8102 | Público en Hugging Face |
| `TriGeoInk3D v1` | MIT | no disponible | `256³` vóxeles | 0,8049 | 0,7988 | Público en Hugging Face (versión anterior) |
| `yupengtang/vesuvius-3d-ink` | MIT (`argus-v3`) | no disponible | no disponible | 0,7965 | 0,8004 | Público (algoritmo exacto reportado) |
| `v2.8` Stock Reference | Privada (`sf3`, `v7`) | no disponible | no disponible | 0,7431 | 0,7280 | No distribuible; pesos privados |
| `v2.8` Fixed Upper Bound | Privada (`sf3`, `v7`) | no disponible | no disponible | 0,7855 | 0,7814 | No distribuible; pesos privados |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; el alcance del entrenamiento se restringe a regiones locales `<= 2,50 mm` de escaneos de sincrotrón de rollos de Herculano, por lo que la generalización fuera de ese dominio (otros materiales, otros escáneres, otras resoluciones) no está verificada.
- Riesgo de alucinación: al tratarse de un modelo de segmentación de tinta sobre superficies de papiro, no se reporta alucinación de texto; no obstante, la lectura final de caracteres requiere un clasificador o un intérprete humano, y las métricas reportadas se calculan contra el oráculo `reader-v4`, no contra transcripción filológica independiente.
- Limitaciones de contexto o idioma: la ventana es espacial (`256³` vóxeles, `<= 2,50 mm` por lado). Solo se evalúa sobre escritura griega en `PHerc0211` y `PHerc1447 w058`; el comportamiento sobre otros alfabetos o idiomas no está documentado.
- Restricciones de licencia: la licencia MIT cubre los pesos, configuraciones y volúmenes Zarr distribuidos; algunos modelos de la propia comparativa (`v2.8`) son privados o CC-BY-NC y no se incluyen. Cualquier usuario debe comprobar en `THIRD_PARTY_NOTICES.md` que su pipeline no arrastra checkpoints CC-BY-NC.
- Caveats de producción: el repositorio lleva solo dos días desde su última actualización y cuenta con 0 descargas y 0 *likes* en el momento de redactar; conviene verificar de forma independiente las métricas publicadas mediante `v2_live_standalone_20crop_report.json`, `pherc0211_blind_showcase_stats.json` y `WEIGHTS_SHA256_MANIFEST.json` antes de usarlo en un flujo crítico.
- El nombre del repositorio en Hugging Face es `LeeXiangNO1/atlas-ink-3d`, mientras que el modelo se denomina oficialmente `TriGeoInk3D v2` y la configuración legada conserva `atlas_ink_3d_v1.json` por compatibilidad; hay que tener presente esa diferencia al referenciar rutas en scripts.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LeeXiangNO1/atlas-ink-3d
- Repositorio de código (MIT independiente): https://github.com/laoniandisko/trigeo-ink-3d
