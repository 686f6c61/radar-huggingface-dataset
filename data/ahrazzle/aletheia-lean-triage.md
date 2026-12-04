# ahrazzle/aletheia-lean-triage

## Resumen

`aletheia-lean-triage` es un micro-modelo especializado desarrollado por Moissanite Labs / Foundation-0 (publicado bajo el usuario de Hugging Face `ahrazzle`) para una tarea muy concreta: la triage previa de teoremas en Lean 4. Dado un fichero Lean 4 o una firma de teorema (con los cuerpos de prueba eliminados antes de la featurizacion), el modelo predice la dificultad de la prueba en tres clases, la familia de tacticas dominante en seis clases, la longitud esperada de la prueba como regresion escalar y un prior de enrutamiento hacia el probador adecuado (`ROUTE_PROVER_05B`, `ESCALATE_FRONTIER` o `UNCERTAIN`). No genera pruebas: es un clasificador previo que ayuda a decidir que estrategia o motor de demostracion conviene invocar.

Su relevancia actual radica en su extrema ligereza y en su runtime. Se trata de una MLP densa de 239.242 parametros cuantizada a INT8, con un peso total de 364.642 bytes (0,3477 MiB), que se ejecuta exclusivamente con la biblioteca estandar de Python 3 (`python3 -I -S -B`), sin PyTorch, sin NumPy y sin GPU. La latencia en CPU es de 0,3939 ms en p50 y 0,8257 ms en p99 sobre un Intel Core i9-11900H. Esto lo hace adecuado para entornos con restricciones severas de recursos, pipelines de CI o sistemas empotrados donde no es viable cargar un modelo grande.

El modelo se distribuye bajo licencia Apache 2.0, solo soporta ingles y forma parte de la coleccion "Aletheia specialists: verified local micro-models" del mismo autor. Es una pieza de infraestructura para asistentes de demostracion automatica, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP densa GELU (`256 -> 896 -> {3, 6, 1}` cabezas; `seed=137`) |
| Parametros totales | 239.242 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada fija de 256 dimensiones: 15 features + 241 TF-IDF) |
| Tipos de cuantizacion | INT8 simetrico por fila (solo pesos, en JSON con base64); sesgos en FP32 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON (`model_int8.json`, 364.642 B) con pesos INT8 empaquetados en base64; verificado mediante `SHA256SUMS` y `config.json` |

## Arquitectura y entrenamiento

La arquitectura es una MLP densa con activacion GELU exacta (`math.erf`) y tres cabezas de salida sobre una capa oculta de 896 unidades: una cabeza de 3 clases para `proof_tier` (`TIER_TRIVIAL_1LINE`, `TIER_MEDIUM_MULTI`, `TIER_HARD_STRUCTURAL`), una de 6 clases para `tactic_family` (`TF_DECIDE_RFL`, `TF_OMEGA_ARITH`, `TF_SIMP_RW`, `TF_EXACT_APPLY`, `TF_INDUCTION_CASES`, `TF_TERM_OR_OTHER`) y una de regresion escalar para `proof_lines_log1p_pred`. La entrada combina 15 features estandarizadas de la firma del objetivo Lean 4 (longitud en caracteres, numero de tokens, cuantificadores, binders, hipotesis, flechas, operaciones aritmeticas, igualdades y flags de tipos como `Fin`, `Nat`, `Int`, `Rat`, `Prop`, `Real`) con una representacion TF-IDF L2-normalizada de 241 dimensiones, sumando 256 dimensiones de entrada.

El entrenamiento se realizo sobre 16.512 objetivos de teoremas Lean 4 puros de `Init` y generales, repartidos en 10.524 de entrenamiento, 2.882 de validacion y 3.106 de test, procedentes de 1.261 ficheros Lean y 108 grupos estrictamente disjuntos por fichero y proyecto. Se aplico un estricto stripping anti-fuga de los cuerpos de prueba: 25 objetivos con terminos de prueba embebidos fueron puestos en cuarentena antes del split, y en inferencia cualquier objetivo con termino de prueba embebido se marca y se enruta a `UNCERTAIN`. El vocabulario (2.048 tokens), el IDF, los escaladores numericos, los terciles de baseline y el umbral de enrutamiento (`route_tau = 0.35`) se ajustaron exclusivamente sobre train y validacion. La promocion del modelo final (MLP densa GELU, `seed=137`, Macro-F1 medio de validacion 0,439764) se hizo estrictamente sobre validacion, superando a una micro-MoE ablacionada de 8 expertos con activacion `ReLU^2` sigmoide (278.034 parametros, Macro-F1 medio de validacion 0,438745), sin consultar el test set. No se mencionan RLHF ni DPO.

## Capacidades

- Clasificacion de dificultad de prueba en 3 clases (`TIER_TRIVIAL_1LINE`, `TIER_MEDIUM_MULTI`, `TIER_HARD_STRUCTURAL`).
- Clasificacion de familia de tacticas dominante en 6 clases (`TF_DECIDE_RFL`, `TF_OMEGA_ARITH`, `TF_SIMP_RW`, `TF_EXACT_APPLY`, `TF_INDUCTION_CASES`, `TF_TERM_OR_OTHER`).
- Regresion de longitud esperada de prueba como `log1p(lines)`.
- Prior de enrutamiento hacia probador (`ROUTE_PROVER_05B`, `ESCALATE_FRONTIER`, `UNCERTAIN`).
- Deteccion de objetivos con termino de prueba embebido, que se marcan y enrutan a `UNCERTAIN` en inferencia.
- Inferencia en CPU pura con la biblioteca estandar de Python, sin dependencias externas.
- Verificacion de integridad de artefactos mediante `SHA256SUMS`, `config.json` y `O_NOFOLLOW` antes del parseo.
- No soporta tool calling, agentes, vision, audio ni generacion de texto libre; es un clasificador de entrada fija.

## Casos de uso

- Triage previo en pipelines de demostracion automatica: antes de invocar un probador, el modelo clasifica el objetivo y emite un prior de enrutamiento, de modo que los objetivos triviales se resuelven con un probador ligero y los estructuralmente dificiles se escalan a un modelo frontier, ahorrando coste computacional.
- Enrutamiento en asistentes de Lean 4 en el editor: al abrir un fichero, el modelo puede predecir que tacticas seran dominantes y sugerir una estrategia inicial, con latencia inferior a 1 ms en CPU.
- Estimacion de esfuerzo en revision de pruebas formales: la prediccion de `log1p(proof_lines)` permite priorizar en colas de revision los teoremas que previsiblemente requieren mas lineas de prueba.
- Filtrado en conjuntos de datos de entrenamiento para probadores: permite etiquetar objetivos por dificultad y familia de tacticas para construir curricula o subconjuntos balanceados.
- Despliegue en entornos con restricciones severas: al ejecutarse con `python3 -I -S -B` y cero dependencias, puede integrarse en contenedores minimos, sistemas empotrados o runners de CI sin GPU.
- Auditoria de integridad en produccion: el runtime verifica `SHA256SUMS`, `config.json` y `O_NOFOLLOW` antes de cargar los pesos, lo que facilita despliegues verificables en pipelines de seguridad estricta.
- Clasificacion masiva offline: con 0,3939 ms p50 por inferencia en un i9-11900H, puede procesar grandes lotes de firmas de teoremas en un portatil sin acelerador.

## Benchmarks y rendimiento

Evaluado sobre el conjunto de test estrictamente disjunto por fichero y proyecto (`n = 3.106` teoremas retenidos, 0 ficheros compartidos entre splits):

| Modelo | Parametros | `proof_tier` Macro-F1 | Tier AUROC | `tactic_family` Macro-F1 | Family AUROC | `proof_lines` MAE (`log1p`) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline heuristico de longitud | 0 | 0,3781 | 0,5653 | 0,2022 | 0,5862 | 0,8531 |
| Baseline lineal TF-IDF | 20.490 | 0,4773 | 0,6843 | 0,3143 | 0,7311 | 0,7100 |
| MLP densa GELU (FP32, `seed=137`) | 239.242 | **0,5023** | 0,7062 | 0,3274 | **0,7407** | 0,6926 |
| `aletheia-lean-triage` (INT8, publicado) | 239.242 | 0,5015 | 0,7062 | 0,3268 | 0,7406 | 0,6926 |
| Micro-MoE `ReLU^2` sigmoide (ablacionada, `seed=137`) | 278.034 | 0,4955 | **0,7247** | **0,3424** | 0,7333 | **0,6887** |
| Control nulo con etiquetas permutadas | 239.242 | 0,2879 | 0,5069 | 0,1465 | 0,5093 | 0,8652 |

Paridad FP32 frente a INT8: acuerdo de etiquetas 0,999034, error absoluto maximo 0,006319 (tier) y 0,007218 (tier+family conjunto). Latencia CPU en Intel Core i9-11900H: p50 = 0,3939 ms, p99 = 0,8257 ms. El entrenamiento completo multi-seed y la ablacion consumieron 41,64 s de reloj en CPU (sin GPU). No se publican datos de consumo energetico controlado.

## Requisitos de hardware

- VRAM: 0 GB; el modelo es residente en CPU y no requiere GPU.
- Peso en disco: 364.642 B (0,3477 MiB) para `model_int8.json`.
- GPU recomendadas: ninguna; no aplica.
- Cabe en cualquier CPU moderna; la medicion de referencia usa un Intel Core i9-11900H (45 W nominales de TDP).
- Despliegue: runtime propio en Python 3 estandar (`python3 -I -S -B`), sin vLLM, llama.cpp, Ollama ni TGI (no aplican a este formato JSON INT8).
- Latencia: p50 0,3939 ms, p99 0,8257 ms por inferencia en el hardware de referencia.
- Throughput: no disponible de forma explicita; a partir de la latencia p50 se puede estimar del orden de 2.500 inferencias por segundo en un solo hilo, aunque el autor no publica una cifra de throughput agregado.

## Comparativa con modelos similares

No se dispone de modelos comparables publicados en la informacion proporcionada. Las alternativas mas cercanas son las ablaciones internas del propio autor (MLP densa FP32, micro-MoE `ReLU^2` sigmoide y baselines TF-IDF), ya recogidas en la tabla de benchmarks. Frente a modelos de triage de teoremas de proposito general basados en LLM, este modelo no es directamente comparable por tamano (239.242 parametros frente a miles de millones), tarea (clasificacion frente a generacion) y requisitos de hardware (CPU pura frente a GPU).

| Modelo | Parametros | Contexto | Tarea | Licencia | Hardware |
| :--- | ---: | :--- | :--- | :--- | :--- |
| `aletheia-lean-triage` | 239.242 | entrada fija de 256 dims | Clasificacion de triage Lean 4 | Apache 2.0 | CPU pura |
| MLP densa GELU FP32 (ablacion) | 239.242 | entrada fija de 256 dims | Clasificacion de triage Lean 4 | no disponible | CPU pura |
| Micro-MoE `ReLU^2` sigmoide (ablacion) | 278.034 | entrada fija de 256 dims | Clasificacion de triage Lean 4 | no disponible | CPU pura |
| Baseline lineal TF-IDF | 20.490 | entrada fija de 256 dims | Clasificacion de triage Lean 4 | no disponible | CPU pura |

## Limitaciones y advertencias

- Ambito muy restringido: solo clasifica objetivos Lean 4 en ingles; no genera pruebas ni razona en otros dominios.
- Rendimiento modesto en terminos absolutos: Macro-F1 de 0,5015 en `proof_tier` y 0,3268 en `tactic_family`, lejos de un clasificador de alta precision; util como prior, no como decision final.
- La micro-MoE ablacionada obtiene mejor AUROC en `proof_tier` (0,7247 frente a 0,7062) y mejor Macro-F1 en `tactic_family` (0,3424 frente a 0,3268); el modelo publicado se eligio por Macro-F1 medio de validacion, no por dominar en todas las metricas.
- Riesgo de error en objetivos con terminos de prueba embebidos: se marcan y enrutan a `UNCERTAIN`, pero el filtrado previo puede no cubrir todos los casos.
- Dependencia de la tokenizacion y del vocabulario TF-IDF de 2.048 tokens ajustado sobre train/val; objetivos con vocabulario fuera de distribucion pueden degradar la prediccion.
- Solo idioma ingles; no se ha validado en otras lenguas ni en notacion Lean fuera de `Init` y teoremas generales.
- No es un modelo generativo: no soporta tool calling, agentes, vision ni audio.
- Los datos de eficiencia energetica son telemetria provisional no controlada en portatil (`UNCONTROLLED_LAPTOP_NOT_CLAIMED`); no deben citarse como claim de eficiencia.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; verificar el SHA-256 del artefacto antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/aletheia-lean-triage
- Coleccion Aletheia specialists: https://huggingface.co/collections/ahrazzle/aletheia-specialists-verified-local-micro-models-6b06db93095bca54db37fd87
- GitHub: https://github.com/Foundation-0/aletheia
- Licencia: https://huggingface.co/ahrazzle/aletheia-lean-triage/blob/main/LICENSE
