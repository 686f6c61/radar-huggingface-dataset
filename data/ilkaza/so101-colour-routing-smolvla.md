# ilkaza/so101-colour-routing-smolvla

## Resumen

SmolVLA SO-101 Colour Routing es un modelo de vision-lenguaje-accion (VLA) obtenido por ajuste fino de `lerobot/smolvla_base` sobre un conjunto de 80 demostraciones teleoperadas de una tarea concreta de manipulacion robotica. Lo desarrolla el usuario ilkaza y resuelve un problema muy acotado: un brazo SO-101 debe coger un vaso transparente que contiene un objeto de color y volcarlo en el cuenco correcto (objeto naranja a cuenco amarillo, objeto amarillo a cuenco azul). Es relevante como ejemplo reproducible de extremo a extremo de imitacion visual con LeRobot v0.6.0, no como modelo de proposito general.

El modelo tiene 450.046.176 parametros (unos 450 M) en formato safetensors y un repositorio de 0,9 GB. Se entrenó durante aproximadamente 6 epocas (6.720 pasos) con batch de 64 en una unica NVIDIA A100 de 80 GB, partiendo de un checkpoint base preentrenado. La politica consume imagenes RGB de dos camaras (vista general y muneca) y emite comandos articulares para el brazo y la pinza.

La licencia es Apache 2.0 y el formato de pesos es el de `pretrained_model` de LeRobot, no safetensors generico de transformers ni GGUF. Por tanto, no se ejecuta con vLLM, llama.cpp u Ollama: requiere el stack de LeRobot y el hardware fisico o simulado correspondiente. No hay datos de benchmarks estandar de lenguaje ni de razonamiento; la unica evaluacion publicada es la tasa de exito en la propia tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (SmolVLA), politica de imitacion con backbone VLM y decodificador de acciones |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos entregados en el formato nativo de LeRobot) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje conversacional) |
| Licencia | Apache 2.0 |
| Formato de pesos | `pretrained_model` de LeRobot (safetensors en el repositorio) |

## Arquitectura y entrenamiento

SmolVLA es una politica de imitacion que combina un codificador visual y de lenguaje con un cabezal de prediccion de acciones sobre el estado del robot. El modelo ajustado parte de `lerobot/smolvla_base` y se entrena con aprendizaje por imitacion supervisada (behavior cloning) sobre pares observacion-accion; no se documenta RLHF ni DPO. La entrada son imagenes RGB de dos camaras (vista general y muneca) a 30 FPS, mas el estado de las articulaciones; la salida son comandos de articulacion y de pinza.

El ajuste fino se realizo con LeRobot v0.6.0 sobre 80 demostraciones teleoperadas (40 con objeto naranja y 40 con objeto amarillo), 71.681 fotogramas en total, durante 6 epocas y 6.720 pasos con batch de 64 en una A100 de 80 GB. Se selecciono el checkpoint final de 6.720 pasos. La model card describe ademas dos mecanismos de despliegue que no forman parte del entrenamiento pero afectan al comportamiento en ejecucion: troceado en tiempo real (RTC) de las acciones y un filtro paso bajo sobre los comandos articulares salientes, que suprime vibraciones de alta frecuencia y deja sin filtrar el comando de la pinza.

## Capacidades

- Manipulacion robotica de una tarea especifica: coger un vaso transparente con un objeto coloreado y volcarlo en el cuenco correspondiente segun el color.
- Percepcion visual multimodal a partir de dos camaras RGB (vista general y muneca).
- Prediccion de acciones articulares y de pinza a partir de observaciones visuales y del estado del robot.
- Ejecucion con troceado en tiempo real (RTC) de acciones para despliegues con inferencia lenta.
- Filtrado opcional de comandos articulares para reducir vibraciones en hardware de bajas prestaciones.
- No soporta tool calling, function calling, razonamiento multi-paso, generacion de texto, codigo ni matematicas: no es un modelo de lenguaje de proposito general.
- Capacidades multilingues: no aplicable.

## Casos de uso

- Automatizacion de una celula de clasificacion por color: el modelo ejecuta el ciclo completo de recogida y vertido en el cuenco correcto, adecuado porque fue entrenado exactamente sobre esa distribucion de 80 demostraciones.
- Banco de pruebas de imitacion visual con LeRobot: sirve como referencia reproducible de ajuste fino de SmolVLA con un dataset pequeno (71.681 fotogramas) y un solo entrenamiento de 6 epocas en una A100.
- Prototipado de politicas VLA en laboratorio educativo: el brazo SO-101 es de bajo coste y el modelo cabe en un repositorio de 0,9 GB, lo que facilita iterar en entornos academicos.
- Evaluacion de tecnicas de despliegue en hardware lento: los modos `rtc` y `rtc-filter` permiten medir como mejora la continuidad del movimiento cuando la inferencia corre a 0,8-1 Hz en un portatil.
- Estudio de filtrado de acciones: el filtro paso bajo sobre comandos articulares es un caso concreto para analizar el compromiso entre suavidad y fidelidad a la politica.
- Base para nuevos ajustes finos: al derivar de `smolvla_base` con licencia Apache 2.0, puede reutilizarse como punto de partida para tareas de manipulacion similares con otros objetos o contenedores.
- Demostracion divulgativa: el proyecto incluye video en YouTube y scripts de entrenamiento y despliegue, util para presentar pipelines VLA de extremo a extremo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica metrica reportada es la evaluacion en la propia tarea:

| Evaluacion | Resultado |
|---|---|
| Exito en la tarea de enrutado por color (en distribucion) | 10/10 ensayos |
| Frecuencia de inferencia sincrona en portatil de pruebas | aproximadamente 0,8-1 Hz |

## Requisitos de hardware

- Entrenamiento: 1x NVIDIA A100 de 80 GB, batch 64, 6.720 pasos, aproximadamente 6 epocas.
- VRAM de inferencia: no disponible de forma explicita; con 450 M de parametros el peso en precision nativa ronda los 1,8 GB en FP32 y unos 0,9 GB en FP16, mas memoria para el codificador visual y los buffers de observacion.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM para inferencia; el cuello de botella documentado no es la memoria sino la latencia, ya que en un portatil se obtuvieron 0,8-1 Hz.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas tipo RTX 3060 o superiores, aunque no se documenta una configuracion concreta.
- Opciones de despliegue: LeRobot con el formato `pretrained_model` y los scripts `rollout_smolvla.sh` en modos `sync`, `filter`, `rtc` y `rtc-filter`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: inferencia sincrona de aproximadamente 0,8-1 Hz en el portatil de pruebas; con RTC y filtrado se obtiene una ejecucion mas continua, sin cifras adicionales publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ilkaza/so101-colour-routing-smolvla | 450 M | Enrutado por color con SO-101 | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| lerobot/smolvla_base | no disponible en la informacion | Politica VLA general preentrenada | no disponible | no disponible en la informacion | Hugging Face (modelo base) |
| Otras politicas VLA de imitacion | no disponible | Manipulacion robotica | no disponible | variable | no disponible |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada. El unico punto de referencia directo es el modelo base del que deriva, que actua como punto de partida preentrenado y no como competidor en la misma tarea.

## Limitaciones y advertencias

- Modelo de una unica tarea: solo se ha evaluado en el enrutado por color descrito; no generaliza a otras tareas, objetos o disposiciones sin nuevo ajuste fino.
- Dataset muy pequeno: 80 demostraciones y 71.681 fotogramas implican alta sensibilidad a cambios de iluminacion, posicion de camaras, fondo o geometria del brazo.
- Sin datos de sesgos: no se documenta analisis de sesgos, y al ser un modelo de control robotico el riesgo relevante es el fallo fisico, no el sesgo linguistico.
- Riesgo de alucinacion en el sentido de acciones incorrectas: la politica puede generar comandos que no correspondan al color observado; la evaluacion 10/10 es solo en distribucion.
- Latencia en hardware modesto: a 0,8-1 Hz la ejecucion presenta pausas y vibraciones visibles; se requiere RTC y filtrado para un comportamiento aceptable.
- El filtro de acciones modifica el comportamiento respecto a la politica original y puede introducir desviaciones en el seguimiento de la trayectoria.
- Licencia Apache 2.0: permite uso comercial, pero no se ofrece garantia ni soporte; la responsabilidad de validar la seguridad del despliegue fisico recae en el integrador.
- Idiomas y contexto: no aplicables; no debe tratarse como un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ilkaza/so101-colour-routing-smolvla
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/ilkaza/so101-colour-routing
- Repositorio GitHub del proyecto: https://github.com/ilkaza/so101-colour-routing
- Video del proyecto: https://youtu.be/A2FqYgL3VR4
