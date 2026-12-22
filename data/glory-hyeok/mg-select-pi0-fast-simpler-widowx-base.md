# glory-hyeok/mg-select-pi0-fast-simpler-widowx-base

## Resumen

MG-Select pi0-FAST sobre SIMPLER-WidowX es un checkpoint de robótica de tipo vision-language-action (VLA) publicado por el usuario glory-hyeok, asociado al artículo "MG-Select: Verifier-free Test-Time Sampling for Vision-Language-Action Models" (ICLR 2026). El modelo es un ajuste fino de pi0-FAST (a su vez derivado de PaliGemma) entrenado sobre el conjunto de datos BridgeData V2 en formato LeRobot, con el objetivo de predecir acciones de manipulacion a partir de observaciones visuales e instrucciones en lenguaje natural.

La relevancia del checkpoint reside en que sirve como modelo base para el metodo MG-Select, una tecnica de muestreo en tiempo de inferencia sin verificador que selecciona entre varias acciones candidatas generadas por el modelo. El repositorio ocupa 10,9 GB e incluye los pesos en formato de parametros del framework openpi, junto con estadisticas de normalizacion y un vocabulario de 1357 tokens de accion FAST. El autor advierte explicitamente de que este checkpoint no es el que respalda las tablas del articulo, por lo que sus resultados pueden diferir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action basada en pi0-FAST (derivada de PaliGemma), con decodificacion autoregresiva de tokens de accion FAST |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones del benchmark SIMPLER-WidowX estan en ingles) |
| Licencia | Gemma Terms of Use (pesos, por ser derivado de Gemma); codigo Apache-2.0 |
| Formato de pesos | parametros del framework openpi (directorio `params/`, pesos EMA) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino estandar de pi0-FAST, un modelo vision-language-action que representa las acciones del robot como una secuencia de tokens discretos (vocabulario FAST de 1357 tokens presentes en los datos de entrenamiento) y las genera de forma autoregresiva condicionada por la imagen de observacion y la instruccion textual. Al estar construido sobre PaliGemma, hereda la arquitectura de vision-language de Gemma. No se dispone de datos sobre el numero de parametros, la composicion exacta del dataset de preentrenamiento ni el uso de RLHF o DPO.

El entrenamiento se realizo con la configuracion `pi0_fast_bridge` del codigo liberado, partiendo de `pi0_fast_base` y utilizando el dataset `IPEC-COMMUNITY/bridge_orig_lerobot` (BridgeData V2). El checkpoint corresponde al paso 9999. El repositorio incluye `assets/bridge/norm_stats.json` con las estadisticas de normalizacion de los datos de entrenamiento y `assets/bridge/action_vocab.json` con el vocabulario de acciones sobre el que MG-Select calcula sus puntuaciones de confianza. La innovacion asociada al metodo MG-Select es el muestreo best-of-n en tiempo de inferencia sin verificador externo, con parametros recomendados de n=4, temperatura 0,1 y temperatura de referencia 10,0 con referencia de estado.

## Capacidades

- Prediccion de acciones roboticas de manipulacion a partir de imagenes e instrucciones en lenguaje natural.
- Generacion autoregresiva de secuencias de tokens de accion FAST.
- Soporte de decodificacion greedy y de muestreo best-of-n mediante MG-Select.
- Integracion con el cliente de evaluacion del benchmark SIMPLER-WidowX.
- No se ha documentado soporte de tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento extendido.
- Capacidades multilingues no documentadas; el entrenamiento se basa en instrucciones en ingles de BridgeData V2.

## Casos de uso

- Evaluacion de investigacion en manipulacion robotica: el checkpoint permite reproducir el benchmark SIMPLER-WidowX con la configuracion `pi0_fast_bridge` y comparar decodificacion greedy frente a MG-Select en las mismas condiciones.
- Punto de partida para ajuste fino en nuevos dominios roboticos: al ser un modelo base entrenado sobre BridgeData V2, puede servir como inicializacion para tareas de manipulacion con brazos WidowX.
- Estudio de tecnicas de test-time sampling: el repositorio incluye el vocabulario de acciones y las estadisticas de normalizacion necesarias para implementar y comparar metodos de seleccion de acciones.
- Prototipado de politicas VLA en simulacion: el modelo se puede servir con `scripts/serve_policy.py` y conectarse al cliente del benchmark para experimentos en entornos simulados.
- Analisis de calibracion de modelos VLA: las puntuaciones de confianza de MG-Select sobre los 1357 tokens de accion permiten estudiar la incertidumbre de la politica.
- Reproducibilidad de articulos: el codigo Apache-2.0 y el checkpoint permiten replicar los experimentos del articulo de ICLR 2026 en un entorno controlado.

## Benchmarks y rendimiento

| Metodo | Tasa de exito (%) |
|---|---|
| Decodificacion greedy | 39,6 |

Resultados del checkpoint publicados por el autor: 4 tareas x 24 configuraciones de objetos, semilla de entorno 7, tasa de exito media en porcentaje. El autor indica que MG-Select se promedia sobre tres semillas de politica, pero no se proporciona el valor numerico de MG-Select para este checkpoint concreto. Tampoco se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 10,9 GB, lo que da una cota inferior del espacio en disco necesario para los pesos; la VRAM requerida para inferencia no esta documentada.
- GPU recomendadas: no disponible. Por el tamano del repositorio, es previsible que requiera GPU con al menos 16-24 GB de VRAM en precision completa, pero no hay datos confirmados.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el autor proporciona `scripts/serve_policy.py` del repositorio MG-Select; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mg-select-pi0-fast-simpler-widowx-base | no disponible | no disponible | 39,6 % greedy en SIMPLER-WidowX | Gemma Terms of Use | Hugging Face |
| mg-select-pi0-fast-simpler-widowx-joint | no disponible | no disponible | no disponible | Gemma Terms of Use | Hugging Face |
| pi0-FAST base | no disponible | no disponible | no disponible | Gemma Terms of Use | openpi |

La unica alternativa directamente comparable documentada es la variante `joint` del mismo autor, que corresponde al otro ajuste fino del articulo. No se dispone de datos de rendimiento de pi0-FAST base ni de otros modelos VLA en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte de que este checkpoint no es el que respalda las tablas del articulo, por lo que sus resultados pueden diferir de los publicados.
- Solo se ha publicado la tasa de exito de decodificacion greedy (39,6 %); no hay datos de MG-Select para este checkpoint.
- Los pesos son un derivado de Gemma y estan sujetos a los Gemma Terms of Use, con restricciones para uso comercial que deben revisarse antes de desplegar.
- El modelo esta entrenado especificamente para el benchmark SIMPLER-WidowX y BridgeData V2; su generalizacion a otros robots, entornos o tareas no esta documentada.
- No hay informacion sobre sesgos, riesgo de alucinacion en instrucciones, ni comportamiento fuera de distribucion.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar un despliegue en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/glory-hyeok/mg-select-pi0-fast-simpler-widowx-base
- Variante joint: https://huggingface.co/glory-hyeok/mg-select-pi0-fast-simpler-widowx-joint
- Articulo (arXiv): https://arxiv.org/abs/2510.05681
- Codigo: https://github.com/suhyeok-jang/MG-Select
- Pagina del proyecto: https://suhyeok-jang.github.io/MG-Select/
- OpenReview: https://openreview.net/forum?id=UD4Rw8MOEK
- Dataset: https://huggingface.co/datasets/IPEC-COMMUNITY/bridge_orig_lerobot
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
