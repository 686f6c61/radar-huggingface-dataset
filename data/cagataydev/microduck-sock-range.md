# cagataydev/microduck-sock-range

## Resumen

Range es una política de control robótico entrenada para el MicroDuck Sock Challenge, un reto de manipulación de tejidos en simulación MuJoCo. El modelo ajusta el alcance, el tiempo de cierre y la presión de la mandíbula de una pinza robótica a partir de dos fotogramas de cámara y realimentación articular. Lo publica el usuario cagataydev dentro de una colección de cinco políticas del mismo reto, bajo el pipeline `robotics` y la librería `microduck`.

No es un modelo de lenguaje ni un modelo generativo de propósito general: es un plan de control con 20 coeficientes que se ejecuta sobre un runtime específico (percepción, puerta de lenguaje, controlador corporal y simulador MuJoCo 3.10.0). Su relevancia es acotada y experimental: en el tablero estándar de ocho arranques obtiene 6 retenciones verificadas de 8 y 0 ciclos completos de 8, y lidera ese tablero de ocho arranques, aunque en 24 arranques adicionales a partir de 31835000 logra 12 retenciones frente a las 16 de Sight.

El repositorio tiene 0 descargas, 0 likes y un tamaño de 0,0 GB, lo que indica que el artefacto es un fichero de política pequeño (`policy.json`) y no un conjunto de pesos de red neuronal en el sentido habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Plan de control con 20 coeficientes (plan `sight`); no se especifica arquitectura de red neuronal |
| Parametros totales | 20 coeficientes de política; no disponible el detalle de parámetros de red |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (entrada: dos fotogramas de cámara y realimentación articular) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; el reto incluye una "language gate" no detallada) |
| Licencia | No disponible en los metadatos; el material de vídeo y geometría citado usa CC BY-NC-SA 4.0 |
| Formato de pesos | `policy.json` (fichero JSON de política) |
| Libreria / runtime | `microduck`, MuJoCo 3.10.0, scoring build `7793280ecb15` |
| Pipeline | `robotics` |
| Tarea | Manipulación robótica de una tira de 60 mm con pinza de cinco secciones articuladas |

## Arquitectura y entrenamiento

La política Range es un plan de control de 20 coeficientes que modula el alcance, el tiempo de cierre y la presión de la mandíbula de la pinza. La entrada de percepción son dos fotogramas de cámara más realimentación de las articulaciones; la salida son consignas de movimiento y agarre. El plan se identifica como `5eba7d7a2a30` y pertenece a la familia de planes `sight`. El reto aporta la percepción, la puerta de lenguaje, el controlador corporal y el simulador MuJoCo, de modo que el fichero requiere ese runtime para ejecutarse.

No se publica información sobre el procedimiento de entrenamiento: no se indica si los 20 coeficientes se obtuvieron por optimización evolutiva, búsqueda de hiperparámetros, aprendizaje por refuerzo o ajuste manual. Tampoco se documentan el número de episodios, la composición de los datos ni el coste de entrenamiento. La evaluación se realiza sobre el curso estándar del reto con una tira de 60 mm, almohadillas divididas y una instrucción emparejada.

## Capacidades

- Control de agarre de una tira flexible: ajusta alcance, tiempo de cierre y presión de mandíbula usando dos fotogramas y realimentación articular.
- Retención verificada: supera el criterio de retención del reto (al menos 30 mm de holgura durante un segundo, contacto opuesto de mandíbulas, soporte de carga y revisión de contacto de 67 mallas).
- Liberación: en el ejemplo con semilla 2700303 la liberación falla porque la tira engancha el tobillo derecho durante el descenso.
- Evaluación reproducible: soporta ejecución por semillas y comparación A/B contra otra política del tablero (por ejemplo, Pivot como política A).
- Integración en el reto: se selecciona desde el hub de políticas del Space y se ejecuta en el simulador MuJoCo.
- No dispone de generación de texto, razonamiento, código, visión general, tool calling ni capacidades multilingües en el sentido de un LLM.

## Casos de uso

- Evaluación comparativa de políticas de agarre: usar Range como política B frente a Pivot como política A con la semilla 2700303 permite reproducir el ejemplo documentado y medir retención y liberación en condiciones idénticas.
- Barrido de semillas en el curso estándar: arrancando en 2700300 con ocho semillas se obtiene el tablero de ocho arranques, donde Range logra 6 retenciones verificadas de 8.
- Estudio de fallos de liberación: el caso de la semilla 2700303 documenta un fallo concreto (enganche en el tobillo derecho) útil para analizar la transición entre agarre y soltado.
- Ajuste de parámetros de control: los 20 coeficientes del plan `sight` se pueden modificar siguiendo la guía de entrenamiento del reto y volver a puntuar con el build de scoring.
- Investigación en manipulación de tejidos deformables: la tira de cinco secciones articuladas unida a un clip sirve como banco de pruebas para estrategias de agarre con holgura mínima de 30 mm.
- Docencia y demostración en simulación: los replays interactivos y el vídeo permiten mostrar el comportamiento de una política de control sin hardware físico.
- Validación de pipelines de percepción: al depender de dos fotogramas y realimentación articular, la política se puede usar para comprobar la latencia y la calidad de la percepción del reto.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Retenciones verificadas (curso estándar, 8 arranques) | 6/8 |
| Ciclos completos (curso estándar, 8 arranques) | 0/8 |
| Posición en el tablero de ocho arranques | Primera (lidera el tablero) |
| Retenciones en 24 arranques desde 31835000 | 12 (Sight: 16) |
| Holgura mínima en la retención de la semilla 2700303 | 55,37 mm durante un segundo |
| Semilla de ejemplo | 2700303 (retención correcta, liberación fallida) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no aplican a este tipo de artefacto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto es un JSON de política y el coste lo determina el simulador MuJoCo y el runtime del reto.
- GPU recomendadas: no disponibles; la ejecución se documenta en el Space del reto y en MuJoCo 3.10.0, sin requisitos de GPU especificados.
- Cabe en GPU de consumo: no disponible; depende del simulador y del renderizado, no del tamaño de la política.
- Opciones de despliegue: el Space del reto (`cagataydev-microduck-sock-challenge.hf.space`) y ejecución local con el runtime `microduck` y MuJoCo 3.10.0.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Retenciones (8 arranques) | Retenciones (24 arranques desde 31835000) | Licencia |
|---|---|---|---|---|
| Range (`cagataydev/microduck-sock-range`) | Política de control, plan `sight` | 6/8 | 12 | No disponible |
| Sight | Política de control del mismo reto | No disponible | 16 | No disponible |
| Pivot | Política de control del mismo reto | No disponible | No disponible | No disponible |

La colección del reto incluye cinco políticas en total; solo se dispone de datos comparativos parciales frente a Sight y de la mención de Pivot como política A en el ejemplo de comparación.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay análisis de sesgo para este artefacto.
- Riesgo de alucinación: no aplica en el sentido de un LLM, pero la política puede producir fallos de liberación (documentado en la semilla 2700303, con enganche en el tobillo derecho).
- Limitaciones de contexto o idioma: no disponible; la entrada se limita a dos fotogramas y realimentación articular.
- Restricciones de licencia: la licencia del modelo no está indicada en los metadatos. El vídeo y el póster usan geometría simplificada y recoloreada de Pollen Robotics bajo CC BY-NC-SA 4.0, y el carril y la cesta provienen de MicroDuck Objects; conviene verificar la licencia antes de cualquier uso comercial.
- Solo simulación: el reto usa cinco secciones articuladas unidas a un clip; los calcetines sueltos y el hardware físico no se han probado.
- Dependencia de runtime: el fichero exige el runtime del reto (percepción, puerta de lenguaje, controlador corporal y MuJoCo 3.10.0) y el build de scoring `7793280ecb15`; fuera de ese entorno no es ejecutable.
- Cero ciclos completos: en el curso estándar no completa ningún ciclo de 8, por lo que la liberación y el retorno vertical son el punto débil.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-sock-range
- Política descargable: https://huggingface.co/cagataydev/microduck-sock-range/resolve/main/policy.json?download=true
- Vídeo de replay: https://huggingface.co/cagataydev/microduck-sock-range/resolve/main/replay.mp4
- Resultados de los ocho ensayos: https://huggingface.co/cagataydev/microduck-sock-range/resolve/main/results.json
- Space del reto: https://cagataydev-microduck-sock-challenge.hf.space/?open=hub
- Tablero interactivo: https://cagataydev-microduck-sock-challenge.hf.space/?open=board
- Colección de las cinco políticas: https://huggingface.co/collections/cagataydev/microduck-sock-challenge-6b2b565dfb25a7f13583f4fe
- Guía de entrenamiento: https://huggingface.co/cagataydev/microduck-sock-training-guide
- MicroDuck RL (Pollen Robotics): https://github.com/pollen-robotics/microduck_rl
- MicroDuck Objects: https://cagataycali.github.io/microduck-objects/
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
