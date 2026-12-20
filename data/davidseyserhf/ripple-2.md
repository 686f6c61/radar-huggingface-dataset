# DavidSeyserHF/ripple-2

## Resumen

ripple-2 es un modelo de accion vision-lenguaje (vision-language-action, VLA) y modelo de mundo (world-action-model) desarrollado por DavidSeyserHF, publicado bajo licencia Apache 2.0. Se construye sobre ripple-1 y droplet-1, con el codificador visual nvidia/C-RADIOv4-SO400M como backbone de percepcion, y esta disenado para control robotico en tiempo real en un unico chip: una RTX 4090 o un modulo Jetson AGX Orin/Thor.

Tecnicamente combina un transformer con bucles iterativos (looped transformer), flujo de matching (flow-matching) para la generacion de trayectorias motoras, un mecanismo de cadena de pensamiento asincrona y en streaming (async-CoT) con etiquetas think, y un modulo de sorpresa basado en prediccion JEPA para autocorreccion. El modelo emite simultaneamente chunks motores de 16x7 y tokens de CoT (planificacion, ejecucion, fallo, replanificacion) a partir de un unico prefill de vision-lenguaje, lo que reduce la latencia de control.

Su relevancia radica en que propone un esquema de inferencia eficiente (menos de 4,6 GB en FP16) que permite cerrar el bucle percepcion-razonamiento-accion a frecuencias de 18-22 Hz incluso en hardware Turing de 2018, y de forma estimada a 72-95 Hz en una RTX 4090. Esta pensado para investigacion en robotica manipulativa sobre los benchmarks LIBERO y el dataset DROID.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer), vision-language-action con world model, flow-matching para acciones, async-CoT en streaming y prediccion JEPA |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (referencia); no se detallan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria pytorch) |
| Tamano del repositorio | 0,6 GB |
| Backbone visual | nvidia/C-RADIOv4-SO400M |
| Modelos base | DavidSeyserHF/ripple-1, DavidSeyserHF/droplet-1, nvidia/C-RADIOv4-SO400M |
| Pipeline | robotics |

## Arquitectura y entrenamiento

ripple-2 es una extension de ripple-1 que anade dos innovaciones principales. La primera es un mecanismo de Shared-Prefill Asynchronous Micro-Chunk CoT: el prefijo de vision-lenguaje (C-RADIOv4 mas Droplet-1) se ejecuta una sola vez por tick y la cache KV se bifurca para emitir en paralelo un chunk motor de 16x7 con ODE de 2 pasos y k=3 tokens de CoT en streaming. La segunda es un modulo de autocorreccion basado en sorpresa del modelo de mundo: una proyeccion de 25 dimensiones (surprise_proj) compara el estado observado (s_t, z_t) con la prediccion a +0,8 s (s_hat, z_hat) y, si la discrepancia supera el umbral, dispara un vaciado de cola, pensamientos de recuperacion marcados como [MISS] y una escalada adaptativa del numero de bucles (R=1/2 a R=4).

El CoT se coloca antes de las consultas de mundo (world_queries), la consulta de propiocepcion (proprio_query) y el experto de accion (action_expert), de modo que los tokens de texto en streaming ([PLAN], [EXEC], [MISS], [REPLAN], [DONE]) influyen causalmente en la trayectoria motora. El entrenamiento parte de ripple-1 en su Stage 4 y sigue tres fases: 4.000 pasos de puente async-CoT con una mezcla del 80 % LIBERO y 20 % DROID real (recuperaciones de reagarre minadas de trayectorias humanas), 200 rollouts con perturbaciones dinamicas a mitad de alcance y 3.000 pasos de RECAP de autocorreccion con perturbaciones.

## Capacidades

- Generacion de trayectorias motoras en chunks de 16x7 mediante flow-matching con ODE de 2 pasos.
- Razonamiento en streaming con cadena de pensamiento asincrona y etiquetas think, con tokens de planificacion, ejecucion, fallo y replanificacion.
- Percepcion visual mediante el backbone C-RADIOv4-SO400M.
- Modelado de mundo con prediccion a corto plazo (+0,8 s) y deteccion de sorpresa para autocorreccion.
- Control de bucle cerrado con escalada adaptativa de bucles (R=1/2 a R=4) segun la incertidumbre.
- Soporte de tareas manipulativas multiobjeto en los entornos LIBERO (libero_object, libero_goal, libero_10).
- Capacidad de recuperacion ante perturbaciones dinamicas a mitad de alcance.
- Soporte multilingue: no disponible (no se documenta).
- Tool calling / function calling: no disponible.

## Casos de uso

- Manipulacion robotica en laboratorio sobre LIBERO: el modelo ejecuta tareas como transportar un objeto a un cesto o colocar un cuenco sobre una cocina a 18-22 Hz en hardware Turing, lo que permite validar politicas VLA en entornos simulados sin infraestructura de GPU de gama alta.
- Control en tiempo real en robot fisico con Jetson AGX Orin o Thor: al caber en menos de 4,6 GB en FP16, puede desplegarse en el propio robot para bucle cerrado de percepcion-accion sin depender de la nube.
- Recuperacion ante fallos de agarre: el modulo de sorpresa detecta desviaciones respecto a la prediccion a +0,8 s y emite pensamientos [MISS] y [REPLAN] para reintentar el agarre, util en tareas de pick-and-place con objetos deformables o resbaladizos.
- Investigacion en world models y JEPA aplicados a robotica: el modelo expone predicciones a corto plazo del estado y del latente, lo que permite estudiar la calidad de las representaciones aprendidas y la calibracion de la senal de sorpresa.
- Generacion de datos sinteticos de trayectorias: los chunks motores y los tokens de CoT pueden registrarse para construir datasets de demostraciones etiquetadas con razonamiento, utiles para entrenar politicas descendientes.
- Evaluacion comparativa de arquitecturas looped transformer: al ser un modelo pequeno y de codigo abierto, sirve como referencia para medir el impacto del numero de bucles (R) y del numero de pasos ODE en la tasa de exito y la latencia.
- Prototipado de pipelines async-CoT en produccion: el esquema de prefill compartido con bifurcacion de cache KV es reutilizable en otros dominios donde se necesite emitir accion y texto simultaneamente con un solo pase de vision-lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, tasas de exito en LIBERO) en la informacion disponible. La model card solo reporta mediciones de velocidad en una GPU robogpu (RTX 6000 Turing de 2018) con R=2, ODE=2 y 3 tokens de CoT por tick:

| Tarea | Tiempo por tick | Frecuencia de accion | Tokens CoT/s | Estado |
|---|---|---|---|---|
| libero_object (butter a basket) | 180,2 ms | 22,2 Hz | 16,6 | ok=True |
| libero_goal (bowl a stove) | 196,9 ms | 20,3 Hz | 15,2 | ok=True |
| libero_10 (2 objetos a basket) | 212,1 ms | 18,9 Hz | 14,1 | ok=True |

El autor estima que en una RTX 4090 el tiempo por tick bajaria a 42-55 ms, lo que equivaldria a 72-95 Hz de acciones y 55-70 tokens de CoT por segundo. Estas cifras son estimaciones del autor, no mediciones publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 4,6 GB en FP16 segun la model card.
- GPU recomendadas: RTX 4090 (objetivo principal) y Jetson AGX Orin o Thor para despliegue embebido. El autor midio en una RTX 6000 Turing de 2018.
- Cabe en GPU de consumo: si, en una RTX 4090 y, por el tamano de pesos (0,6 GB de repositorio), previsiblemente en GPUs de consumo con 8 GB o mas, aunque no se documentan mediciones en otras tarjetas.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el modelo se distribuye como pesos PyTorch/safetensors y se ejecuta con el codigo del autor.
- Latencia y throughput: 180-212 ms por tick en RTX 6000 Turing (18,9-22,2 Hz de acciones); estimacion de 42-55 ms por tick en RTX 4090 (72-95 Hz).

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para comparar ripple-2 con alternativas de la misma categoria (VLA o world-action models como OpenVLA, Octo o pi0). Los unicos puntos de comparacion documentados son sus propios predecesores:

| Modelo | Base | Tamano en disco | Licencia | Latencia documentada |
|---|---|---|---|---|
| ripple-2 | ripple-1 + droplet-1 + C-RADIOv4-SO400M | 0,6 GB (repo) | Apache 2.0 | 180-212 ms/tick en RTX 6000 Turing |
| ripple-1 | no disponible | no disponible | no disponible | no disponible |
| droplet-1 | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; el entrenamiento se apoya en LIBERO (simulacion) y en un 20 % de DROID real, lo que puede limitar la generalizacion a entornos fisicos fuera de esa distribucion.
- Riesgo de alucinacion: no se evalua; en un VLA el riesgo se manifiesta como trayectorias motoras incorrectas o pensamientos de planificacion incoherentes con el estado observado.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados. El CoT en streaming esta limitado a k=3 tokens por tick, lo que restringe la profundidad de razonamiento por paso.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones de sus modelos base (ripple-1, droplet-1 y nvidia/C-RADIOv4-SO400M), cuyas licencias no se detallan en la informacion disponible y deben verificarse antes de uso comercial.
- Caveat para produccion: el modelo tiene 0 descargas y 0 likes en Hugging Face y fue creado en diciembre de 2026, por lo que no hay validacion comunitaria ni soporte conocido. Las cifras de rendimiento en RTX 4090 son estimaciones del autor, no mediciones. No se documentan cuantizaciones alternativas ni integraciones con servidores de inferencia estandar.
- El despliegue requiere el codigo de inferencia del autor (prefill compartido, bifurcacion de cache KV, modulo de sorpresa), que no forma parte del repositorio de pesos descrito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DavidSeyserHF/ripple-2
- Modelo base ripple-1: https://huggingface.co/DavidSeyserHF/ripple-1
- Modelo base droplet-1: https://huggingface.co/DavidSeyserHF/droplet-1
- Backbone visual nvidia/C-RADIOv4-SO400M: https://huggingface.co/nvidia/C-RADIOv4-SO400M
