# aegean-ai/minivla-clawgrab-ppo-60it-temp1p0

## Resumen

`aegean-ai/minivla-clawgrab-ppo-60it-temp1p0` es un modelo de Vision-Language-Action (VLA) de tipo "PicoVLA-D" afinado mediante aprendizaje por refuerzo (PPO) sobre una política inicial de clonación de comportamiento (behavioral cloning). Lo publica el usuario `aegean-ai` en Hugging Face bajo licencia Apache 2.0, y está orientado a una tarea concreta de manipulación robótica denominada "clawgrab" (agarre con pinza), con una recompensa dispersa definida por la entrega exitosa del objeto.

El modelo parte del checkpoint `aegean-ai/picovla-d-clawgrab-bc@v3` y se entrena durante 60 iteraciones de PPO con una temperatura de muestreo de 1.0. El repositorio de pesos ocupa 0.0 GB según los metadatos del Hub, con 915.853 parámetros totales declarados, lo que lo sitúa en la categoría de políticas muy ligeras pensables para control robótico en tiempo real. Se trata de un artefacto de investigación con 60 descargas y 0 likes, sin pipeline declarado en el Hub.

Su relevancia radica en que documenta de forma explícita la configuración de PPO y la curva de aprendizaje (recompensa de rollout y greedy por iteración), lo que permite reproducir o auditar el proceso de entrenamiento, algo poco habitual en modelos VLA publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) tipo PicoVLA-D; detalles internos no disponibles |
| Parametros totales | 915.853 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una política VLA de la familia PicoVLA-D, afinada con PPO sobre una recompensa dispersa de entrega ("sparse delivery reward"). El punto de partida es el checkpoint `aegean-ai/picovla-d-clawgrab-bc@v3`, entrenado previamente por clonación de comportamiento. La configuración de PPO publicada en la model card incluye: `clip=0.2`, `gamma=0.99`, `lam=0.95`, `lr=3e-05`, `epochs=4`, `minibatch=1024`, `n_envs=128`, `horizon=64`, `max_kl=0.01`, `critic_warmup=5`, `detach_critic=True` y `temp=1`. El entrenamiento se ejecuta durante 60 iteraciones con semilla 0.

La curva de entrenamiento registrada muestra una progresión clara de la recompensa de rollout: 0.0391 en la iteración 1, 0.144 en la 20, 0.437 en la 40 y 0.679 en la 60. La recompensa greedy se mantiene estable en torno a 0.68-0.72 durante todo el proceso (0.692 en la iteración 1, 0.718 en la 50, 0.69 en la 60), lo que sugiere que la política determinista ya era razonablemente buena al partir del checkpoint de BC y que el PPO principalmente reduce la brecha entre la política estocástica y la determinista. La KL aproximada se mantiene controlada por debajo de `max_kl=0.01` en todo el entrenamiento (valor máximo observado 0.0115 en la iteración 10).

## Capacidades

- Control robótico de manipulación: política de acción para la tarea "clawgrab" (agarre con pinza) con recompensa de entrega.
- Entrada multimodal: al ser un VLA, se espera que consuma observaciones visuales y lenguaje, aunque la model card no detalla la interfaz exacta.
- Política estocástica y determinista: el checkpoint se entrenó con temperatura 1.0 y se reportan métricas tanto de rollout (estocástico) como greedy (determinista).
- No se documentan capacidades de tool calling, agentes multi-paso, generación de texto libre ni multilingüismo.

## Casos de uso

- Investigación en aprendizaje por refuerzo para robótica: el modelo sirve como referencia reproducible de un pipeline PPO sobre una política VLA con recompensa dispersa, gracias a la configuración completa y la curva de métricas publicadas.
- Evaluación de políticas BC frente a políticas PPO: al partir de un checkpoint de clonación de comportamiento concreto (`picovla-d-clawgrab-bc@v3`), permite comparar directamente el efecto del afinado con RL sobre la misma tarea.
- Control de pinza en entornos simulados de agarre: la tarea "clawgrab" sugiere un escenario de recogida y entrega de objetos, adecuado para validar políticas ligeras en simuladores de manipulación.
- Despliegue en hardware de bajo coste: con 915.853 parámetros, la política es candidata a ejecutarse en plataformas embebidas o GPUs de consumo para control en tiempo real, aunque no se publican requisitos de hardware.
- Estudio de estabilidad de PPO: los valores de `approx_kl` y la evolución de recompensas permiten analizar el comportamiento del algoritmo bajo `max_kl=0.01` y `critic_warmup=5`.
- Base para experimentos de ajuste de temperatura: al ser la variante `temp1p0`, puede compararse con otras variantes de temperatura del mismo autor si están publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas internas de entrenamiento (recompensa de rollout, recompensa greedy y KL aproximada):

| Iteracion | rollout_delivery | greedy_delivery | approx_kl |
|---|---|---|---|
| 1 | 0.0391 | 0.692 | 2.21e-08 |
| 10 | 0.0809 | 0.684 | 0.0115 |
| 20 | 0.144 | 0.69 | 0.00673 |
| 30 | 0.24 | 0.678 | 0.00924 |
| 40 | 0.437 | 0.696 | 0.00889 |
| 50 | 0.662 | 0.718 | 0.00863 |
| 60 | 0.679 | 0.69 | 0.00691 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 915.853 parámetros, el peso en fp32 sería de aproximadamente 3,7 MB, por lo que cabría en cualquier GPU moderna, pero no se confirma el formato ni los requisitos reales.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de parámetros, aunque no está confirmado por el autor.
- Opciones de despliegue: no disponible (no se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni similares).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (VLA de manipulación "clawgrab") ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Modelo de investigación con 60 descargas y 0 likes: no hay evidencia de validación externa ni de uso en producción.
- Tarea muy específica ("clawgrab"): la política está entrenada para una única tarea de agarre y entrega; no se documenta generalización a otras tareas.
- Sin información sobre idiomas, contexto ni interfaz de entrada: no se puede asumir soporte multilingüe ni de lenguaje natural complejo.
- Recompensa dispersa: la métrica de entrega es binaria o escasa, lo que puede provocar políticas frágiles ante variaciones del entorno.
- Brecha entre política estocástica y determinista: en la iteración 60, `rollout_delivery=0.679` frente a `greedy_delivery=0.69`, lo que indica que la política aún no está completamente convergida.
- Licencia Apache 2.0: permite uso comercial, pero al ser un artefacto de investigación sin documentación de seguridad, su uso en robótica real conlleva riesgos no evaluados.
- No se publican requisitos de hardware, cuantizaciones ni formato de despliegue, lo que dificulta la integración en producción.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-ppo-60it-temp1p0
- Checkpoint base (BC): https://huggingface.co/aegean-ai/picovla-d-clawgrab-bc
- Página del libro/lección: https://aegean.ai/aiml-common/lectures/vla/ppo-vla
