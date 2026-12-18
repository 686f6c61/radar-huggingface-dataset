# ksb21st/mug-hang-ppo

## Resumen

`ksb21st/mug-hang-ppo` es un conjunto de checkpoints de políticas PPO (Proximal Policy Optimization) para control robótico simulado. El autor, ksb21st, entrena un brazo Franka Panda con pinza Robotiq 2F-85 para realizar una tarea de manipulación concreta: coger una taza de una estantería, ensartar el asa en una púa de un soporte independiente, soltarla y retirarse. El entrenamiento se realiza en el simulador Genesis con 4096 entornos paralelos en GPU.

El repositorio contiene dos semillas de entrenamiento (`ppo_s0` y `ppo_s1`) con checkpoints periódicos hasta la actualización 300, un cargador mínimo (`policy.py`) y ficheros de configuración. La política es puramente basada en estado (observación de 105 valores privilegiados) y no utiliza visión. El checkpoint recomendado, `ppo_s0/checkpoints/update_00100.pt`, alcanza 50/50 episodios exitosos en el simulador de referencia tras 9,8 millones de pasos de entorno.

Es relevante como ejemplo reproducible de entrenamiento RL a gran escala en simulación para manipulación diestra, aunque su aplicabilidad directa a robots reales es limitada por depender de poses exactas y fuerzas de contacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de red neuronal para PPO (detalles de capas no disponibles) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica |
| Licencia | No disponible |
| Formato de pesos | Checkpoints PyTorch `.pt` (contienen `model`, `opt`, `lr`, `update`, `env_steps`, `obs_dim`) |

## Arquitectura y entrenamiento

La política se entrena con PPO en el simulador Genesis usando 4096 entornos paralelos en GPU. La observación tiene 105 dimensiones: estado privilegiado del simulador (articulaciones, pose de la pinza, poses de la taza y del soporte, fuerzas de contacto y errores relativos al agarre y a la púa). La acción tiene 7 dimensiones a 10 Hz, cada una en [-1, 1]: traslación de la pinza (2,5 cm por unidad), rotación (0,15 rad por unidad) y cambio en el cierre de la pinza (0,2 por unidad), convertidas a comandos articulares mediante cinemática inversa diferencial.

El entrenamiento finaliza en la actualización 300, muy por debajo del máximo configurado de 6000 actualizaciones. Entre el 60% y el 70% de los episodios de entrenamiento comienzan desde estados intermedios grabados de un controlador programado; PPO nunca vio las acciones de ese controlador. No se aleatorizaron parámetros físicos ni se añadió ruido a las observaciones.

## Capacidades

- Control robótico simulado de una tarea de manipulación: coger una taza, ensartar el asa en una púa, soltar y retirarse.
- Política basada en estado con observación privilegiada de 105 valores (poses exactas, fuerzas de contacto, errores relativos).
- Salida de acciones continuas de 7 dimensiones a 10 Hz para control de pinza y efector final.
- Generalización limitada a variaciones pequeñas de layout: taza ±2 cm, soporte ±3 cm, guiñada ±0,15 rad, articulaciones del brazo ±0,02 rad.
- No dispone de capacidades de visión, lenguaje, tool calling ni razonamiento multi-paso.

## Casos de uso

- Investigación en aprendizaje por refuerzo para manipulación: sirve como referencia reproducible de entrenamiento PPO con 4096 entornos paralelos y curvas de éxito por checkpoint.
- Desarrollo de controladores de agarre y ensartado en simulación: la tarea de ensartar el asa en una púa es un benchmark útil para evaluar precisión de efector final.
- Generación de datos de demostración sintéticos: los checkpoints exitosos pueden usarse para recolectar trayectorias en el simulador Genesis y alimentar métodos de imitación.
- Estudio de currículos y estados iniciales: el repositorio documenta el uso de estados intermedios de un controlador programado, útil para analizar su efecto en la convergencia de PPO.
- Evaluación de sim-to-real: como punto de partida para analizar qué información privilegiada (fuerzas de contacto, poses exactas) resulta crítica antes de transferir a un robot físico.
- Benchmark de robustez: las variaciones acotadas de layout permiten medir sensibilidad de la política a perturbaciones controladas en posición y orientación.

## Benchmarks y rendimiento

| Checkpoint | Pasos de entorno | Simulador de entrenamiento | Simulador de referencia |
|---|---|---|---|
| `ppo_s0` update 50 | 4,9M | 62,7% de 2048 | 13/20 |
| **`ppo_s0` update 100** | 9,8M | 2048/2048 | **50/50** (IC 95%: 93-100%) |
| `ppo_s0` update 300 | 29,5M | 2046/2048 | 48/50 |
| `ppo_s1` update 100 | 9,8M | 1984/2048 | 50/50 |
| `ppo_s1` update 300 | 29,5M | 2048/2048 | 50/50 |

Los layouts de test no se usaron durante el entrenamiento y cada evaluación parte del inicio de la tarea. El simulador de referencia ejecuta la escena completa con un paso temporal más fino y un evaluador independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,2 GB, lo que sugiere que los checkpoints son pequeños y caben con holgura en cualquier GPU consumer.
- GPU recomendadas: no disponible. El entrenamiento requirió 4096 entornos paralelos en GPU, lo que implica hardware de datacenter, pero la inferencia de una sola política es ligera.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del repositorio, aunque no hay datos confirmados.
- Opciones de despliegue: carga directa con PyTorch mediante `policy.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas de control).
- Latencia y throughput estimados: no disponibles. Las acciones se emiten a 10 Hz por diseño del entorno.

## Comparativa con modelos similares

No disponible. El repositorio no incluye comparaciones con otras políticas de manipulación, y no se han encontrado alternativas directamente comparables en la información proporcionada.

## Limitaciones y advertencias

- La política requiere poses exactas de los objetos y fuerzas de contacto; no es visual y no se ha probado en un robot real.
- Los layouts varían solo ligeramente (taza ±2 cm, soporte ±3 cm, guiñada ±0,15 rad, articulaciones ±0,02 rad), y la evaluación usa los mismos rangos.
- No se aleatorizaron parámetros físicos ni se añadió ruido a las observaciones, lo que limita la robustez ante discrepancias de simulación.
- Entre el 60% y el 70% de los episodios de entrenamiento partieron de estados intermedios grabados de un controlador programado cuyas acciones PPO nunca observó.
- El entorno y el código que construye la observación no están incluidos en el repositorio, por lo que las políticas no pueden ejecutarse solo con este repositorio.
- La licencia no está especificada, lo que impide confirmar si el uso comercial está permitido.
- El entrenamiento se detuvo en la actualización 300 frente a un máximo configurado de 6000, por lo que puede no estar completamente convergido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ksb21st/mug-hang-ppo
