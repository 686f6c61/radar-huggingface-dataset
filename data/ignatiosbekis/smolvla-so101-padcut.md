# IgnatiosBekis/smolvla-so101-padcut

## Resumen

SmolVLA SO-ARM101 + padcut es un derivado del modelo de robotica SmolVLA afinado por IgnatiosBekis sobre el brazo SO-ARM101 para la tarea de introducir un cubo en una taza. No es un modelo de lenguaje: es una politica vision-lenguaje-accion (VLA) que recibe imagenes de camara y estado del robot y emite comandos de articulacion. El modelo parte de un checkpoint entrenado con 50 demostraciones (IgnatiosBekis/smolvla-so101-cube-into-mug) y le aplica una unica edicion de pesos, sin gradientes, realizada por un agente de codigo.

La edicion, denominada padcut, pone a cero las columnas 6 a 31 de la matriz `model.action_in_proj.weight`, es decir, 18.720 valores (0.004 % del total). SmolVLA rellena la accion de 6 dimensiones hasta 32 dimensiones; en inferencia las 26 dimensiones de relleno solo contienen el ruido inicial del muestreador, y la red lo propagaba a los comandos articulares. Tras la edicion, el modelo es ciego a ese ruido.

La relevancia es metodologica: demuestra que una intervencion quirurgica sobre pesos puede reducir el jerk comandado un 53 % y el jerk medido del brazo un 32 % sin reentrenar, con una diferencia de exito no significativa (11 frente a 9 sobre 20 ensayos, p de Fisher = 0,75). El modelo tiene 450.046.176 parametros, pesa 0,9 GB en safetensors y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (politica vision-lenguaje-accion sobre transformer, con proyeccion de acciones de 6 a 32 dimensiones) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,9 GB; edicion en `edits/padcut/delta.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es SmolVLA, una politica VLA de la familia LeRobot que combina un codificador visual y de lenguaje con un cabezal de acciones; internamente proyecta la accion de 6 dimensiones del SO-ARM101 a un espacio de 32 dimensiones (`action_in_proj`), donde las 26 dimensiones restantes son relleno. El checkpoint original se afino con 50 demostraciones de la tarea cubo-into-mug sobre el brazo SO-ARM101. No se dispone de informacion sobre el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO.

La innovacion de esta variante es la edicion de pesos sin entrenamiento: un agente de codigo identifico que el ruido del muestreador en las dimensiones de relleno se filtraba a los comandos articulares y anulo las columnas 6-31 de `model.action_in_proj.weight`. La edicion se documenta en `edits/padcut/` con el delta, un `info.json` y las notas del agente (`NOTES.md`). No hay decodificacion especulativa ni atencion lineal; el cambio es puramente estructural sobre la proyeccion de entrada de acciones.

## Capacidades

- Control robotico de manipulacion: genera comandos de 6 articulaciones para el brazo SO-ARM101 a partir de observaciones visuales y de estado.
- Ejecucion de la tarea especifica cubo-into-mug aprendida de 50 demostraciones.
- Movimiento mas suave: reduce el jerk comandado un 53 % y el jerk medido un 32 % respecto al modelo base.
- Integracion con LeRobot: cargable mediante la libreria `lerobot` con `pipeline_tag: robotics`.
- Edicion de pesos documentada y reproducible mediante el delta en safetensors.
- No dispone de tool calling, function calling, razonamiento multi-paso, capacidades multilingues ni modo thinking; no es un modelo de proposito general.

## Casos de uso

- Manipulacion robotica de pick-and-place: el modelo ejecuta la secuencia de aproximacion, agarre y deposito del cubo en la taza sobre el SO-ARM101, tarea para la que fue afinado con 50 demostraciones.
- Despliegue en laboratorios con hardware de bajo coste: sus 450 millones de parametros y 0,9 GB permiten cargarlo en una GPU de consumo para experimentacion con brazos SO-ARM101.
- Investigacion en edicion de pesos: sirve como caso de estudio reproducible de intervencion sin gradientes sobre una politica VLA, con delta y notas publicados.
- Evaluacion de suavidad de movimiento: util como referencia para medir jerk comandado y medido en politicas de imitacion y comparar tecnicas de filtrado o regularizacion.
- Docencia en robotica de imitacion: el par base/padcut permite mostrar el efecto de una edicion minima (0,004 % de los pesos) sobre el comportamiento fisico.
- Base para nuevos afinados: al mantener la licencia Apache 2.0 y el formato LeRobot, puede reutilizarse como punto de partida para otras tareas del mismo brazo.

## Benchmarks y rendimiento

Evaluacion en robot real, 20 ensayos por variante, con la camara frontal desplazada:

| Metrica | Baseline | padcut | Variacion |
|---|---|---|---|
| Exitos completos | 11/20 | 9/20 | p de Fisher = 0,75 |
| Jerk comandado (m/s^3) | 373 | 173 | -53 % |
| Jerk medido del brazo (m/s^3) | 49,6 | 33,9 | -32 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; no aplican a una politica robotica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 millones de parametros en fp32 el peso ronda 1,8 GB, y en fp16/bf16 unos 0,9 GB, mas el coste de las activaciones visuales.
- GPU recomendadas: no especificadas por el autor; por tamano, una RTX 4090 o una A100 son suficientes y sobradas para inferencia.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 4-8 GB de VRAM en precision reducida; no confirmado por el autor.
- Opciones de despliegue: libreria `lerobot` (formato nativo); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla-so101-padcut | 450.046.176 | no disponible | 9/20 exitos, jerk comandado 173 m/s^3 | Apache 2.0 | Hugging Face, 24 descargas |
| smolvla-so101-cube-into-mug (base) | 450.046.176 | no disponible | 11/20 exitos, jerk comandado 373 m/s^3 | Apache 2.0 | Hugging Face |
| SmolVLA original (familia LeRobot) | no disponible | no disponible | no disponible | no disponible | Hugging Face / LeRobot |

No se dispone de datos de otras alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Tarea muy restringida: solo se ha evaluado en cubo-into-mug sobre SO-ARM101; no hay evidencia de generalizacion a otras tareas u objetos.
- Muestra pequena: 20 ensayos por variante y una diferencia de exito no significativa (p = 0,75); no puede afirmarse que la edicion no degrade el exito.
- Evaluacion con la camara frontal desplazada: los resultados pueden no trasladarse a otras configuraciones de camara.
- Riesgo de alucinacion en el sentido de acciones plausibles pero incorrectas: al ser una politica de imitacion, puede fallar ante estados fuera de distribucion.
- Sesgos conocidos: no documentados por el autor; el dataset de 50 demostraciones puede introducir sesgos de posicion y de iluminacion.
- Idiomas: no aplica; no se documentan capacidades de lenguaje.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Reproducibilidad: la edicion depende del checkpoint base concreto; aplicarla a otro afinado requiere recalcular el delta.
- Modelo de muy baja adopcion (24 descargas, 0 likes): sin validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IgnatiosBekis/smolvla-so101-padcut
- Modelo base: https://huggingface.co/IgnatiosBekis/smolvla-so101-cube-into-mug
- Proyecto con codigo, protocolo de evaluacion y resultados: https://github.com/IgnatiosDalampekis/smolvla-soarm
