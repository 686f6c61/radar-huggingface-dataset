# Kevinnieto0001/autonomous-rally-ppo

## Resumen

`autonomous-rally-ppo` es un agente de aprendizaje por refuerzo entrenado con PPO (Proximal Policy Optimization) mediante la librería Stable-Baselines3 sobre un entorno propio de conducción autónoma denominado `AutonomousRally-v0`. Lo desarrolla el usuario Kevinnieto0001 como proyecto final de MLOps de la Universidad Externado de Colombia. El agente debe completar una vuelta a un circuito de 1 048,6 m inspirado en Mónaco, pasando seis checkpoints en orden, en condiciones de seco, lluvia y perturbaciones de sensores y de pista.

No es un modelo de lenguaje ni un transformer generativo: es una política neuronal que mapea una observación de 24 valores a una acción de control continua. Su relevancia es metodológica, no de escala: documenta un pipeline completo de MLOps (entrenamiento en GitHub Actions, versionado con etiquetas de git, registro de runs en MLflow, hash SHA-256 de los pesos y un test reservado de 100 semillas ejecutado una sola vez). La versión publicada como recomendada es `ppo-modelo-v6-pistas-s1`, que se entrenó en tres pistas (Mónaco, Bosque y Puerto) para evitar el sobreajuste a un único trazado.

El repositorio ocupa 0,0 GB, acumula 44 descargas y no declara licencia ni idiomas, algo coherente con un artefacto de política de control y no con un modelo multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de aprendizaje por refuerzo (PPO, Stable-Baselines3); topología de la red no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; observación de 24 valores por paso |
| Tipos de cuantizacion | no disponible (pesos en `modelo.zip` de Stable-Baselines3, sin variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | `modelo.zip` (serialización de Stable-Baselines3); SHA-256 `1f68d191777373d5811c205ce23650558dd0cf2ac55d6fd50156be20c1c94edf` |
| Version | `ppo-modelo-v6-pistas-s1` (etiqueta de git `modelo-v6-pistas-s1`) |
| Entorno | `AutonomousRally-v0` versión `0.4-monaco-configurable` |
| Semilla | 1 |
| Commit | `a193a45805a863c199eddcca7b1cbcb54b86042a` |
| Run de MLflow | `65771e5dc18146f9ac59caaf44214212` |

## Arquitectura y entrenamiento

El agente sigue el esquema actor-crítico de PPO implementado en Stable-Baselines3, con una política que consume una observación de 24 valores y emite acciones de control del vehículo en el entorno Gymnasium `AutonomousRally-v0` (versión `0.4-monaco-configurable`). El número de capas y de neuronas de la red no se detalla en la información disponible.

El entrenamiento combina dos fases: imitación con un piloto maestro mediante DAgger y posterior optimización con PPO sobre tres pistas (Mónaco, Bosque y Puerto), con dominio aleatorio y ruido en los sensores. El proceso se ejecutó en GitHub Actions con la semilla 1 y quedó registrado en MLflow. Esta versión sustituye a `ppo-modelo-v5-s1`, que se conserva con la etiqueta `v5-s1` para hacer rollback. La innovación destacable no es algorítmica sino de ingeniería: trazabilidad completa del artefacto (hash del `.zip`, commit, run de MLflow) y evaluación sobre un conjunto de semillas reservado y no filtrado.

## Capacidades

- Control continuo de un vehículo en un circuito de rally simulado de 1 048,6 m con seis checkpoints obligatorios en orden.
- Conducción robusta en seco, mojado, llovizna, casi seco, diluvio y en el límite de lluvia.
- Adaptación a variaciones de agarre, de anchura de pista (angosta y ancha) y de salida torcida.
- Tolerancia a ruido en sensores y a sensores cortos o largos.
- Generalización a condiciones de vehículo lento y de vehículo rápido con lluvia.
- Entrenamiento multi-pista para reducir la memorización de un único trazado.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües: es una política de control, no un modelo generativo.

## Casos de uso

- Simulación de conducción autónoma en investigación: sirve como línea base reproducible de PPO sobre un entorno Gymnasium propio, con pesos verificables por hash y un run de MLflow asociado, lo que permite repetir experimentos y comparar variantes.
- Docencia de MLOps: el repositorio documenta el ciclo completo (entrenamiento en CI, versionado con etiquetas de git, registro de experimentos y test reservado), por lo que es útil como plantilla de asignatura para proyectos de refuerzo.
- Evaluación de robustez frente a dominio aleatorio: el conjunto de 19 pruebas extremas (lluvia, ruido, anchura de pista, salida torcida) permite medir la degradación de una política ante perturbaciones sistemáticas.
- Pruebas de regresión de entornos de simulación: al fijar el SHA-256 del modelo y la versión `0.4-monaco-configurable` del entorno, se puede detectar si un cambio en el simulador rompe el comportamiento del agente.
- Comparación de algoritmos de RL: la etiqueta `v5-s1` disponible para rollback permite contrastar dos políticas del mismo autor y medir el intercambio entre velocidad (68,6 s en seco en v5) y robustez (80,4 s en v6).
- Generación de datos sintéticos de trayectorias: las vueltas completadas al 100 % en las 21 condiciones documentadas pueden emplearse como referencia para entrenar o validar otros controladores.
- Demostración de despliegue de políticas en pipelines: la carga vía `hf_hub_download` con revisión fijada encaja en flujos de integración que necesitan artefactos inmutables.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre el test reservado de 100 semillas de `AutonomousRally-v0` 0.4. Todos los promedios de las 19 pruebas extremas alcanzan el 100 % de vueltas completas.

| Condición | Vueltas | Tiempo mediano |
|---|---|---|
| Seco | 100 % | 80,4 s |
| Mojado | 100 % | 104,8 s |
| Llovizna | 100 % | 105,2 s |
| Casi seco | 100 % | 105,7 s |
| Más agarre | 100 % | 79,5 s |
| Salida torcida | 100 % | 80,5 s |
| Salida torcida con lluvia | 100 % | 104,8 s |
| Sensores con ruido | 100 % | 81,0 s |
| Sensores con ruido y lluvia | 100 % | 105,8 s |
| Diluvio | 100 % | 105,5 s |
| Límite de lluvia | 100 % | 80,9 s |
| Pista angosta | 100 % | 80,8 s |
| Pista angosta con lluvia | 100 % | 106,1 s |
| Pista ancha | 100 % | 80,9 s |
| Pista ancha con lluvia | 100 % | 104,2 s |
| Sensores cortos | 100 % | 81,6 s |
| Sensores cortos con lluvia | 100 % | 104,4 s |
| Sensores largos | 100 % | 81,5 s |
| Sensores largos con lluvia | 100 % | 105,2 s |
| Coche lento | 100 % | 92,5 s |
| Coche rápido con lluvia | 100 % | 103,8 s |

Comparación interna declarada: la v6 semilla 1 es 11,8 s más lenta en seco que la v5 semilla 1 (80,4 s frente a 68,6 s), a cambio de robustez y de generalización a pistas nuevas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; al tratarse de una política MLP sobre 24 entradas, el artefacto `modelo.zip` es de tamaño reducido y cabe holgadamente en cualquier GPU consumer, e incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con soporte de PyTorch sirve, y para inferencia en tiempo real de un solo agente una RTX 3060 o superior es más que suficiente.
- Cabe en GPU consumer: sí, con amplio margen; también en CPU para evaluación por lotes.
- Opciones de despliegue: Stable-Baselines3 con PyTorch, carga vía `hf_hub_download` fijando la revisión (`v5-s1` en el ejemplo de la model card), y el paquete `rally` del repositorio para registrar el entorno Gymnasium. No hay soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput estimados: no disponibles de forma oficial; los tiempos de vuelta reportados (80,4 s en seco) corresponden a la simulación, no a la latencia de inferencia.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de otros autores en la información proporcionada. La única comparación posible es interna, con la versión anterior del mismo autor:

| Modelo | Algoritmo | Pistas de entrenamiento | Vueltas en seco | Tiempo mediano en seco | Robustez ante lluvia y ruido | Licencia |
|---|---|---|---|---|---|---|
| `ppo-modelo-v6-pistas-s1` | PPO + DAgger | Mónaco, Bosque y Puerto | 100 % | 80,4 s | 100 % en las 19 pruebas extremas | no disponible |
| `ppo-modelo-v5-s1` | PPO + DAgger | no disponible | no disponible | 68,6 s | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia no está declarada: no hay autorización explícita para uso comercial ni para redistribución, por lo que en producción habría que contactar con el autor.
- Los resultados del test reservado los declara el propio autor y figuran como no verificados en el model-index; no hay evaluación independiente.
- La pista reservada (la Sierra) ya se usó con la semilla 0 de la v6; esta semilla no se ha probado en un trazado que el modelo no haya visto nunca, lo que limita las conclusiones sobre generalización real.
- El modelo es sensible al entorno: requiere la versión `0.4-monaco-configurable` de `AutonomousRally-v0` y el paquete `rally` del repositorio; cambios en el simulador pueden invalidar el comportamiento.
- La observación es de solo 24 valores y el dominio es un simulador propio, no un coche real ni un benchmark estándar de conducción autónoma; la transferencia a otros simuladores o a hardware físico no está demostrada.
- No procesa lenguaje natural ni soporta tool calling, por lo que no encaja en arquitecturas de agentes basadas en LLM.
- El equilibrio velocidad-robustez es explícito: la v6 es 11,8 s más lenta en seco que la v5, de modo que no es la opción adecuada si el objetivo es minimizar tiempo de vuelta.
- Riesgo de sobreajuste a las condiciones de dominio aleatorio usadas en entrenamiento (ruido de sensores, anchuras de pista y agarre); no hay datos sobre comportamientos fuera de ese rango.
- No se documentan sesgos en el sentido de modelos de lenguaje, pero sí un sesgo de diseño hacia el circuito de Mónaco y sus variantes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kevinnieto0001/autonomous-rally-ppo
- Código y paquete `rally`: https://github.com/melo11miguel/defiende-el-servidor
- Stable-Baselines3: no disponible en la información proporcionada
- Gymnasium: no disponible en la información proporcionada
- Run de MLflow: `65771e5dc18146f9ac59caaf44214212` (identificador, sin URL pública en la información disponible)
- Paper o blog del autor: no disponible
