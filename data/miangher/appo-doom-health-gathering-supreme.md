# miangher/appo-doom-health-gathering-supreme

## Resumen

`miangher/appo-doom-health-gathering-supreme` es un agente de aprendizaje por refuerzo entrenado con el algoritmo APPO (Asynchronous Proximal Policy Optimization) de Sample Factory 2.1.1 sobre el entorno `doom_health_gathering_supreme` de ViZDoom 1.2.4. Lo publica el usuario `miangher` como práctica de la unidad 8.2 del curso de aprendizaje por refuerzo de Hugging Face, con entrenamiento y evaluación automatizados localmente con asistencia de OpenAI Codex.

No es un modelo de lenguaje: es una política neuronal entrenada desde cero para una tarea concreta de control en un simulador 3D (recoger botiquines en Doom manteniendo la salud). Tras 4.005.888 pasos de entrenamiento, la evaluación en 30 episodios reporta una recompensa media de 11,3927 con desviación estándar poblacional de 4,8696, lo que supera el umbral de 5 puntos exigido por la práctica.

Su relevancia es educativa y de reproducibilidad: el repositorio incluye los pesos y un `eval.json` con los retornos individuales y el hash SHA-256 de los pesos, lo que permite verificar que los resultados declarados corresponden a la ejecución publicada. No está pensado para uso en producción ni para transferencia a otras tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de aprendizaje por refuerzo (algoritmo APPO de Sample Factory 2.1.1) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; agente de RL sobre observaciones de ViZDoom) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `.pth` (checkpoint de PyTorch para Sample Factory, ubicado en `checkpoint_p0` junto a `config.json`) |

## Arquitectura y entrenamiento

El agente se entrena con APPO, la variante asíncrona de PPO implementada en Sample Factory 2.1.1, sobre el entorno `doom_health_gathering_supreme` de ViZDoom 1.2.4. Los pesos se entrenaron desde cero, sin inicialización desde un modelo preentrenado, durante 4.005.888 pasos de entorno. La model card no detalla la topología exacta de la red (capas, canales, tamaño de las representaciones) ni la composición del dataset, porque en RL no hay dataset: la política se optimiza a partir de la recompensa del entorno.

La evaluación se realizó con `enjoy_vizdoom` sin renderizado sobre 30 episodios. La métrica reportada al Hub es `true_objective`, que es la que Sample Factory envía; las recompensas con incentivos auxiliares figuran por separado en `eval.json`. El resultado declarado es una recompensa media de 11,3927 con desviación estándar poblacional de 4,8696, es decir, 6,5230 puntos por encima del umbral de 5 de la práctica. El autor advierte de que los resultados corresponden a esa ejecución concreta y pueden variar con otras semillas.

## Capacidades

- Control de un agente en el simulador ViZDoom 1.2.4 para la tarea `doom_health_gathering_supreme`: desplazarse y recoger botiquines manteniendo la salud.
- Inferencia determinista con `enjoy_vizdoom` de Sample Factory sin renderizado.
- Reproducción verificable: el repositorio incluye los pesos `.pth` y un `eval.json` con los retornos individuales y la suma SHA-256 de los pesos.
- No soporta generación de texto, razonamiento simbólico, código, matemáticas, visión general, tool calling, function calling, agentes multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Docencia y práctica de RL: reproducir la unidad 8.2 del curso de RL de Hugging Face cargando el checkpoint en `checkpoint_p0` junto a `config.json` y ejecutando `enjoy_vizdoom` para comprobar la recompensa media declarada.
- Verificación de resultados: usar `eval.json` y el SHA-256 de los pesos para auditar que la recompensa media de 11,3927 corresponde exactamente a la ejecución publicada.
- Punto de partida para experimentos de APPO: servir como baseline entrenado desde cero en `doom_health_gathering_supreme` para comparar hiperparámetros, semillas o variantes del algoritmo en Sample Factory 2.1.1.
- Estudio de variabilidad entre semillas: la desviación estándar poblacional de 4,8696 en 30 episodios permite analizar la dispersión de retornos y diseñar evaluaciones con más episodios o intervalos de confianza.
- Automatización de pipelines de entrenamiento y evaluación: el autor automatizó localmente el entrenamiento y la evaluación con asistencia de OpenAI Codex, por lo que el repositorio sirve de ejemplo de flujo reproducible para prácticas de RL.
- Comparación de algoritmos en el mismo entorno: al ser un agente APPO sobre ViZDoom, se puede contrastar frente a políticas PPO síncronas u otros algoritmos en la misma tarea y con el mismo presupuesto de pasos.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Entorno | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Reinforcement Learning | doom_health_gathering_supreme | Mean reward | 11,3927 +/- 4,8696 | No |

Contexto adicional de la model card: 4.005.888 pasos de entrenamiento, 30 episodios evaluados, desviación estándar poblacional de 4,8696 y umbral de la práctica de 5 puntos. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al tratarse de una política de RL para ViZDoom, el consumo depende del tamaño de la red y del propio simulador, datos que la model card no detalla.
- GPU recomendadas: no disponible. Sample Factory 2.1.1 está diseñado para entrenamiento asíncrono en GPU, pero el autor no especifica el hardware utilizado.
- Cabe en GPU de consumo: no disponible; no se indica el modelo de GPU empleado ni el tamaño del checkpoint.
- Opciones de despliegue: Sample Factory 2.1.1 con ViZDoom 1.2.4 y `enjoy_vizdoom` sin renderizado. No aplican vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros agentes de RL publicados en el Hub para `doom_health_gathering_supreme` ni datos de comparación con alternativas.

## Limitaciones y advertencias

- Modelo educativo para un simulador concreto: no es transferible a otras tareas, entornos ni dominios sin reentrenamiento.
- Solo se incluyen los pesos del modelo; no se distribuyen los recursos del entorno ViZDoom, que deben obtenerse por separado.
- Los resultados corresponden a una única ejecución y pueden variar con otras semillas; la desviación estándar de 4,8696 sobre 30 episodios indica una dispersión considerable.
- La métrica reportada al Hub es `true_objective`; las recompensas con incentivos auxiliares figuran aparte en `eval.json`, por lo que hay que tener cuidado al comparar cifras entre fuentes.
- Licencia no disponible: no se especifican términos de uso, lo que impide confirmar si se permite uso comercial.
- No hay información sobre sesgos, alucinación o limitaciones de idioma porque no es un modelo de lenguaje; esas categorías no aplican.
- No se han verificado los resultados declarados (`verified: false` en el `model-index`).

## Enlaces

- Hugging Face: https://huggingface.co/miangher/appo-doom-health-gathering-supreme
- Curso de aprendizaje por refuerzo de Hugging Face (unidad 8.2): https://huggingface.co/learn/deep-rl-course/en/unit0/introduction
