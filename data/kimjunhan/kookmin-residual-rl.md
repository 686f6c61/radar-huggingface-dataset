# kimjunhan/kookmin-residual-rl

## Resumen

Kookmin campus residual-RL es una coleccion de checkpoints de aprendizaje por refuerzo (RL) publicada por el usuario kimjunhan bajo el identificador `kimjunhan/kookmin-residual-rl`. No se trata de un modelo de lenguaje, sino de politicas residuales entrenadas con PPO, SAC y α-RPO que se superponen a un controlador base PID para la conduccion autonoma en ocho escenarios de campus: peatones y bicicletas ocluidos, scooters que se cruzan, peatones que irrumpen, motocicletas, obras, cierre de carril y paso junto a coches aparcados.

El paquete se distribuye como artefactos de Stable-Baselines3 (ficheros `model.zip` junto con `eval.json` y `train_log.json`) y esta pensado para reproduccion e investigacion en seguridad de politicas de conduccion. La variante recomendada combina la politica residual con un planificador hibrido basado en reglas (zona de obras, limite de velocidad por oclusion y escudo de borde de carretera), alcanzando un 91,2 % de exito en bucle cerrado sobre CARLA con solo un 1,2 % de colisiones.

La relevancia actual reside en su enfoque de RL seguro (safe RL): incorpora costes lagrangianos basados en tiempo hasta colision (TTC) y en la regla RSS, ademas de un modelo de error de percepcion inspirado en HiP-AD, lo que permite evaluar la robustez frente a fallos sensoriales realistas. El repositorio ocupa 0,1 GB y acumula 1519 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politicas residuales (PPO, SAC, α-RPO) sobre controlador base PID; red neuronal de politica SB3 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoints `.zip` de Stable-Baselines3, sin cuantizacion publicada) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.zip` (Stable-Baselines3), con `eval.json` y `train_log.json` asociados |

## Arquitectura y entrenamiento

La arquitectura combina un controlador base PID con una politica residual aprendida que corrige la accion del PID. Se entrenaron variantes con PPO, SAC y α-RPO usando Stable-Baselines3 2.3.2 y Gymnasium 0.29.1 sobre un entorno propio (`rl/scenario_env.py`). El entrenamiento principal (reward v6) se ejecuto durante 1,5 millones de pasos por variante y semilla, con 5 semillas para `ppo`, 3 para `ppo+lag` y 3 para `ppo+occl+rlag`. La comparacion de algoritmos se realizo con reward v5 en `rl/runs_v5/`.

La innovacion tecnica clave es la incorporacion de restricciones de seguridad mediante PPO-Lagrangian con coste basado en TTC (presupuesto 2), la adicion de caracteristicas de oclusion, un coste RSS para trafico en sentido contrario y un presupuesto normalizado por referencia. La variante de despliegue recomendada anade aleatorizacion de direccion (ganancia de direccion 0,75–1,0 y retardo 0–0,15 s), modelo de error de percepcion (latencia 0,1 s, fallos correlacionados temporalmente dependientes de distancia, ruido de rango del 2 % y ruido lateral de 0,15 m), ajuste fino desde la ejecucion `road` y un planificador hibrido con reglas expertas en `rl/expert.py`.

## Capacidades

- Conduccion autonoma en 8 escenarios de campus: peaton/bici ocluido, scooter que se cruza, peaton que irrumpe, motocicleta cruzando, obras, cierre de carril y paso junto a coche aparcado.
- Politica residual que corrige un controlador PID base en modo `residual`.
- Seguridad restringida mediante PPO-Lagrangian con coste TTC y coste RSS.
- Manejo de oclusiones explicitas mediante caracteristicas de oclusion (`occl=True`).
- Robustez a errores de percepcion mediante modelo de error configurable (`perc=True`).
- Planificador hibrido con reglas expertas (zona de obras, limite de velocidad por oclusion, escudo de borde de carretera).
- Deteccion de conos asumida a 30 m mediante fusion LiDAR (`det_cone=30`).
- No soporta tool calling, agentes linguisticos ni capacidades multilingues.

## Casos de uso

- Investigacion en RL seguro: comparar PPO frente a PPO-Lagrangian y α-RPO en escenarios de riesgo, usando los checkpoints y los `eval.json` para reproducir las tasas de exito y colision publicadas.
- Validacion en simulador CARLA: desplegar la configuracion hibrida (`ppo+dr+ft+occl+perc+post+rlag+road_s0/s4` + planificador experto) sobre el mundo 3D de Kookmin para medir robustez en bucle cerrado con 3 rutas, 8 escenarios y 5 episodios.
- Estudio de robustez perceptiva: evaluar como degrada el rendimiento al introducir latencia de 0,1 s, ruido de rango del 2 % y ruido lateral de 0,15 m, util para disenar requisitos de sensores.
- Desarrollo de escudos de seguridad: reutilizar el escudo de borde de carretera y el limite de velocidad por oclusion como capas de seguridad deterministas sobre politicas aprendidas.
- Benchmarking de algoritmos RL: usar `rl/runs_v5/` para comparar PPO, SAC y α-RPO bajo el mismo entorno y reward v5.
- Formacion y docencia: emplear el entorno `scenario_env.py` y `train_compare.py` como base para practicas de RL con restricciones en conduccion autonoma.
- Pruebas de integracion con planificadores: combinar la politica residual con planificadores basados en reglas (`Hybrid`) para evaluar la mejora de exito del 49,4 % al 91,2 % en CARLA.

## Benchmarks y rendimiento

Resultados en el entorno propio (reward v6, 1,5 M pasos):

| Variante | Modulos | Semillas | Exito | Colision |
|---|---|---|---|---|
| `ppo` | PPO residual | 5 | 53,4 % | 2,3 % |
| `ppo+lag` | + PPO-Lagrangian (coste TTC, presupuesto 2) | 3 | 67,3 % | 2,0 % |
| `ppo+occl+rlag` | + caracteristicas de oclusion + coste RSS + presupuesto normalizado | 3 | 68,2 % | 1,6 % |

Resultados en bucle cerrado CARLA (3 rutas x 8 escenarios x 5 episodios, semillas reservadas, con modelo de error de percepcion tipo HiP-AD):

| Configuracion | Exito CARLA | Colision |
|---|---|---|
| Controlador base PID | 45,8 % | 33,3 % |
| `ppo+occl+post+rlag` (original, sin bordillos) | 49,4 % | 2,2 % |
| `ppo+dr+occl+post+rlag+road` (borde de carretera + aleatorizacion de direccion) | 70,3 % | 1,4 % |
| Hibrido: `ppo+dr+ft+occl+perc+post+rlag+road_s0/s4` + planificador de obras + limite por oclusion + escudo de borde | 91,2 % (s0 92,5; s4 90,0) | 1,2 % |

## Requisitos de hardware

- No se especifican requisitos de GPU en la informacion disponible; los checkpoints son ligeros (repositorio de 0,1 GB) y corresponden a politicas SB3 de pequeno tamano.
- Inferencia viable en CPU para la politica residual; el cuello de botella es el simulador (CARLA) y el controlador PID.
- Para entrenamiento se recomienda GPU (no se especifica modelo concreto); Stable-Baselines3 funciona en CPU y GPU.
- Despliegue mediante la libreria `stable-baselines3` cargando `model.zip`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput no disponibles; la latencia del modelo de percepcion simulado es de 0,1 s.
- Para evaluacion en CARLA se requiere el mundo 3D de Kookmin y el modelo de error de percepcion descrito.

## Comparativa con modelos similares

| Modelo | Tipo | Escenarios | Exito | Colision | Licencia |
|---|---|---|---|---|---|
| Kookmin residual-RL (hibrido) | RL residual + planificador | 8 campus | 91,2 % (CARLA) | 1,2 % | Apache-2.0 |
| Kookmin residual-RL (`ppo+occl+rlag`) | RL residual | 8 campus | 68,2 % (entorno propio) | 1,6 % | Apache-2.0 |
| Kookmin residual-RL (`ppo`) | RL residual | 8 campus | 53,4 % (entorno propio) | 2,3 % | Apache-2.0 |

No se dispone de comparaciones con otros modelos o repositorios de RL para conduccion autonoma en la informacion proporcionada; no disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni capacidades multilingues.
- Resultados dependientes del simulador: las metricas de exito y colision se obtuvieron en el entorno propio y en CARLA con el mundo de Kookmin; la transferencia a otros mapas o vehiculos no esta validada.
- El modelo de percepcion es simulado (latencia, ruido y fallos correlacionados); el rendimiento con sensores reales no esta verificado.
- La deteccion de conos asume fusion LiDAR a 30 m; sin esa condicion el planificador de obras puede degradarse.
- Las ejecuciones antiguas de α-RPO, lag y curriculum afectadas por un bug de `set_attr` de SB3 quedaron excluidas, por lo que no hay resultados validos de α-RPO en el paquete.
- Riesgo de alucinacion no aplica; el riesgo principal es de colision o decision insegura en escenarios no cubiertos por el entrenamiento.
- Licencia Apache-2.0 permite uso comercial, pero no se ofrece garantia ni soporte; el autor no documenta sesgos ni evaluaciones de seguridad independientes.
- El repositorio tiene 0 likes y no se han publicado revisiones por pares en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/kimjunhan/kookmin-residual-rl
- Repositorio de codigo de entorno y entrenamiento: GitHub `rl/scenario_env.py`, `rl/train_compare.py` (referenciado en la model card; URL completa no disponible)
- Planificador hibrido: `rl/expert.py` (referenciado en la model card)
- Resultados por escenario: `hybrid_eval_c30_perc_cap.json` y repositorio de dataset `experiments/carla_rl_final/` (referenciados en la model card)
- Licencia: fichero `LICENSE` del repositorio (Apache-2.0)
