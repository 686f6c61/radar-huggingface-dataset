# addyo07/disfluency-cleanup-en

## Resumen

`addyo07/disfluency-cleanup-en` es un modelo encoder de clasificación de tokens en inglés, afinado a partir de `microsoft/deberta-v3-large` (435 M de parámetros, encoder bidireccional), cuya tarea es limpiar disfluencias en frases de dictado ya finalizadas (con puntuación final cerrada). Detecta y marca como `DELETE` palabras y signos ambiguos que normalmente quedan tras una primera pasada de normalización inversa de texto (ITN): muletillas conversacionales como «like», «you know», «I mean», «basically» o «so» cuando no son semánticas, autocorrecciones habladas («at 3, 4 PM» → «at 4 PM»), falsos arranques («I was going to, can you check...») y repeticiones de varias palabras.

Su rasgo técnico diferencial es que no reescribe texto: la cabeza es un CRF lineal (Viterbi) sobre pooling de palabras, y una capa determinista posterior recorta únicamente los tramos de caracteres marcados como `DELETE` en la cadena original. Así se evita la alucinación en un paso de post-procesado donde cualquier reescritura es inaceptable. Distribuye variantes ONNX en FP32 (1,66 GB) e INT8 con SmoothQuant α=0,75 (612 MB, `MatMul` + `Gather` QInt8 por canal), pensadas para inferencia en CPU sin PyTorch ni Transformers.

El modelo es relevante ahora como pieza de infraestructura para pipelines de dictado en escritorio y servidor, pero el propio autor lo publica en estado `HOLD FOR TARGETED FIXES`: no está aprobado para producción por consumo de memoria (RSS de 1,67 GB frente a un SLA de 600 MB), paridad de la versión INT8 en el conjunto `holdout_v2` (98,47 % frente a 99,5 %) y una borración errónea de un flag de CLI (`--release`) solo presente en el conjunto ciego de QA. La licencia es Apache-2.0 y el repositorio, de 4,7 GB, incluye pesos, tokenizador, scripts y el informe de QA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer bidireccional (DeBERTa-v3-large) + cabeza de pooling medio de palabras (`bmm`) + Linear FP32 + CRF de cadena lineal (Viterbi) |
| Parametros totales | 435 M (modelo base `microsoft/deberta-v3-large`); no se indica el total de la cabeza CRF |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible (los datos de entrenamiento usan `max_len = 192` tokens) |
| Tipos de cuantizacion | ONNX FP32 y ONNX INT8 con SmoothQuant α=0,75 (`MatMul` + `Gather`, QInt8 por canal); un segundo modelo opcional (`answerdotai/ModernBERT-large`) exportado como `QUInt8` dinámico INT8 de 526 MB |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`debv3_l_int8.onnx`, `debv3_l_fp32.onnx`, `modbert_l_int8.onnx`), PyTorch state dict (`r4_debv3_l_best_f1_state.pt`), parámetros CRF en JSON y `.npy`, tokenizador standalone (`tokenizer.json`) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/deberta-v3-large` y añade una cabeza específica de tarea: pooling medio de palabras mediante `bmm`, una capa Linear en FP32 y un CRF de cadena lineal denominado `word_pool_crf`. La tokenización usa el modo `punct`, que separa la puntuación inicial y final (`,.;:!?`) en tokens propios y conserva intactas formas como `don't`, `$49`, `3:00`, `retry_count`, `src/auth.py` o `1,000`. La decodificación se hace con Viterbi en una cadena de dos estados por token (`KEEP` / `DELETE`), usando `start_trans`, `end_trans` y `trans_matrix[src][dst]` exportados aparte; después, una capa determinista de recorte elimina exactamente los tramos de caracteres marcados sobre la cadena original. No se menciona RLHF ni DPO: es un ajuste supervisado de clasificación de secuencias.

El entrenamiento se realizó con afinado completo en FP32, `lr = 1,5e-5`, `batch_size = 8`, `max_len = 192`, sobre el conjunto `addyo07/dictation-disfluency-english` (`rung4_desktop_v1.jsonl`, 14.252 filas, reparto 50/50 entre ejemplos limpios y con disfluencias); el autor advierte de que el conjunto incluye filas públicas `cc-by-sa-*`. El mejor checkpoint es la época 3 (`r4_debv3_l_crf_punct/best_f1_state.pt`). Existe opcionalmente un segundo encoder (`ensemble_modbert_l/`, basado en `answerdotai/ModernBERT-large`, FP32, época 5, exportado como `QUInt8` dinámico de 526 MB) para intersección exacta de tramos entre dos modelos con umbral `t=0.9995`.

## Capacidades

- Detección de disfluencias a nivel de palabra y puntuación mediante etiquetado `KEEP` / `DELETE` y decodificación Viterbi CRF.
- Eliminación de muletillas conversacionales ambiguas en inglés (`like`, `you know`, `I mean`, `basically`, `well`, `so`, `actually`) cuando no aportan significado.
- Resolución de autocorrecciones habladas y falsos arranques (`at 3, 4 PM` → `at 4 PM`, `Monday, wait no, Tuesday` → `Tuesday`).
- Eliminación de repeticiones de varias palabras; la repetición exacta adyacente de una sola palabra y las interjecciones `um`/`uh`/`ah`/`er`/`hmm` corresponden a la capa Tier-1 previa, no a este modelo.
- Restricción estricta de no reescritura: el modelo nunca genera texto nuevo; solo propone recortes sobre la cadena original.
- Modo de guarda de dígitos configurable (`allow_digit_drop=False`) para evitar eliminar números en reparaciones válidas.
- Inferencia en CPU sin dependencias de PyTorch/Transformers: grafo ONNX + `tokenizers` + Viterbi en Rust (~50 líneas según el contrato de integración del README).
- Capacidad de gating por intersección de dos modelos (DeBERTa-v3-large y ModernBERT-large) para reducir falsos positivos (over-deletion baja al 0,00 % en `desktop_gold_v1`).
- No soporta tool calling, ni comportamiento de agente, ni visión, ni audio: es un marcador de tokens de un único paso.

## Casos de uso

- Limpieza post-ITN en dictado de escritorio: el modelo se aplica a frases ya finalizadas para retirar muletillas y falsos arranques conservando la cadena de caracteres original; en `desktop_gold_v1` consigue 92,08 % de coincidencia exacta (EM) y 0,00 % de over-deletion, con latencia p95 de 25,1 ms en CPU con la variante INT8.
- Integración en un cliente de dictado nativo en Rust mediante `ort` + `tokenizers`: el contrato documentado exige pre-tokenizar con modo `punct`, construir `input_ids`/`attention_mask`/`word_ids`, ejecutar el grafo ONNX y decodificar Viterbi con los parámetros CRF del repositorio.
- Transcripción de notas clínicas o de reuniones en inglés: al evitar cualquier reescritura generativa, el texto clínico no puede sufrir alteraciones semánticas no verificables; las reparaciones numéricas como «3, 4 PM» pueden aceptarse con `allow_digit_drop=True` (85,00 % EM en modo estricto).
- Post-procesado de ASR en servidores sin GPU: la variante INT8 ocupa 612 MB en disco y se ejecutó en un Ryzen 9 7950X con `CPUExecutionProvider`, lote 1, 4 hilos y 25,1 ms p95; encaja en despliegues con restricciones de accelerator.
- Cumplimiento de transcripciones literales con trazabilidad: como el recorte es determinista sobre la cadena original, se puede auditar exactamente qué caracteres se eliminaron, algo útil en registros legales o de ingeniería destinados a revisión humana.
- Purga de ruido en corpus de entrenamiento de texto coloquial: aplicar el modelo en lote para eliminar muletillas y repeticiones de transcripciones en inglés antes de alimentar modelos de destino o bases de datos de búsqueda.
- Gating de bajo riesgo mediante el ensamblado DeBERTa ∩ ModernBERT: cuando se prioriza cero eliminaciones erróneas (0,00 % de over-deletion en `desktop_gold_v1`, 0,00 % de corrupción en `holdout_v2` normalizado), el ensamblado reduce el EM a 85,21 % a cambio de eliminar por completo los falsos recortes.

## Benchmarks y rendimiento

Datos de QA independiente reproducidos con ONNX Runtime puro (sin PyTorch/Transformers), en un AMD Ryzen 9 7950X, `CPUExecutionProvider`, lote 1, 4 hilos. `EM` = coincidencia exacta, `DE` = EM en casos con disfluencia, `F1` de la etiqueta DELETE, `OD` = over-deletion, `Cor` = corrupción:

| Variante | Tamano | `desktop_gold_v1` (n=480) EM / DE / F1 / OD / Cor | `holdout_v2` RAW (n=196) EM / DE / F1 / OD / Cor | `holdout_v2` LC-norm EM / DE / F1 / OD / Cor | Paridad Val / H2 | CPU p95 (4t) | ΔRSS (<= 600 MB) |
|---|---:|---|---|---|---|---:|---:|---:|
| PyTorch / `onnx/debv3_l_fp32.onnx` | 1,66 GB | 92,08 % / 84,17 % / 0,878 / 0,00 % / 0,92 % | 73,47 % / 53,77 % / 0,662 / 3,33 % / 17,9 % | 83,67 % / 72,64 % / 0,835 / 3,33 % / 9,06 % | 100 % / 100 % | 48,4 ms | 2.611 MB (FALLA) |
| `onnx/debv3_l_int8.onnx` (SQ α=0,75) | 612 MB | 91,88 % / 83,75 % / 0,873 / 0,00 % / 0,93 % | 73,98 % / 53,77 % / 0,662 / 2,22 % / 17,4 % | 84,18 % / 72,64 % / 0,835 / 2,22 % / 8,37 % | 99,79 % / 98,47 % | 25,1 ms | 1.669 MB (FALLA) |
| Ensamblado DeB ∩ ModB (t=0,9995, PT) | — | 85,21 % / 70,42 % / 0,809 / 0,00 % / 0,00 % | — / 25,47 % / — / 0,00 % / 13,2 % | 61,73 % / 29,25 % / 0,520 / 0,00 % / 3,23 % | — | 54,6 ms | 1.858 MB (FALLA) |

Resultados adicionales publicados por el autor:

| Prueba | Resultado |
|---|---|
| Guarda de dígitos estricta (`allow_digit_drop=False`, FP32) en `desktop_gold_v1` | 85,00 % EM / 70,00 % DE / F1 0,784 / 0,00 % OD / 1,06 % Cor; 34 aperturas por `dropped_digit` en reparaciones numéricas válidas |
| Suite ciega de 40 frases con `debv3_l_int8.onnx` (DISFLUENCY, 20 casos) | 18/20 (90,0 %) EM, 0 corrupciones |
| Suite ciega de 40 frases con `debv3_l_int8.onnx` (CLEAN, 20 casos) | 19/20 intactas (5,0 % OD; eliminó `--release` en `pass --release --locked`) |
| Criterios de salida no cumplidos | RSS 1,67 GB frente a SLA de 600 MB; paridad INT8 en `holdout_v2` 98,47 % frente a 99,5 %; una eliminación no vista de flag de CLI; hueco en la guarda de dígitos |

No hay datos de MMLU, HumanEval ni GSM8K: no son aplicables a un modelo de marcado de tokens, y no se han publicado en la información disponible.

## Requisitos de hardware

- VRAM/CPU: no requiere GPU; las pruebas de referencia son 100 % CPU (`CPUExecutionProvider`). En disco, 612 MB (INT8) o 1,66 GB (FP32) solo para el grafo principal; el repositorio completo ocupa 4,7 GB.
- GPU recomendadas: no disponibles ni evaluadas por el autor; al ser un encoder de 435 M, cualquier GPU con más de ~2 GB de VRAM podría ejecutarlo, pero no hay mediciones publicadas.
- Cabe en GPU de consumo: sí por tamaño, aunque las métricas publicadas son de CPU; no se han reportado resultados en RTX 4090, A100 u H100.
- Memoria RAM medida (ΔRSS): 1.669 MB con INT8 y 2.611 MB con FP32, ambos por encima del SLA de 600 MB declarado por el autor; el ensamblado de dos modelos alcanza 1.858 MB.
- Opciones de despliegue: ONNX Runtime en Rust (`ort` + `tokenizers`), con decodificación Viterbi propia a partir de `debv3_l_crf_params.json` y `debv3_l_transitions.npy`; no se documenta soporte ni verificación con vLLM, llama.cpp, Ollama o TGI (son orientados a modelos generativos y no aplican al formato de este modelo).
- Latencia y throughput: p95 de 25,1 ms (INT8) y 48,4 ms (FP32) en un Ryzen 9 7950X con 4 hilos y lote 1; 54,6 ms para el ensamblado de dos modelos. No se reporta throughput para lotes mayores.
- Longitud de entrada: el entrenamiento usa `max_len = 192` tokens; entradas más largas requerirían truncado o segmentación, sin datos publicados sobre su efecto.

## Comparativa con modelos similares

No se han publicado comparaciones con modelos comparables en la información disponible. Como referencia estructural, el único contraste documentado internamente es el del propio autor entre la variante DeBERTa-v3-large y el segundo encoder `answerdotai/ModernBERT-large`:

| Modelo | Rol | Tamano | Formato | Metricas publicadas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `addyo07/disfluency-cleanup-en` (DeBERTa-v3-large) | Deteccion de disfluencias en dictado EN | 435 M | ONNX FP32 / INT8 | `desktop_gold_v1` 92,08 % EM, 0,00 % OD (FP32) | Apache-2.0 | Hugging Face (0 descargas, 0 likes en la informacion disponible) |
| `ensemble_modbert_l` (`answerdotai/ModernBERT-large`, integrado en el repo) | Segundo encoder para gating por interseccion | no disponible | ONNX QUInt8 dinamico, 526 MB | Contribuye al ensamblado DeB ∩ ModB: 85,21 % EM, 0,00 % OD | no disponible | Incluido en el repositorio |
| Modelos generativos de limpieza de texto (p. ej. reescritura con LLM) | Reescritura de transcripciones | no disponible | no disponible | no disponible | no disponible | no evaluados por el autor |

## Limitaciones y advertencias

- Estado de publicación: el autor marca el modelo como `HOLD FOR TARGETED FIXES` y explícitamente no aprobado para producción por RSS (1,67 GB frente a 600 MB), paridad INT8 en `holdout_v2` (98,47 % frente a 99,5 %), una eliminación no vista de un flag de CLI (`--release` en `pass --release --locked`) y un hueco en la guarda de dígitos.
- Solo inglés: el modelo está etiquetado `en`; no hay datos de funcionamiento en otros idiomas.
- No es un modelo de primera pasada: presupone que la capa Tier-1 ya normalizó números, moneda, puntuación, mayúsculas reales, interjecciones (`um`, `uh`, `ah`, `er`, `hmm`) y tartamudeos de palabra adyacente exacta; aplicarlo antes de esa capa puede dar resultados inconsistentes.
- Riesgo de over-deletion: aunque es 0,00 % en `desktop_gold_v1`, el conjunto ciego CLEAN mostró 5,0 % de borrado erróneo (`--release` eliminado); en `holdout_v2` RAW la tasa de over-deletion sube al 3,33 % (FP32) y la corrupción al 17,9 %.
- El modo estricto de guarda de dígitos bloquea reparaciones numéricas legítimas: 34 aperturas (`dropped_digit`) en `desktop_gold_v1`, con EM bajando del 92,08 % al 85,00 %.
- Degradación en texto no normalizado: la variante LC-norm de `holdout_v2` da 83,67 % (FP32) y 84,18 % (INT8) de EM, frente a 73,47 % / 73,98 % en RAW; una entrada sin normalizar empeora notablemente el rendimiento.
- Dependencia del estado de CRF: la decodificación Viterbi debe usar exactamente `start_trans`, `end_trans` y `trans_matrix` del repositorio; una implementación incorrecta cambia las etiquetas.
- Sin datos de sesgo, toxicidad o robustez frente a dominios especializados (legal, médico, código); el conjunto de entrenamiento incluye filas públicas `cc-by-sa-*`, lo que conviene revisar antes de redistribuir derivados.
- Licencia Apache-2.0: permite uso comercial con atribución y aviso de cambios, pero el estado de QA y las métricas no cumplidas deben tenerse en cuenta en cualquier despliegue productivo; el README remite a `HANDOFF.md` para el plan de correcciones pendientes.
- El repositorio ocupa 4,7 GB, desproporcionado para la inferencia (612 MB en INT8), porque incluye pesos PyTorch, segundo modelo, scripts e informes.

## Enlaces

- Hugging Face: https://huggingface.co/addyo07/disfluency-cleanup-en
- Modelo base: https://huggingface.co/microsoft/deberta-v3-large
- Segundo encoder (`answerdotai/ModernBERT-large`): https://huggingface.co/answerdotai/ModernBERT-large
- Conjunto de datos: https://huggingface.co/datasets/addyo07/dictation-disfluency-english
- Repositorio del modelo (archivos ONNX, tokenizador, CRF, scripts, informes): https://huggingface.co/addyo07/disfluency-cleanup-en/tree/main
- Informe de QA: `reports/FINAL_QA_REPORT.md` en el repositorio
- Playbook de correcciones pendientes: `HANDOFF.md` en el repositorio
