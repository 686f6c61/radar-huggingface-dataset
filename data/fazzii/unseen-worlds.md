# fazzii/unseen-worlds

## Resumen
`fazzii/unseen-worlds` es un modelo minúsculo de 656 parametros que resuelve un problema concreto de diseno de experimentos: dado un mundo con una regla oculta y las observaciones acumuladas tras ejecutar pruebas, puntua las ocho pruebas posibles y recomienda cual ejecutar a continuacion maximizando la ganancia de informacion. Lo desarrolla Faizan Farooq (usuario `fazzii`) y se publica bajo licencia MIT en Hugging Face, con el dataset asociado `fazzii/unseen-worlds` y codigo en GitHub.

La red tiene 18 entradas, una capa oculta de 24 unidades tanh y 8 salidas; cada salida predice la ganancia de informacion en bits de una prueba candidata. Es un caso de estudio de aprendizaje por imitacion a escala extrema, no un modelo de proposito general: el autor lo presenta como "un modelo de 656 parametros que elige el siguiente experimento".

Su relevancia ahora es metodologica: demuestra que una red de 656 parametros entrenada con 8.640 ejemplos (432 mundos, 90 epocas de Adam, solo CPU) puede igualar a su profesor heuristico de ganancia de informacion en 288 mundos de evaluacion no vistos, resolviendo 288/288 frente a 63,8/288 de una politica aleatoria y 60/288 del mejor plan fijo. Publicado el 29 de diciembre de 2026, el repo ocupa 0,0 GB y registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptron multicapa: 18 entradas, 24 unidades ocultas con activacion tanh, 8 salidas |
| Parametros totales | 656 (segun la model card; el recuento del Hub figura sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; la entrada es un vector fijo de 18 valores) |
| Tipos de cuantizacion | No disponible; pesos publicados en float32 |
| Idiomas soportados | No aplica / no disponibles (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | `model.safetensors` (float32) y `chooser.json` (checkpoint original) |

## Arquitectura y entrenamiento
El modelo es una red neuronal feedforward minima: 18 entradas, una capa oculta de 24 neuronas tanh y 8 salidas. Las entradas codifican el vector unitario de la aceleracion inicial (indices 0 y 1), que prueba `a` se ha ejecutado ya (indices `2 + 2a`) y la respuesta a la prueba `a` en unidades de la aceleracion inicial (indices `3 + 2a`). Las ocho salidas representan la ganancia de informacion predicha, en bits, de cada una de las ocho pruebas candidatas; el uso consiste en descartar las ya ejecutadas y tomar la de mayor valor.

El espacio de reglas posibles esta listado de antemano, ocho por familia, y un programa exacto implementa la eliminacion y los pronosticos: el modelo solo elige las pruebas, nunca descubre fisica. El entrenamiento se hizo por imitacion de una politica de ganancia de informacion escrita a mano, con 8.640 ejemplos procedentes de 432 mundos, 90 epocas de Adam, semilla 731 y ejecucion exclusivamente en CPU. El MSE final de entrenamiento fue 0,0081. No se documenta RLHF, DPO ni decodificacion especulativa.

## Capacidades
- Puntuacion de pruebas candidatas: produce 8 valores de ganancia de informacion en bits a partir del estado de observacion actual.
- Seleccion de la siguiente prueba: recomienda la accion con mayor puntuacion descartando las ya ejecutadas.
- Integracion en bucles de diseno experimental iterativo: alimenta con observaciones actualizadas y vuelve a puntuar tras cada prueba.
- Prediccion de la utilidad esperada de una accion de informacion (information gain estimation).
- Inferencia determinista y verificada: `model.safetensors` reproduce las mismas elecciones que el checkpoint original en las 864 decisiones de la evaluacion (3 pruebas en cada uno de 288 mundos).
- No dispone de generacion de texto, codigo, vision, audio, tool calling, capacidades de agente ni soporte multilingue.

## Casos de uso
- Seleccion de la siguiente prueba en entornos con reglas discretas: el modelo puntua las ocho pruebas disponibles y elige la de mayor ganancia de informacion esperada, reduciendo el tiempo hasta identificar la regla oculta frente a planes fijos.
- Aprendizaje activo en simulaciones didacticas: el Space del proyecto permite jugar al experimento y, por debajo, el modelo decide que prueba ejecutar primero.
- Ensenanza de imitacion a escala extrema: sirve como ejemplo reproducible (656 parametros, 90 epocas de Adam, solo CPU) para ensenar por que una red pequena puede igualar a una heuristica en una tarea acotada.
- Prototipado de politicas de diseno experimental: actuando como baseline barato antes de entrenar modelos mayores, fija un techo de referencia (288/288 mundos resueltos, error medio de pronostico 0).
- Verificacion de portabilidad de pesos: el par `model.safetensors`/`chooser.json` permite comprobar que una conversion de formato conserva exactamente las decisiones del checkpoint original en 864 casos.
- Pipeline de investigacion sobre el dataset asociado: reproducir los resultados de `FINDINGS.md` sobre las 432 trayectorias de entrenamiento y las 288 de evaluacion con dependencias minimas (numpy, safetensors, huggingface_hub).

## Benchmarks y rendimiento
Los datos publicados en la model card comparan estrategias sobre 288 mundos de evaluacion no vistos; todas usan el mismo predictor y solo cambia la seleccion de pruebas.

| Como se eligen las pruebas | Mundos resueltos | Error medio de pronostico |
|---|---:|---:|
| Este modelo | 288 / 288 | 0 |
| Ganancia de informacion (el profesor imitado) | 288 / 288 | 0 |
| Mejor plan fijo, elegido sobre mundos de entrenamiento | 60 / 288 | 2,65 |
| Aleatorio (16 semillas) | 63,8 / 288 de media | 5,70 |

El plan fijo obtiene menor error que la politica aleatoria pero no resuelve mas mundos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible, y no aplican a este modelo.

## Requisitos de hardware
- VRAM estimada: practicamente nula; 656 parametros en float32 equivalen a unos 2,6 KB de pesos.
- GPU recomendadas: ninguna; el proyecto se entreno y ejecuta solo en CPU.
- GPU de consumo: cabe en cualquier CPU o GPU, incluidos entornos embebidos; no es necesaria GPU.
- Opciones de despliegue: inferencia directa con numpy y safetensors (dependencias: numpy, safetensors, huggingface_hub), codigo en `predict.py`; no hay soporte para vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion de la model card; dada la carga en CPU, el cuello de botella sera la logica Python, no la red.
- Tamano del repositorio en el Hub: 0,0 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fazzii/unseen-worlds` | 656 | No aplica (entrada vectorial fija de 18 valores) | 288/288 mundos resueltos, error 0 | MIT | Hugging Face + Space + GitHub |
| Politica de ganancia de informacion (profesor heuristica) | No es una red neuronal | No aplica | 288/288 mundos resueltos, error 0 | No disponible | Implementacion en el codigo del proyecto |
| Mejor plan fijo de referencia | No es una red neuronal | No aplica | 60/288 mundos resueltos, error 2,65 | No disponible | Referencia de evaluacion del proyecto |
| Politica aleatoria | No es una red neuronal | No aplica | 63,8/288 de media (16 semillas), error 5,70 | No disponible | Referencia de evaluacion del proyecto |

No disponible: alternativas de terceros comparables fuera del proyecto.

## Limitaciones y advertencias
- No descubre fisica: las reglas posibles estan predefinidas (ocho por familia) y la eliminacion y los pronosticos los ejecuta un programa exacto; la red solo elige pruebas.
- No supera a su profesor: fue entrenada para copiar una politica de ganancia de informacion escrita a mano y solo la iguala; no se espera mejor rendimiento en distribuciones distintas.
- Entorno idealizado: el mundo es limpio y cerrado, sin ruido de sensores, sin colisiones y sin reglas fuera de la lista, por lo que la generalizacion a problemas reales no esta demostrada.
- Evaluacion estrecha: 216 de los 288 mundos varian solo las posiciones iniciales; los otros 72 usan pares familia-fuerza ausentes en entrenamiento, aunque cada fuerza y cada regla se vieron por separado, y las entradas ya eliminan la fuerza del campo.
- Alcance de la aplicacion muy especifico: no procesa texto, no tiene soporte multilingue ni capacidad conversacional; no sirve como sustituto de un modelo de lenguaje.
- Recuento de parametros sin verificar en el Hub: el propio cargador advierte que el recuento no esta verificado y que no se infiera tamano de pesos ni VRAM a partir de el; las cifras de 656 parametros proceden de la model card.
- Adopcion practica nula en el momento de la consulta: 0 descargas y 0 likes; no existe ecosistema de herramientas ni comunidad probada.
- Licencia MIT permisiva para uso comercial, con la obligacion habitual de mantener el aviso de copyright y la licencia; aun asi, su utilidad comercial es marginal dado el dominio acotado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/fazzii/unseen-worlds
- Space de demostracion: https://huggingface.co/spaces/fazzii/unseen-worlds
- Dataset: https://huggingface.co/datasets/fazzii/unseen-worlds
- Repositorio de codigo: https://github.com/faizan896/unseen-worlds
- Script de entrenamiento: https://github.com/faizan896/unseen-worlds/blob/main/scripts/train.py
- Resultados completos (FINDINGS.md): https://github.com/faizan896/unseen-worlds/blob/main/FINDINGS.md
- Sitio del autor: https://faizan.sh
