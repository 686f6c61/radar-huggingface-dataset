# jungter/ucnrl-fused-v1

## Resumen
ucnrl-fused-v1 es un modelo de clasificacion de imagenes desarrollado por el usuario de Hugging Face jungter dentro del proyecto UCNRL, orientado a percibir el estado de una partida de *Ultimate Custom Night* (UCN) a partir de capturas de pantalla. Forma la capa de vision del bot: junto al modelo de control ucnrl-u44, permite jugar al juego real sin leer el estado desde la memoria del proceso.

El modelo combina un tronco ResNet-18 con cabezales ligeros especializados en digitos, barras, monedas y botones, con 27 millones de parametros y una latencia de unos 3,3 ms por imagen en una RTX 3080 Ti. La entrada es una captura de 1280x720 en BGR de 8 bits mas el angulo de giro de la oficina; la salida cubre 97 senales visuales (personajes y elementos visibles), el estado del jugador, energia, monedas, temperatura, reloj y la posicion del boton MUTE CALL.

Es relevante como ejemplo de percepcion visual aplicada a agentes en videojuegos: demuestra que una red de vision de tamano moderado puede sustituir la lectura de memoria con datos propios (101.346 imagenes de entrenamiento y 18.889 de validacion) y una licencia de tipo "other" que no concede derechos sobre el contenido del juego. No es, sin embargo, un modelo de lenguaje: no tiene contexto, idiomas ni cuantizacion aplicable.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | CNN: tronco ResNet-18 con cabezales ligeros para digitos, barras, monedas y botones (clase `FusedNet`) |
| Parametros totales | 27 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 1280x720) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch; no se documenta cuantizacion) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | PyTorch (`fused_v1.pt`, cargable con `torch.load(..., weights_only=True)`) |

## Arquitectura y entrenamiento
La red es una ResNet-18 que actua como extractor de caracteristicas visuales sobre la captura de 1280x720 en BGR de 8 bits, complementada por el angulo de giro de la oficina como entrada auxiliar. Sobre ese tronco se acoplan cabezales especificos para tareas concretas: lectura de digitos, barras de estado, monedas y deteccion de botones. La salida se compone de 97 senales (quien y que se ve en pantalla), el estado del jugador (uso, ruido, vista, monitor, mascara, aire viciado), energia, monedas, temperatura, reloj, monedas en las camaras, la presencia de Nightmare BB de pie y la posicion del boton MUTE CALL.

El entrenamiento se realizo con el conjunto de datos jungter/ucnrl-vision, que contiene 101.346 imagenes, evaluado sobre 18.889 imagenes procedentes de 11 noches no vistas durante el entrenamiento. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; al ser un modelo de clasificacion, tampoco hay datos sobre composicion del dataset ni proceso de ajuste fino mas alla de lo indicado.

## Capacidades
- Clasificacion de imagenes de juego a 1280x720 (entrada BGR de 8 bits) con 97 senales de percepcion.
- Lectura de digitos con precision del 99,2 % al 100 % cuando el modelo expresan confianza.
- Deteccion de elementos de interfaz: monedas en camaras (85 %), posicion del boton MUTE CALL (65 %).
- Estimacion del estado del jugador: uso, ruido, vista, monitor, mascara, aire viciado.
- Deteccion de la presencia de Nightmare BB de pie (97 % de aciertos, 0,4 % de falsos positivos).
- Reconocimiento de monedas, temperatura y reloj en pantalla.
- Integracion con el bot de control ucnrl-u44 para jugar sin leer la memoria del proceso.
- Uso en bucle de juego: las predicciones de imagenes consecutivas se combinan.
- Sin capacidades de generacion de texto, codigo, razonamiento, tool calling ni agentes.

## Casos de uso
- Automatizacion de partidas de *Ultimate Custom Night*: el modelo lee cada fotograma a ~3,3 ms y alimenta al controlador ucnrl-u44 para tomar decisiones sin acceso a memoria, lo que evita tecnicas de inyeccion o lectura de estado.
- Investigacion en agentes visuales para videojuegos: sirve como capa de percepcion de referencia para estudiar politicas de control basadas solo en imagen, replicando el pipeline `FusedNet` + `ucnrl-u44`.
- Deteccion de interfaz en tiempo real: sus cabezales de digitos y botones pueden reutilizarse o adaptarse para localizar controles y leer valores numericos en capturas de juegos con HUD.
- Validacion de pipelines de vision industrial ligera: el diseño tronco + cabezales multiples con 27 M de parametros y 3,3 ms de latencia sirve como plantilla para tareas de lectura de paneles e indicadores.
- Evaluacion de robustez visual: el propio autor documenta degradaciones al cambiar resolucion, ajustes de pantalla o version del juego, lo que lo convierte en un caso de estudio de generalizacion fuera de distribucion.
- Replicacion educativa de un bot completo: el repositorio UCNRL y los pesos (visión, sonido y control) permiten montar de principio a fin un agente multimodal de videojuego como ejercicio de aprendizaje.
- Benchmarking de clasificacion multi-tarea en imagenes de baja resolucion: el conjunto de 97 senales y las metricas por categoría (cues, monedas, boton) son utiles para comparar cabezales.

## Benchmarks y rendimiento
Resultados sobre 18.889 imagenes de 11 noches no vistas (metricas por imagen individual; en juego se combinan varias consecutivas):

| Tarea | Acierto | Falsos positivos |
|---|---|---|
| Senales mas importantes | 86 % | no disponible |
| Todas las 44 senales que aparecieron | 82 % | 0,7 % |
| Nightmare BB de pie | 97 % | 0,4 % |
| Monedas en las camaras | 85 % | 0,3 % |
| Boton MUTE CALL | 65 % | 0,1 % |
| Digitos con alta confianza | 99,2 % - 100 % | no disponible |

Puntos debiles reportados: Mangle (40 %), Bonnet (25 %) y la vista de la oficina girada muy a la izquierda. Algunos personajes poco frecuentes no aparecieron en las noches de validacion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; con 27 M de parametros en precision estandar, el modelo es muy pequeno y cabe con holgura en cualquier GPU moderna. Existe tambien el archivo `fused_v1.pt` de ~0,1 GB de tamano de repositorio.
- GPU de referencia: RTX 3080 Ti, con ~3,3 ms por imagen de 1280x720.
- Cabe en GPU de consumo: si, por el tamano (27 M de parametros) y la latencia reportada en una GPU de gama alta de consumo.
- Opciones de despliegue: carga directa con PyTorch (`torch.load(..., weights_only=True)`) dentro del pipeline `ucnrl.perception.fused`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de vision).
- Latencia y throughput: ~3,3 ms por imagen en RTX 3080 Ti (aprox. 300 imagenes por segundo en ese hardware).
- Requisitos de entorno: el bot completo funciona solo en Windows, necesita una copia propia del juego y toma control de raton y teclado (F8 lo detiene).

## Comparativa con modelos similares
No se dispone de datos de otros modelos comparables en la informacion proporcionada. Por categoria (clasificacion de imagenes para videojuegos), el modelo es especifico de *Ultimate Custom Night* y no tiene equivalentes publicados conocidos en esta ficha.

| Modelo | Parametros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| ucnrl-fused-v1 | 27 M | Percepcion visual de UCN (97 senales) | other | Hugging Face |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Entrenado en una sola pantalla: con otra resolucion, otros ajustes de visualizacion u otra version del juego el rendimiento puede degradarse.
- Sesgos y puntos debiles conocidos: Mangle (40 %) y Bonnet (25 %) tienen acierto bajo; la vista de la oficina girada muy a la izquierda tambien falla.
- Caracteres raros que no aparecieron en las noches de validacion; su comportamiento no esta medido.
- Riesgo de falsos positivos y negativos: hasta 0,7 % de falsos positivos en senales y 0,1 % en el boton MUTE CALL; en produccion conviene depurar con predicciones consecutivas.
- Licencia "other" sin texto adicional: no se documentan derechos de uso comercial; el proyecto es de fans con fines de investigacion y no esta afiliado a los autores del juego.
- *Ultimate Custom Night* y *UCN Unlocked* pertenecen a sus respectivos autores; nada del modelo concede derechos sobre imagenes o sonidos del juego.
- Dependencia de un runtime especifico (Windows, `ucnrl.perception.fused`, `ucnrl-u44`, dataset de sonidos) y de una copia legal del juego.
- No es un modelo de lenguaje: no admite prompts, contexto, tool calling ni multilenguaje.
- No se documenta cuantizacion ni despliegue en entornos no PyTorch.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jungter/ucnrl-fused-v1
- Repositorio del proyecto: https://github.com/Ungter/UCNRL
- Modelo de control: https://huggingface.co/jungter/ucnrl-u44
- Dataset de sonidos: https://huggingface.co/datasets/jungter/ucnrl-sounds
- Dataset de vision: https://huggingface.co/datasets/jungter/ucnrl-vision
- Articulo o demo: no disponible
