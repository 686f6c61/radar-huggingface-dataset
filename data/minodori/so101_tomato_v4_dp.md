# minodori/so101_tomato_v4_dp

## Resumen

so101_tomato_v4_dp es un modelo de Diffusion Policy para robotica manipulativa, entrenado con la libreria LeRobot 0.6.1 por el usuario minodori. Resuelve una tarea concreta de pick-and-place: el brazo robotico SO-101 recoge un tomate de PLA de 50 mm y lo deposita en una caja. No es un modelo de lenguaje, sino una politica visuomotora que mapea observaciones (estado articular y dos camaras) a acciones de control del brazo.

El modelo se entrena sobre el dataset minodori/so101_tomato_v4, compuesto por 60 episodios teleoperados que cubren 6 posiciones distintas del tomate con 10 repeticiones cada una. El checkpoint publicado corresponde al paso 40000 de entrenamiento y el autor lo senala como el mejor resultado de su proyecto, con el movimiento mas suave entre las rondas evaluadas.

Su relevancia es practica para la comunidad de robotica open source: demuestra un flujo completo de entrenamiento y despliegue en hardware de bajo coste (brazo SO-101) con licencia Apache 2.0, incluyendo codigo, notas de laboratorio y analisis de sesgos en un repositorio publico de GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (politica de difusion para robotica) |
| Parametros totales | 277.839.366 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de robotica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo implementa Diffusion Policy, una arquitectura que genera trayectorias de accion mediante un proceso de difusion condicionado por observaciones. Las entradas son el estado articular del brazo (`observation.state`, 6 dimensiones) y dos flujos de imagen: una camara cenital a 1280x720 (`observation.images.top`) y una camara en la muneca a 640x480 (`observation.images.wrist`). La salida es la secuencia de acciones para el brazo SO-101.

El entrenamiento se realizo con LeRobot 0.6.1 sobre 60 episodios teleoperados del dataset minodori/so101_tomato_v4, que cubren 6 posiciones del tomate con 10 repeticiones por posicion. El checkpoint publicado es el paso 40000. Como innovacion tecnica destacable, el autor senala que Diffusion Policy requiere un parche local de LeRobot para poder apilar camaras con resoluciones distintas; dicho parche se distribuye en la carpeta `patches/` del repositorio de GitHub. No se dispone de informacion sobre el numero total de tokens o pasos de entrenamiento mas alla del checkpoint indicado.

## Capacidades

- Control visuomotor de un brazo robotico SO-101 para tareas de pick-and-place.
- Percepcion multimodal con dos camaras (cenital y de muneca) y estado articular de 6 dimensiones.
- Generacion de trayectorias de accion suaves mediante difusion, con el mejor resultado reportado del proyecto.
- Ejecucion autonoma de la tarea de recoger un tomate de PLA de 50 mm y depositarlo en una caja.
- No dispone de generacion de texto, razonamiento linguistico, codigo, matematicas, tool calling, soporte de agentes ni capacidades multilingues.
- No dispone de modo de pensamiento (thinking), vision generativa ni audio.

## Casos de uso

- Automatizacion de pick-and-place en laboratorio: el modelo ejecuta la tarea completa de recoger el tomate y depositarlo en la caja, con una tasa de exito real de 11/18 en 6 posiciones y 3 ensayos por posicion, lo que lo hace adecuado para validar pipelines de robotica de bajo coste.
- Investigacion en Diffusion Policy: sirve como referencia reproducible para estudiar el efecto del numero de episodios (60 en esta ronda) y la suavidad de trayectorias en politicas de difusion.
- Prototipado de manipulacion con SO-101: el modelo se despliega sobre el brazo SO-101 con un limite de paso de 10 grados para el brazo y 40 para el gripper, y 35 segundos por ensayo, lo que permite integrarlo en bancos de pruebas de robotica educativa.
- Evaluacion de sesgos en politicas visuomotoras: el repositorio de GitHub incluye un analisis de sesgos (`docs/SO101_SUMMARY.md`) que puede reutilizarse para estudiar fallos sistematicos por posicion del objeto.
- Base para fine-tuning en tareas de manipulacion similares: al estar bajo Apache 2.0 y en formato safetensors con LeRobot, puede reentrenarse sobre nuevos datasets de pick-and-place con objetos o posiciones distintas.
- Despliegue en entornos de investigacion con hardware consumer: al ser un modelo de 277,8 millones de parametros y 1,1 GB de repositorio, es viable ejecutarlo en estaciones de trabajo con GPU consumer para experimentacion en robotica.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Exito en robot real | 11/18 (6 posiciones x 3 ensayos) |
| Checkpoint evaluado | paso 40000 |
| Condiciones de despliegue | sin ensemble temporal, limite de paso del brazo 10 grados, gripper 40, 35 s por ensayo |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, al tratarse de un modelo de robotica y no de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 277,8 millones de parametros y pesos en safetensors (repositorio de 1,1 GB), la inferencia cabe holgadamente en GPU consumer de 8 GB o superiores.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente, y tambien es viable en CPU para pruebas.
- Cabe en GPU consumer: si, por el tamano del modelo (277,8 M de parametros).
- Opciones de despliegue: LeRobot 0.6.1 con el parche local para apilar camaras de distinta resolucion (`patches/` en el repositorio de GitHub). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el autor indica 35 segundos por ensayo en el despliegue real, sin ensemble temporal.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. El autor menciona una comparativa de todas las rondas del proyecto en `docs/SO101_SUMMARY.md` del repositorio de GitHub, pero no se incluyen datos de modelos alternativos en la model card.

## Limitaciones y advertencias

- Tasa de exito limitada: 11/18 en robot real (aproximadamente 61 %), insuficiente para produccion sin mejoras.
- Entrenado para una tarea muy concreta (tomate de PLA de 50 mm en 6 posiciones); no generaliza a otros objetos ni posiciones fuera de las vistas en entrenamiento.
- Requiere un parche local de LeRobot 0.6.1 para apilar camaras de distinta resolucion; sin el, el despliegue falla.
- El despliegue reportado usa condiciones especificas (sin ensemble temporal, limite de paso de 10 grados en brazo y 40 en gripper, 35 s por ensayo) que condicionan los resultados.
- Sesgos conocidos: el repositorio incluye un analisis de sesgos, pero los detalles no estan en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero si existe riesgo de trayectorias erroneas o fallos de agarre.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo depende de LeRobot y del parche local, cuyas condiciones deben verificarse.
- No soporta idiomas ni tareas de lenguaje; no debe evaluarse con benchmarks de texto.

## Enlaces

- Hugging Face: https://huggingface.co/minodori/so101_tomato_v4_dp
- Dataset: https://huggingface.co/datasets/minodori/so101_tomato_v4
- Repositorio de codigo, notas y analisis: https://github.com/minodori/so101-tomato-act-dp
