# melos77/q-Taxi-v3

## Resumen

q-Taxi-v3 es un agente de aprendizaje por refuerzo clásico (Q-learning tabular) desarrollado por el usuario melos77, entrenado para resolver el entorno Taxi-v3 del ecosistema Gymnasium. No se trata de un modelo generativo ni de una red neuronal: es una tabla de 500 filas por 6 columnas (500 estados x 6 acciones) que almacena valores Q y se explota de forma determinista eligiendo la acción con mayor valor para cada estado.

El agente fue entrenado como parte de la Unidad 2 del curso de Deep RL de Hugging Face, con 3.000 episodios ("practice rides"), tasa de aprendizaje 1.0, factor de descuento gamma 0.95 y una probabilidad de movimiento aleatorio (epsilon) fija en 1.0 durante todo el entrenamiento.

Su relevancia es fundamentalmente docente y de referencia: sirve como ejemplo mínimo y reproducible de un pipeline de RL tabular (entrenamiento, exportación en pickle y carga con huggingface_hub) sin dependencias de aprendizaje profundo, lo que permite validar agentes de RL con recursos mínimos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-learning tabular (tabla de 500 estados x 6 acciones, sin red neuronal) |
| Parametros totales | 3.000 valores Q (500 x 6); no son parametros de red neuronal |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no aplica; el artefacto es un serializado pickle) |
| Idiomas soportados | no disponibles (no aplica; el agente no procesa texto) |
| Licencia | no disponible |
| Formato de pesos | pickle (`q-learning.pkl`) con las claves `env_id` y `qtable` |

## Arquitectura y entrenamiento

El agente es una implementación personalizada de Q-learning tabular. El entorno Taxi-v3 tiene 500 estados discretos (combinaciones de posición del taxi, posición del pasajero y destino) y 6 acciones discretas (norte, sur, este, oeste, recoger y dejar). La política resultante es greedy pura: para cada estado se selecciona `argmax` de la fila correspondiente de la tabla Q. No existe red neuronal, función de aproximación, buffer de repetición ni proceso de destilación.

El entrenamiento consistió en 3.000 episodios con `learning_rate = 1.0`, `gamma = 0.95` y probabilidad de acción aleatoria fijada en `1.0`. Este último valor implica, según los datos declarados en la model card, una exploración totalmente aleatoria durante el entrenamiento, un detalle poco habitual y que conviene verificar antes de reutilizar el artefacto. No se reporta composición de dataset (es un entorno simulado), ni fine-tuning posterior, ni preferencias/RLHF.

## Capacidades

- Control discreto en el entorno Taxi-v3: recoger pasajeros y dejarlos en el destino optimizando la recompensa acumulada.
- Política determinista greedy derivada de la tabla Q (`argmax` por fila).
- Inferencia directa y sin dependencias de deep learning: cualquier runtime Python con `pickle` puede ejecutarla.
- Integración con Gymnasium mediante `gym.make(model["env_id"], render_mode="human")`.
- Distribución y carga mediante `huggingface_hub.hf_hub_download`.
- No soporta tool calling, function calling, razonamiento multi-paso fuera del MDP, visión, audio, ni capacidades multilingües.

## Casos de uso

- Docencia en aprendizaje por refuerzo: usar el agente como solución de referencia completa en la Unidad 2 del curso de Deep RL de Hugging Face, para que el alumnado compare su implementación con un artefacto ya entrenado.
- Verificación de pipelines de carga: validar la descarga desde el Hub y la deserialización con pickle en entornos CI sin GPU ni bibliotecas de deep learning.
- Experimentos de baseline: servir como línea base tabular frente a agentes con descomposición de valor, DQN o métodos Monte Carlo en Taxi-v3, comparando el `mean_reward` reportado.
- Depuración de entornos Gymnasium: comprobar `env.reset()`, `env.step()` y renderizado con una política funcional para detectar cambios de API entre versiones.
- Pruebas de política greedy en entornos discretos: analizar el comportamiento estado a estado de la tabla Q exportada para estudiar la cobertura del espacio de estados.
- Prototipado educativo de despliegue en el Hub: replicar el flujo completo de subida de un artefacto de RL con model-index y métricas declaradas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (`verified: false`):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| reinforcement-learning | Taxi-v3 | mean_reward | 7.56 +/- 2.71 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB. El artefacto es una tabla de 3.000 valores serializada en pickle; cabe en memoria principal de cualquier equipo.
- GPU recomendadas: ninguna; la inferencia es CPU pura (operaciones de indexación y `argmax` sobre una matriz 500 x 6).
- GPU de consumo: irrelevante, el agente cabe en cualquier máquina, incluida una Raspberry Pi.
- Opciones de despliegue: Python con `pickle` y `gymnasium`; descarga vía `huggingface_hub`. No aplica servido con vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles como dato publicado. Por la naturaleza del cálculo (una operación `argmax` sobre 6 valores por paso), la latencia dominante será la del propio entorno, no la del agente.

## Comparativa con modelos similares

| Modelo | Enfoque | Espacio de estados/acciones | Metrica reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| q-Taxi-v3 (melos77) | Q-learning tabular | 500 estados x 6 acciones | mean_reward 7.56 +/- 2.71 (no verificado) | no disponible | Hub de Hugging Face |
| Agente de referencia del curso HF Deep RL (Taxi-v3) | Q-learning tabular | 500 x 6 | no disponible | no disponible | no disponible |
| Variantes DQN publicadas para Taxi-v3 | Red neuronal Q | 500 x 6 | no disponible | no disponible | no disponible |

No hay datos suficientes en la información disponible para una comparativa cuantitativa fiable con alternativas concretas.

## Limitaciones y advertencias

- El agente es específico del entorno Taxi-v3 y de sus 500 estados x 6 acciones; no extrapola a problemas con otro espacio de estados.
- Resultado declarado con `verified: false`: el `mean_reward` de 7.56 +/- 2.71 debe tratarse como dato del autor, no como benchmark auditado.
- La descripción de la model card indica una probabilidad de movimiento aleatorio fija en 1.0 durante el entrenamiento; esto es incoherente con un aprendizaje estándar de Q-learning y conviene revisarlo antes de reutilizar el artefacto en producción o investigación.
- El artefacto se distribuye en pickle; cargar pickles de origen externo implica riesgo de ejecución de código arbitrario, por lo que se recomienda cargarlo solo en entornos aislados y tras verificar el repositorio.
- Licencia no declarada: no hay autorización explícita de uso comercial ni de redistribución.
- No hay gestión de sesgos, robustez a perturbaciones ni evaluación fuera de la distribución visto el dominio discreto del entorno.
- No es un modelo de lenguaje: no admite prompting en texto natural ni manejo de contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/melos77/q-Taxi-v3
- Repositorio del curso Deep RL de Hugging Face (referencia de la Unidad 2): https://huggingface.co/deep-rl-course/unit0/introduction
- Documentación de Gymnasium y entorno Taxi-v3: https://gymnasium.farama.org/environments/toy_text/taxi/
- Repositorio del entorno Taxi-v3 (Farama Foundation): https://github.com/Farama-Foundation/Gymnasium
