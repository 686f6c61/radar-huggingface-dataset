# cagataydev/microduck-014-boxing-coach

## Resumen

`cagataydev/microduck-014-boxing-coach` es una política de control entrenada mediante aprendizaje por refuerzo (PPO) para un robot simulado tipo pato ("microduck") que ejecuta una rutina de esquiva de boxeo: cinco deslizamientos laterales de cabeza, un guante estacionario y un golpe abortado. El modelo no es un modelo de lenguaje: es un actor ONNX de robótica que se usa junto con un host de simulación (`stage_host.py`) que aporta la secuencia de comandos y la intención temporal.

Lo desarrolla el usuario `cagataydev` como pieza número 014 de una colección de 100 políticas experimentales (`microduck`), entrenadas con el framework `mjlab` sobre simulación física. La innovación principal es que no se entrena el controlador desde cero: se congela una red VelStand previa que genera los objetivos articulares originales y se entrena una red pequeña de correcciones motoras acotadas sobre ella.

Es relevante ahora como ejemplo reproducible de entrenamiento de controladores motores con RL en simulación, con métricas de evaluación explícitas (83/96 ensayos completos en condiciones frescas) y artefactos de evidencia publicados. Es un modelo experimental, de simulación exclusivamente, sin licencia declarada y con 27 descargas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal pequeña de correcciones motoras acotadas sobre una red VelStand congelada (actor ONNX); no disponible el detalle de capas |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en (etiqueta de la model card; el modelo no procesa texto) |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Librería | microduck |
| Pipeline | robotics |
| Tamaño del repo | 0.0 GB |
| Frecuencia de comando | 50 Hz |
| Duración de la rutina | 12 segundos |

## Arquitectura y entrenamiento

La política es un actor ONNX que recibe del host un lado y un evento etiquetado, y devuelve correcciones motoras acotadas que se suman a los objetivos articulares producidos por una red VelStand congelada de una release anterior. La recompensa motora favorece el movimiento lateral de la cámara de cabeza y la inclinación de tronco solicitada. El controlador congelado fallaba repetidamente la ventana de retorno, por lo que los ensayos de desarrollo probaron pulsos más cortos.

El entrenamiento se realizó con PPO en mundos simulados de `mjlab`. La model card muestra la tabla de entrenamiento y reproducción truncada en la sección de método (se ve "PPO updates", "Rollout" y "Seed", pero no los valores). No hay muestras de Bluetooth: la fuente de comandos aporta el timing y la intención. El ONNX exportado necesita el host acompañante para reproducir la rutina completa; una entrada constante de dashboard no reproduce el vídeo. No se especifican el número de tokens ni dataset, al no ser un modelo de lenguaje.

## Capacidades

- Control motor simulado: ejecuta cinco deslizamientos laterales de cabeza, un guante estacionario y un golpe abortado según los eventos etiquetados del host.
- Respuesta a comandos temporizados a 50 Hz con fuente de comandos externa (lado y evento).
- Corrección de objetivos articulares sobre una política base congelada (VelStand).
- Evaluación física simulada: límites articulares, contacto con el suelo, inclinación máxima y deriva planar.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni capacidades multilingües.
- No es un agente conversacional ni soporta razonamiento multi-paso.

## Casos de uso

- Evaluación de controladores RL en simulación: usar el actor ONNX junto con `stage_host.py` para reproducir la rutina de 12 segundos y comparar el rendimiento del controlador entrenado frente al base en los mismos 96 casos.
- Investigación en aprendizaje por refuerzo aplicado a robótica: estudiar el enfoque de entrenar una red pequeña de correcciones acotadas sobre una política congelada, con métricas de éxito publicadas (83/96 ensayos completos).
- Pruebas de robustez ante perturbaciones físicas: el modelo incluye un test de estrés con retardo motor fijo de 35 ms y multiplicadores de fricción de 0,71 y 1,29, útil para validar controladores bajo condiciones adversas.
- Benchmarking de pipelines de simulación: los artefactos de evidencia (`fresh-box-96.json`, `stress-box-96.json`, `paired.json`) permiten comparar controladores con criterios objetivos de paso (margen articular, inclinación, contacto no podal).
- Desarrollo de rutinas de animación robótica: la secuencia de comandos del host define timing e intención, por lo que el modelo puede servir como base para coreografías de movimiento en robots simulados.
- Docencia y divulgación de RL: el par de vídeos comparativos (base frente a entrenado) y las trazas de movimiento (`motion.png`) ilustran el efecto del entrenamiento en una tarea motora concreta.
- Validación de exportación ONNX: el modelo sirve como caso de prueba para verificar que un actor ONNX exportado funciona correctamente con su host de simulación asociado.

## Benchmarks y rendimiento

| Actor | Ensayos completos | Chequeos individuales | Error de cabeza | Inclinación alta o contacto no podal |
|---|---:|---:|---:|---:|
| Base walker | 72/96 | 734/768 | 6,40° | 0 |
| Entrenado | 83/96 | 750/768 | 6,27° | 0 |

| Métrica | Valor |
|---|---|
| Holgura más ajustada (mediana) | 12,5 mm |
| Inclinación máxima | 9,8° |
| Margen articular mínimo | 9,43° |
| Test de estrés (retardo 35 ms, fricción 0,71 y 1,29) | 21/32 entrenado frente a 20/32 base |
| Margen articular mínimo en estrés | 8,80° |
| Fallos en ensayos frescos | slip mm × 9, ignore static × 5, ignore abort × 4 |
| Fallos en estrés | slip mm × 16 |

El error de cabeza es la diferencia RMS frente a los cuatro desplazamientos comandados de cabeza y cuello tras una alineación fija de 100 ms. Un ensayo completo requiere además los chequeos de postura y articulaciones. El autor advierte que una sola semilla no establece una ventaja repetible. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repo es de 0,0 GB y el actor es una red pequeña de correcciones, por lo que la huella de memoria del modelo en sí es mínima.
- GPU recomendadas: no disponible; el cuello de botella es la simulación física (evaluador CAD a 5 ms), no la inferencia del actor.
- Cabe en GPU de consumo: no disponible, pero el actor ONNX por sí solo no requiere GPU dedicada.
- Opciones de despliegue: ONNX Runtime con el host de simulación `stage_host.py` y la secuencia de comandos; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no son aplicables).
- Latencia y throughput estimados: no disponible; se conoce la frecuencia de comando de 50 Hz y la duración de la rutina de 12 segundos.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| microduck-014-boxing-coach | Política RL ONNX (simulación) | no disponible | no aplica | 83/96 ensayos completos | no disponible | Hugging Face, 27 descargas |
| microduck-013-moonwalk-mixtape | Política RL (misma colección) | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| microduck-015-shy-duck | Política RL (misma colección) | no disponible | no aplica | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento de las políticas hermanas en la información proporcionada. No se conocen modelos comparables de otras colecciones con métricas publicadas en esta búsqueda.

## Limitaciones y advertencias

- Modelo experimental y de simulación exclusivamente: no está validado en hardware físico.
- No es un modelo de lenguaje ni un chatbot; no procesa texto ni mantiene conversaciones.
- El ONNX exportado necesita el host acompañante y la secuencia de comandos; una entrada constante no reproduce la rutina.
- La métrica de paso es un proxy de holgura unidimensional con etiquetas de evento suministradas: no modela un golpe físico real, la geometría completa de la cabeza ni reconocimiento visual.
- Una sola semilla de entrenamiento: el autor indica que no establece una ventaja repetible (12 aciertos ganados y 1 perdido en los mismos 96 casos).
- El actor entrenado falló una condición en el vídeo comparativo y presentó 16 fallos por slip mm bajo estrés.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Soporte de idioma limitado a la etiqueta "en"; sin capacidades multilingües.
- Riesgo de alucinación no aplicable, al no generar texto.
- Los datos de arquitectura interna, parámetros y cuantización no están publicados, lo que dificulta la reproducibilidad completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-014-boxing-coach
- Colección completa de 100 políticas: https://huggingface.co/collections/cagataydev/microduck-6b24c32e4031f985b078f6a2
- Política anterior (013 Moonwalk Mixtape): https://huggingface.co/cagataydev/microduck-013-moonwalk-mixtape
- Política siguiente (015 Shy Duck): https://huggingface.co/cagataydev/microduck-015-shy-duck
- Vídeo de la rutina: https://huggingface.co/cagataydev/microduck-014-boxing-coach/resolve/main/box.mp4
- Vídeo con capítulos: https://huggingface.co/cagataydev/microduck-014-boxing-coach/resolve/main/media/chapters.mp4
- Vídeo comparativo base frente a entrenado: https://huggingface.co/cagataydev/microduck-014-boxing-coach/resolve/main/paired.mp4
- Host de simulación: https://huggingface.co/cagataydev/microduck-014-boxing-coach/blob/main/stage_host.py
- Manifiesto de entradas: https://huggingface.co/cagataydev/microduck-014-boxing-coach/blob/main/manifest.json
- Detalles de ensayo: https://huggingface.co/cagataydev/microduck-014-boxing-coach/blob/main/box.json
- Evidencia de ensayos frescos (base): https://huggingface.co/cagataydev/microduck-014-boxing-coach/blob/main/evidence/fresh-raw.json
- Evidencia de ensayos frescos (entrenado): https://huggingface.co/cagataydev/microduck-014-boxing-coach/blob/main/evidence/fresh-box-96.json
- Evidencia de estrés (entrenado): https://huggingface.co/cagataydev/microduck-014-boxing-coach/blob/main/evidence/stress-box-96.json
- Evidencia de estrés (base): https://huggingface.co/cagataydev/microduck-014-boxing-coach/blob/main/evidence/stress-raw.json
