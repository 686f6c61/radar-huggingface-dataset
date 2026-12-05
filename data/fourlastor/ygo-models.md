# fourlastor/ygo-models

## Resumen

`ygo-models` es una coleccion de redes neuronales entrenadas para jugar duelos de Yu-Gi-Oh!, desarrollada por el usuario fourlastor y publicada bajo licencia Apache 2.0. No se trata de un modelo de lenguaje: es un conjunto de checkpoints de aprendizaje por refuerzo (PPO) que actuan como agentes de juego, entrenados mediante la herramienta `ygo-training`. Cada red recibe como entrada una representacion estructurada del estado del duelo, definida por el proyecto `ygo-model-input`, y produce como salida una decision de juego.

El repositorio, de 15,8 GB, organiza las redes en generaciones. La generacion 1 contiene un campeon por cada uno de los 71 mazos de `ygo-policies`, cada uno con 7M de pesos entrenado desde cero para su mazo concreto. La generacion 2 amplia el conjunto a 512 mazos y anade redes "student" que destilan el conocimiento de todos los campeones en un unico modelo capaz de jugar cualquier mazo, en tres tamanos: 7M, 16M y 37M de parametros.

Su relevancia es acotada y especifica: es un ejemplo practico de entrenamiento multiagente con self-play y destilacion aplicado a un juego de cartas de gran complejidad combinatoria, no una herramienta de proposito general. La ficha se elabora a partir exclusivamente de la model card y los metadatos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feedforward para politica de juego (detalles internos no disponibles) |
| Parametros totales | 7M (campeones gen 1 y students 7M); 16M y 37M (students de mayor tamano); resto no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada es un estado de duelo estructurado, no una secuencia de texto) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch; exportacion a safetensors) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (checkpoint PyTorch de ygo-training, formato 15); exportable a safetensors |

## Arquitectura y entrenamiento

Las redes son politicas de aprendizaje por refuerzo entrenadas con PPO (Proximal Policy Optimization) sobre el motor de duelos de Yu-Gi-Oh!. La entrada del modelo la define `ygo-model-input`, que transforma el estado observable del duelo en un tensor; la model card menciona dimensiones de embedding de identidad de carta y de decision (por ejemplo, 96 y 192 para el tamano 7M, 192 y 384 para el 16M, 384 y 768 para el 37M), lo que sugiere una red con capas de embedding y proyecciones internas.

El entrenamiento combina imitacion y refuerzo. En la generacion 1, cada campeon de mazo se entrena desde cero con 240 actualizaciones de imitacion de un piloto scriptado, seguidas de 720 actualizaciones de PPO con 520 duelos por actualizacion, la mitad contra si mismo y la mitad contra pilotos de trece mazos. El student `seventy-one-champions` imita los duelos grabados de los campeones durante 11.360 actualizaciones y luego juega 21.900 actualizaciones de PPO contra si mismo. `batch-seven` se entrena por lotes con destilacion para retener lo aprendido. En la generacion 2, cada campeon parte de `batch-seven` y entrena 960 actualizaciones de PPO de 520 duelos, con self-play y, a partir de la quinta ronda, con la otra plaza fija en `batch-seven`. Los students se obtienen por destilacion de las probabilidades de los campeones durante 4.096 actualizaciones.

## Capacidades

- Jugar duelos de Yu-Gi-Oh! tomando decisiones de juego a partir del estado del duelo.
- Especializacion por mazo: cada campeon de la generacion 1 y 2 juega un mazo concreto.
- Generalizacion multi-mazo: los students juegan todos los mazos del pool (71 en gen 1, hasta 512 en gen 2).
- Aprendizaje por refuerzo con self-play y destilacion entre redes.
- Exportacion de checkpoints a safetensors para inferencia sin PyTorch.
- No soporta tool calling, agentes conversacionales, vision, audio ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Investigacion en aprendizaje por refuerzo: usar los checkpoints como linea base reproducible para estudiar PPO, self-play y destilacion en un dominio de juego complejo.
- Entrenamiento de agentes de juego de cartas: reutilizar `ygo-training` y `ygo-model-input` para entrenar nuevas politicas sobre el mismo motor.
- Evaluacion de estrategias por mazo: comparar el rendimiento de los campeones de cada mazo para analizar que estrategias aprende la red.
- Destilacion de politicas: emplear los students como ejemplo de como comprimir el conocimiento de cientos de especialistas en una sola red de 7M a 37M de parametros.
- Benchmark de agentes en Yu-Gi-Oh!: servir de referencia para comparar nuevas arquitecturas o algoritmos de RL en el mismo entorno.
- Despliegue de un agente de juego ligero: exportar los pesos a safetensors e integrarlos en un motor de inferencia sin PyTorch para partidas automatizadas o demos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: muy reducida para los modelos de 7M a 37M de parametros; cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; no se requieren A100 ni H100 para inferencia.
- Cabe en GPU consumer: si, practicamente en cualquier tarjeta actual.
- Opciones de despliegue: inferencia mediante `ygo_training.checkpoints.load_inference_model` (PyTorch) o exportacion a safetensors con `tools/export_checkpoint.py` para entornos sin PyTorch.
- Latencia y throughput: no disponibles. El coste dominante no es la red sino el motor de duelos.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (agentes RL para Yu-Gi-Oh!) con los que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas ni soporta conversacion.
- Dominio cerrado: solo funciona dentro del motor de duelos y el formato de entrada de `ygo-model-input`.
- Los checkpoints `.pt` son pickles: cargar unicamente ficheros de confianza por riesgo de ejecucion de codigo.
- El motor de duelos y los scripts de cartas usados en el entrenamiento estan bajo AGPL-3.0 y no forman parte de los ficheros; su uso conjunto puede imponer obligaciones de licencia adicionales.
- Yu-Gi-Oh! y los nombres de sus cartas son marcas de Konami; el proyecto no esta afiliado ni respaldado por Konami y no incluye arte del juego.
- Riesgo de sobreajuste a los mazos y pilotos de entrenamiento; el rendimiento fuera del pool de mazos no esta documentado.
- No hay datos publicados de benchmarks, sesgos ni evaluacion cuantitativa de rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/fourlastor/ygo-models
- Repositorio de entrenamiento: https://github.com/fourlastor/ygo-training
- Definicion de entrada del modelo: https://github.com/fourlastor/ygo-model-input
- Mazos y politicas: https://github.com/fourlastor/ygo-policies
