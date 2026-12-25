# mlboydaisuke/Dexter-1-0.8B-LiteRT

## Resumen

Dexter-1-0.8B-LiteRT es la conversion a LiteRT del modelo SteelmanLabs/Dexter-1-0.8B, un modelo de 0,8B de parametros orientado a agentes de interfaz grafica (GUI agents) y "computer use". A partir de una captura de pantalla de escritorio y una instruccion corta en lenguaje natural, predice el siguiente paso de raton: un punto en pixeles de la captura, una accion concreta y un estado de la tarea. Lo publica el usuario de Hugging Face mlboydaisuke y esta pensado para ejecutarse en el movil (Android) y en CPU de escritorio.

El paquete incluye tres grafos `.tflite` con las matrices de pesos grandes almacenadas en fp16, una tabla de pesos, el tokenizador del autor y scripts en Python para ejecutar el modelo en un ordenador o en un telefono Android via `adb`. Es relevante porque demuestra la viabilidad de correr un modelo de prediccion de acciones GUI en hardware movil sin GPU de datacenter, con validacion numerica frente al modelo original en PyTorch: 14 ejecuciones en GPU de Pixel 11 Pro y 12 en CPU Linux x86-64 superaron la comparacion con tolerancias definidas por el autor.

El modelo esta limitado por diseno a pantallas de escritorio y cursor de raton; no sirve para operar la pantalla del propio movil. Tampoco ejecuta las acciones: solo devuelve la prediccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en detalle (modelo base SteelmanLabs/Dexter-1-0.8B; grafo LiteRT) |
| Parametros totales | 0,8B (segun nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Entrada de longitud fija no cuantificada en tokens; con timestamps por defecto quedan ~25 tokens para la instruccion |
| Tipos de cuantizacion | fp16 en matrices de pesos grandes; resto no especificado |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | `.tflite` (LiteRT), tabla de pesos aparte y tokenizador |
| Pipeline | robotics |
| Tamano del repo | 2,5 GB |
| Libreria | litert |
| Modelo base | SteelmanLabs/Dexter-1-0.8B |

## Arquitectura y entrenamiento

No se proporciona informacion detallada sobre la arquitectura interna del modelo base ni sobre sus datos de entrenamiento (numero de tokens, composicion, uso de RLHF/DPO u otros metodos). Lo que si se indica es que el repositorio contiene tres grafos LiteRT (`.tflite`) en los que las matrices de pesos grandes se almacenan en fp16, acompanados de un archivo de tabla y del tokenizador del autor.

La entrada al modelo combina la instruccion, imagenes (captura actual y captura de 200 ms antes) y un historial de cursor de hasta 60 estados con sus marcas de tiempo. Las capturas de otros tamanos se redimensionan a 1920x1080 y el punto predicho se mapea de vuelta a los pixeles de la captura original. La salida es una tupla con `xy`, `action`, `status` y el backend donde se ha ejecutado la inferencia.

## Capacidades

- Prediccion del siguiente paso de raton a partir de captura de pantalla e instruccion en ingles.
- Clasificacion de accion en un conjunto fijo: `up`, `hold`, `click`, `double_click`, `right_click`, `scroll_up`, `scroll_down`.
- Prediccion de estado de la tarea: `in_progress`, `complete`, `impossible`.
- Uso de dos capturas (actual y 200 ms anteriores) e historial de cursor con posicion, botones y scroll.
- Ejecucion en CPU Linux x86-64 y en GPU y CPU de Android (Pixel 11 Pro validado).
- Modelo unicamente en ingles.
- No ejecuta acciones: solo devuelve predicciones; los comandos imprimen el resultado JSON.
- No soporta operar pantallas de movil; esta disenado para pantallas de escritorio.

## Casos de uso

- Automatizacion de escritorio asistida por LLM en pipelines de agentes: el modelo puede actuar como "cabecera de accion" que, dado un estado de pantalla, propone donde hacer clic o arrastrar, y otro componente ejecuta el gesto. Es adecuado porque la salida es directamente un punto en pixeles y una accion discreta.
- Pruebas de aplicaciones GUI en CI/CD: capturas generadas por un driver de escritorio pueden alimentarse al modelo para localizar botones ("Click the Apply button") y registrar predicciones, util para regresiones visuales.
- Asistencia para personas con movilidad reducida: el modelo sugiere el siguiente punto de interaccion a partir de una instruccion hablada y una captura, delegando la ejecucion real en software de control.
- Robotica y agentes fisicos en entornos simulados: el tag `pipeline_tag: robotics` y la vista de captura con historial de cursor permiten integrar la prediccion como politica de bajo nivel en brazos o punteros virtuales.
- Prototipos en Android sin servidor: la ejecucion local con GPU del telefono (Pixel 11 Pro) permite desplegar el modelo en una app de ejemplo y operar escritorios remotos.
- Investigacion educativa y benchmarks de GUI agents: el repo ofrece validacion numerica contra PyTorch (14 runs en GPU movil, 12 en CPU Linux), util para replicar resultados en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el test de CPU en Linux alcanzo un pico de 6,0 GiB de memoria residente con 12 ejecuciones en un proceso.
- GPU de escritorio: opcion `--gpu` no verificada; en la maquina de prueba Linux LiteRT no compilo un grafo para la GPU y el comando se detuvo con error, sin fallback a CPU.
- GPU movil: 14 ejecuciones en la GPU de un Pixel 11 Pro pasaron la comparacion con el modelo PyTorch original. En otros telefonos, el autor recomienda repetir con `--cpu` y comprobar que `action`/`status` coinciden y que los puntos `xy` difieren en 2 px o menos.
- Otros telefonos: no validados explicitamente; el autor advierte de que una GPU puede dar predicciones erroneas sin error visible.
- Despliegue: `litert` (grafo `.tflite`), script de escritorio `run_dexter.py` y script Android `android/run_on_android.py` via `adb`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI; el formato no es un `.litertlm` para LiteRT-LM.
- Latencia y throughput: no disponibles; el autor indica que la velocidad "se esta afinando".

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dexter-1-0.8B-LiteRT | ~0,8B | `.tflite` (LiteRT) | Android, CPU Linux | apache-2.0 | Hugging Face |
| SteelmanLabs/Dexter-1-0.8B | ~0,8B | PyTorch (modelo base) | Segun modelo card del base | no disponible en esta ficha | Hugging Face |

No se dispone en la informacion proporcionada de otros modelos comparables de la misma categoria (GUI agents de ~0,8B en formato movil) con los que hacer una comparativa numerica.

## Limitaciones y advertencias

- Disenado solo para pantallas de escritorio con cursor de raton; no sirve para operar la pantalla del telefono.
- Instrucciones largas: con los timestamps por defecto quedan ~25 tokens para la instruccion; en dos frases en ingles contadas por el autor fueron 23 y 25 palabras. El comando aborta con `error: input too long, shorten the instruction` si se supera la longitud fija.
- GPU de escritorio no verificada; con `--gpu` no hay fallback a CPU.
- En telefonos distintos del Pixel 11 Pro, una GPU puede devolver predicciones incorrectas sin error; hay que validar contra `--cpu` y comprobar que los puntos `xy` estan a 2 px o menos.
- Memoria: requiere ~6 GiB de pico en CPU Linux; el comando Android rechaza arrancar si hay poca memoria libre.
- Idiomas: solo ingles.
- Modelo de prediccion, no de ejecucion: los comandos imprimen la salida pero no mueven raton ni hacen clic.
- La salida depende de tolerancias no publicadas en esta ficha; el autor remite a la seccion "What was checked" del repositorio.
- Riesgo de alucinacion en instrucciones ambiguas o pantallas fuera de distribucion no evaluado publicamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/Dexter-1-0.8B-LiteRT
- Modelo base: https://huggingface.co/SteelmanLabs/Dexter-1-0.8B
- App Android de ejemplo: https://github.com/john-rocky/hfmodels-android/releases/tag/dexter-0.1
