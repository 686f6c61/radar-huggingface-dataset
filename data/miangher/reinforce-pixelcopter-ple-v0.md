# miangher/reinforce-Pixelcopter-PLE-v0

## Resumen

`miangher/reinforce-Pixelcopter-PLE-v0` es una política de aprendizaje por refuerzo entrenada con el algoritmo REINFORCE sobre el entorno Pixelcopter de la librería PLE (PyGame Learning Environment). Lo desarrolla el usuario de Hugging Face `miangher` como práctica de la unidad 4 del curso de aprendizaje por refuerzo de Hugging Face, con entrenamiento y evaluación automatizados localmente mediante asistencia de OpenAI Codex.

No es un modelo de lenguaje ni una red neuronal de gran escala: se trata de un perceptrón multicapa muy pequeño (7 entradas, 32 unidades ocultas con activación Tanh y 2 salidas) que aprende a controlar un helicóptero en un simulador 2D. Su relevancia es exclusivamente educativa y de referencia: documenta un flujo completo de entrenamiento, evaluación reproducible (con `eval.json` y hash SHA-256 de los pesos) y publicación en el Hub.

El resultado declarado tras 1.695.705 pasos de entrenamiento es una recompensa media de 76,42 con desviación estándar poblacional de 70,06 en 50 episodios, lo que arroja 6,36 puntos por encima del umbral de la práctica (5). El repositorio ocupa 0,0 GB y no incluye los recursos del entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptron multicapa (MLP): Linear(7, 32) + Tanh + Linear(32, 2) |
| Parametros totales | No disponible (se deduce del diseno: 7*32+32 + 32*2+2 = 322 parametros, dato no confirmado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; la observacion es un vector de 7 caracteristicas por paso) |
| Tipos de cuantizacion | No disponible (pesos en precision estandar de PyTorch) |
| Idiomas soportados | No disponible (no procesa texto) |
| Licencia | No disponible |
| Formato de pesos | Pesos de PyTorch, cargables con `weights_only=True` |

## Arquitectura y entrenamiento

La política es una red de PyTorch con dos capas lineales separadas por una activación Tanh: `Linear(7, 32)`, `Tanh` y `Linear(32, 2)`. Recibe observaciones normalizadas derivadas del vector de estado de PLE (posición vertical, velocidad, techo, suelo, distancia al obstáculo y bordes superior e inferior del obstáculo) y selecciona la acción con mayor logit. La función de preprocesado `obs(s)` está documentada en la model card y transforma el vector de 7 componentes de PLE en las 7 características de entrada mediante operaciones de centrado, normalización y una señal de proximidad al obstáculo.

El entrenamiento se realizó desde cero con el algoritmo REINFORCE (policy gradient con retorno completo) durante 1.695.705 pasos, con un límite de 10.000 pasos por episodio. La model card indica que se utilizó una recompensa auxiliar por separación de los obstáculos durante el entrenamiento, pero que esta se excluyó de la evaluación. La evaluación cubrió 50 episodios y reportó recompensa media de 76,4200 y desviación estándar poblacional de 70,0566. El autor advierte que los resultados corresponden a esta ejecución concreta y pueden variar con otras semillas.

## Capacidades

- Control de política en el entorno Pixelcopter-PLE-v0: selecciona una de dos acciones discretas a partir de la observación normalizada.
- Aprendizaje por refuerzo con REINFORCE: la red está entrenada para maximizar el retorno esperado en este entorno concreto.
- Inferencia determinista: elige la acción de mayor logit, sin muestreo estocástico en despliegue.
- Preprocesado reproducible: la función `obs(s)` que convierte el vector de PLE en características de entrada está documentada.
- Carga segura de pesos: compatible con `torch.load(..., weights_only=True)`.
- Reproducibilidad parcial: el repositorio incluye `eval.json` con retornos individuales y hash SHA-256 de los pesos.
- No soporta tool calling, agentes multi-paso, razonamiento simbólico, visión, audio ni capacidades multilingües.

## Casos de uso

- Docencia de aprendizaje por refuerzo: sirve como referencia práctica de un pipeline completo (entorno PLE, preprocesado, entrenamiento REINFORCE, evaluación con 50 episodios y publicación en el Hub) para estudiantes que siguen el curso de deep RL de Hugging Face.
- Reproducción de experimentos: el `eval.json` con retornos individuales y el hash SHA-256 de los pesos permiten verificar que una ejecución local reproduce exactamente la política publicada.
- Línea base para comparativas de algoritmos: al ser una política mínima de 322 parámetros sobre un entorno discreto, es un punto de partida para medir mejoras al sustituir REINFORCE por PPO, A2C o DQN en Pixelcopter.
- Estudio de preprocesado de observaciones: la función `obs(s)` documentada permite analizar cómo el diseño de características afecta al aprendizaje en entornos con observaciones parcialmente redundantes.
- Integración en simuladores PLE: la red puede cargarse en scripts de evaluación sobre PLE sin dependencias de modelos grandes, útil en entornos con recursos muy limitados.
- Demostración de carga segura de pesos: ejemplo de uso de `weights_only=True` en un flujo de publicación de modelos de RL, relevante para buenas prácticas de seguridad en el Hub.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados por un tercero):

| Metrica | Valor |
|---|---|
| Entorno | Pixelcopter-PLE-v0 |
| Algoritmo | REINFORCE |
| Pasos de entrenamiento | 1.695.705 |
| Episodios de evaluacion | 50 |
| Recompensa media | 76,4200 |
| Desviacion estandar poblacional | 70,0566 |
| Puntuacion neta (media - desviacion) | 6,3634 |
| Umbral de la practica | 5 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB; la red tiene 322 parámetros en precisión estándar de PyTorch.
- GPU recomendadas: no requiere GPU; funciona en CPU sin penalización apreciable.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, integradas) y en cualquier CPU moderna.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` con `weights_only=True`) dentro de un script que instancie el entorno PLE. No aplica vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; el cuello de botella será el renderizado del entorno PLE, no la inferencia de la red.

## Comparativa con modelos similares

No disponible. No se han encontrado en la informacion proporcionada modelos comparables publicados en el Hub para Pixelcopter-PLE-v0 con los que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo opera sobre un simulador determinista y no procesa datos sociales ni textuales.
- Riesgo de alucinacion: no aplica, pero la política puede generalizar mal fuera de la distribución de observaciones vista durante el entrenamiento.
- Varianza alta en evaluacion: la desviacion estandar poblacional (70,0566) es casi tan grande como la media (76,4200), lo que indica retornos muy dispersos entre episodios; la puntuacion neta de 6,3634 supera por poco el umbral de 5.
- Dependencia de semilla: el autor advierte explicitamente que los resultados pueden variar con otras semillas.
- Limitacion de contexto: la politica solo ve un vector de 7 caracteristicas por paso; no tiene memoria ni historial.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada, por lo que no puede asumirse uso comercial sin consultar al autor.
- Recursos del entorno no incluidos: el repositorio no contiene los recursos de PLE; es necesario instalar la libreria por separado.
- Modelo educativo: el autor lo describe como modelo educativo para este simulador, no como componente listo para produccion.
- Recompensa auxiliar de entrenamiento: la recompensa por separacion de obstaculos se uso solo durante el entrenamiento y se excluyo de la evaluacion, lo que puede dificultar comparaciones directas con otras politicas entrenadas sin ella.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/miangher/reinforce-Pixelcopter-PLE-v0
- Curso de aprendizaje por refuerzo de Hugging Face (unidad 4): https://huggingface.co/learn/deep-rl-course/en/unit0/introduction
