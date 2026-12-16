# CheonggyeRoad/cgc-autonomous-driving-pure-ppo

## Resumen

`cgc-autonomous-driving-pure-ppo` es un modelo de aprendizaje por refuerzo (reinforcement learning) desarrollado por CheonggyeRoad para conduccion autonoma de autobuses urbanos en un entorno simulado con SUMO. Se trata de una politica entrenada con PPO puro (on-policy, sin reglas externas, sin shield de seguridad y sin datos de demostracion de expertos) unicamente mediante diseno de funcion de recompensa, observaciones y curriculo. El modelo se publica como checkpoint de PyTorch bajo licencia MIT.

La arquitectura es un `HybridActorCritic` basado en MLP de 256x256 que emite simultaneamente una distribucion normal continua para aceleracion/desaceleracion longitudinal y una probabilidad discreta para cambio de carril. El entrenamiento se estructuro en cinco etapas de curriculo (parada en zona de 15 m durante 10 s, semaforos, incorporacion lateral, zona escolar a 20 km/h y conduccion con observacion parcial POMDP).

El modelo es relevante como referencia negativa y de analisis: documenta de forma transparente las limitaciones estructurales de PPO puro en entornos de conduccion urbana complejos (eventos dispersos, conflicto entre recompensas, control de precision en casos limite y olvido catastrofico entre etapas de curriculo). El propio autor indica que este modelo fue superado por un enfoque posterior Teacher-Student con imitacion (`bc_ppo`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HybridActorCritic (MLP 256x256, salida continua normal + salida discreta de cambio de carril) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; politica RL sobre observaciones del entorno) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (checkpoints `.pt`) |

## Arquitectura y entrenamiento

El modelo implementa un `HybridActorCritic` con redes MLP de 256x256 que produce dos cabezas de accion: una distribucion normal para el control longitudinal continuo (aceleracion y frenado) y una distribucion categorica para la decision discreta de cambio de carril. El entrenamiento es PPO puro on-policy, sin reglas heuristicas codificadas, sin shield de seguridad y sin demostraciones expertas; toda la senal de aprendizaje proviene de recompensas densas disenadas manualmente sobre el entorno de simulacion SUMO.

El curriculo se divide en cinco etapas: Stage 1 (conduccion basica y parada de 10 s en zona de 15 m), Stage 2 (reconocimiento de semaforos rojo y amarillo y respeto de la linea de parada), Stage 3 (incorporacion lateral en `bs_02`, Cheonggye 1-ga y Gwanggyo), Stage 4 (limite de 20 km/h en zona escolar) y Stage 5 (conduccion con observacion parcial POMDP por limitacion sensorial). No se documenta el numero total de tokens ni de pasos de entrenamiento agregado; los checkpoints citados oscilan entre 200k y 700k pasos por etapa.

## Capacidades

- Control longitudinal continuo (aceleracion y frenado) y decision discreta de cambio de carril en simulacion SUMO.
- Conduccion basica con mantenimiento de carril y regulacion de velocidad.
- Deteccion de semaforo rojo y amarillo y respeto de linea de parada (con violaciones frecuentes en zona de dilema).
- Parada en zona de autobus de 15 m durante 10 s (aprendida solo en etapas avanzadas tras rediseno de recompensa).
- Incorporacion lateral y cambio de carril en entornos con trafico lateral.
- Respeto de limite de velocidad en zona escolar (20 km/h), con convergencia imprecisa.
- Operacion con observacion parcial (POMDP) en Stage 5.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingues ni vision/audio; no es un modelo de lenguaje.

## Casos de uso

- Investigacion en aprendizaje por refuerzo para conduccion autonoma: servir como linea base reproducible de PPO puro sobre SUMO para comparar frente a enfoques con shield, reglas o imitacion, dado que el autor documenta explicitamente sus fallos y metricas por etapa.
- Analisis de diseno de funciones de recompensa: el modelo y su model card permiten estudiar empíricamente el trade-off entre recompensa de eficiencia (velocidad, tiempo de completado) y recompensa de seguridad (parada, semaforo, zona escolar), util para calibrar pesos en nuevos experimentos.
- Estudio de olvido catastrofico en curriculos RL: los checkpoints por etapa (Stage 1 a Stage 5) permiten medir degradacion de habilidades previas al avanzar de fase y disenar estrategias de replay o regularizacion.
- Evaluacion de exploracion en eventos dispersos: util como caso de estudio de por que PPO on-policy falla cuando la fraccion de timesteps relevantes (parada en zona, zona de dilema) es inferior al 1 %, y como motivacion para metodos con demostraciones o recompensas conformadas.
- Simulacion de politicas de autobus urbano en SUMO para pruebas de estres: permite ejecutar rollouts con trafico lateral, semaforos y zonas escolares para identificar modos de fallo (colisiones laterales, violaciones de linea de parada) antes de pasar a un modelo Teacher-Student.
- Docencia y formacion en RL aplicado: ejemplo completo y abierto (MIT) de pipeline PPO con curriculo, espacio de acciones hibrido y evaluacion por etapas, adecuado para cursos de aprendizaje por refuerzo.

## Benchmarks y rendimiento

Resultados cualitativos y tasas de fallo reportados por el autor por etapa (no se publican benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo):

| Etapa | Checkpoint ejemplo | Resultado observado |
|---|---|---|
| Stage 1 | `cgc_stage1_300k`, `cgc_stage1_real_300k` | Tasa de completado 0 % y colisiones 40-95 % antes del rediseno de recompensa; tras rediseno se aprende conduccion basica y parada |
| Stage 2 | `cgc_stage2_200k`, `cgc_stage2_brake_200k`, `cgc_stage2_overnight_500k` | Violaciones frecuentes de semaforo rojo en zona de dilema; muestras de frenado representan menos del 1 % de los pasos |
| Stage 3-4 | `cgc_v1_300k_s0`, `cgc_v1_resume_700k` | Colisiones con trafico lateral al esperar cambio de carril en `bs_02` y timeouts; frenado brusco impreciso antes de zona escolar |

No se han publicado resultados de benchmarks numericos adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de decenas de MB, dado que la politica es un MLP 256x256; no se dispone de medicion exacta.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente para entrenamiento e inferencia; para entrenamiento PPO con multiples entornos SUMO en paralelo se recomienda RTX 4090, A100 o H100.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 4 GB de VRAM, e incluso en CPU para inferencia.
- Opciones de despliegue: carga directa de checkpoints `.pt` con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo). El entorno de simulacion requiere SUMO.
- Latencia y throughput estimados: no disponibles; dependen principalmente del coste de la simulacion SUMO, no de la red neuronal.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `cgc-autonomous-driving-pure-ppo` | PPO puro on-policy, MLP 256x256 | no disponible | no aplica | Limitado: colisiones 40-95 % en Stage 1 inicial, violaciones de semaforo y timeouts en etapas avanzadas | MIT | Hugging Face |
| `cgc-autonomous-driving-bc-ppo` (CheonggyeRoad) | Teacher-Student con BC/DAgger y KL-PPO | no disponible | no aplica | No disponible en esta ficha; el autor lo presenta como superador del modelo pure-ppo | no disponible | Hugging Face |
| Politicas RL con shield o reglas heuristicas para SUMO | Hibrido RL + reglas | no disponible | no aplica | No disponible | variable | no disponible |

No se dispone de datos numericos de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el modelo opera en simulacion SUMO, por lo que su comportamiento no se ha validado en entornos reales ni con distribuciones de trafico distintas a las del entrenamiento.
- Riesgo de alucinacion: no aplica en sentido estricto (no es un modelo generativo de lenguaje), pero si existe riesgo de politicas erroneas por sobreajuste al curriculo y a la funcion de recompensa.
- Limitaciones de contexto o idioma: no aplica idioma; el modelo depende de la representacion de observaciones definida en el entorno y no generaliza fuera de ella.
- Restricciones de licencia: MIT permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo no esta validado para uso en vehiculos reales.
- Caveats para produccion: el autor documenta explicitamente cuatro limitaciones estructurales: exploracion insuficiente en eventos dispersos, conflicto entre recompensas de eficiencia y seguridad, control impreciso en casos limite (cambios de carril con trafico lateral, linea de parada a 2,5 m) y olvido catastrofico entre etapas de curriculo con alta varianza entre semillas. No se recomienda su uso directo en produccion; el propio autor indica que la linea correcta es el enfoque Teacher-Student (`bc_ppo`).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano reportado es 0.0 GB, lo que sugiere que los checkpoints pueden no estar subidos o son de muy pequeno tamano; conviene verificar la disponibilidad real de los pesos antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/CheonggyeRoad/cgc-autonomous-driving-pure-ppo
- Modelo posterior (Teacher-Student / Imitation Learning): https://huggingface.co/CheonggyeRoad/cgc-autonomous-driving-bc-ppo/blob/main/step250k.pt
