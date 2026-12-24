# cagataydev/microduck-kick-right

## Resumen

MicroDuck Right Kick es una política de control para el robot bípedo educativo MicroDuck de Pollen Robotics, entrenada mediante aprendizaje por refuerzo para ejecutar una patada con la pierna derecha hacia delante y mantenerse en pie. El modelo lo publica el usuario cagataydev como un ajuste fino (finetune) del checkpoint `ball_kick_right/sdpv1ozw_3498` de `pollen-robotics/microduck-training`, y se distribuye como un único fichero `policy.onnx` consumible con ONNX Runtime.

Su relevancia es práctica: sustituye la política de patada del firmware original y mejora dos métricas medibles en simulación, la desviación lateral del balón (mediana de 4,2° frente a 8,2°) y la estabilidad del robot tras la patada (99,8 % de veces en pie frente a 91,5 %), manteniendo una tasa de acierto equivalente (99,3 % frente a 99,5 %) sobre 400 patadas de un balón de 70 mm y 15 g. Es, por tanto, un ejemplo compacto de sim-to-real para robótica de bajo coste, con observaciones de 65 dimensiones y acciones de 15 dimensiones a 50 Hz.

El alcance es limitado y conviene explicitarlo: 0 descargas y 0 likes en el momento de la consulta, licencia no declarada en la ficha de Hugging Face y, según el propio autor, la política todavía no se ha probado sobre un MicroDuck físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (MLP de control; capas no disponibles) entrenada con PPO |
| Parametros totales | No disponible (pesos exportados como grafo ONNX, tamano de repo 0,0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; bucle de control con observacion de 65 valores y horizonte de ejecucion de 0,5 s a 50 Hz (25 pasos) |
| Tipos de cuantizacion | No disponible (exportacion ONNX en precisión de entrenamiento, presumiblemente FP32) |
| Idiomas soportados | Ingles (etiqueta de la model card; el modelo no procesa lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`), con metadatos de pose y orden de articulaciones embebidos |

Especificaciones adicionales del interfaz:

| Elemento | Valor |
|---|---|
| Entrada | Tensor `obs` de forma (1, 65), float32 |
| Salida | Tensor de forma (1, 15), float32: desplazamientos articulares en radianes respecto a la pose de pie |
| Frecuencia de control | 50 Hz durante 0,5 s |
| Frecuencia de muestreo del bucle | 50 veces por segundo, 25 acciones por patada |
| Postprocesado | El software del robot multiplica la salida por 0,9 y la suaviza |
| Pipeline declarado | robotics |
| Libreria | microduck |

Desglose de las 65 componentes de la observacion:

| Indices | Contenido |
|---|---|
| 0–2 | Velocidad angular del cuerpo, rad/s |
| 3–5 | Direccion de la gravedad en el sistema de referencia del cuerpo |
| 6–20 | Posiciones articulares menos la pose de pie, rad |
| 21–35 | Velocidades articulares, rad/s |
| 36–50 | Salida anterior del propio modelo |
| 51–53 | Comando: 0, 0, 0 |
| 54–57 | Pose de cabeza: 0 |
| 58–63 | Pose de cuerpo: 0 |
| 64 | Angulo de boca: cerrada = −0,0873 |

## Arquitectura y entrenamiento

El modelo es una política de control continuo entrenada con PPO (Proximal Policy Optimization) en MuJoCo Warp, partiendo del checkpoint `ball_kick_right/sdpv1ozw_3498` del repositorio `pollen-robotics/microduck-training`. El autor no detalla el número de capas ni de unidades de la red, solo el contrato de entrada y salida: 65 observaciones (velocidades angulares, gravedad proyectada, posiciones y velocidades articulares, acción previa, comando, poses de cabeza y cuerpo y ángulo de boca) y 15 acciones relativas a la pose de pie, producidas en rad/s y ejecutadas a 50 Hz durante medio segundo. Tras esa media ventana, la política de marcha `microduck-walk` del mismo autor toma el relevo.

El proceso de sim-to-real se apoya en dos bloques de pruebas. En MuJoCo plano con motores más débiles, sensor de movimiento inclinado, holgura en el mecanismo, retardos y suelos resbaladizos o en pendiente, la política se evaluó en 400 patadas con patas portadoras de pequeños defectos, ninguna usada en entrenamiento ni en la selección del checkpoint. En un segundo barrido se varió el balón (entre 60 y 80 mm y entre 8 y 45 g) y se dejó que el robot caminase hasta colocarse antes de lanzar la patada, con 300 intentos por política sobre los mismos robots empleados en la selección. No se documenta el volumen de datos de entrenamiento ni si hubo procesos adicionales de ajuste con datos humanos, algo esperable en un ajuste PPO puro sobre un checkpoint base.

## Capacidades

- Ejecutar una patada con la pierna derecha orientada al frente, sin desplazar el balón hacia los lados.
- Mantener el equilibrio tras la patada: 99,8 % de éxito en permanecer en pie sobre 400 intentos.
- Encadenar la patada con la política de marcha `microduck-walk`, que devuelve al robot a la locomoción.
- Operar en bucle cerrado a 50 Hz con realimentación completa de estado (velocidades angulares, gravedad, articulaciones y acción previa).
- Tolerar perturbaciones de simulación: motores debilitados, inclinación del sensor, holgura mecánica, retardos y suelos deslizantes o inclinados.
- Adaptarse a un rango de balones de 60 a 80 mm de diámetro y 8 a 45 g de masa.
- No dispone de generación de texto, razonamiento lingüístico, visión, tool calling, capacidad de agente ni multilingüismo: es exclusivamente un controlador de bajos niveles.

## Casos de uso

- Robot educativo MicroDuck en actividades de robótica: sustituir la patada original del firmware por esta política desde la aplicación Quack (Care → How it moves → Right kick → Replace) para demostrar control de equilibrio en un bípedo de bajo coste.
- Demostración de sim-to-real en lazo cerrado: integrar `policy.onnx` en un banc de simulación propio y verificar que la patada mantiene la precisión lateral declarada antes de trasladarla a la plataforma física.
- Investigación en políticas de habilidad corta: usar la ventana de 0,5 s y las 15 acciones como referencia de comparación frente a otros checkpoints de `ball_kick_right`, con protocolo reproducible de 300–400 intentos.
- Evaluación de robustez frente a perturbaciones: reproducir el barrido del autor (motores débiles, retardos, suelos inclinados) para cuantificar la caída de rendimiento de políticas candidatas en condiciones no vistas.
- Composición de habilidades: encadenar patada derecha con la política de marcha para construir secuencias de juego o retornos a la posición de espera en demostraciones de fútbol entre robots.
- Enseñanza de aprendizaje por refuerzo aplicado: emplear el par observación/acción documentado (65 → 15) como caso de estudio de un espacio de observación completamente especificado y de un ajuste fino desde un checkpoint previo.

## Benchmarks y rendimiento

Evaluación del autor en MuJoCo: 400 patadas de un balón de 70 mm y 15 g con robots simulados que presentan pequeños defectos, ninguno de ellos empleado en entrenamiento ni en la selección del modelo. Tras la patada actúa la política `microduck-walk`.

| Metrica | Patada de Pollen | Esta patada |
|---|---|---|
| Impacta el balon | 99,5 % | 99,3 % |
| Desviacion lateral del balon, mediana | 8,2° | 4,2° (mejor) |
| El pato permanece en pie | 91,5 % | 99,8 % (mejor) |

Segunda prueba: balón variado de 60 a 80 mm y de 8 a 45 g, con el robot caminando hasta colocarse antes de la patada. 300 intentos por política sobre los mismos robots usados en la selección.

| Metrica | Patada de Pollen | Esta patada |
|---|---|---|
| Impacta el balon | 90 % | 99 % |
| Desviacion lateral del balon, mediana | 9,9° | 2,8° |

No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K u otros) en la información disponible; no aplican a un controlador de robótica.

## Requisitos de hardware

- VRAM estimada: no disponible en la ficha; el repositorio ocupa 0,0 GB y el modelo es un grafo ONNX de dimensiones 65 → 15, por lo que el peso en memoria es despreciable frente a los propios requisitos del simulador.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime sirve, y el propio bucle de control a 50 Hz es viable en CPU.
- GPU de consumo: cabe con margen amplio en cualquier GPU de consumo, e incluso en CPU; no es un modelo que requiera A100, H100 ni RTX 4090.
- Opciones de despliegue: ONNX Runtime (`ort.InferenceSession` sobre `policy.onnx`, descargado con `hf_hub_download`), y la aplicación Quack (Care → How it moves → Right kick → Replace) para instalarlo en el robot. No hay conversión documentada a vLLM, llama.cpp, Ollama, TGI ni formatos GGUF.
- Latencia y throughput: la política se consulta 25 veces por patada (50 Hz durante 0,5 s); no se publican mediciones de latencia por inferencia.
- Colocacion del balón: el centro del balón debe estar 9 cm por delante del centro del cuerpo y 4 cm a la derecha; se probó con una tolerancia de hasta 1,5 cm en cada dirección. El modo de fútbol propio del robot coloca el balón a unos 15 cm por delante, desde donde esta patada falla con frecuencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Observacion / accion | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| cagataydev/microduck-kick-right (este modelo) | PPO + ONNX, patada derecha | No disponible | 65 / 15, 50 Hz | 99,3 % de impacto, 4,2° de desviacion mediana, 99,8 % en pie | No disponible | Hugging Face, 0 descargas |
| Patada de Pollen (`ball_kick_right`, base del finetune) | PPO, patada derecha | No disponible | No especificado | 99,5 % de impacto, 8,2° de desviacion mediana, 91,5 % en pie | No disponible en la informacion | `pollen-robotics/microduck-training` |
| cagataydev/microduck-kick-left | PPO + ONNX, patada izquierda | No disponible | No especificado | No disponible | No disponible | Hugging Face (política separada) |
| cagataydev/microduck-walk | PPO + ONNX, marcha | No disponible | No especificado | No disponible | No disponible | Hugging Face (se encadena tras la patada) |

Todos los comparables operan sobre la misma plataforma MicroDuck y comparten el contrato de despliegue en Quack; las diferencias documentadas se reducen a la métrica de precisión lateral y a la estabilidad post-patada.

## Limitaciones y advertencias

- No se ha probado sobre un MicroDuck real; el autor indica explícitamente que todavía no ha pateado sobre un robot físico. Todos los números provienen de simulación.
- La licencia no está declarada en la ficha de Hugging Face ni en la model card, por lo que no se puede asumir uso comercial. Los modelos 3D de Pollen Robotics usados en el vídeo se publican bajo CC BY-NC-SA 4.0.
- Depende de la colocación precisa del balón: 9 cm al frente y 4 cm a la derecha, con 1,5 cm de tolerancia por dirección. El modo de fútbol nativo, con el balón a unos 15 cm, se traduce en fallos frecuentes.
- La ventana de ejecución es de solo 0,5 s (25 pasos a 50 Hz); no es una política autónoma completa, requiere la política de marcha para volver a la locomoción.
- No existe capacidad lingüística, visual ni de razonamiento simbólico; la etiqueta de idioma "en" es administrativa.
- El postprocesado del firmware (escalado por 0,9 y suavizado) forma parte del comportamiento observado; ejecutar el ONNX sin ese condicionamiento en el actuador puede alterar el rendimiento.
- La pose de pie y el orden de articulaciones están en los metadatos del fichero y deben respetarse: un orden incorrecto produce acciones sin sentido físico.
- Sesgos y riesgo de alucinacion tal como se entienden en modelos de lenguaje no aplican; el fallo análogo es la generalización a condiciones fuera de la distribución probada (masas, suelos o motores distintos de los ensayados).
- El ajuste parte del checkpoint `ball_kick_right/sdpv1ozw_3498`; los defectos de la política base pueden persistir y su propia licencia no está documentada en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-kick-right
- Repositorio MicroDuck de Pollen Robotics: https://github.com/pollen-robotics/microduck
- Checkpoint base usado para el ajuste: https://huggingface.co/pollen-robotics/microduck-training/tree/main/bundles/ball_kick_right/sdpv1ozw_3498
- Política de marcha complementaria: https://huggingface.co/cagataydev/microduck-walk
- Política de patada izquierda: https://huggingface.co/cagataydev/microduck-kick-left
- Aplicación Quack: https://github.com/cagataycali/quack-the-microduck
- Fichero de pesos: https://huggingface.co/cagataydev/microduck-kick-right/blob/main/policy.onnx
- Vídeo de demostracion: https://huggingface.co/cagataydev/microduck-kick-right/resolve/main/media/kick-right.mp4
- Licencia CC BY-NC-SA 4.0 de los modelos 3D de Pollen Robotics: https://creativecommons.org/licenses/by-nc-sa/4.0/
