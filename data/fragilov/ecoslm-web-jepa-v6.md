# fragilov/ecoslm-web-jepa-v6

## Resumen

EcoSLM-WebJEPA v6 (variante `v6_openweb`) es un modelo compacto de 11.939.599 parámetros desarrollado por el usuario fragilov, orientado a la navegación autónoma de agentes web en entornos de navegador de extremo a extremo (edge). No es un modelo generativo de propósito general, sino un sistema compuesto por tres componentes ONNX INT8 (Policy, World Predictor y CF Interaction) que implementa una arquitectura de modelo del mundo contrafactual basada en JEPA (Joint-Embedding Predictive Architecture), siguiendo el trabajo de Balestriero, LeCun y Varaku (arXiv:2611.24778).

El modelo resuelve un problema concreto: la selección de la siguiente acción en páginas web abiertas y densas, con inmunidad a trampas de menú y modales, y recuperación ante perturbaciones sin reentrenamiento. La versión v6 amplía la representación estructural de 12 a 16 flags, incorporando un extractor DOM consciente de landmarks y un reranker Top-32 de relevancia de objetivo, lo que permite aislar modales bloqueantes, detectar CAPTCHA y eliminar el ruido de cabeceras y menús en páginas con entre 35 y 160 nodos DOM.

Su relevancia actual radica en el despliegue en CPU y dispositivos de borde: el bundle completo INT8 ocupa 16,39 MB y la latencia media del policy es de 28,87 ms en CPU, lo que lo hace viable para extensiones de navegador o agentes locales sin GPU. La licencia Apache 2.0 y los formatos PyTorch/ONNX facilitan su integración en pipelines existentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | JEPA contrafactual (Joint-Embedding Predictive Architecture) con Policy + World Predictor + CF Interaction |
| Parámetros totales | 11.939.599 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT8 (ONNX); pesos PyTorch originales |
| Idiomas soportados | vi, en |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch, ONNX (INT8) |
| Pipeline | text-classification |
| Tamaño del repo | 0,1 GB |
| Bundle INT8 total | 16,39 MB |

## Arquitectura y entrenamiento

El modelo se compone de tres módulos diferenciados: un policy network que clasifica la siguiente acción sobre el DOM, un world predictor que modela el estado siguiente del navegador y un módulo de interacción contrafactual que evalúa selecciones duales y recuperación ante alternativas. La representación de entrada se construye mediante un extractor DOM consciente de landmarks (`src/open_web_dom.py`) que clasifica controles visibles en `modal`, `header`, `nav`, `aside`, `footer`, `main`, `form` y `searchbox`, y aplica un reranker Top-32 de relevancia de objetivo sobre entre 35 y 160 nodos DOM en bruto. La dimensionalidad estructural pasa de 12 flags en v5 a 16 en v6, añadiendo `in_nav_chrome`, `in_main`, `is_searchbox` y `already_clicked`, manteniendo compatibilidad hacia atrás con las representaciones de 7 dimensiones (v3/v4) y 12 dimensiones (v5).

El entrenamiento se realizó sobre Kaggle CUDA durante 50 épocas con regularización R-Drop, partiendo de un warm start desde `fragilov/ecoslm-web-jepa-v5` e incorporando tokenización byte-level BPE con inicialización SVD inspirada en BamiBERT (Qualcomm AI Research). El dataset combina datos legacy, Playwright v5 y Open-Web v6 del conjunto `fragilov/ecoslm-web-dm-distill`. La extracción de consultas de búsqueda se resuelve con un esquema de tres niveles: extracción determinista de citas, extracción estructurada vi/en en menos de 50 ms en CPU y un fallback compacto de Qwen2.5 con 2 shots y guardia anti-eco. No se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de las fuentes citadas.

## Capacidades

- Clasificación de la siguiente acción web sobre controles DOM (operación Top-1 y selección de objetivo).
- Navegación autónoma en páginas web abiertas y densas con poda de nodos DOM a Top-32.
- Inmunidad a trampas de menú y cabecera (`in_nav_chrome`) en objetivos que no son de navegación.
- Aislamiento de modales bloqueantes y detección de puertas CAPTCHA/anti-bot (`ANTI_BOT_GUARD`).
- Recuperación ante perturbaciones sin reentrenamiento (zero-retrain disturbance recovery).
- Razonamiento contrafactual: selección dual y recuperación ante alternativas (`cf_dual_selection_acc`, `cf_dual_alt_recovery_acc`).
- Extracción de consultas de búsqueda en vietnamita e inglés con guardia anti-eco y envío automático de Enter en `searchbox`.
- Anti-loop en tiempo de ejecución: enmascara clics repetidos en la misma URL, clics en chrome de navegación para objetivos no-nav y searchboxes ya enviados.
- Desambiguación de estados `BLOCKED` frente a `DONE` tras el envío mediante lecturas del estado JEPA (`is_done` vs `is_blocked`).
- Soporte multilingüe limitado a vietnamita e inglés.

## Casos de uso

- Agentes de navegador en extensiones locales: el bundle INT8 de 16,39 MB y la latencia media de 28,87 ms en CPU permiten ejecutar el policy dentro de una extensión de navegador sin GPU, seleccionando la siguiente acción sobre el DOM en tiempo real.
- Automatización de formularios web: el extractor DOM distingue `form` y `searchbox`, y el anti-loop evita reenvíos; se puede usar para rellenar y enviar formularios multi-paso en flujos de back-office.
- Rellenado y envío de búsquedas en páginas abiertas: la extracción de consultas en tres niveles (determinista, estructurada vi/en y fallback Qwen2.5) permite construir agentes de búsqueda web que no repiten la consulta original (anti-eco).
- Recuperación ante cambios de layout sin reentrenamiento: los benchmarks de recuperación contrafactual (selección 0,9667 y 0,9000 en escenarios persistentes y de recuperación) lo hacen adecuado para entornos web que cambian con frecuencia, donde no se puede reentrenar el modelo.
- Detección y evitación de CAPTCHA y anti-bot: la flag `ANTI_BOT_GUARD` permite que el agente se detenga o derive a un humano cuando encuentra una puerta anti-bot, integrándose en pipelines de scraping ético.
- Evaluación de agentes web en CI: al ser un modelo pequeño y determinista en formato ONNX, se puede usar como componente de referencia en tests de regresión de agentes de navegador, comparando la acción predicha contra la esperada en suites tipo `playwright_eval.jsonl`.
- Clasificación de intención de clic en páginas con menús densos: el reranker Top-32 y las flags estructurales permiten distinguir clics en `main` frente a clics en `nav` o `header`, útil en asistentes de accesibilidad que guían al usuario hacia el control correcto.

## Benchmarks y rendimiento

Evaluación ciega en open-web (`open_web_eval.jsonl`, 52 pasos):

| Suite | Modelo | Op Top-1 | Target Top-1 | Exec Target Top-1 | Nav Chrome False-Click | CF Dual Selection |
|---|---|---|---|---|---|---|
| `open_web_eval.jsonl` | v5 (12-dim) | 0,3654 | 0,5250 | 0,5263 | 0,0192 | 0,5625 |
| `open_web_eval.jsonl` | v6 (16-dim) | 0,6346 | 0,7250 | 0,8077 | 0,0000 | 1,0000 |
| `open_web_eval_v6_clean.jsonl` | v5 (12-dim) | 0,3800 | 0,5676 | 0,6316 | 0,0204 | — |
| `open_web_eval_v6_clean.jsonl` | v6 (16-dim) | 0,6600 | 0,7027 | 0,7917 | 0,0204 | — |

Suites de no regresión con v5 congelado (`benchmarks/web_jepa_v6_report.json`):

| Suite | Op Top-1 | Target Top-1 | Exec Target Top-1 | Notas |
|---|---|---|---|---|
| `val.jsonl` (144 pasos, PyTorch) | 0,9306 | 0,9347 | 0,9703 | `op_ece=0,0502`, `target_ece=0,0229`, `val_d_cos=0,8798` |
| `val.jsonl` (144 pasos, ONNX INT8) | 0,9306 | — | 0,9703 | media 28,87 ms, mediana 26,31 ms, p95 51,67 ms |
| `val_v2_frozen.jsonl` (35 pasos) | 0,8571 | 0,8923 | 0,9615 | split congelado WebDM v2 |
| `playwright_eval.jsonl` (60 pasos) | 0,9667 | 0,9722 | 0,9783 | paridad exacta ONNX INT8 |
| `counterfactual_persistent_eval` (30 esc.) | — | — | — | selección 0,9667, recuperación alt. 0,9667 |
| `counterfactual_recovery_eval` (50 esc.) | — | — | — | selección 0,9000, recuperación alt. 0,9000 |
| `playwright_cf_eval` (12 esc.) | — | — | — | selección 1,0000, recuperación alt. 1,0000 |

Huella edge (`onnx/*.int8.onnx`):

| Artefacto | Tamaño INT8 | Latencia (B=1 CPU, `val.jsonl`, K=4) |
|---|---|---|
| `ecoslm_web_jepa_policy.int8.onnx` | 15,46 MB | media 28,87 ms, mediana 26,31 ms |
| `ecoslm_web_jepa_world.int8.onnx` | 0,35 MB | media 0,43 ms, mediana 0,26 ms |
| `ecoslm_web_jepa_cf_interact.int8.onnx` | 0,58 MB | media 1,62 ms, mediana 0,74 ms |
| Bundle INT8 total | 16,39 MB | runtime edge puro (`--allow-fallback` OFF) |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para CPU (ONNX INT8). El bundle completo ocupa 16,39 MB en disco y en memoria.
- GPU recomendadas: no disponibles; el entrenamiento se realizó en Kaggle CUDA, pero la inferencia verificada es en CPU.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) e incluso en CPU de gama baja; no requiere VRAM dedicada.
- Opciones de despliegue: ONNX Runtime (INT8, verificado), PyTorch (pesos originales). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y por el tamaño y la tarea (clasificación) no son el vehículo natural.
- Latencia y throughput: policy media 28,87 ms / mediana 26,31 ms / p95 51,67 ms en CPU con B=1 y K=4; world predictor 0,43 ms de media; CF interaction 1,62 ms de media. Throughput no publicado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoSLM-WebJEPA v6 | 11,94 M | no disponible | Agente web edge (clasificación de acción) | Apache 2.0 | Hugging Face (0 descargas) |
| EcoSLM-WebJEPA v5 | no disponible | no disponible | Agente web edge (12-dim) | Apache 2.0 | Hugging Face (predecesor) |
| WebDM v2 (frozen split) | no disponible | no disponible | Agente web | no disponible | Referenciado en benchmarks |
| BamiBERT | no disponible | no disponible | Pretraining vi (byte-level BPE) | no disponible | Referenciado como base de tokenización |

No se dispone de datos de benchmarks públicos de modelos comparables de la misma categoría (agentes web edge de ~12 M de parámetros) en la información proporcionada; la comparativa se limita a los predecesores y referencias citadas por el autor.

## Limitaciones y advertencias

- Idiomas limitados a vietnamita e inglés; no hay soporte declarado para castellano ni para otros idiomas.
- El modelo es un clasificador de acciones web, no un generador de texto; no debe evaluarse con métricas de generación (MMLU, HumanEval, GSM8K) ni usarse como chatbot.
- Los benchmarks son internos del autor, con conjuntos de evaluación pequeños (52, 50, 60, 144 pasos) y sin validación externa independiente; la generalización a dominios web no vistos no está demostrada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, lo que limita la evidencia de uso en producción por terceros.
- Riesgo de alucinación de acciones: el policy puede seleccionar controles inexistentes o irrelevantes en páginas con DOM atípico; el anti-loop y el enmascaramiento mitigan pero no eliminan este riesgo.
- La detección de CAPTCHA/anti-bot (`ANTI_BOT_GUARD`) no garantiza el cumplimiento de los términos de servicio de los sitios; el uso en scraping debe revisarse legalmente.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo se distribuye "tal cual".
- Dependencia de un extractor DOM específico (`src/open_web_dom.py`) y de un esquema de flags estructurales; cambios en el pipeline de extracción pueden degradar el rendimiento.
- El fallback de extracción de consultas depende de Qwen2.5, lo que introduce una dependencia externa no incluida en el bundle INT8 de 16,39 MB.
- No se especifican sesgos conocidos, composición del dataset ni procesos de RLHF/DPO; la calibración reportada (`op_ece=0,0502`, `target_ece=0,0229`) es interna.

## Enlaces

- Hugging Face: https://huggingface.co/fragilov/ecoslm-web-jepa-v6
- Paper de referencia JEPA contrafactual: Balestriero, R., LeCun, Y., & Varaku, M. (2026). *Counterfactual World Models: JEPAs That Reason About "What If"* (arXiv:2611.24778v1)
- Paper de referencia BamiBERT: Qualcomm AI Research (2026). *BamiBERT: Efficient Vietnamese Pretraining with Byte-Level BPE* (`papers/2607.02259v1.pdf`)
- Paper de calibración: Guo, C., Pleiss, G., Sun, Y., & Weinberger, K. Q. (2017). *On Calibration of Modern Neural Networks*. ICML 2017
- Dataset de entrenamiento: `fragilov/ecoslm-web-dm-distill`
- Modelo predecesor: `fragilov/ecoslm-web-jepa-v5`
