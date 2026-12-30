# hhgbao/charging-mapf-d-learn

## Resumen

Charging-MAPF station scorer es un conjunto de checkpoints (una red MLP pequeña) publicado por el usuario hhgbao para la tarea de multi-agent path finding (MAPF) con recarga de batería. El modelo puntúa estaciones de carga candidatas para un robot a partir de su vista local, sustituyendo únicamente el paso de selección de estación del controlador descentralizado basado en reglas D-rule; el movimiento, las acciones de carga y el guardia de seguridad siguen siendo reglas. Es, por tanto, un componente de aprendizaje de imitación (behavior cloning y DAgger) que se integra en un simulador, no un modelo de lenguaje ni un paquete autónomo.

Se proporcionan dos variantes: D-BC (behavior cloning, mejor de tres semillas) y D-learn (DAgger ronda 1, inicializada desde el checkpoint de BC). La red es un MLP de 31 características de entrada, arquitectura 31 → 128 → 64 → 1 con ReLU, compartida entre candidatos y con máscara para descartar estaciones inviables. El contexto de entrenamiento es un experto centralizado (Hungarian + EECBS) sobre fixtures generados de 20 familias de mapas.

Es relevante para investigadores en robótica multi-agente que quieran evaluar si un scorer aprendido mejora a una heurística descentralizada en la asignación de estaciones de carga. Los resultados publicados muestran una mejora moderada y mixta, no garantizada, frente a D-rule en un benchmark confirmatorio de simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (31 → 128 → 64 → 1, ReLU), compartido entre candidatos con máscara de factibilidad |
| Parametros totales | No disponible (no se indica el recuento; una red de este tamaño es del orden de decenas de miles de parámetros, pero no se publica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada de 31 características por estación candidata, más opción "defer") |
| Tipos de cuantizacion | No disponible (se ofrecen pesos en PyTorch `.pt` y en NumPy `.npz` para inferencia en CPU) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` y NumPy `.npz` |

## Arquitectura y entrenamiento

La red es un perceptrón multicapa de tres capas (31 → 128 → 64 → 1) con activación ReLU, compartida entre todas las estaciones candidatas para producir una puntuación relativa por candidata, con una máscara que elimina las estaciones infeasibles y una opción adicional "defer". Las 31 características de entrada incluyen batería, flags de fase, desplazamiento relativo y distancia BFS a la estación, capacidad, estimación de espera a partir de señales recibidas, margen de energía, antigüedad del dato, intenciones recibidas e indicadores de valores ausentes. La extracción de características y el cargador residen en el repositorio GitHub (`bc_agent.py`, clase `Predictor`, y `bc_features.py`).

El entrenamiento imita a un experto centralizado (asignación húngara + EECBS con información global) sobre fixtures generados a partir de 20 familias de mapas divididas por familia (14 de entrenamiento, 3 de validación, 3 de test). La etapa BC usó 862 muestras de entrenamiento (772 elecciones de estación y 90 defers) y 176 de validación; se entrenaron tres semillas (`seed_7`, `seed_17`, `seed_27`) y se seleccionó la mejor por validación en bucle cerrado. La ronda 1 de DAgger se inicializó desde el checkpoint de BC (registrado en `parent_sha` de `train_config.json`), con 192 muestras originales y 64 reetiquetadas por actualización, un pool de 330 observaciones reetiquetadas y 10 épocas. Optimizador AdamW con tasa de aprendizaje 3e-4. El split de test no se usó ni para entrenamiento ni para selección.

## Capacidades

- Puntuación de estaciones de carga candidatas para un robot individual a partir de su vista local (31 características por candidata).
- Opción de "defer" para no comprometerse con ninguna estación candidata.
- Máscara de factibilidad para excluir estaciones inviables.
- Integración como paso de selección de estación dentro de un controlador descentralizado D-rule; el resto de la política permanece basada en reglas.
- Inferencia sin PyTorch mediante pesos NumPy (`.npz`) en CPU.
- Dos variantes entrenadas: D-BC (behavior cloning) y D-learn (DAgger ronda 1).
- No soporta tool calling, agentes conversacionales, visión, audio ni procesamiento de lenguaje natural.

## Casos de uso

- Evaluación de políticas de asignación de carga en simulación MAPF: el scorer puntúa estaciones candidatas en cada paso y permite comparar D-learn frente a D-rule y al baseline centralizado C9A-net en redes como N0, N2, N4 y N5.
- Investigación en aprendizaje por imitación para robótica multi-agente: sirve como ejemplo reproducible de BC + DAgger sobre un experto centralizado (Hungarian + EECBS), con código y dataset públicos.
- Sustitución acotada de una heurística en un controlador descentralizado: al reemplazar solo la selección de estación, se puede aislar el efecto del componente aprendido sin rediseñar movimiento ni seguridad.
- Baseline para futuros métodos de selección de estación con información local: los checkpoints D-BC y D-learn y el benchmark confirmatorio proporcionan una referencia cuantitativa (equipos cualificados sobre 36) para comparar nuevas propuestas.
- Inferencia ligera en CPU en entornos de simulación o prototipado: los pesos `.npz` permiten ejecutar el scorer sin dependencia de PyTorch, útil en pipelines de experimentación rápida.
- Estudio de degradación fuera de distribución: el modelo permite medir cómo se comporta un scorer aprendido cuando cambian familias de mapas o el tamaño de la flota (hasta 50 robots), aunque estos regímenes están sin validar.

## Benchmarks y rendimiento

Resultados en simulación (benchmark confirmatorio), equipos cualificados sobre 36 por red:

| Red | C9A-net | D-rule | D-learn |
|---|---|---|---|
| N0 | 25 | 7 | 10 |
| N2 | 0 | 9 | 11 |
| N4 | 0 | 9 | 10 |
| N5 | 23 | 6 | 9 |

En 9 fixtures pequeños reservados (N0), D-learn cualificó 6/9 equipos frente a 7/9 de D-rule, y fue más lento en los equipos en los que ambos tuvieron éxito en la rama grande (+7,6 a +15 ticks). El propio autor describe la mejora como modesta y mixta, no garantizada.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; la red es un MLP de 31 → 128 → 64 → 1, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU es suficiente y la inferencia en CPU es viable con los pesos `.npz`.
- Cabe en GPU consumer: sí, en cualquier modelo (RTX 4090, RTX 3060, etc.) y en CPU.
- Opciones de despliegue: el checkpoint no es un paquete autónomo; requiere el simulador y el formato `LocalView`, con el cargador y la extracción de características del repositorio GitHub (`bc_agent.py`, `bc_features.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles; el autor solo reporta diferencias de ticks en simulación (+7,6 a +15 ticks en la rama grande para N0).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (equipos cualificados / 36) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| D-learn (este modelo) | MLP scorer de estaciones | No disponible | No aplica (31 features) | N0: 10, N2: 11, N4: 10, N5: 9 | MIT | Hugging Face + GitHub |
| D-BC (misma repo) | MLP scorer, behavior cloning | No disponible | No aplica (31 features) | No disponible en la información | MIT | Hugging Face + GitHub |
| D-rule | Controlador descentralizado basado en reglas | No aplica | No aplica | N0: 7, N2: 9, N4: 9, N5: 6 | No disponible | Repositorio GitHub |
| C9A-net | Baseline centralizado | No disponible | No aplica | N0: 25, N2: 0, N4: 0, N5: 23 | No disponible | Repositorio GitHub |

No se conocen otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente en un simulador de rejilla discreta; no hay validación en hardware real.
- Solo tres familias de mapas confirmatorias; el comportamiento fuera de N0, N2, N4 y N5 está sin probar.
- Flotas superiores a 50 robots no han sido evaluadas.
- Los checkpoints no son un paquete autónomo: dependen del formato `LocalView` del simulador y del código del repositorio GitHub.
- La mejora frente a D-rule es mixta: en N0 con 9 fixtures reservados D-learn cualifica 6/9 frente a 7/9 de D-rule, y es más lento (+7,6 a +15 ticks) en la rama grande.
- El experto centralizado usado para generar etiquetas se basa en EECBS (licencia de investigación de USC) y no está incluido en el repositorio; quien quiera reproducir el pipeline de etiquetado debe tener en cuenta esa licencia separada.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de generalización pobre fuera de la distribución de entrenamiento.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia para uso comercial: los pesos se publican bajo MIT; el uso del experto EECBS para generar nuevos datos está sujeto a su licencia de investigación de USC.

## Enlaces

- Hugging Face: https://huggingface.co/hhgbao/charging-mapf-d-learn
- Dataset: https://huggingface.co/datasets/hhgbao/charging-mapf-benchmark
- Código y benchmark: https://github.com/hhgbao/Multi-Agent-Path-Finding
