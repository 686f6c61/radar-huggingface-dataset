# cagataydev/microduck-walk-versions

## Resumen

MicroDuck Walk: every version es una coleccion de politicas de locomocion entrenadas mediante aprendizaje por refuerzo para el robot cuadrupedo MicroDuck de Pollen Robotics, publicada por el usuario cagataydev. El repositorio recopila siete iteraciones (v1 a v7) de una politica de marcha y bipedestacion, pensadas para comparar su comportamiento sobre un robot fisico propio, y complementa la publicacion principal del autor (cagataydev/microduck-walk).

El modelo parte de pollen-robotics/microduck-training y se distribuye como pesos ONNX para inferencia en el robot, con un pipeline declarado de "robotics". Su relevancia radica en que expone el proceso iterativo de ajuste de una politica sim-to-real (caidas, velocidad maxima, estabilidad al recibir empujones, tiempo de arranque) con evidencia cualitativa de pruebas sobre hardware real en algunas versiones, lo que resulta util para quien quiera elegir un compromiso concreto entre agresividad y robustez.

No hay datos publicados sobre arquitectura interna de la red, numero de parametros, contexto (no aplica en el sentido de LLM) ni licencia explicita. El tamano del repositorio figura como 0,0 GB en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (politica de control para robot cuadrupedo, probablemente red neuronal entrenada con RL; se distribuye en ONNX) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica / no disponible |
| Tipos de cuantizacion | No disponible (pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles (documentacion) |
| Licencia | No disponible |
| Formato de pesos | ONNX |
| Modelo base | pollen-robotics/microduck-training (finetune) |
| Libreria / pipeline | microduck / robotics |
| Fecha de creacion | 2026-12-25 |
| Descargas (ficha HF) | 273 |

## Arquitectura y entrenamiento

No se publica la arquitectura concreta de la red neuronal que produce las acciones de la politica (numero de capas, observaciones de entrada, acciones de salida ni frecuencia de control). Lo que si indica la model card es que las politicas se entrenan con aprendizaje por refuerzo (tag reinforcement-learning) sobre MuJoCo y siguen un enfoque sim-to-real para transferir la marcha al robot fisico. La autoria del robot, de la politica inicial y del codigo de entrenamiento corresponde a Pollen Robotics; este repositorio es un finetune sobre pollen-robotics/microduck-training.

Las siete versiones documentadas reflejan un proceso iterativo de ajuste con objetivos distintos: v1 es estable pero arranca tarde y deja la cabeza caida; v2 reacciona rapido al joystick y se recupera bien tras caer, pero vibra y cayo tres veces en medio minuto sobre hardware real; v3 es tranquila y se detiene limpiamente; v4 casi no cae e incorpora marcha atras a velocidad comandada; v5 mantiene la marcha de v4 con bipedestacion mas calma y desplazamiento lento a velocidad comandada; v6 anade recuperacion ante empujones por detras mientras esta de pie y se probo en robot real durante minuto y medio a hasta 0,4 m/s sin caidas; v7 anade a v6 la recuperacion ante empujones hacia atras en bipedestacion, aunque no se ha probado aun en hardware.

## Capacidades

- Generacion de comandos de marcha y bipedestacion para el robot MicroDuck a partir de observaciones del entorno y de la velocidad solicitada.
- Control de velocidad comandada hacia delante y hacia atras (v4 y posteriores) y giro (evidencia en v6 en robot real).
- Detencion controlada y mantenimiento de la posicion de pie (v3 en adelante, con mejoras en v5 y v7).
- Recuperacion tras caida (ejemplo documentado en v2).
- Respuesta ante perturbaciones externas: empujones por detras en bipedestacion (v6 y v7) y empujones hacia delante (v5 cae mas que v4).
- Control de inclinacion bajo comando con umbral documentado en v4: se inclina cuando se pide mas de 9 grados.
- No aplica tool calling, function calling ni razonamiento multi-paso en el sentido de un LLM.
- Capacidades multilingues no aplicables; la documentacion esta en ingles.

## Casos de uso

- Seleccion de politica de marcha para un MicroDuck fisico: comparar v1-v7 sobre el propio robot utilizando el flujo de Quack (Care → How it moves → Walking → Replace) e identificar la version que mejor se adapta a las condiciones de uso, en terminos de velocidad, estabilidad y recuperacion ante empujones.
- Demostraciones educativas de sim-to-real en robotica: la model card documenta explicitamente que v6 recorrio y giro durante minuto y medio a hasta 0,4 m/s sin caidas en hardware real, lo que sirve como caso practico de transferencia de politicas RL entrenadas en MuJoCo.
- Investigacion sobre robustez a perturbaciones: usar v6 y v7 como base para estudiar recuperacion ante empujones mientras el robot esta de pie, comparando el comportamiento con v5, que cae mas ante empujones hacia delante.
- Integracion en el firmware o en un flujo de control externo: los pesos en ONNX permiten cargar la politica en el robot o en un PC conectado sin depender de framework de entrenamiento.
- Comparativas de control de velocidad: v4 incorpora marcha atras a velocidad comandada y v5 un desplazamiento lento comandado, utiles para evaluar el seguimiento de consignas del joystick frente a la marcha fija.
- Estudio de fallos y vibraciones: v2 sirve como referencia negativa documentada (vibra y cae tres veces en medio minuto en robot real), util para calibrar umbrales de seguridad y tests de regresion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La unica evidencia de rendimiento es cualitativa y se recoge en la model card:

| Version | Comportamiento en simulacion/documentado | Prueba en robot real |
|---|---|---|
| v7 | Camina y se mantiene de pie como v6; recupera empujones hacia atras estando de pie | No probada aun; v6, con las mismas redes para caminar y estar de pie, se balancea ligeramente al estar de pie |
| v6 | Camina y se mantiene de pie como v5; recupera empujones por detras estando de pie | Camino y giro 1,5 minutos en total a hasta 0,4 m/s sin caidas; se balancea ligeramente al estar de pie |
| v5 | Camina como v4; bipedestacion mas calma y desplazamiento lento comandado; cae mas que v4 ante empujones fuertes hacia delante | No probada |
| v4 | Casi no cae; marcha atras a velocidad comandada; se inclina si se pide mas de 9 grados | No probada |
| v3 | Tranquila; se detiene limpiamente y aguanta de pie; algo mas rapida hacia delante que v4 y mas lenta hacia atras; apenas se inclina bajo comando | No probada |
| v2 | Arranca al instante, sigue el joystick de cerca y se levanta bien tras caer | Vibra y cae 3 veces en medio minuto; solo para comparar, con la mano junto al robot |
| v1 | Tranquila; arranca tarde y deja la cabeza caida hacia un lado | Cae una o dos veces en 4 minutos de marcha |

## Requisitos de hardware

- No se publican requisitos de VRAM ni de computo; el tamano del repositorio figura como 0,0 GB y los pesos estan en ONNX, por lo que la inferencia esta disenada para ejecutarse en el propio MicroDuck o en un equipo conectado.
- No hay datos sobre GPU recomendadas ni sobre si la inferencia requiere aceleracion dedicada.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI; no aplican a una politica de control robotico.
- No se publican cifras de latencia ni de throughput. El unico dato dinamico disponible es la velocidad de desplazamiento observada en robot real: hasta 0,4 m/s con v6.
- El flujo de uso descrito pasa por la aplicacion Quack (Care → How it moves → Walking → Replace) con el identificador cagataydev/microduck-walk-versions.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| cagataydev/microduck-walk-versions | Politica RL para MicroDuck (ONNX) | No disponible | No aplica | Evidencia cualitativa por version; v6 a 0,4 m/s en robot real | No disponible | Hugging Face, 273 descargas |
| cagataydev/microduck-walk | Politica RL para MicroDuck (version principal) | No disponible | No aplica | Incluye tests frente a la marcha de Pollen, video y la version mas reciente | No disponible | Hugging Face |
| pollen-robotics/microduck-training | Politica base de Pollen Robotics | No disponible | No aplica | Marcha original de referencia | No disponible (robot y codigo bajo repositorio de Pollen) | Hugging Face y GitHub |

No hay otros modelos comparables identificados en la informacion disponible.

## Limitaciones y advertencias

- La licencia no esta declarada en la ficha de Hugging Face, por lo que no puede asumirse uso comercial sin consultar al autor. Los modelos 3D de Pollen Robotics usados en el video estan bajo CC BY-NC-SA 4.0, que restringe el uso comercial de esas representaciones.
- Las versiones v3, v4, v5 y v7 no han sido probadas en robot fisico segun la model card; su rendimiento real es desconocido.
- v2 se desaconseja para uso general: vibra y cae tres veces en medio minuto en hardware real y solo debe usarse para comparar, con la mano junto al robot.
- v5 cae mas a menudo que v4 cuando se empuja con fuerza hacia delante estando de pie.
- v6 y v7 se balancean ligeramente al permanecer de pie, segun la evidencia de v6.
- v1 arranca tarde y deja la cabeza caida hacia un lado; v3 apenas se inclina bajo comando.
- El control de inclinacion tiene un umbral documentado de 9 grados en v4: por encima de esa consigna el comportamiento cambia.
- La documentacion no detalla la arquitectura, los datos de entrenamiento, el numero de episodios ni el procedimiento de evaluacion, lo que impide reproducir o auditar el entrenamiento.
- Al ser una politica de control sim-to-real, el comportamiento puede degradarse fuera de las condiciones de simulacion o del entorno fisico documentado. Se recomienda arrancar despacio, con espacio libre alrededor del robot y supervision directa.
- Toda la documentacion esta en ingles; no hay version en castellano.

## Enlaces

- Hugging Face: https://huggingface.co/cagataydev/microduck-walk-versions
- Version principal de la marcha: https://huggingface.co/cagataydev/microduck-walk
- Modelo base: https://huggingface.co/pollen-robotics/microduck-training
- Repositorio del robot MicroDuck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Aplicacion Quack para MicroDuck: https://github.com/cagataycali/quack-the-microduck
- Licencia de los modelos 3D de Pollen Robotics (CC BY-NC-SA 4.0): https://creativecommons.org/licenses/by-nc-sa/4.0/
