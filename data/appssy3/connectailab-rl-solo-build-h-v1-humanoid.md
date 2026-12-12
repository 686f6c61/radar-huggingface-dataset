# appssy3/connectailab-rl-solo-build-H-v1-Humanoid

## Resumen

connectailab-rl-solo-build-H-v1-Humanoid es un agente de aprendizaje por refuerzo (RL) entrenado para el entorno Humanoid-v5 de MuJoCo, uno de los problemas de control continuo de mayor dificultad en Gymnasium. Lo desarrolla el autor appssy3 en el marco del curso "AI City Builders" de CONNECT AI LAB, y su objetivo es que un cuerpo humanoide simulado de 17 actuadores aprenda a mantenerse en pie y dar sus primeros pasos. No es un modelo de lenguaje: es una politica Actor-Critic entrenada con PPO que mapea 348 observaciones sensoriales a 17 comandos de par articular.

El interes de esta ficha es distinto al de un LLM. Se trata de un artefacto educativo y reproducible de RL: arquitectura MLP pequena, hiperparametros declarados y una evaluacion publicada en la model card. Su relevancia actual es la de servir como referencia de partida (baseline) para quien quiera comparar curvas de aprendizaje en Humanoid-v5 con un presupuesto de entrenamiento modesto de 100.000 pasos.

El autor describe el estado del agente como "primera etapa de gateo": equilibrio bipedo conseguido, sin locomocion estable todavia. El repositorio ocupa 0,0 GB segun Hugging Face, lo que es coherente con un checkpoint de una red MLP de dos capas y 256 unidades ocultas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor-Critic con MLP de 2 capas, 256 unidades ocultas |
| Parametros totales | no disponible (estimable en el orden de 10^5, no declarado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | no disponible (libreria declarada: pytorch) |

## Arquitectura y entrenamiento

La politica es una red Actor-Critic con perceptron multicapa de dos capas y 256 unidades ocultas por capa. La entrada son 348 dimensiones de observacion del entorno Humanoid-v5: angulos articulares, velocidades, datos inerciales y fuerzas de contacto en las plantas de los pies, normalizadas en tiempo real. La salida son 17 acciones continuas de par motor, una por articulacion del cuerpo simulado.

El algoritmo de optimizacion es PPO con recorte de epsilon de 0,2 y lambda de GAE de 0,95. El entrenamiento declarado es de 100.000 pasos temporales con visualizacion por GUI, una cifra muy baja para Humanoid-v5, donde las politicas de referencia suelen requerir varios millones de pasos. No se mencionan datos de RLHF, DPO ni innovaciones como decodificacion especulativa o atencion lineal, que no aplican a este dominio.

## Capacidades

- Control continuo de un cuerpo humanoide simulado con 17 actuadores de par.
- Normalizacion en linea de 348 senales sensoriales por paso de simulacion.
- Equilibrio bipedo estatico: mantener la verticalidad y el centro de masas.
- Aprendizaje de politica mediante PPO con funcion de ventaja generalizada.
- Evaluacion reproducible sobre el entorno estandar Gymnasium MuJoCo Humanoid-v5.
- No soporta tool calling, agentes multi-paso, vision, audio ni capacidades multilingues.

## Casos de uso

- Docencia de RL: sirve como ejemplo ejecutable de un ciclo completo de PPO en un entorno de alta dimensionalidad, con hiperparametros y curva de aprendizaje publicados.
- Baseline de comparacion: permite medir cuanto mejora una politica nueva frente a un agente de 100.000 pasos en Humanoid-v5 bajo la misma metrica de recompensa media.
- Estudio de recompensas: util para analizar como evoluciona la recompensa de MuJoCo (que penaliza el esfuerzo de control y premia la velocidad frontal) en las primeras fases del entrenamiento.
- Depuracion de entornos: al ser un checkpoint pequeno, se puede cargar rapido para validar que la instalacion de MuJoCo y Gymnasium funciona correctamente antes de lanzar entrenamientos largos.
- Demostraciones visuales: el replay incluido en la model card sirve para ilustrar en clase o en articulos el paso de un agente que cae a uno que se sostiene.
- Punto de partida para fine-tuning: el checkpoint puede inicializar un entrenamiento mas largo con curriculum o recompensas modificadas, aunque el autor no documenta esta practica.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente, campo `verified: false`):

| Metrica | Valor | Entorno |
|---|---|---|
| Recompensa media (Mean Reward) | 435,0 | Humanoid-v5 (MuJoCo) |
| Pasos de supervivencia medios | 94,7 pasos | Humanoid-v5 (MuJoCo) |
| Pasos de supervivencia maximos | 126,0 pasos | Humanoid-v5 (MuJoCo) |

No se han publicado resultados de benchmarks adicionales (comparativas con otras politicas, curvas de evaluacion por semilla ni desviaciones estandar) en la informacion disponible.

## Requisitos de hardware

- VRAM: minima; una red MLP de dos capas y 256 unidades ocupa del orden de megabytes, por lo que cabe en cualquier GPU consumer e incluso en CPU para inferencia.
- GPU recomendadas: ninguna en particular; una RTX 3060 o superior acelera el entrenamiento, pero la inferencia es viable en CPU.
- Cabe en GPU consumer: si, sin restricciones practicas de memoria.
- Despliegue: PyTorch con Gymnasium y MuJoCo; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un agente de RL.
- Latencia y throughput: no disponibles; dependen principalmente del paso de simulacion de MuJoCo, no del coste de la red.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| connectailab-rl-solo-build-H-v1-Humanoid | PPO, MLP Actor-Critic | Humanoid-v5 | 100.000 pasos | no disponible | Hugging Face |
| Politicas de referencia de Stable-Baselines3 | PPO, MLP | Humanoid-v3/v4 | millones de pasos | MIT (libreria) | GitHub / Zoo |
| CleanRL PPO | PPO, MLP | MuJoCo suite | configurable | MIT (libreria) | GitHub |

La comparacion con implementaciones de referencia es cualitativa: no se dispone de resultados de esos proyectos medidos en Humanoid-v5 con el mismo presupuesto de pasos en la informacion proporcionada.

## Limitaciones y advertencias

- El agente solo alcanza equilibrio bipedo; no hay locomocion estable ni marcha sostenida segun la propia model card.
- Los resultados (435 de recompensa, 94,7 pasos medios) estan declarados por el autor y no verificados; no se indican semillas ni intervalos de confianza.
- Con 100.000 pasos de entrenamiento, el agente esta lejos de la convergencia tipica en Humanoid-v5; el rendimiento no es representativo del maximo alcanzable en el entorno.
- La licencia no esta declarada, lo que impide asumir permisos de uso comercial o redistribucion.
- No hay informacion sobre sesgos, robustez ante perturbaciones ni generalizacion a variantes del entorno.
- No es un modelo de lenguaje: no debe evaluarse con metricas de NLP ni desplegarse en tareas de texto.
- El repositorio figura con 0,0 GB, por lo que conviene verificar la integridad de los pesos antes de cargarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/appssy3/connectailab-rl-solo-build-H-v1-Humanoid
- Replay de entrenamiento: https://huggingface.co/appssy3/connectailab-rl-solo-build-H-v1-Humanoid/resolve/main/replay.mp4
- Hub del desarrollador (SOLO BUILD-H): https://appssy3-art.github.io/solo-build-studio/
- Canal de YouTube (SOLO BUILD): https://www.youtube.com/@solobuild.studio
