# mrvictoru/AEMO_simulated_trade_sdp

## Resumen

AEMO SDP-Teacher Decision Transformer es un modelo de aprendizaje por refuerzo offline diseñado para la operación de una batería en el mercado eléctrico australiano (National Electricity Market, NEM). Lo desarrolla mrvictoru como parte del benchmark `energydecision` y se distribuye como un Decision Transformer de 8 bloques que aprende, a partir de trayectorias generadas por un planificador SDP (programación dinámica estocástica), una política de despacho de energía y de ofertas en los servicios auxiliares (FCAS). El modelo destila a un profesor que es honesto (no clarividente) y consciente de la degradación de la batería, de modo que la política final no necesita ejecutar ningún solver en el bucle de control: la señal de retorno objetivo `J_t(soc)` se calcula previamente.

La relevancia actual del modelo radica en que aborda dos problemas prácticos del arbitraje con almacenamiento: la dependencia de un optimizador en línea (costoso y frágil) y la modelización realista del desgaste. La versión physics-v2, publicada en septiembre de 2026, corrige errores de física de degradación y de eficiencia (rendimiento de ida y vuelta de 0,80, envejecimiento de calendario y unidades de rainflow corregidas) y recalibra el profesor con un factor `deg_calibration` de 0,12. El resultado se compara favorablemente con políticas PPO entrenadas durante 4 millones de pasos, aunque la ventaja depende de la semilla.

Se trata de un modelo pequeño en parámetros (8 bloques, dimensión oculta 768) pero con un repositorio de 5,1 GB, dominado por los pesos y los artefactos de entrenamiento. La longitud de contexto efectiva está acotada por `rope_max_position=630` y `max_timestep=2016`, adecuada para horizontes de planificación de episodios de mercado. La licencia MIT permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decision Transformer (transformer decoder causal) con GQA y QK-Norm |
| Parametros totales | no disponible (8 bloques, hidden dim 768; pesos con weight tying) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | `rope_max_position=630`, `max_timestep=2016` |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pt`, no se documentan variantes GGUF/AWQ) |
| Idiomas soportados | en (el modelo no procesa lenguaje natural; la etiqueta se refiere al idioma de la documentación) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (checkpoint) con sidecar `.pt.meta.json` |
| Dimension de estado / accion | 18 / 9 (`full_fcas`) |
| Cabeza de accion | Mixta (Tanh para energia, Sigmoid para FCAS) |
| `return_scale` | 23.284,83 (calibrado en entrenamiento, especifico del checkpoint) |

## Arquitectura y entrenamiento

El modelo es un Decision Transformer con 8 bloques y dimensión oculta 768, atención con grouped-query attention (12 cabezas de query y 6 de key/value) y QK-Norm. Usa RoPE con `rope_max_position` de 630 y `max_timestep` de 2016, FFN con SwiGLU y dropout de 0,15, y weight tying entre la embedding de entrada y la cabeza de salida. La cabeza de acción es mixta: la dimensión 0 representa el despacho de energía en [-1, 1] mediante Tanh y las dimensiones 1 a 8 son ofertas FCAS en [0, 1] mediante Sigmoid (RAISEREG, LOWERREG, RAISE6SEC, LOWER6SEC, RAISE60SEC, LOWER60SEC, RAISE5MIN, LOWER5MIN). El estado de entrada es un vector de 18 dimensiones normalizado con características temporales, precio RRP, demanda, ocho precios FCAS, mix de generación y estado de carga (SOC).

El entrenamiento es offline RL por destilación de planificador: se generan trayectorias con un profesor SDP consciente del desgaste y se condiciona al transformer con el retorno objetivo `J_t(soc)` por episodio. El corpus publicado (`dt_trajectories_jtsoc_v2cal_conservative.parquet`) contiene 320 episodios y 3,13 millones de filas, generado con `--deg-calibration 0.12` y `--rtg-mode j_t_soc`. La innovación principal es que el solver no interviene en la inferencia: la señal `J_t(soc)` está precalculada, lo que reduce la latencia del bucle de control. La versión physics-v2 corrige cuatro errores: la inferencia de corriente por rainflow usaba %SoC/hora en lugar de C-rate (unas 100 veces mayor), el estimador de degradación del planificador devolvía siempre cero, el desgaste por paso sobrecontaba 8,4 veces el desgaste real por ciclo y había un bug de signo en el despacho `J_t(soc)` con impacto y otro en `return_scale` del runner de evaluación.

## Capacidades

- Generación de políticas de despacho de energía para una batería en el NEM australiano, con acción continua acotada.
- Ofertas simultáneas en ocho mercados FCAS (regulación y reserva en distintas escalas temporales).
- Razonamiento secuencial sobre horizontes de mercado mediante condicionamiento en retorno objetivo `J_t(soc)`.
- Planificación consciente de la degradación: incorpora envejecimiento de calendario y por ciclos, con eficiencia de ida y vuelta de 0,80.
- Evaluación fuera de distribución: el modelo se ha probado en datos de 2025 no vistos durante el entrenamiento.
- No soporta tool calling, function calling ni agentes multi-paso en el sentido de los LLM; es un modelo de control, no un asistente conversacional.
- No tiene capacidades multilingües, de visión ni de audio.
- No dispone de modo de razonamiento explícito (thinking mode) ni etiquetas think.

## Casos de uso

- Arbitraje de energía en el NEM: el modelo decide la carga y descarga horaria de una batería a partir de precios RRP y estado de carga, sustituyendo a un solver SDP en producción y reduciendo la latencia por decisión.
- Participación en mercados FCAS: genera ofertas simultáneas en ocho productos de reserva, lo que permite capturar ingresos adicionales al arbitraje energético sin un optimizador en línea.
- Gestión de flotas de baterías residenciales o comerciales: al ser un checkpoint pequeño (8 bloques, 768 de dimensión), puede desplegarse por unidad o en un servicio centralizado que sirva a muchos activos.
- Backtesting de estrategias de trading: el modelo sirve como política de referencia frente a la que comparar heurísticas o agentes PPO en simulaciones históricas de 2024 y 2025.
- Investigación en RL offline y destilación de planificadores: el par profesor SDP / estudiante DT es un caso reproducible de destilación de políticas con restricciones físicas.
- Evaluación de impacto de mercado: la variante con impacto por tramos permite estudiar cómo cambia el despacho cuando la propia acción del agente mueve el precio, con 8 de 9 celdas ganadas frente a PPO.
- Docencia y experimentación: la licencia MIT y el corpus público permiten reentrenar y modificar la física de degradación sin restricciones legales.

## Benchmarks y rendimiento

| Superficie | Este modelo | PPO 4M, media de 3 semillas | Ratio | IC 95% emparejado sobre Δ | n |
|---|---:|---:|---:|---:|---:|
| Estándar 2024 (5 regiones × 6 periodos) | 16.501 $/ep | 9.708 $ | 1,70× | [4.996, 8.695] | 30 |
| Despacho emparejado (SA1 año completo) | 33.791 $/ep | 28.070 $ | 1,20× | [−1.769, 10.999] | 12 |
| 2024 ampliado | 29.124 $/ep | 17.214 $ | 1,69× | [6.787, 20.435] | 30 |
| 2025 fuera de distribución | 30.791 $/ep | 19.212 $ | 1,60× | [3.776, 24.888] | 6 |
| Impacto de mercado (por tramos) | 8/9 victorias por celda | 133.056 $ | 1,60× | Δ 79.736 $ [29.842, 132.933] | 9 |

La ventaja es positiva en las cuatro medias de identidad, pero el intervalo de confianza del despacho incluye cero y una semilla de PPO supera al modelo en las superficies de despacho, ampliada y 2025 fuera de distribución. Los ratios específicos por semilla de impacto son 2,26×, 0,91× y 2,96×.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; con 8 bloques y dimensión 768, el checkpoint cabe holgadamente en cualquier GPU consumer con 8 GB o más, aunque el tamaño exacto de los pesos no se documenta.
- GPU recomendadas: cualquier GPU con soporte PyTorch (RTX 3060 en adelante); para barridos de evaluación a gran escala, A100 o H100 reducen el tiempo de simulación.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y equivalentes.
- Opciones de despliegue: PyTorch nativo con el checkpoint `.pt` y su sidecar `.pt.meta.json`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La ventaja de diseño es que no hay solver en el bucle de decisión, solo una pasada del transformer con el prompt `J_t(soc)` precalculado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AEMO SDP-Teacher DT (este) | 8 bloques / 768 dim | `rope_max_position=630`, `max_timestep=2016` | 16.501 $/ep en 2024 estándar | MIT | Hugging Face |
| PPO 4M (3 semillas, mismo benchmark) | no disponible | no aplica | 9.708 $/ep en 2024 estándar | no disponible | Referencia interna del benchmark |
| Planificador SDP profesor | no disponible | no aplica | no disponible por separado | no disponible | Dependencia de generación de corpus |
| SOC-waypoint DT (`energydecision-waypoint-dt`) | no disponible | no disponible | no disponible | no disponible | Hugging Face; solo para generación de corpus |

## Limitaciones y advertencias

- La ventaja frente a PPO depende de la semilla: el intervalo de confianza del despacho incluye cero y una semilla de PPO supera al modelo en tres superficies.
- El valor `return_scale` de 23.284,83 es específico del checkpoint y debe aplicarse en inferencia; no se reproduce exactamente como `p90(|J_t|)/10` del corpus publicado (recalculado ≈21.067).
- El modelo está entrenado para el mercado australiano (AEMO/NEM) y no se ha validado en otros mercados sin reentrenamiento.
- La física de degradación se ha corregido en physics-v2; los números anteriores a las correcciones A3, A4, A5, A6, B1, B4 y B8 son históricos y no deben citarse como vigentes.
- Riesgo de alucinación en el sentido de políticas no realistas: al ser un modelo de control, puede producir acciones que violen restricciones físicas si se usa fuera de la distribución de estados de entrenamiento.
- Sesgos conocidos: no documentados explícitamente; la política hereda los sesgos del profesor SDP y del corpus de 320 episodios, que puede no cubrir condiciones extremas de mercado.
- Restricciones de licencia: MIT permite uso comercial, modificación y redistribución con atribución; no se documentan cláusulas adicionales.
- El modelo no procesa lenguaje natural ni soporta tool calling; no debe presentarse como un LLM.
- El corpus de entrenamiento depende de un modelo auxiliar (SOC-waypoint DT) que no es necesario en inferencia, pero cuya disponibilidad condiciona la reproducibilidad del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/mrvictoru/AEMO_simulated_trade_sdp
- Dataset: https://huggingface.co/datasets/mrvictoru/AEMO_simulated_trade_sdp
- Repositorio del benchmark: https://github.com/mrvictoru/energydecision
- Informe de reentrenamiento PPO: https://github.com/mrvictoru/energydecision/blob/main/paper/audit/ppo_retrain_20261125.md
- Modelo SOC-waypoint DT: https://huggingface.co/mrvictoru/energydecision-waypoint-dt
- Script de generación de objetivos SOC-waypoint: https://github.com/mrvictoru/energydecision/blob/main/scripts/generate_soc_waypoint_targets.py
