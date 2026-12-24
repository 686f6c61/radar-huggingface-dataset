# johndpope/platos-ears-qwen4

## Resumen

`johndpope/platos-ears-qwen4` es un puerto independiente del sistema Plato's Ears, un adaptador cross-modal de audio que inyecta representaciones musicales en las capas iniciales de un transformer de texto congelado sin actualizar ningun parametro del receptor. El autor, `johndpope`, parte del trabajo original `m-e-acc/platos-ears` (entrenado sobre `GLM-5.3-Flash` con dimension 4096) y lo traslada a un receptor `Qwen4-35B-A3B-NVFP4` de dimension 2048 y 40 capas, usando Procrustes ortogonal en `L04/L08/L12` y una atencion cruzada Dual-Stream Cochlea-v3.

El repositorio no distribuye un modelo generativo completo, sino los pesos del puente (`bridge_qwen4_35b_l00_world_ear.pt`, 218 MB), sondas auxiliares, un arnes en C++ sobre `qwengine` que empalma las embeddings de audio en los 4 streams residuales, scripts de entrenamiento y evaluacion, y trazas JSON de benchmarks. El resultado declarado es un `UnitNormPolyphonicEar` de 2048 dimensiones que alcanza un 97,06 % (198/204) en un gauntlet de teoria musical frente al 100 % del profesor `GLM-5.3`, y un 73,53 % (150/204) en inferencia viva end-to-end con el `arm0` base.

Es relevante porque demuestra un flujo de adaptacion cross-modal "zero-backprop": se entrena un puente ex-vivo sin tocar el receptor congelado, manteniendo paridad de texto bit-exacta cuando el empalme esta desactivado. Todo el material esta publicado bajo Apache 2.0, aunque el ecosistema de ejecucion (`qwengine`, `Qwen4-35B-A3B-NVFP4`) no es de acceso publico estandar, lo que limita la reproducibilidad fuera del entorno del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Puente cross-modal (UnitNormPolyphonicEar) sobre receptor transformer Qwen4-35B-A3B con 4-stream manifold-constrained hyper-connections y Layer-1 PLE n-gram hashing |
| Parametros totales | No disponible (el receptor Qwen4-35B-A3B se cita como 35B totales; el puente pesa 218 MB) |
| Parametros activos | No disponible (el sufijo A3B sugiere ~3B activos, no confirmado en la model card) |
| Longitud de contexto | No disponible (presupuestos de think de 512 tokens y answer de 192 tokens usados en evaluacion) |
| Tipos de cuantizacion | NVFP4 (formato del receptor); pesos del puente en PyTorch `.pt` sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (el receptor referenciado esta en NVFP4, no incluido en el repo) |

## Arquitectura y entrenamiento

El sistema es un adaptador de percepcion musical acoplado a un transformer congelado. El puente `UnitNormPolyphonicEar` de 2048 dimensiones se ajusta mediante Procrustes ortogonal contra el espacio de embeddings del receptor en las capas `L04`, `L08` y `L12` (coseno de anclaje `anc_cos=0.8091` en `L04`), y emplea una atencion cruzada "Dual-Stream Cochlea-v3" para mapear representaciones de audio hacia el espacio de tokens. El arnes C++ `qwengine_ear.cpp` empalma las embeddings de audio de `L00` en los cuatro streams residuales (`ws.X`) del receptor, con una opcion de anulacion host-staged de las PLE de Layer-1 (`zero_ple`) y forzado de presupuesto nativo en la KV-cache mediante etiquetas think. La variante `qwengine_loop_ear.cpp` implementa un esquema "Looped-Qwen4 v2.2" que itera sobre las capas `L12..L27` con estado KV/GDN por pasada y kernels CUDA en FP32 (`FourStreamWorkspaceEntry` y `GroupedCrossPassMixer`).

El entrenamiento es completamente ex-vivo: no se actualiza ningun parametro del receptor. El conjunto de datos se construye con un script que genera 2.600 anclas SVD sin fuga (zero-leakage), 1.108 clips de entrenamiento (3.160 ventanas) y 204 clips de test retenidos para el `music_theory_gauntlet`. El ajuste Procrustes y el entrenamiento del `UnitNormPolyphonicEar` contra `embed_tokens.weight` congelado se realizan en 6.000 pasos, con un tiempo reportado de 238,9 s en una RTX 5090. El exportador del donante (`scripts/export_donor.py`) fusiona 240 pares LoRA en `Qwen/Qwen2.5-Omni-7B` y trunca a `L00..L12` con una diferencia maxima absoluta de `0.00e+00`. No se documenta uso de RLHF, DPO ni datos de texto adicionales.

## Capacidades

- Representacion cross-modal de audio musical en el espacio de embeddings de un transformer de texto, sin reentrenar el receptor.
- Clasificacion y recuperacion musical en 204 tareas del `music_theory_gauntlet` (chord mode, dynamic arc, melodic contour, musical tempo, section shift, honesty).
- Empalme de embeddings de audio en los 4 streams residuales del receptor (`L00` splice).
- Control de presupuesto de razonamiento mediante forzado nativo de la KV-cache con etiquetas think (think_budget=512, answer_budget=192).
- Iteracion por pasadas `T=1/2/3` sobre las capas `L12..L27` con estado KV/GDN persistente entre pasadas (variante Looped-Qwen4 v2.2).
- Ablaciones controladas (`zero_ple`, ajuste de alpha y modo think) y verificacion de paridad de texto bit-exacta cuando el empalme esta desactivado.
- Sondas auxiliares de clasificacion y regresion lineal entrenadas junto al puente `L00` (`qwen4_35b_ear_aux_v2.pt`, 639 KB).

## Casos de uso

- Analisis armonico automatico de pistas: el puente clasifica el modo de acorde y la progresion sobre los embeddings del receptor; en el gauntlet alcanza 88,33 % (53/60) en `mt_chord_mode` frente al 43,33 % del `arm0` en vivo, por lo que serviria como capa perceptual previa a un generador de simbolos musicales.
- Deteccion de cambios de seccion y estructura formal: el puente obtiene 100 % (24/24) en `mt_section_shift` en L00 y 100 % en el resto de tareas del gauntlet, util para indexar o segmentar pistas largas.
- Estimacion de tempo y seguimiento ritmico: `mt_musical_tempo` alcanza 100 % (32/32) tanto en L00 como en inferencia viva `arm0`, adecuado para sincronizacion de librerias musicales en pipelines de produccion.
- Recuperacion de canciones basada en similitud cross-modal: los controles `song-harness` obtienen margen de `+0.10178` frente a la clave incorrecta (5/5), lo que permite ordenar candidatos por cercania semantica en un buscador musical.
- Investigacion sobre adaptacion de modalidades sin backprop: el repositorio incluye todos los scripts (`train_qwen4_ear.py`, `eval_qwen4_live.py`, `ablate_qwen4_live.py`) para replicar experimentos de puentes Procrustes sobre receptores congelados y comparar contra el profesor `GLM-5.3`.
- Control de razonamiento acotado en produccion: el forzado de presupuesto nativo en la KV-cache permite fijar ventanas de 512 tokens de think y 192 de answer, limitando coste y latencia de las respuestas del receptor en tareas musicales.
- Aumento de receptores especializados para tareas de audio en agentes: al no actualizar el receptor, la capa de percepcion se puede intercambiar o ablarar sin riesgo de degradar el comportamiento textual original (paridad bit-exacta verificada en 3/3 prompts).

## Benchmarks y rendimiento

Los datos provienen del gauntlet de 204 clips retenidos y 5 controles A/B `song-harness`, tal como los publica la model card.

Comparativa L00 (pre-transformer) frente al profesor `GLM-5.3` de 4096 dimensiones:

| Sistema | `mt_chord_mode` (60) | `mt_dynamic_arc` (32) | `mt_melodic_contour` (32) | `mt_musical_tempo` (32) | `mt_section_shift` (24) | `honesty` (24) | Overall (204) | `song-harness` |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `GLM-5.3` 4096-d L00 teacher | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % (204/204) | 5/5 (+0,01899) |
| `Qwen4` 2048-d L00 bridge | 88,33 % | 100,0 % | 96,88 % | 100,0 % | 100,0 % | 100,0 % | 97,06 % (198/204) | 5/5 (+0,10178) |

Inferencia viva con `Qwen4-35B-A3B-NVFP4` via `qwengine_ear` en RTX 5090 (`QWENGINE_PLE_VRAM=0`):

| Arm | Unit-Renorm | `zero_ple` | Alpha | Think | Chord (60) | Arc (32) | Contour (32) | Tempo (32) | Shift (24) | Honesty (24) | Overall (204) | Live A/B (5) |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `arm0` (baseline) | No | Off | 1,0 | Off | 43,33 % | 84,38 % | 87,50 % | 100,0 % | 54,17 % | 100,0 % | 73,53 % (150) | 3/5 |

Otras cifras reportadas en las trazas JSON: `93,63 %` para `unit_a20` con budget forcing y `0/216` respuestas sin cerrar; en `Looped-Qwen4 v2.2` se observa `T=1` con 93,63 %, `T=2` con 95,10 % y `T=3` con 93,63 %. La paridad de texto bit-exacta (`splices=[]`, `zero_ple=True` frente a `zero_ple=False`) paso 3/3 prompts con `gen_ids` identicos (`17*23 -> "391"`).

## Requisitos de hardware

- VRAM para el puente: 218 MB en FP32/BF16 para `bridge_qwen4_35b_l00_world_ear.pt`, mas 639 KB para las sondas auxiliares.
- Receptor `Qwen4-35B-A3B-NVFP4`: el autor usa una RTX 5090 como plataforma de entrenamiento (238,9 s para 6.000 pasos) e inferencia en vivo. No se publica el consumo exacto de VRAM del receptor en NVFP4.
- Reduccion de VRAM: la opcion `QWENGINE_PLE_VRAM=0` descarga las PLE de Layer-1 a memoria host, reduciendo la huella del dispositivo.
- Cabe en GPU consumer: si, condicionado a disponer de un receptor cuantizado en NVFP4 y una GPU con soporte NVFP4 (Blackwell); no se documenta ejecucion en GPUs consumer anteriores ni en A100/H100.
- Despliegue: arnes propio en C++ sobre `qwengine` (`qwengine_ear.cpp`, `qwengine_loop_ear.cpp` con kernels CUDA en `qwengine_loop_kernels.{h,cu}`). No se referencia soporte nativo para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el unico dato de tiempo es el entrenamiento (238,9 s en RTX 5090).
- Ruta de compilacion: los scripts incluyen rutas por defecto del entorno local del autor (`/run/media/johndpope/1TB/platos-ears/...` y `/home/johndpope/models/local-writer-qwen4-nvfp4`); es necesario ajustarlas a la maquina destino.

## Comparativa con modelos similares

No se han publicado alternativas directamente comparables en la informacion disponible; el unico sistema de referencia es el trabajo original `m-e-acc/platos-ears` del que deriva este puerto.

| Modelo | Parametros | Contexto | Rendimiento en gauntlet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `johndpope/platos-ears-qwen4` | Puente de 218 MB sobre receptor Qwen4-35B-A3B | No disponible | 97,06 % L00; 73,53 % en vivo `arm0` | Apache 2.0 | Hugging Face (pesos del puente y scripts); receptor no incluido |
| `m-e-acc/platos-ears` (original) | No disponible (sobre `GLM-5.3-Flash`, dim 4096) | No disponible | 100,0 % en L00 segun la model card del puerto | No disponible | Hugging Face |

## Limitaciones y advertencias

- El repositorio no contiene un modelo generativo autonomo: los pesos son del puente cross-modal y requieren un receptor `Qwen4-35B-A3B-NVFP4` y el motor `qwengine` no distribuidos aqui; sin ellos el material es inutilizable en produccion.
- La inferencia viva cae del 97,06 % (L00 bridge) al 73,53 % (`arm0`), lo que indica perdidas sustanciales al acoplar el puente al receptor y recomienda validar cualquier uso real mas alla de la evaluacion en seco.
- La evaluacion se limita a un gauntlet de teoria musical de 204 clips y a 5 controles A/B; no hay cobertura de otros dominios de audio (voz, audio ambiental, musica no occidental).
- Idioma y capacidades de texto del receptor no estan documentados en el repositorio; no asumir comportamiento multilingue ni de codigo.
- Riesgo de alucinacion no cuantificado; la metrica `honesty` (24 clips) es solo una sonda del gauntlet, no una garantia general.
- Las etiquetas think se usan para forzar presupuesto en la KV-cache; cualquier integracion debe respetar los presupuestos y extraer la respuesta posterior al cierre.
- La licencia Apache 2.0 cubre los archivos del repositorio, pero el uso del receptor Qwen4 y del motor `qwengine` queda sujeto a sus propias condiciones, no especificadas.
- Advertencia del autor: el puerto es independiente y todos los scripts contienen rutas de disco del entorno local; reproducir requerira reorganizar el arbol de ficheros.
- Los kernels CUDA (`FourStreamWorkspaceEntry`, `GroupedCrossPassMixer`) y el estado KV/GDN por pasada introducen dependencia de arquitectura y de precision FP32; sin datos de latencia ni de consumo no es posible estimar throughput en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/johndpope/platos-ears-qwen4
- Write-up interactivo: https://scrya.com/platos_ears_qwen4
- Trabajo upstream (Plato's Ears): https://huggingface.co/m-e-acc/platos-ears
- Referencia de paper: arxiv:2405.07987
- Receptor donante utilizado en el exportador: https://huggingface.co/Qwen/Qwen2.5-Omni-7B
