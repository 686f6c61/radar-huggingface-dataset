# ManuelBoissiere/lerobot-jepa-gramreg-v02

## Resumen

JEPAGramRegPolicy v0.2.0 es un checkpoint preentrenado para LeRobot que implementa una política de robótica basada en un world model con filtrado por gramiano de controlabilidad transitiva de contacto (U_world = U_ctrl + U_ctc). Lo desarrolla ManuelBoissiere y se distribuye bajo licencia MIT con el identificador `jepa_gramreg` dentro del ecosistema LeRobot. El modelo resuelve el problema de generalización cero-shot bajo cambios de dominio (domain shifts) en manipulación robótica, un escenario donde políticas clásicas como ACT o DiffusionPolicy caen por debajo del 5% de éxito.

La propuesta combina un world model JEPA con un mecanismo de flow matching para generar chunks de acciones condicionados por U_world, y opcionalmente un planificador jerárquico de subobjetivos Voronoi (HierarchicalGramianPlanner, H-JEPA). El checkpoint tiene 325.264 parámetros totales, lo que lo sitúa en la categoría de modelos ligeros orientados a control, no a generación de lenguaje. Su relevancia actual radica en que demuestra mejoras sustanciales de robustez frente a políticas de imitación estándar en benchmarks de manipulación con perturbaciones, respaldado por 14 teoremas verificados en Lean 4.36.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política robótica JEPA con world model filtrado por gramiano de controlabilidad y flow matching para action chunking; planificador jerárquico opcional H-JEPA |
| Parametros totales | 325.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura combina tres componentes: un world model JEPA con filtrado por gramiano de controlabilidad transitiva de contacto (`U_world = U_ctrl + U_ctc`), un mecanismo de flow matching antipodal Heun para generar chunks de acciones condicionados por `U_world` (`chunk_head_type="flow_matching"`), y un planificador jerárquico opcional (`HierarchicalGramianPlanner`, H-JEPA) que dirige subobjetivos Voronoi. El modo `gramreg_mode="auto"` activa un fallback cuando no hay contacto, lo que permite operar en fases de aproximación sin señal de contacto.

El entrenamiento se apoya en el ecosistema LeRobot y se evalúa sobre benchmarks de manipulación con cambios de dominio (RoboWild) y un brazo robótico articulado de 6 grados de libertad en MuJoCo 4.2.0. La librería subyacente `jepa-gramreg v1.2.0` está respaldada por 14 teoremas verificados en Lean 4.36.0 sin `sorry`, lo que aporta garantías formales sobre propiedades del filtrado gramiano. No se dispone de información sobre el número de tokens, composición del dataset ni si hubo RLHF o DPO, ya que no es un modelo de lenguaje.

## Capacidades

- Generación de chunks de acciones para control robótico mediante flow matching condicionado por el world model.
- Filtrado de representaciones mediante gramiano de controlabilidad transitiva de contacto (`U_world = U_ctrl + U_ctc`).
- Fallback automático sin contacto (`gramreg_mode="auto"`) para fases de aproximación.
- Planificación jerárquica opcional de subobjetivos Voronoi mediante `HierarchicalGramianPlanner` (H-JEPA).
- Descubrimiento no supervisado del rango causal del world model (rango exacto 2+2=4 en el benchmark 1A sobre 5/5 semillas).
- Recarga determinista del checkpoint con paridad exacta (`from_pretrained` max abs action delta = 0.00e+00).
- Integración nativa con LeRobot (`policy.type=jepa_gramreg`).
- No dispone de capacidades de generación de texto, visión general, tool calling, agentes conversacionales ni multilingüismo.

## Casos de uso

- Manipulación robótica cero-shot bajo cambios de dominio: el modelo mantiene un 40,4% ± 7,6% de éxito en RoboWild 4-Shift frente al 1,7% de DiffusionPolicy, lo que lo hace adecuado para entornos donde las condiciones de entrenamiento no coinciden con las de despliegue.
- Control de brazos articulados en simulación MuJoCo: se integra como política en tareas de 6-DoF con perturbaciones, alcanzando el 10,0% ± 6,2% de éxito en el benchmark 1B frente al 1,7% de DiffusionPolicy.
- Navegación con obstáculos rígidos (puck-detour): el planificador H-GramReg permite rodear barreras rígidas en tareas de empuje, útil en entornos con colisiones.
- Investigación en world models y control: el modelo sirve como referencia para validar técnicas de filtrado gramiano y flow matching en robótica, con teoremas formales en Lean 4 que respaldan las propiedades del filtrado.
- Prototipado rápido en LeRobot: al ser un checkpoint ligero (325.264 parámetros) y con integración directa (`JEPAGramRegPolicy.from_pretrained`), permite iterar en pipelines de investigación sin infraestructura pesada.
- Evaluación comparativa de políticas de imitación: se puede usar como baseline fuerte frente a ACT y DiffusionPolicy en benchmarks de manipulación con domain shift.
- Despliegue en entornos con recursos limitados: el tamaño reducido del modelo permite ejecutarlo en GPUs de consumo (la evaluación reportada se hizo en RTX 3090).

## Benchmarks y rendimiento

Evaluación con 5 semillas (11, 23, 37, 53, 71) en RTX 3090, zero-shot con Full RoboWild:

| Benchmark | ACTPolicy | DiffusionPolicy | JEPAGramReg v0.1.0 | JEPAGramReg v0.2.0 |
|---|---|---|---|---|
| 1A. RoboWild 4-Shift Manipulation | 2,1% ± 3,2% | 1,7% ± 1,6% | 30,0% ± 13,8% | 40,4% ± 7,6% (1,8% nuisance) |
| 1B. 3D MuJoCo 4.2.0 6-DoF Robot Arm | 3,3% ± 4,1% | 1,7% ± 3,3% | n/a (LeWM: 5,8%) | 10,0% ± 6,2% (#1 completion) |

Datos adicionales reportados: paridad de recarga del checkpoint con delta máximo absoluto de acción 0,00e+00; rango causal descubierto en 1A exactamente 2+2=4 (2D gripper + 2D puck) en 5/5 semillas sin supervisión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 325.264 parámetros el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: la evaluación oficial se realizó en RTX 3090; por tamaño, cabe en RTX 4090, RTX 3080, RTX 3060 y GPUs de gama media.
- Cabe en consumer GPU: sí, sin restricciones aparentes por tamaño de pesos.
- Opciones de despliegue: LeRobot (`JEPAGramRegPolicy.from_pretrained`), con plugin `lerobot-policy-jepa-gramreg>=0.2.0`; no se reportan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento 1A (RoboWild 4-Shift) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JEPAGramRegPolicy v0.2.0 | 325.264 | no disponible | 40,4% ± 7,6% | MIT | Hugging Face + LeRobot |
| ACTPolicy (oficial) | no disponible | no disponible | 2,1% ± 3,2% | no disponible | LeRobot |
| DiffusionPolicy (oficial) | no disponible | no disponible | 1,7% ± 1,6% | no disponible | LeRobot |
| JEPAGramReg v0.1.0 | no disponible | no disponible | 30,0% ± 13,8% | MIT | Hugging Face |
| LeWM | no disponible | no disponible | 5,8% (benchmark 1B) | no disponible | no disponible |

## Limitaciones y advertencias

- El rendimiento absoluto en 1B (10,0% ± 6,2%) sigue siendo bajo en términos absolutos, aunque supera a las alternativas evaluadas.
- El benchmark 1A reporta un 1,8% de "nuisance", es decir, cierta sensibilidad a factores no relevantes.
- No hay información sobre sesgos, ya que no es un modelo de lenguaje ni de visión general.
- Riesgo de alucinación no aplica en el sentido habitual; el riesgo relevante es el fallo de la política en escenarios fuera de la distribución de entrenamiento.
- La licencia MIT permite uso comercial, pero no se documentan restricciones adicionales ni garantías de seguridad en entornos físicos reales.
- El modelo está orientado exclusivamente a robótica y depende del ecosistema LeRobot y del plugin `lerobot-policy-jepa-gramreg`; no es un modelo de propósito general.
- No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni sobre el proceso de entrenamiento (RLHF/DPO no aplican).
- Las métricas reportadas provienen del propio autor y no de una evaluación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ManuelBoissiere/lerobot-jepa-gramreg-v02
- Repositorio del plugin LeRobot: https://github.com/TPFLegionaire/lerobot_policy_jepa_gramreg
- Librería core y pruebas Lean 4.36.0: https://github.com/TPFLegionaire/jepa-gramre
- Hugging Face Space interactivo: https://huggingface.co/spaces/ManuelBoissiere/jepa-gramreg
- Paper 1 (Zenodo): https://doi.org/10.5281/zenodo.25316851
- Paper 2 (Zenodo): https://doi.org/10.5281/zenodo.25464878
