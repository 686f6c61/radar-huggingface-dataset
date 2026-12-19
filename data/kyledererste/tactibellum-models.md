# KyleDerErste/tactibellum-models

## Resumen

Tactibellum Surrogate (`surrogate_v3_b2386.onnx`) es un modelo surrogate de prediccion de resultados de combate publicado en formato ONNX por el usuario KyleDerErste para el proyecto Tactibellum, un simulador o juego de estrategia asociado a Mechabellum. No es un modelo de lenguaje: se trata de un modelo de regresion/clasificacion que recibe una representacion tensorial de unidades (`[B, U, 39]`) y devuelve un logit de victoria (`win_logit [B]`) junto con una variacion de puntos de vida (`hp_delta [B]`).

El modelo esta etiquetado con la build de juego 2386 y la version de ABI 1, lo que indica que esta fuertemente acoplado a una version concreta del simulador. Su relevancia es acotada: sirve como oraculo rapido para evaluar composiciones de ejercitos, entrenar agentes de refuerzo o acelerar busquedas dentro del ecosistema Tactibellum, evitando ejecutar la simulacion completa en cada evaluacion.

El repositorio es de tamano practicamente nulo (0.0 GB reportados), sin descargas ni likes en el momento de la consulta, y la model card no documenta arquitectura de red, numero de parametros ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ONNX de tipo surrogate; entrada `units [B, U, 39]`, salidas `win_logit [B]` y `hp_delta [B]`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (`surrogate_v3_b2386.onnx`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de la red neuronal: solo se especifica la interfaz de entrada y salida mediante la ABI version 1, con un tensor de unidades de forma `[B, U, 39]` (lote B, U unidades, 39 caracteristicas por unidad) y dos cabezas de salida, un logit de victoria por muestra y un delta de HP por muestra. El sufijo `v3` del nombre del fichero sugiere una tercera iteracion del modelo, y `b2386` indica la build del juego contra la que se genero o valido.

No se documentan el numero de tokens, la composicion del dataset, el algoritmo de entrenamiento, ni si hubo tecnicas de regularizacion o ajuste fino. Tampoco se indica si el modelo se entreno mediante aprendizaje supervisado a partir de partidas simuladas o mediante otro esquema. La unica referencia tecnica adicional es el hash SHA-256 del fichero: `a9322b5dddf665771264ee37746c0f351f24f93fe39b0c0aae0aa9fef68c0b5c`.

## Capacidades

- Prediccion de resultado de combate: emite un logit de victoria (`win_logit`) por muestra, interpretable como probabilidad tras aplicar sigmoide.
- Estimacion de variacion de puntos de vida (`hp_delta`) por muestra, util para valorar el coste de una victoria o derrota.
- Evaluacion por lotes: la dimension B de la entrada permite inferir sobre multiples enfrentamientos en una sola pasada.
- Integracion como oraculo surrogate en bucles de simulacion o busqueda (por ejemplo, para acelerar la evaluacion de composiciones de unidades).
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, vision, audio, tool calling ni capacidades multilingues.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Evaluacion rapida de composiciones de ejercitos: dado un conjunto de unidades representado en el tensor `[B, U, 39]`, el modelo devuelve en una unica pasada la probabilidad de victoria y el delta de HP, lo que permite cribar miles de combinaciones sin lanzar la simulacion completa de Mechabellum.
- Entrenamiento de agentes de refuerzo: el surrogate puede actuar como funcion de recompensa aproximada o como modelo de entorno, reduciendo el coste computacional de cada episodio durante el entrenamiento de politicas.
- Busqueda y optimizacion de builds: en algoritmos geneticos o de busqueda tipo MCTS, el modelo sirve como heuristica de evaluacion rapida para descartar ramas poco prometedoras antes de simularlas con fidelidad.
- Analisis de balance de parches: comparando las predicciones del modelo entre builds (por ejemplo, 2386 frente a versiones posteriores) se pueden detectar desviaciones sistematicas que indiquen cambios de balance en unidades concretas.
- Herramientas de apoyo para jugadores: un asistente que, dada una composicion propuesta, estime la probabilidad de exito frente a un oponente conocido, siempre que las unidades se codifiquen segun la ABI version 1.
- Validacion de pipelines de simulacion: al ser un modelo ONNX pequeno y determinista, puede usarse como test de regresion para verificar que la extraccion de caracteristicas `[B, U, 39]` del simulador sigue siendo coherente con la build 2386.

## Benchmarks y rendimiento

Los unicos resultados publicados en la model card son los siguientes:

| Benchmark | Metrica | Valor |
|---|---|---|
| Benchmark B (Tournament Test / Mechcore 2386) | Accuracy | 66.69% |
| Benchmark B (Tournament Test / Mechcore 2386) | Brier score | 0.2101 |
| Benchmark A (`local_all`) | Accuracy | 70.37% |

No se han publicado resultados adicionales de benchmarks (por ejemplo, calibracion por subconjuntos, matriz de confusion o comparativas frente a otros surrogates) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio reporta 0.0 GB de tamano, por lo que el fichero ONNX es muy pequeno y previsiblemente cabe en CPU.
- GPU recomendadas: no disponibles; al tratarse de un modelo ONNX de inferencia ligera, no requiere GPU dedicada y puede ejecutarse en CPU con ONNX Runtime.
- Compatibilidad con GPU de consumo: practicamente cualquier GPU con soporte ONNX Runtime (incluidas GTX/RTX de gama baja) seria suficiente, aunque no hay datos oficiales de latencia.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), TensorRT para despliegue en NVIDIA, y cualquier runtime compatible con el formato ONNX. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre otros modelos surrogate comparables para Tactibellum o Mechabellum en la documentacion proporcionada. La comparativa se limita a los datos intrínsecos del propio modelo:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tactibellum Surrogate v3 (b2386) | no disponible | no aplica | 66.69% accuracy (Benchmark B), 70.37% (Benchmark A) | MIT | Hugging Face (ONNX) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Acoplamiento a version: el modelo esta entrenado y validado para la build 2386 y la ABI version 1; cambios en el formato de unidades o en el balance del juego invalidan sus predicciones.
- Sin documentacion de arquitectura ni de datos de entrenamiento: no es posible auditar sesgos, distribucion de entrenamiento ni riesgos de sobreajuste a composiciones concretas.
- Riesgo de predicciones poco fiables fuera de distribucion: al ser un surrogate, su precision decae previsiblemente ante composiciones de unidades no representadas en los datos de entrenamiento.
- Metricas limitadas: solo se reportan accuracy y Brier score en dos benchmarks; no hay informacion sobre calibracion, intervalos de confianza ni rendimiento por clase.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero el modelo depende del proyecto Tactibellum y de sus propios terminos si se integra en el simulador.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de mantenimiento continuado ni de soporte por parte del autor.
- No es un modelo de lenguaje: no debe emplearse para tareas de generacion de texto, razonamiento o dialogo.

## Enlaces

- Hugging Face: https://huggingface.co/KyleDerErste/tactibellum-models
- Repositorio Tactibellum: https://github.com/KyleDerZweite/tactibellum
