# chin1707/eee598-dsrl-agents

## Resumen

`chin1707/eee598-dsrl-agents` es una coleccion de 18 agentes de aprendizaje por refuerzo (SAC) entrenados mediante DSRL (diffusion steering via RL, Wagenmaker et al., CoRL 2025) para la tarea de insercion de cables del AI for Industry Challenge en el simulador Gazebo. No es un modelo de lenguaje: cada agente aprende a seleccionar el bloque de ruido de 30 × 20 (600 dimensiones) que alimenta a una politica base X-VLA congelada, de modo que la accion final es el bloque de ruido acotado en [−b, b]^600. Los pesos de la politica base no se modifican.

El artefacto es un resultado de proyecto de curso (EEE 598 AIC) y se distribuye como material de investigacion. Cada carpeta contiene `agent.pt` (actor, doble critico, criticos objetivo, estados del optimizador y log α) junto con el fichero `bound` que define la cota del ruido. La observacion combina el estado del robot con una estimacion del puerto basada en camara (45 dimensiones de observacion, 600 de accion); un paso de RL equivale a un chunk de accion de 1 s.

Su relevancia es acotada pero instructiva: documenta un intento de aplicar RL sobre una politica VLA congelada en un entorno simulado, y el propio autor advierte de que los aprendices SAC divergieron en todas las ejecuciones (la temperatura de entropia y los valores del critico crecieron muy por encima de la escala de recompensa). En la evaluacion emparejada y con semillas, ninguna comparacion preregistrada contra la base tiene un intervalo de confianza por encima de cero, y dos quedan por debajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Soft actor-critic (SAC) sobre politica base X-VLA congelada; actor y doble critico con observacion de 45 dimensiones y accion de 600 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; un paso de RL = un chunk de accion de 1 s) |
| Tipos de cuantizacion | no disponible (pesos en `agent.pt`, sin variantes GGUF u otras) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | no disponible |
| Formato de pesos | `agent.pt` (PyTorch) por agente, mas fichero `bound` con la cota de ruido |

## Arquitectura y entrenamiento

Cada agente es un aprendiz SAC que actua como capa de control sobre una politica base X-VLA congelada. La accion del agente es el bloque de ruido de 30 × 20 (600 valores) que la politica base consume para generar el chunk de accion de 1 s; la recompensa proviene del entorno de insercion de cables en Gazebo. El actor y los dos criticos se entrenan con estados del optimizador persistidos en `agent.pt`, junto con el parametro de temperatura de entropia (log α).

El entrenamiento se organizo en 15 rondas de 20 tableros aleatorios (semillas de tablero 30500–30514), con hasta 300 episodios por semilla; 8 de las 18 semillas terminaron entre 260 y 289 episodios. Se exploraron cuatro configuraciones: cota ±1.5 con recompensa original (6 semillas), cota ±1.5 con recompensa recomendada espejo del scorer (6 semillas), cota ±1.5 con recompensa recomendada y ajuste de entropia del paper DSRL (3 semillas) y cota ±5 con recompensa original (3 semillas). Los buffers de replay no se publican; solo son necesarios para la comprobacion de salud del SAC, y para evaluacion basta con un `buffer.npz` vacio porque el actor determinista nunca muestrea de el.

## Capacidades

- Control de ruido para una politica VLA congelada en una tarea de insercion de cables simulada en Gazebo.
- Seleccion determinista de accion en evaluacion (el actor no muestrea del buffer).
- Ejecucion por chunks de accion de 1 s, con una accion de 600 dimensiones por paso.
- Entrenamiento con recompensa original o con recompensa recomendada espejo del scorer.
- Configuraciones con distintas cotas de ruido (±1.5 y ±5) y ajuste de entropia.
- No soporta tool calling, agentes multi-paso, vision nativa propia ni capacidades multilingues; la vision entra solo a traves de la estimacion del puerto de la politica base.

## Casos de uso

- Investigacion en RL sobre politicas VLA congeladas: sirve como referencia reproducible de como se entrena un actor SAC que selecciona ruido para una politica base, con pesos y estados del optimizador publicados.
- Estudio de divergencia de SAC: los agentes permiten analizar por que la temperatura de entropia y los valores del critico crecen fuera de la escala de recompensa en todas las ejecuciones.
- Reproduccion de experimentos de curso: el codigo de la rama `dsrl-standalone` y estos agentes permiten repetir el pipeline de entrenamiento y evaluacion en Gazebo.
- Comparacion de esquemas de recompensa: las cuatro configuraciones (original, recomendada, con entropia del paper, cota ±5) permiten contrastar el efecto del diseno de recompensa en el aprendizaje.
- Evaluacion emparejada con semillas: util para metodologia de evaluacion de agentes RL frente a una base, dado que el autor reporta intervalos de confianza.
- Punto de partida para integrar DSRL en `rl/dsrl/` del repositorio `main`, segun la propuesta del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que, en la evaluacion emparejada con semillas, ninguna comparacion preregistrada contra la base tiene un intervalo de confianza por encima de cero y dos quedan por debajo (recompensa original y cota ±5); los resultados detallados se remiten al README del repositorio, seccion Results.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.5 GB y cada `agent.pt` contiene actor, doble critico, criticos objetivo, estados del optimizador y log α.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: carga de `agent.pt` con el loader del repositorio `dsrl-standalone`; evaluacion en Gazebo mediante `eval/run_eval.sh` de la version integrada, que genera un `buffer.npz` vacio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `chin1707/eee598-dsrl-agents` | 18 agentes SAC sobre X-VLA congelada | no disponible | no aplica | no disponible | Hugging Face, 0 descargas |
| `muhammad-ibraheem/aic-rl-agents` (`dsrl_xvla/`) | Primer agente DSRL del proyecto (Nov 15, ±1.5, recompensa original) | no disponible | no aplica | no disponible | Hugging Face |
| X-VLA base (`muhammad-ibraheem/xvla-aic-v4`) | Politica VLA base congelada | no disponible | no aplica | no disponible | Hugging Face |

## Limitaciones y advertencias

- Los aprendices SAC divergieron en todas las ejecuciones: la temperatura de entropia y los valores del critico crecieron muy por encima de la escala de recompensa.
- En la evaluacion emparejada con semillas, ninguna comparacion preregistrada contra la base tiene un intervalo de confianza por encima de cero; dos quedan por debajo (recompensa original y cota ±5).
- Son artefactos de investigacion de un proyecto de curso, no agentes listos para produccion.
- Los buffers de replay no se publican; solo son necesarios para la comprobacion de salud del SAC, pero impiden reproducir el entrenamiento completo tal cual.
- Licencia no disponible: no hay autorizacion explicita para uso comercial.
- El alcance es una unica tarea (insercion de cables en Gazebo) y un unico entorno simulado; no hay evidencia de transferencia a otros dominios.
- No es un modelo linguistico: no tiene capacidades de texto, codigo, matematicas ni multilingues.

## Enlaces

- Hugging Face: https://huggingface.co/chin1707/eee598-dsrl-agents
- Politica base X-VLA: https://huggingface.co/muhammad-ibraheem/xvla-aic-v4
- Primer agente DSRL del proyecto: https://huggingface.co/muhammad-ibraheem/aic-rl-agents
- Codigo de entrenamiento y evaluacion (rama `dsrl-standalone`): https://github.com/ibraheem-111/eee598-aic/tree/dsrl-standalone
- Resultados del proyecto: https://github.com/ibraheem-111/eee598-aic/blob/dsrl-standalone/README.md#results
- AI for Industry Challenge: https://www.intrinsic.ai/events/ai-for-industry-challenge
