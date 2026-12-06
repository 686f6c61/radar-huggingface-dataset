# ahm3texe/neurodino

## Resumen

NeuroDino es una red neuronal de muy pequeno tamano entrenada mediante neuroevolucion para jugar al juego del dinosaurio de Chrome (T-Rex runner). No es un modelo de lenguaje ni un transformer: es un perceptron multicapa (MLP) de 899 parametros implementado con NumPy, sin framework de aprendizaje automatico, que recibe 12 senales del estado del juego y emite una de tres acciones (saltar, agacharse o correr). Lo desarrolla el usuario ahm3texe y se distribuye con licencia MIT.

Su interes no reside en capacidades generativas, sino en ser un ejemplo reproducible y didactico de neuroevolucion aplicada a un entorno de control en tiempo real. La version actual (v3) parte de un algoritmo genetico sobre 50 redes por generacion y anade una fase de descenso de gradiente para corregir el unico fallo sistematico que quedaba: no agacharse en el aire para caer mas rapido ante un obstaculo inminente.

El modelo se publica en formato safetensors (float64) junto con los pesos en JSON para el visor web, los registros de entrenamiento y las versiones anteriores (v1 y v2). Es relevante como referencia de bajo coste computacional: entrena e infiere en CPU, con un coste de inferencia de una multiplicacion matricial de 12x56 y 56x3 por fotograma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptron multicapa (MLP) con activacion tanh en la capa oculta y softmax en la salida |
| Parametros totales | 899 (pesos 12x56 + 56x3 = 840; sesgos 56 + 3 = 59) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; recibe 12 entradas por fotograma) |
| Tipos de cuantizacion | no disponible (pesos en float64; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (float64) y JSON (`best-brain.json`) |

## Arquitectura y entrenamiento

La red es un MLP de 12 entradas, 56 neuronas ocultas con tanh y 3 salidas con softmax (saltar, agacharse, correr). Las neuronas ocultas 48 a 55 alimentan unicamente la salida de agacharse; sus pesos hacia saltar y correr son cero, un detalle de diseno que aísla la funcion de caida rapida del resto del comportamiento. Las entradas codifican distancia, tipo y anchura de los dos obstaculos mas proximos, velocidad del juego, hueco entre obstaculos y estado del dinosaurio (altura, velocidad vertical, en el aire, agachado), normalizadas a rangos acotados.

El entrenamiento combina dos fases. La v1 se obtuvo con un algoritmo genetico de 50 redes por generacion durante 83 generaciones, con elitismo de dos individuos, seleccion por torneo, cruce uniforme y mutacion gaussiana. La v2 continuo el mismo esquema 40 generaciones mas, evaluando cada red en 10 partidas identicas por generacion y seleccionando sobre partidas de validacion. La v3 mantiene intactos los pesos de v2 y anade las 8 neuronas dedicadas a agacharse, entrenadas por descenso de gradiente sobre etiquetas generadas al reproducir cada fotograma en el aire dos veces (con y sin agacharse); despues se rebaja el sesgo de la salida de agacharse en 1. El resultado es que todos los saltos de v3 son exactamente los de v2.

## Capacidades

- Control de un agente en el juego T-Rex de Chrome: decide entre saltar, agacharse o correr en cada fotograma.
- Inferencia en tiempo real sin GPU: una multiplicacion matricial de 12x56 y otra de 56x3 por fotograma.
- Caida rapida en el aire mediante la accion de agacharse (anadida en v3).
- Reproducibilidad completa: pesos en dos formatos, registros de entrenamiento y partidas de evaluacion publicadas.
- Ejecucion sin dependencias de frameworks de ML (solo NumPy y safetensors).
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues.

## Casos de uso

- Docencia de neuroevolucion: el modelo y su codigo permiten reproducir un algoritmo genetico completo sobre un entorno de control real, con registros de cada generacion para analizar convergencia y diversidad.
- Demostracion de neuroevolucion en navegador: el Space de Hugging Face dibuja la red junto al juego, lo que sirve para explicar visualmente como un MLP pequeno toma decisiones fotograma a fotograma.
- Benchmark de entornos de simulacion: al publicarse las 200 partidas de test y 1.000 partidas nuevas, se puede usar como referencia para comparar variantes del juego o del bucle de simulacion.
- Estudio de hibridacion genetica-gradiente: la v3 ilustra como anadir una fase de descenso de gradiente sobre un subconjunto de neuronas para corregir un fallo sistematico sin alterar el comportamiento ya aprendido.
- Prototipo de agentes para juegos tipo endless runner: sirve como base para portar el esquema de entradas y acciones a otros juegos de desplazamiento lateral con obstaculos.
- Ejemplo minimo de despliegue de pesos en safetensors: util para probar pipelines de carga y serializacion de modelos sin la complejidad de un transformer.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el motor del sitio web, con partidas de cuatro horas:

| Version | Partidas | Terminadas antes de velocidad maxima | Duraron 4 horas | Choques a velocidad maxima |
|---|---|---|---|---|
| v1 | 200 (test) | 113 | 85 | 2 |
| v2 | 200 (test) | 0 | 190 | 10 |
| v3 | 200 (test) | 0 | 198 | 2 |
| v2 | 1.000 nuevas | 0 | 960 | 40 (1 cada ~100 h) |
| v3 | 1.000 nuevas | 0 | 997 | 3 (1 cada ~1.300 h) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; los pesos ocupan unos pocos kilobytes en float64.
- GPU recomendadas: no requiere GPU; funciona en CPU.
- Cabe en cualquier GPU de consumo y en cualquier CPU moderna, incluidos dispositivos de bajos recursos.
- Opciones de despliegue: NumPy y safetensors directamente, o el visor web del Space; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este modelo.
- Latencia y throughput: una inferencia por fotograma a 60 fps es trivial para cualquier CPU; no se publican mediciones formales de latencia.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (MLP neuroevolutivo para el juego T-Rex de Chrome) con parametros, contexto, rendimiento y licencia documentados.

## Limitaciones y advertencias

- Solo aprende a agacharse para caer rapido en el aire, no para pasar bajo un pajaro: la entrada de actividad del obstaculo solo marca el pajaro mas alto, que no requiere accion, por lo que un pajaro bajo el cual habria que agacharse se representa igual que uno bajo que se puede saltar.
- La sincronizacion esta ajustada a aproximadamente un fotograma; ejecutado en otro bucle de juego los resultados cambian por completo (la evaluacion de v1 en el repositorio lo documenta).
- Solo percibe dos obstaculos y distingue distancias hasta 50 fotogramas por delante; el hueco entre obstaculos nunca supera 0 con los espaciados normales de Chrome.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- Riesgo de alucinacion no aplica; el riesgo es de fallo de control en estados no vistos durante el entrenamiento.
- Licencia MIT permite uso comercial y modificacion; el juego original (Chromium T-Rex runner) es BSD-3-Clause y el proyecto no esta afiliado a Google.
- No se documentan sesgos sociales ni limitaciones de idioma porque el modelo no procesa lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahm3texe/neurodino
- Space de demostracion: https://huggingface.co/spaces/ahm3texe/neurodino
- Repositorio de codigo: https://github.com/ahm3texe/NeuroDino
- Paper (ingles): https://ahm3texe-neurodino.static.hf.space/paper/neurodino-en.pdf
- Paper (turco): https://ahm3texe-neurodino.static.hf.space/paper/neurodino.pdf
- Implementacion de sensores: https://github.com/ahm3texe/NeuroDino/blob/main/neurodino/sensors.py
- Pipeline de entrenamiento v3: https://github.com/ahm3texe/NeuroDino/tree/main/training
- Partidas de evaluacion: https://github.com/ahm3texe/NeuroDino/tree/main/evaluation
