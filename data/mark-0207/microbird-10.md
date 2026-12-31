# mark-0207/microbird-10

## Resumen

MicroBird-10 (PyTorch Edition) es un agente de aprendizaje por refuerzo (RL) entrenado con PPO vectorizado para jugar a Flappy Bird a partir de cinco observaciones fisicas sin procesar. Lo desarrolla el usuario de Hugging Face mark-0207 y esta publicado en el repositorio `mark-0207/microbird-10` con licencia MIT.

Su relevancia no reside en el rendimiento bruto, sino en su minimalismo extremo: la politica de inferencia (actor) es una unica capa lineal `Linear(5 -> 1)` con 6 parametros (5 pesos y 1 sesgo), equivalentes a 24 bytes en FP32. Durante el entrenamiento se anade un critico `Linear(3 -> 1)` con 4 parametros, lo que suma 10 parametros FP32 (40 bytes) en total. Es, segun el autor, una de las politicas de control aprendidas mas pequenas posibles.

El checkpoint publicado `model/best.pt` alcanza 999/999 puntos en 20 de 20 semillas con la fisica estandar del entorno, verificado de forma independiente por el script `code/verify_999.py`. El proyecto incluye entorno, entrenador, verificador y exportador de repeticiones HTML5 en un unico repositorio de menos de 1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal minima sin capas ocultas: actor `Linear(5 -> 1)` y critico `Linear(3 -> 1)` |
| Parametros totales | 10 en FP32 (40 bytes) entrenamiento; 6 en inferencia (24 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (pasa de RL basado en observaciones, sin ventana de texto) |
| Tipos de cuantizacion | No disponible; el autor solo publica pesos FP32 |
| Idiomas soportados | No aplica (no es un modelo de lenguaje); la model card declara `en` |
| Licencia | MIT |
| Formato de pesos | `model/best.pt` (PyTorch) y `model/weights_10.json` (pesos legibles) |

## Arquitectura y entrenamiento

La politica es una capa lineal unica que recibe cinco observaciones normalizadas `[y_norm, vy_norm, dx1, dy1, dy2]` y emite un logit de accion que se interpreta como Bernoulli: el agente aletea si `sigmoid(actor_logit) >= 0.5`. No hay capas ocultas ni trayectorias futuras codificadas a mano. El critico, usado solo en entrenamiento, toma `[y_norm, vy_norm, dy1]` y produce un valor escalar de linea base.

El entrenamiento se realiza con PPO vectorizado sobre un entorno puro de NumPy (`code/microbird10_env.py`) con constantes fisicas `BASE_FLAP_VY = -0.019`, `BASE_GRAVITY = 0.0022`, `GAP_SIZE = 0.25` y `BIRD_R = 0.024`. El comando por defecto usa 400 actualizaciones, 256 entornos en paralelo y tasa de aprendizaje `1e-2`. No se documenta el numero de tokens, la composicion del dataset ni el uso de RLHF/DPO, porque no se trata de un modelo de lenguaje: la senal de recompensa es la puntuacion del juego. Como innovacion tecnica destacable, el autor subraya que el resultado 999/999 se verifica de forma independiente con un verificador que comprueba el sha256 del checkpoint registrado en `assets/eval_999.json` y aplica una politica determinista sin muestreo ni busqueda.

## Capacidades

- Control de un entorno concreto: juego de Flappy Bird con la fisica definida en `code/microbird10_env.py`.
- Politica de inferencia determinista: decision de aletear o no a partir de cinco observaciones fisicas.
- Verificacion reproducible: `code/verify_999.py` ejecuta 20 semillas y devuelve el codigo de salida 0 solo si todas alcanzan 999.
- Exportacion de repeticiones: `code/play_local.py` genera reproducciones HTML5 a partir de una partida local.
- Entrenamiento reanudable desde cero: `code/train_microbird10.py` reentrena con PPO vectorizado.
- Inferencia en CPU a aproximadamente 350 pasos por segundo en modo monoentorno.
- No dispone de tool calling, agentes multi-paso, generacion de texto, vision, audio ni capacidades multilingues.

## Casos de uso

- Docencia de aprendizaje por refuerzo: el modelo sirve para ilustrar PPO y la formulacion de actores y criticos con un ejemplo de 10 parametros que se puede entrenar, verificar y modificar en minutes.
- Divulgacion tecnica: presentar una politica aprendida de 24 bytes funciona como demostracion visual de que una red lineal puede resolver un control fisico sencillo si la observacion es informativa.
- Validacion de entornos RL: `code/verify_999.py` sirve como prueba de regresion reproducible para comprobar que un cambio en la fisica o en el entorno no rompe la politica.
- Reproduccion de resultados: el registro de sha256 en `assets/eval_999.json` y los 20 seeds fijos permiten reejecutar la comprobacion en cualquier maquina con Python 3.10 y PyTorch 2.1.
- Prototipado de politica de control embebida: con 6 parametros y 24 bytes, la politica cabe en microcontroladores y sirve de referencia para sistemas con presupuesto de memoria minimo en tareas de control similares.
- Generacion de demos interactivas: `code/play_local.py` exporta una repeticion HTML5 que se puede incrustar en una pagina web para mostrar una partida sin desplegar servidores de modelos.
- Estudio de mecanismos de PPO: comparar actor y critico de una sola capa frente a redes profundas permite aislar con claridad el efecto del value baseline y del numero de entornos vectorizados.

## Benchmarks y rendimiento

| Metrica | Resultado | Checkpoint/condicion |
|---|---|---|
| Semillas que alcanzan 999/999 (fisica estandar) | 20/20 (`won=True`) | `model/best.pt`, actualizacion de guardado 400 |
| Pasos por partida (fisica estandar) | 43.303 | `model/best.pt` |
| Apex de un solo aleteo | 0,0820 (40,6 % del hueco efectivo de 0,2020) | Entorno estandar |
| Rendimiento en CPU | ~350 pasos/s en inferencia monoentorno | `code/microbird10_env.py` |
| Robustez con domain randomization | No medida para este checkpoint | Prueba opcional con `--domain-rand` |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, porque el modelo no es de lenguaje.

## Requisitos de hardware

- Inferencia en CPU: el modelo ocupa 24 bytes en actor (40 bytes con critico), de modo que cabe en cualquier procesador; el autor reporta unos 350 pasos por segundo en monoentorno con NumPy.
- VRAM: practicamente nula; el checkpoint completo es de menos de 1 KB. No requiere GPU.
- GPU recomendadas: no aplica; cualquier GPU compatible con PyTorch aceleraria el entrenamiento vectorizado, pero no se documentan cifras por modelo.
- Compatibilidad con GPU de consumo: si, en cualquier GPU de consumo e incluso en CPU, por el tamano minimo de los tensores.
- Opciones de despliegue: scripts propios (`code/play_local.py`, `code/verify_999.py`) sobre Python 3.10+, PyTorch 2.1+ y NumPy 1.24+. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, porque no es un modelo de lenguaje.
- Latencia y throughput: ~350 pasos/s en CPU para el bucle de inferencia del entorno; no se publican latencias en GPU.
- Entrenamiento: comando documentado con 400 actualizaciones, 256 entornos vectorizados y tasa de aprendizaje `1e-2`; no se indica el tiempo total ni el hardware usado.

## Comparativa con modelos similares

| Aspecto | MicroBird-10 (mark-0207) | Politica DQN tipica para Flappy Bird | Redes MLP de RL para control (p. ej. 2x64 tanh) |
|---|---|---|---|
| Parametros | 10 entrenamiento / 6 inferencia | Tipicamente decenas o cientos de miles | Miles a decenas de miles |
| Arquitectura | Lineal unica, sin capas ocultas | Convencional con capas ocultas | MLP con varias capas |
| Algoritmo | PPO vectorizado | DQN o Double DQN | PPO, A2C o SAC |
| Entorno | Flappy Bird simplificado en NumPy | Flappy Bird o variantes | Varios entornos de control |
| Verificacion reproducible publicada | Si, con hash y 20 semillas | No disponible | No disponible |
| Licencia | MIT | Variable segun autor | Variable segun autor |
| Peso del artefacto | Menos de 1 KB | No disponible | No disponible |

Los modelos comparables citados no provienen de la informacion proporcionada; las columnas se describen como tipologias generales y no como productos concretos con cifras verificadas.

## Limitaciones y advertencias

- Entorno y tarea especificos: la politica solo sirve para el juego Flappy Bird definido en `code/microbird10_env.py`; no se puede reutilizar tal cual en otros dominios.
- Sin robustez medida: los resultados 999/999 corresponden a la fisica estandar; no se ha medido la robustez con domain randomization para este checkpoint.
- El techo de 999 puntos es un limite configurado (`max_score`) para la demo, no un maximo real de la politica.
- Politica determinista: la decision usa umbral 0,5 sobre el sigmoide del logit, sin muestreo ni busqueda; no se han documentado variantes estocasticas.
- Sesgos: no aplica en el sentido de sesgos sociales, pero la politica hereda el sesgo de la fisica y de la recompensa del entorno, y no se documenta ningun analisis de comportamiento fuera de distribucion.
- Riesgo de alucinacion: no aplica; el modelo no genera lenguaje.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion y manteniendo el aviso de copyright; no se documentan restricciones adicionales.
- Dependencias: requiere Python 3.10+, `torch>=2.1` y `numpy>=1.24`; el repo pesa aproximadamente 0,0 GB segun Hugging Face.
- Popularidad y soporte: 0 descargas y 0 likes en el momento de la consulta, por lo que no hay comunidad que haya reportado problemas ni mejoras.

## Enlaces

- Hugging Face: https://huggingface.co/mark-0207/microbird-10
- Repositorio clonable: https://huggingface.co/mark-0207/microbird-10 (git clone)
- Ficheros citados en la model card: `model/best.pt`, `model/config.json`, `model/weights_10.json`, `code/microbird10_model.py`, `code/microbird10_env.py`, `code/train_microbird10.py`, `code/play_local.py`, `code/verify_999.py`, `code/viewer_template.html`, `assets/eval_999.json`, `requirements.txt`, `LICENSE`
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos publicas asociados al modelo.
