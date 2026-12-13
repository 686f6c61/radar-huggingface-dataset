# mrvictoru/energydecision-dt-v2-sdp

## Resumen

El modelo `mrvictoru/energydecision-dt-v2-sdp` es un Decision Transformer (DT) entrenado para la gestión de despacho energético y pujas en el mercado eléctrico australiano (NEM, operado por AEMO), con almacenamiento en baterías. Lo desarrolla el autor independiente mrvictoru como artefacto principal del benchmark `energydecision`, y su rasgo distintivo es que se ha destilado a partir de un planificador SDP (programación dinámica estocástica) que actúa como profesor, de modo que en el bucle de control por decisión no se ejecuta ningún solver: el prompt de valor `J_t(soc)` se precalcula. La versión publicada es la "physics-v2", retrenada sobre física corregida de degradación y eficiencia (eficiencia de ida y vuelta 0,80, envejecimiento de calendario, unidades de C-rate corregidas en rainflow) y con un profesor calibrado en desgaste.

Arquitectónicamente es un transformer causal de 8 bloques y dimensión oculta 768, con atención GQA (12 cabezas Q, 6 KV), QK-Norm, RoPE y FFN SwiGLU, que mapea un estado de 18 dimensiones (features de mercado normalizadas y SOC) a una acción de 9 dimensiones (despacho de energía más 8 bandas FCAS). El contexto de decisión se construye con `max_timestep=2016` y `rope_max_position=630`, y el modelo está condicionado por retorno objetivo escalado con un `return_scale` específico del checkpoint (23.284,83) que debe aplicarse en inferencia.

Su relevancia es doble: por un lado, es un caso práctico de offline RL aplicado a trading de energía con restricciones físicas reales (degradación de batería, eficiencia); por otro, la model card documenta con inusual rigor los fallos corregidos (signo del despacho impact-aware, sobreconteo de desgaste 8,4×, bug de `return_scale`) y presenta resultados con intervalos de confianza honestos, incluyendo el hecho de que la ventaja frente a PPO es sensible a la semilla y que el CI de dispatch incluye cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Decision Transformer) con GQA, QK-Norm, RoPE y SwiGLU |
| Parametros totales | no disponible (8 bloques, hidden dim 768; no se publica el recuento exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | `max_timestep=2016`, `rope_max_position=630` |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pt`) |
| Idiomas soportados | no disponible (modelo numérico, sin interfaz de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (+ sidecar `.pt.meta.json`) |

## Arquitectura y entrenamiento

El modelo es un Decision Transformer que condiciona la acción en el estado actual y en un retorno objetivo (`return-to-go`) expresado como valor `J_t(soc)` procedente de un planificador SDP. La arquitectura concreta incluye 8 bloques, dimensión oculta 768, atención agrupada con 12 cabezas de consulta y 6 de clave/valor, QK-Norm, embeddings rotatorios con `rope_max_position=630`, FFN SwiGLU con dropout 0,15 y weight tying. La cabeza de acción es mixta: una salida Tanh para la dimensión de energía (rango [-1, 1]) y salidas Sigmoid para las 8 bandas FCAS (rango [0, 1]). El estado de entrada tiene 18 dimensiones (features temporales, RRP, demanda, 8 precios FCAS, mix de generación y SOC) y la acción 9 dimensiones.

El entrenamiento se realizó sobre el corpus `dt_trajectories_jtsoc_v2cal_conservative.parquet`, con 320 episodios y 3,13 millones de filas, generado por el profesor SDP calibrado en desgaste (`--deg-calibration 0.12`) con prompts `J_t(soc)` por episodio. La destilación sustituye al solver en el bucle de control: el valor `J_t(soc)` se precalcula y se pasa como condicionamiento, de modo que la política es standalone en inferencia (no necesita el modelo SOC-waypoint ni el planificador). La física v2 corrige varios defectos documentados: la corriente inferida por rainflow estaba en %SoC/hora en lugar de C-rate (≈100× demasiado grande y luego truncada), el estimador de degradación del planificador devolvía siempre 0, el desgaste por paso del planificador sobrecontaba 8,4× el desgaste real por ciclo, y había un bug de signo en el despacho impact-aware y otro en el sidecar `return_scale`. No se documenta en la información disponible el uso de RLHF/DPO (no aplica a este dominio), ni el número total de tokens de entrenamiento más allá de las 3,13 millones de filas del corpus.

## Capacidades

- Despacho de energía para baterías en el mercado NEM australiano: produce una acción de energía continua en [-1, 1] por paso.
- Pujas en 8 bandas FCAS simultáneas (RAISEREG, LOWERREG, RAISE6SEC, LOWER6SEC, RAISE60SEC, LOWER60SEC, RAISE5MIN, LOWER5MIN) con salidas Sigmoide en [0, 1].
- Condicionamiento por retorno objetivo (`J_t(soc)`) precalculado: permite operar sin solver en el bucle de control.
- Conciencia de degradación: la política se entrenó con un profesor calibrado en desgaste, por lo que incorpora el coste de ciclado en la decisión.
- Razonamiento multi-paso sobre horizonte largo: `max_timestep=2016` pasos y RoPE hasta 630 posiciones.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes conversacionales: no disponible.
- Capacidades multilingües: no aplica (entrada numérica).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Despacho diario de una batería en el NEM: el modelo recibe el estado de 18 dimensiones (precios RRP, demanda, precios FCAS, mix de generación, SOC) y emite la acción de energía y las pujas FCAS para el siguiente intervalo, sustituyendo a un solver SDP en producción y reduciendo la latencia de decisión.
- Backtesting de estrategias de trading: al ser un checkpoint autocontenido con `return_scale` fijo, se puede ejecutar sobre series históricas de AEMO para comparar ingresos por episodio frente a baselines PPO, tal como reporta la model card (16.501 $/ep en el conjunto estándar 2024).
- Investigación en offline RL aplicado a energía: sirve como referencia reproducible para estudiar destilación de planificadores y el efecto de la calibración de desgaste en políticas de almacenamiento.
- Evaluación de degradación de batería en operación: la física v2 (eficiencia 0,80, envejecimiento de calendario, rainflow corregido) permite usar el modelo para analizar el compromiso entre ingresos y desgaste por ciclo.
- Pujas en mercados auxiliares (FCAS): las 8 salidas Sigmoide permiten generar ofertas conjuntas de regulación y reserva, útiles para estudios de cooptimización energía-FCAS.
- Análisis de impacto de mercado: la model card reporta una evaluación "market impact (piecewise)" con 8 de 9 victorias por celda frente a PPO, lo que permite estudiar cómo una política aprendida afecta a los precios si se despliega a escala.
- Formación y docencia: como artefacto del benchmark `energydecision`, se puede usar en cursos de RL offline para ilustrar el ciclo completo profesor SDP → corpus → DT → evaluación con intervalos de confianza.

## Benchmarks y rendimiento

Resultados reportados en la model card para el checkpoint publicado (`aemo_dt_sdp_jtsoc_v2cal.pt`, `rtg_mode="auto"`), comparados con PPO afinado a 4M pasos y media de 3 semillas:

| Superficie | Este modelo ($/ep) | PPO 4M, media 3 semillas ($/ep) | Ratio | IC 95% pareado sobre Δ | n |
|---|---:|---:|---:|---|---:|
| Estándar 2024 (5 regiones × 6 periodos) | 16.501 | 9.708 | 1,70× | [4.996, 8.695] | 30 |
| Dispatch-matched (SA1 año completo) | 33.791 | 28.070 | 1,20× | [−1.769, 10.999] | 12 |
| Broad-2024 expandido | 29.124 | 17.214 | 1,69× | [6.787, 20.435] | 30 |
| 2025 OOD | 30.791 | 19.212 | 1,60× | [3.776, 24.888] | 6 |
| Impacto de mercado (piecewise) | 8/9 victorias por celda | 133.056 | 1,60× | Δ 79.736 [29.842, 132.933] | 9 |

Advertencia reportada por el autor: la ventaja es sensible a la semilla; los ratios por semilla en impacto son 2,26×, 0,91× y 2,96×, y el IC de dispatch incluye cero. No se han publicado resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K) en la información disponible, ya que no aplican a este dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 8 bloques y hidden 768, el checkpoint es pequeño en parámetros, pero el repositorio ocupa 5,1 GB (probablemente por el corpus y artefactos auxiliares); conviene verificar el tamaño real del `.pt` antes de dimensionar.
- GPU recomendadas: no disponible. Por el tamaño arquitectónico, una GPU consumer (RTX 3090/4090, 24 GB) debería ser suficiente para inferencia en fp32/fp16, pero no se confirma en la información.
- Cabe en GPU consumer: probablemente sí, aunque no confirmado por el autor.
- Opciones de despliegue: PyTorch nativo (librería declarada `pytorch`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un DT numérico).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `mrvictoru/energydecision-dt-v2-sdp` | Decision Transformer destilado de SDP | no disponible (8 bloques, 768) | 2016 pasos | 16.501 $/ep (estándar 2024) | MIT | Hugging Face |
| PPO 4M (baseline del propio benchmark) | Política RL online | no disponible | no aplica | 9.708 $/ep (media 3 semillas) | no disponible | Entrenado por el autor, no publicado como checkpoint |
| `mrvictoru/energydecision-waypoint-dt` | Decision Transformer SOC-waypoint | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| `aemo_dt_sdp_jtsoc_fullcorpus.pt` (v1) | Versión previa del mismo modelo | no disponible | no disponible | Histórico (pre-fix de física) | MIT (repo) | Dentro del mismo repo |

No se conocen en la información disponible otros modelos públicos comparables de Decision Transformer para trading de energía en el NEM.

## Limitaciones y advertencias

- Dominio muy específico: solo cubre el mercado NEM australiano y un espacio de estados/acciones fijo (18/9 dimensiones); no es transferible a otros mercados sin reentrenamiento.
- Sensibilidad a la semilla: la ventaja frente a PPO no es robusta; el IC de dispatch-matched incluye cero y una semilla PPO supera al modelo en dispatch, broad-2024 y 2025 OOD.
- Dependencia del `return_scale`: el valor 23.284,83 es específico del checkpoint y debe aplicarse en inferencia; el autor documenta que no se reproduce exactamente como `p90(|J_t|)/10` del corpus publicado (recomputado ≈21.067), siendo el sidecar la fuente autoritativa.
- Riesgo de extrapolación fuera de distribución: los resultados en 2025 OOD son positivos pero con n=6 y CI amplio; el comportamiento en regímenes de precio no vistos es incierto.
- Física corregida reciente: los números previos a las correcciones A3/A4/A5/A6/B1/B4 son históricos y no comparables; cualquier trabajo que cite la versión anterior debe revalidarse.
- Sin capacidades de lenguaje: no soporta tool calling, agentes conversacionales ni multilingüismo; no debe presentarse como un modelo de propósito general.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción ni sobre el impacto de mercado de un despliegue a escala.
- Sesgos conocidos: no documentados explícitamente en la información disponible; al entrenarse sobre datos simulados de AEMO, hereda los supuestos del simulador y del profesor SDP.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrvictoru/energydecision-dt-v2-sdp
- Repositorio GitHub del benchmark: https://github.com/mrvictoru/energydecision
- Informe de reentrenamiento de PPO (auditoría de baseline): https://github.com/mrvictoru/energydecision/blob/main/paper/audit/ppo_retrain_20261125.md
- Script de generación de objetivos SOC-waypoint: https://github.com/mrvictoru/energydecision/blob/main/scripts/generate_soc_waypoint_targets.py
- Modelo SOC-waypoint DT: https://huggingface.co/mrvictoru/energydecision-waypoint-dt
- Dataset de trayectorias: `mrvictoru/AEMO_simulated_trade_sdp` (referenciado en los tags del modelo)
