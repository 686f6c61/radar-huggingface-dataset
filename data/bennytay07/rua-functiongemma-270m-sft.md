# bennytay07/rua-functiongemma-270m-sft

## Resumen

rua-functiongemma-270m-sft es un modelo de lenguaje de 270 millones de parametros derivado de google/functiongemma-270m-it mediante ajuste fino supervisado (SFT), desarrollado por el usuario bennytay07 dentro de su coleccion rua_local_llms. Su proposito es controlar un brazo robotico SO-101 emitiendo llamadas a herramientas (tool calling): el modelo recibe la escena como texto con posiciones de objetos en centimetros y decide invocar `move_to(x, y, z)`, `open_gripper()` o `close_gripper()`.

El modelo esta pensado para ejecutarse en local, en hardware de consumo, sin depender de APIs externas. Es relevante porque demuestra que un modelo de 270M parametros, tras SFT sobre demostraciones expertas de simulacion, puede resolver tareas de manipulacion robotica con tasas de exito altas en los entornos entrenados (100/100 en alcance SO-101, 99/100 en elevacion), aunque degrada notablemente cuando los objetos aparecen en posiciones no vistas durante el entrenamiento.

No procesa imagenes: requiere un paso de percepcion separado que traduzca la escena a texto. El entrenamiento fue solo SFT, sin refuerzo (RL), sobre 1.600 episodios SO-101 y 2.000 episodios LIBERO-Spatial y LIBERO-Object.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma3_text (transformer decoder-only, segun tag del Hub) |
| Parametros totales | 268.098.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (valor usado en `vllm serve --max-model-len 8192`; el maximo nativo no se indica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura gemma3_text del modelo base google/functiongemma-270m-it, un transformer decoder-only de 268M de parametros orientado a generacion de texto y tool calling. No hay informacion sobre innovaciones tecnicas adicionales de la arquitectura en la model card.

El ajuste fino consistio en una epoca de SFT (103 pasos, batch size 32, learning rate 1e-5) sobre demostraciones expertas generadas por script, a partir de 1.600 episodios SO-101 y 2.000 episodios LIBERO-Spatial y LIBERO-Object. El entrenamiento se realizo con verl en una unica A100. No se aplico RL ni DPO. Antes del ajuste fino, el modelo base resolvio 0 de 90 episodios de alcance, elevacion y colocacion, lo que indica que la capacidad de control emerge del SFT sobre demostraciones.

## Capacidades

- Generacion de texto y razonamiento de alcance limitado, orientado a la tarea de control robotico.
- Tool calling / function calling con tres herramientas fijas: `move_to(x, y, z)`, `open_gripper()` y `close_gripper()`.
- Interpretacion de la escena descrita como texto con posiciones de objetos en centimetros.
- Control de brazo robotico SO-101 en simulacion (alcance, elevacion, colocacion).
- Resolucion de tareas en los entornos LIBERO-Spatial y LIBERO-Object.
- Capacidad multilingue: solo ingles (tag `en`).
- Sin capacidad de vision: no procesa imagenes.
- Sin modo de razonamiento explicito ni etiquetas think documentadas.

## Casos de uso

- Control de brazo robotico SO-101 en simulacion: el modelo recibe posiciones de objetos en texto y emite llamadas a `move_to`, `open_gripper` y `close_gripper`; con 100/100 en alcance y 99/100 en elevacion en los episodios evaluados, es adecuado para prototipos de manipulacion en entornos simulados.
- Pipeline de robotica con percepcion separada: al no ver imagenes, se integra detras de un modulo de vision que detecte objetos y produzca las coordenadas en centimetros que el modelo consume como texto.
- Evaluacion de modelos pequenos para control: sirve como referencia para comparar el efecto del SFT frente al modelo base (que resolvio 0/90 episodios) en tareas de manipulacion.
- Despliegue local en portatil con GPU de consumo: con 268M de parametros cabe en una RTX 5070 laptop y ofrece 0,07 s de mediana por turno con vLLM, adecuado para bucles de control de baja latencia.
- Investigacion en tool calling: el modelo ejemplifica un caso de function calling restringido a tres herramientas con formato de prompt y definiciones fijas, util para estudiar el ajuste de modelos pequenos a interfaces de herramientas.
- Benchmarking de generalizacion a posiciones no vistas: los resultados de LIBERO-PRO Position (10,2% en Spatial, 79,6% en Object) permiten estudiar la sensibilidad del modelo a cambios de distribucion en la posicion de los objetos.

## Benchmarks y rendimiento

Todos los resultados son en simulacion, con decodificacion greedy y posiciones exactas de los objetos dadas como texto.

| Tarea | Exito |
|---|---|
| SO-101 reach | 100/100 |
| SO-101 lift | 99/100 |
| SO-101 place | 96/100 |
| SO-101 place con bloques distractores | 45/50 |
| LIBERO-Spatial | 254/500 (50,8%) |
| LIBERO-Object | 493/500 (98,6%) |
| LIBERO-PRO Position, Spatial | 51/500 (10,2%) |
| LIBERO-PRO Position, Object | 398/500 (79,6%) |

- Modelo base antes del SFT: 0 de 90 episodios de reach, lift y place.
- Tiempo por turno: 0,07 s de mediana en una RTX 5070 laptop, una peticion a la vez, en las tareas SO-101 con vLLM.
- Las tareas SO-101 y LIBERO-Spatial/Object fueron las usadas en entrenamiento (con layouts iniciales distintos); LIBERO-PRO Position intercambia posiciones de objetos y no estaba en los datos de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 268M de parametros en safetensors el modelo ocupa alrededor de 1,1 GB en pesos de precision completa (tamano del repo en el Hub), por lo que en cuantizacion cabe holgadamente en GPUs de consumo.
- GPU recomendadas: el autor reporta ejecucion en una RTX 5070 laptop; no se indican otras GPU.
- Cabe en GPU de consumo: si, segun la evaluacion del autor en RTX 5070 laptop.
- Opciones de despliegue: vLLM (comando documentado: `vllm serve bennytay07/rua-functiongemma-270m-sft --max-model-len 8192 --enable-auto-tool-choice --tool-call-parser functiongemma`); tambien compatible con transformers y text-generation-inference segun tags del Hub.
- Latencia y throughput: 0,07 s de mediana por turno en RTX 5070 laptop con vLLM, una peticion a la vez, en tareas SO-101.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| rua-functiongemma-270m-sft | 268M | 8.192 (usado en despliegue) | Tool calling para control de brazo SO-101 y LIBERO | gemma |
| google/functiongemma-270m-it (base) | 268M | no disponible | Tool calling general; 0/90 en las tareas SO-101 evaluadas | gemma |
| Alternativas de control robotico de mayor tamano | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de otros modelos comparables de la misma categoria con datos de rendimiento.

## Limitaciones y advertencias

- Menor fiabilidad cuando los objetos no estan donde aparecian en entrenamiento: LIBERO-PRO Position cae a 10,2% en Spatial frente a 50,8% en LIBERO-Spatial.
- Sin capa de seguridad: en hardware real deben aplicarse limites de espacio de trabajo y velocidad, y mantener una persona junto al boton de parada.
- No tiene vision: cualquier uso real requiere un paso de percepcion separado que aporte las posiciones.
- Solo ingles como idioma soportado.
- Riesgo de alucinacion en llamadas a herramientas fuera de las tres definidas o con coordenadas invalidas; no se documenta validacion de salidas.
- Licencia Gemma Terms of Use: se aplican las restricciones de uso de la seccion 3.2 a cualquier uso o redistribucion del modelo derivado.
- Entrenado solo con SFT, sin RL; el alcance de generalizacion fuera de los entornos entrenados es limitado.
- Resultados de evaluacion exclusivamente en simulacion, con posiciones exactas dadas como texto y decodificacion greedy.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bennytay07/rua-functiongemma-270m-sft
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Coleccion rua_local_llms: https://huggingface.co/collections/bennytay07/rua-local-llms-6b23e0dbb0b5b510fa301d52
- Codigo en GitHub: https://github.com/bennytay/rua_local_llms
- Logs de evaluacion (rama evals/sft-5070): https://github.com/bennytay/rua_local_llms/tree/evals/sft-5070/results
- Prompts y definiciones de herramientas: https://github.com/bennytay/rua_local_llms/blob/main/code/rl_training_so101/src/so101_rl/prompts.py
- Arnés de evaluacion: https://github.com/bennytay/rua_local_llms/tree/main/rua
- Configuracion de entrenamiento (run_meta.json): https://huggingface.co/bennytay07/rua-functiongemma-270m-sft/blob/main/run_meta.json
- Terminos de uso de Gemma: https://gemma.ai/resources/terms
