# kevin0002/LendMeYourHands-robotwin

## Resumen

LendMeYourHands-robotwin es un world-action model (WAM) para manipulacion robotica desarrollado por kevin0002 (investigacion academica vinculada al paper "Lend Me Your Hands: Exploring Egocentric-Only Pretraining of World Action Models", arXiv:2612.15069). Se trata de un ajuste fino (post-training) del modelo base LendMeYourHands-pretrain, entrenado sobre 21.450 pasos de demostraciones limpias del simulador RoboTwin 2.0 y evaluado en escenas aleatorizadas.

El modelo resuelve el problema de la manipulacion robotica generalizable: predice acciones de manipulacion a partir de observaciones visuales y de estado del robot, combinando un objetivo de world model (prediccion del entorno) con la generacion de acciones. Su relevancia actual radica en que explora el preentrenamiento exclusivamente con datos egocentricos humanos (OpenAoE y Gen-HumanEgo) como alternativa al coste de recopilar demostraciones robotizadas a gran escala.

El repositorio contiene los pesos en un archivo `.pt` (12,4 GB en total) junto con estadisticas de normalizacion de estado y accion (`norm_stats.json`). No se dispone de informacion publica sobre arquitectura interna, numero de parametros ni longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model (WAM); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotics, no linguistico) |
| Licencia | MIT |
| Formato de pesos | `.pt` (checkpoint PyTorch cargado con `wam.training.checkpoint.load_wam_checkpoint`) |

Datos adicionales: tamano del repositorio 12,4 GB; pipeline tag `robotics`; modelo base `kevin0002/LendMeYourHands-pretrain`; 21.450 pasos de post-entrenamiento sobre RoboTwin 2.0.

## Arquitectura y entrenamiento

La model card describe el modelo como un world-action model (WAM) preentrenado unicamente con datos egocentricos humanos y posteriormente ajustado en el simulador RoboTwin 2.0. El preentrenamiento se realizo durante 90.000 pasos sobre anotaciones egocentricas procesadas (OpenAoE y Gen-HumanEgo, publicadas en el dataset `LendMeYourHands-data`). El post-entrenamiento en RoboTwin 2.0 se ejecuto con la configuracion `configs/posttrain/robotwin.yaml` durante 21.450 pasos sobre demostraciones limpias y se evaluo en escenas aleatorizadas.

No se detalla en la informacion disponible el tipo de backbone (transformer, difusion, hibrido), el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF/DPO. Tampoco se especifica si el modelo predice directamente acciones o si genera futuros visuales como paso intermedio, aunque la etiqueta `world-action-model` sugiere un objetivo conjunto de prediccion del mundo y de la accion. El archivo `norm_stats.json` indica que el modelo consume estado y produce acciones normalizados.

## Capacidades

- Prediccion de acciones de manipulacion robotica a partir de observaciones egocentricas.
- Modelado del entorno (world model) combinado con generacion de acciones.
- Ajuste especifico para el benchmark y simulador RoboTwin 2.0, con evaluacion en escenas aleatorizadas.
- Carga de pesos mediante la libreria `wam` (`wam.training.checkpoint.load_wam_checkpoint`).
- Normalizacion de estado y accion mediante `norm_stats.json` (`WAM_NORM_STATS`).
- Soporte de tool calling: no disponible.
- Soporte de agentes multi-paso: no disponible.
- Capacidades multilingues: no aplicable (modelo no linguistico).
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.

## Casos de uso

- Manipulacion robotica en simulador RoboTwin 2.0: el modelo se usa como politica entrenada para tareas de manipulacion en escenas aleatorizadas, aprovechando su ajuste especifico sobre 21.450 pasos de demostraciones limpias del simulador. Es el caso de uso principal y el unico validado explicitamente en la model card.
- Investigacion en world-action models: sirve como punto de partida reproducible (licencia MIT, pesos publicos) para estudiar el efecto del preentrenamiento egocentrico frente a datos robotizados en tareas de manipulacion.
- Generacion de datos sinteticos de manipulacion: al combinar world model y politica, puede emplearse en pipelines de aumento de datos para entrenar otras politicas en RoboTwin 2.0.
- Transferencia a entornos reales (experimental): el preentrenamiento con datos humanos egocentricos sugiere potencial de transferencia a manipulacion con manos humanas o robots antropomorficos, aunque no hay validacion publicada en hardware real en la informacion disponible.
- Evaluacion comparativa de politicas: junto con `LendMeYourHands-libero` (post-entrenado en LIBERO), permite comparar el rendimiento de un mismo preentrenamiento en dos benchmarks de manipulacion distintos.
- Base para ajuste fino en tareas especificas: al ser un checkpoint post-entrenado con licencia MIT, puede reentrenarse sobre demostraciones propias de un simulador o robot concreto partiendo de `LendMeYourHands-pretrain` o de este checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluacion en escenas aleatorizadas de RoboTwin 2.0, pero no incluye cifras de exito ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 12,4 GB, lo que da una cota inferior orientativa del orden de 12-16 GB en precision de checkpoint, pero no se especifica el tipo de precision ni el pico de memoria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por el tamano del checkpoint (12,4 GB) es plausible que requiera GPUs con al menos 16-24 GB de VRAM, pero es una estimacion no verificada.
- Opciones de despliegue: carga mediante la libreria `wam` del repositorio de codigo (https://github.com/kevin2000A/LendMeYourHands); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de robotics.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LendMeYourHands-robotwin | WAM post-entrenado en RoboTwin 2.0 | no disponible | no disponible | MIT | Pesos publicos en HF |
| LendMeYourHands-libero | WAM post-entrenado en LIBERO | no disponible | no disponible | MIT (mismo autor) | Pesos publicos en HF |
| LendMeYourHands-pretrain | WAM preentrenado (90k pasos, egocentrico) | no disponible | no disponible | MIT (mismo autor) | Pesos publicos en HF |

No se dispone de informacion sobre otros world-action models comparables (parametros, contexto, rendimiento) en la informacion proporcionada, por lo que la comparativa con alternativas externas queda como no disponible.

## Limitaciones y advertencias

- Entrenado y evaluado en el simulador RoboTwin 2.0; no hay evidencia publicada de rendimiento en robots reales.
- No se publican cifras de exito ni benchmarks, lo que impide valorar su rendimiento frente a alternativas.
- No se especifican arquitectura, numero de parametros ni datos de entrenamiento detallados, lo que dificulta la reproducibilidad completa.
- El modelo depende de la libreria `wam` y de `norm_stats.json` para cargar pesos y normalizar estado/accion; un uso fuera de ese pipeline requiere adaptacion.
- Licencia MIT: permite uso comercial sin restricciones, pero el autor no ofrece garantias ni soporte.
- Riesgo de sobreajuste al simulador RoboTwin 2.0 y a las condiciones de las demostraciones limpias empleadas en el post-entrenamiento.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no aplicable en el sentido linguistico; en robotics el riesgo equivalente es la generacion de acciones invalidas fuera de la distribucion de entrenamiento, no cuantificado en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validacion por la comunidad muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/kevin0002/LendMeYourHands-robotwin
- Modelo base: https://huggingface.co/kevin0002/LendMeYourHands-pretrain
- Variante LIBERO: https://huggingface.co/kevin0002/LendMeYourHands-libero
- Dataset: https://huggingface.co/datasets/kevin0002/LendMeYourHands-data
- Paper: https://arxiv.org/abs/2612.15069
- Codigo: https://github.com/kevin2000A/LendMeYourHands
- Pagina del proyecto: https://kevin2000a.github.io/lend_me_your_hands/
