# miangher/reinforce-CartPole-v1

## Resumen

`miangher/reinforce-CartPole-v1` es una politica de aprendizaje por refuerzo entrenada con el algoritmo REINFORCE para el entorno CartPole-v1 de Gymnasium. Lo desarrolla Miguel Angel Hernandez Martinez (usuario miangher) como practica de la unidad 4 del curso de aprendizaje por refuerzo de Hugging Face. El modelo resuelve el problema clasico de equilibrar un pendulo invertido sobre un carro contrarrestando dos acciones discretas, y su interes es puramente docente: sirve como referencia reproducible de un pipeline completo (entrenamiento, evaluacion y publicacion) con pesos entrenados desde cero.

La politica es una red neuronal PyTorch de tres capas (Linear(4,32) -> Tanh -> Linear(32,2)) que mapea la observacion de cuatro dimensiones a dos logits de accion. El autor declara una recompensa media de 487,42 +/- 49,06 tras 8.554 pasos de entrenamiento, por encima del umbral de 350 puntos de la practica y cerca del maximo teorico de 500 por episodio. El repositorio no ocupa practicamente espacio y no incluye los recursos del entorno.

No es un modelo de lenguaje: no tiene contexto, no procesa texto ni imagenes y no soporta tool calling. Su relevancia es educativa, como ejemplo minimo de checkpoint de RL subido a Hugging Face con model-index.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de PyTorch: Linear(4,32), Tanh, Linear(32,2) |
| Parametros totales | no disponible (aprox. 290 segun la arquitectura declarada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `.pt` (PyTorch, `torch.load` con `weights_only=True`) |

## Arquitectura y entrenamiento

La politica es un perceptron multicapa pequeno con capas Linear(4,32), Tanh y Linear(32,2). La evaluacion segun la model card requiere multiplicar la observacion por [2, 1, 6, 1] y seleccionar el indice de mayor logit. El autor indica que el entrenamiento y la evaluacion se automatizaron localmente con asistencia de OpenAI Codex y que los pesos se entrenaron desde cero con REINFORCE, el algoritmo de gradiente de politica basado en retornos Monte Carlo.

No se especifican hiperparametros (tasa de aprendizaje, factor de descuento, tamano de lote, numero de episodios ni funcion de recompensa). No hay datos de RLHF, DPO, datasets ni innovaciones tecnicas adicionales. La model card indica que no se incluyen los recursos del entorno.

## Capacidades

- Control de politica discreta en CartPole-v1: idonea para el entorno declarado.
- Evaluacion determinista: multiplicar la observacion por [2, 1, 6, 1] y seleccionar el indice de mayor logit.
- Reproducibilidad parcial: se incluye `eval.json` con retornos y suma SHA-256 de los pesos.
- No soporta generacion de texto, razonamiento simbolico, codigo, matematicas, vision, audio, tool calling, agentes ni capacidades multilingues.
- No tiene modo de razonamiento ni etiquetas think.

## Casos de uso

- Practica docente de RL: ejecutar la politica cargando `policy.pt` con `torch.load("policy.pt", map_location="cpu", weights_only=True)` y comprobar su recompensa frente al umbral de 350 puntos.
- Referencia de pipeline de publicacion: usar este repositorio como plantilla de model-index y estructura de model card para subir checkpoints de RL a Hugging Face.
- Regresion de codigo de evaluacion: verificar una implementacion de REINFORCE comparando los retornos contra los de `eval.json`.
- Ejemplo minimo de inferencia en produccion embebida: la red requiere muy poco compute (290 parametros aproximados) y puede ejecutarse en CPU sin dependencias de GPU.
- Comparacion controlada de semillas: ejecutar el env con distintas semillas y medir la variabilidad del retorno (el autor advierte de que los resultados dependen de la semilla).
- Baseline de control para experimentos mas avanzados en CartPole (PPO, A2C, DQN): usar esta politica como referencia de recompensa media cerca del maximo de 500.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (cada episodio dur maximo 500 pasos):

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Reinforcement Learning | CartPole-v1 | Mean reward | 487,4200 +/- 49,0608 | false |

Tras 8.554 pasos de entrenamiento, 50 episodios de evaluacion dieron una recompensa media de 487,42 con desviacion estandar poblacional de 49,06, es decir, 438,3592 puntos por debajo de la media. El umbral de la practica es 350. No hay mas resultados publicados.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo cabe en CPU, ya que la red tiene del orden de 290 parametros.
- GPU recomendadas: ninguna en particular; cualquier CPU o GPU es suficiente.
- Consumer GPU: si, irrelevante; apenas requiere memoria.
- Opciones de despliegue: PyTorch nativo (`torch.load`), aunque solo se documenta `torch.load("policy.pt", map_location="cpu", weights_only=True)`. No hay soporte conocido para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; una inferencia por paso es trivial en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| miangher/reinforce-CartPole-v1 | no disponible (aprox. 290) | no disponible | 487,42 +/- 49,06 en CartPole-v1 | no disponible | Hugging Face |
| Otros checkpoints de CartPole-v1 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado alternativas concretas con datos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Politica especifica de CartPole-v1: no es un modelo generalista y no debe usarse fuera de ese entorno.
- La recompensa reportada tiene desviacion estandar de 49,06; varian las semillas y el resultado no esta verificado (`verified: false`).
- No se declara licencia: no hay permisos explicitos de uso comercial o redistribucion, por lo que conviene contactar al autor antes de reutilizarlo.
- No se incluyen los recursos del entorno; es necesario disponer de Gymnasium con CartPole-v1.
- El autor documenta un preprocesado manual de la observacion ([2, 1, 6, 1]) y la seleccion por argmax de logits; omitirlo cambia el comportamiento.
- No hay informacion de hiperparametros de entrenamiento, por lo que la reproducibilidad exacta no esta garantizada.
- Modelo educativo; no se debe tratar como componente de produccion para aplicaciones criticas.

## Enlaces

- Repositorio Hugging Face: [miangher/reinforce-CartPole-v1](https://huggingface.co/miangher/reinforce-CartPole-v1)
- Curso de aprendizaje por refuerzo de Hugging Face: [huggingface.co/learn/deep-rl-course/en/unit0/introduction](https://huggingface.co/learn/deep-rl-course/en/unit0/introduction)
- Autor en Hugging Face: [huggingface.co/miangher](https://huggingface.co/miangher)
- GitHub del autor: [github.com/miangher](https://github.com/miangher)
- LinkedIn del autor: [linkedin.com/in/miangher](https://www.linkedin.com/in/miangher)
