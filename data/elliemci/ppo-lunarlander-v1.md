# elliemci/ppo-LunarLander-v1

## Resumen

`elliemci/ppo-LunarLander-v1` es un agente de aprendizaje por refuerzo entrenado con Proximal Policy Optimization (PPO) para resolver la tarea `LunarLander-v3` de Gymnasium, que consiste en aterrizar un modulo lunar entre dos banderas controlando empuje y orientacion. Lo desarrolla la usuaria de Hugging Face elliemci como parte de la unidad 8 del Deep RL Course de Hugging Face, con una implementacion propia de PPO en PyTorch inspirada en el diseno de `ppo.py` de CleanRL.

No es un modelo de lenguaje: es una red actor-critico de pequeno tamano (dos MLP de dos capas ocultas de 64 unidades Tanh, una para el actor y otra para el critico) que mapea un vector de observacion de 8 dimensiones a 4 acciones discretas. El repositorio contiene unicamente el `state_dict` de PyTorch (`model.pt`), sin pesos en otros formatos, y ocupa 0.0 GB.

Su relevancia es educativa y de referencia: documenta de forma reproducible la configuracion exacta de entrenamiento (4 millones de timesteps, 8 entornos en paralelo, semilla 1) y el rendimiento alcanzado (239.42 ± 31.53 de recompensa media con acciones greedy), lo que lo convierte en un ejemplo util para quienes quieran replicar un pipeline PPO desde cero con CleanRL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor-critico con dos MLP independientes (8 -> 64 -> 64 -> 1 el critico; 8 -> 64 -> 64 -> 4 el actor), activacion Tanh, inicializacion ortogonal |
| Parametros totales | no disponible (red pequena de dos capas de 64 unidades; el autor no publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno con observacion de 8 dimensiones por paso) |
| Tipos de cuantizacion | no disponible (no se documentan; solo se distribuye `model.pt` en precision de entrenamiento) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch `state_dict` (`model.pt`) |

## Arquitectura y entrenamiento

La red sigue el esquema de CleanRL: un actor y un critico separados, cada uno con dos capas ocultas de 64 unidades y activacion Tanh, inicializados de forma ortogonal. El entrenamiento usa PPO con estimacion de ventaja generalizada (GAE, lambda 0.98), recorte de la perdida de politica y de la perdida de valor (coeficiente de recorte 0.2), normalizacion de ventajas y recorte de la norma del gradiente a 0.5. Se emplean 8 entornos en paralelo con 1024 pasos por rollout (lote de 8192), 32 minilotes de tamano 256 y 4 epocas de actualizacion por iteracion. La tasa de aprendizaje es 2.5e-4 con decaimiento lineal hasta 0, gamma 0.999, coeficiente de entropia 0.01 y coeficiente de perdida de valor 0.5.

El entrenamiento consistio en una unica ejecucion de 4.000.000 de timesteps con semilla 1, realizada en una instancia Colab T4 a unas 2500 pasos por segundo. No se registraron las versiones de las librerias y, por un fallo en el registro de retornos por episodio, solo se guardaron metricas de perdida y velocidad en TensorBoard; la curva de recompensa de entrenamiento no esta disponible. El agente se entreno con acciones muestreadas, pero se evalua con la accion mas probable (greedy), que es el modo que reporta el resultado principal.

## Capacidades

- Control discreto en el entorno `LunarLander-v3`: selecciona entre 4 acciones (no hacer nada, encender motor principal, encender motor de orientacion izquierdo, encender motor de orientacion derecho) a partir de un vector de 8 observaciones (posicion, velocidad, angulo, velocidad angular, contacto con el suelo).
- Politica determinista mediante `argmax` sobre los logits del actor, o estocastica muestreando de la distribucion categorica.
- Entrenamiento y evaluacion reproducibles con la configuracion documentada (comando de CleanRL incluido en la model card).
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingues, vision, audio ni modo de razonamiento: es un agente de RL de proposito unico.
- No transfiere a otros entornos distintos de `LunarLander-v3`.

## Casos de uso

- Material didactico para el Deep RL Course: sirve como referencia resuelta de la unidad 8, con hiperparametros, comando de entrenamiento y script de evaluacion listos para comparar con la propia implementacion del estudiante.
- Replicacion de experimentos PPO: la configuracion completa (8 entornos, 1024 pasos, 32 minilotes, 4 epocas) permite reproducir el pipeline en una T4 y medir el efecto de cambiar semilla, gamma o coeficiente de entropia.
- Punto de partida para comparativas de algoritmos: util como linea base PPO frente a A2C, DQN o SAC en `LunarLander-v3`, dado que el resultado declarado (239.42 ± 31.53) esta por encima del umbral de 200 que se considera "resuelto".
- Demostracion de evaluacion greedy frente a estocastica: el autor documenta que la politica estocastica baja a 158.03 ± 22.29 con 10 episodios, lo que sirve para ilustrar el impacto del modo de evaluacion en RL.
- Integracion en notebooks de ensenanza: el snippet de la model card carga el `state_dict` con `huggingface_hub`, instancia el entorno con Gymnasium y ejecuta un episodio completo en pocas lineas.
- Pruebas de infraestructura de RL: al ser un modelo diminuto, se puede usar para validar pipelines de entrenamiento, logging en TensorBoard o integracion con entornos Box2D sin consumir recursos significativos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` y en la model card (no verificados por terceros, `verified: false`):

| Evaluacion | Episodios | Recompensa media ± desviacion tipica | Fuente |
|---|---|---|---|
| Acciones greedy (accion mas probable) | 100 | 239.42 ± 31.53 | `results.json` |
| Acciones muestreadas (politica estocastica) | 10 | 158.03 ± 22.29 | version anterior de la model card |

El autor senala que `LunarLander` se considera resuelto con una recompensa media de 200 o mas, y que la media menos una desviacion tipica ronda 208. Los resultados provienen de una unica ejecucion con una unica semilla, por lo que pueden variar algunos puntos con otras semillas o con otro numero de episodios de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; la red tiene dos MLP de dos capas de 64 unidades, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: ninguna en particular; el entrenamiento se realizo en una Colab T4. Cualquier GPU con soporte PyTorch (T4, RTX 3060, RTX 4090, A100, H100) es mas que suficiente.
- Cabe en GPU consumer: si, en todas las gamas actuales, y tambien en CPU para inferencia.
- Opciones de despliegue: PyTorch nativo cargando el `state_dict` con `torch.load`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo. Requiere `pip install torch "gymnasium[box2d]" huggingface_hub`.
- Latencia y throughput: el entrenamiento alcanzo unas 2500 pasos por segundo en una T4 con 8 entornos en paralelo; no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Parametros | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| elliemci/ppo-LunarLander-v1 | PPO (implementacion propia, CleanRL) | LunarLander-v3 | no disponible (MLP 64x64) | 239.42 ± 31.53 (greedy, 100 episodios) | no disponible | Hugging Face |
| stable-baselines3 PPO LunarLander | PPO (Stable-Baselines3) | LunarLander-v2/v3 | red por defecto de SB3 (MLP 64x64) | no disponible en la informacion proporcionada | MIT (SB3) | Repositorio SB3 / RL Zoo |
| CleanRL ppo.py LunarLander | PPO (CleanRL) | LunarLander-v2 | MLP 64x64 | no disponible en la informacion proporcionada | MIT (CleanRL) | GitHub CleanRL |

No se dispone de datos de benchmarks publicados para las alternativas en la informacion proporcionada, por lo que la comparacion de rendimiento se limita al resultado declarado por el autor de este modelo.

## Limitaciones y advertencias

- El resultado principal (239.42 ± 31.53) no ha sido verificado por terceros (`verified: false`) y proviene de una unica ejecucion con una unica semilla; puede no repetirse exactamente.
- El agente solo funciona en `LunarLander-v3`; no transfiere a otros entornos ni tareas.
- La evaluacion greedy infla la recompensa respecto a la politica estocastica con la que se entreno (158.03 ± 22.29 en 10 episodios), lo que puede llevar a conclusiones erroneas si se compara con evaluaciones estocasticas de otros agentes.
- No se registraron las versiones de las librerias usadas en el entrenamiento, lo que dificulta la reproducibilidad exacta.
- La curva de recompensa de entrenamiento no esta disponible por un fallo en el logging de retornos por episodio.
- La licencia no esta declarada, por lo que el uso comercial queda sin marco legal explicito hasta que el autor la especifique.
- Al ser un modelo de RL de proposito unico, no tiene sesgos linguisticos ni riesgo de alucinacion en el sentido habitual, pero su politica puede ser fragil ante variaciones del entorno no vistas durante el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elliemci/ppo-LunarLander-v1
- Video de replay: https://huggingface.co/elliemci/ppo-LunarLander-v1/blob/main/replay.mp4
- Resultados (`results.json`): https://huggingface.co/elliemci/ppo-LunarLander-v1/blob/main/results.json
- Version anterior de la model card: https://huggingface.co/elliemci/ppo-LunarLander-v1/blob/e20097f/README.md
- Codigo en GitHub (unit8a-ppo-from-scratch): https://github.com/elliemci/deep-rl/tree/main/units/unit8a-ppo-from-scratch
- CleanRL PPO: https://docs.cleanrl.dev/rl-algorithms/ppo/
- Unidad 8 del Deep RL Course: https://huggingface.co/learn/deep-rl-course/unit8/introduction
