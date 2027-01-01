# lpettingill/microduck-deep-bow-failure

## Resumen

`microduck-deep-bow-failure` es una política de control por aprendizaje por refuerzo desarrollada por el usuario lpettingill para el robot cuadrúpedo MicroDuck, orientada a ejecutar una reverencia profunda («deep bow»). El repositorio no contiene un modelo de lenguaje, sino un artefacto de robótica en formato ONNX que documenta un fallo real: la política funcionó en el 99,6 % de 256 intentos simulados, pero en el robot físico provocó un bloqueo de la articulación del cuello, un chasquido mecánico audible y el sobrecalentamiento del motor de `head_pitch`.

El interés de esta ficha es sobre todo metodológico: el autor publica el fallo junto con el análisis de causa raíz (la simulación no modelaba la colisión del cuello, se exigió una articulación con un rango de 75° frente a los 32° de la reverencia previa, y se ejecutó dos veces antes de revisar el vídeo del primer intento). La política se distribuye explícitamente «solo para inspección», con el aviso de no cargarla en un MicroDuck real.

Es relevante ahora porque ejemplifica un patrón habitual en robótica con simulación: resultados casi perfectos en `mjlab` que no transferen al hardware, y la necesidad de protocolos de despliegue conservadores (un intento, revisión de vídeo y temperaturas de motor antes de repetir).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (RL) para control robótico; red neuronal no especificada en detalle, exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (entrada fija de 65 observaciones, salida de 15 acciones a 50 Hz) |
| Tipos de cuantizacion | no disponible (artefacto ONNX con normalizador integrado) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`deep-bow-DO-NOT-RUN.onnx`) |
| Frecuencia de control | 50 Hz |
| Comando de entrada | Primer valor de comando: 1 para reverencia, 0 para erguirse |
| Entrenamiento (simulador) | `mjlab` (entorno de simulación de robótica) |
| Evaluación en simulación | 99,6 % de éxito en 256 intentos |

## Arquitectura y entrenamiento

Se trata de una política entrenada mediante aprendizaje por refuerzo en el simulador `mjlab`, que mapea 65 observaciones del estado del robot a 15 acciones de control a 50 Hz. El paquete ONNX incluye el normalizador de observaciones en el propio archivo, de modo que la inferencia se realiza directamente sobre las observaciones crudas sin preprocesado externo. No se documentan en la información disponible el número de capas, el tamaño de las capas ocultas, el algoritmo de RL empleado (PPO, SAC u otro) ni el volumen de pasos de entrenamiento.

La innovación técnica del repositorio no es arquitectónica, sino de documentación de fallos: se publican los vídeos del fracaso, la telemetría térmica del motor (42 °C antes, 51 °C después) y la evolución de la inclinación de la cabeza en reposo (15° antes, 30° tras la primera reverencia, 50° tras la segunda, 75° un minuto o dos después). El autor identifica tres errores de diseño: la política exige ~75° de recorrido en la articulación del cuello frente a los 32° de la reverencia anterior; el simulador no modelaba ningún obstáculo con el que el cuello pudiera engancharse; y la primera reverencia real ya se quedó corta respecto a la profundidad simulada sin que se investigara la causa.

## Capacidades

- Ejecución de una política de control de robótica en tiempo real a 50 Hz con 65 observaciones y 15 acciones.
- Comando binario de tarea: 1 inicia la reverencia, 0 devuelve al robot a la postura erguida.
- Normalización de observaciones integrada en el archivo ONNX.
- Reproducción determinista para inspección: los autores verificaron que las salidas coinciden exactamente con el archivo original en 500 entradas aleatorias.
- Documentación de fallo con evidencia multimedia (tres vídeos: dos reverencias con chasquido audible y el estado posterior de las articulaciones).
- No dispone de capacidades de generación de texto, visión, audio, tool calling ni razonamiento multilingüe: no es un modelo generativo de lenguaje.

## Casos de uso

- Análisis de causa raíz en robótica: cargar la política en simulación y estudiar por qué el 99,6 % de éxito en `mjlab` no transfiere al hardware, comparando el rango de 75° solicitado en `head_pitch` con los 32° de la reverencia previa que sí funcionó.
- Diseño de protocolos de despliegue seguro: usar el fallo como caso de estudio para justificar la regla «un intento, ver el vídeo, leer temperaturas de motor, y solo entonces repetir».
- Validación de modelos de simulación: comprobar qué colisiones y contactos faltan en el escenario `mjlab` para que el cuello pueda engancharse, y añadirlos antes de volver a entrenar.
- Investigación sobre sim-to-real en robots de bajo coste: la telemetría publicada (42 °C → 51 °C, inclinación 15° → 75°) sirve como referencia para calibrar umbrales de par y temperatura en políticas de brazos y cuellos.
- Auditoría de artefactos de modelos: el caso ilustra por qué conviene retirar rutas privadas de los metadatos y verificar la equivalencia de salidas tras editar un ONNX (comprobación sobre 500 entradas aleatorias).
- Docencia y formación en ingeniería de sistemas de IA: ejemplo real de sobreajuste al simulador y de gestión de fallos en producción con robots físicos.
- Reproducción del entrenamiento en `mjlab`: el archivo ONNX permite comparar políticas y evaluar variantes más conservadoras (reverencia desde las caderas con el cuello fijo, como propone el autor).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos cuantitativos publicados son de evaluación propia en simulación y de telemetría en hardware:

| Métrica | Valor |
|---|---|
| Tasa de éxito en simulación (`mjlab`) | 99,6 % de 256 intentos |
| Ángulo solicitado en `head_pitch` (simulación) | ~75° |
| Ángulo de la reverencia anterior que sí funcionó | 32° |
| Inclinación de la cabeza en reposo, antes | 15° (estimación visual) |
| Inclinación en reposo, tras primera reverencia | 30° |
| Inclinación en reposo, tras segunda reverencia | 50° |
| Inclinación en reposo, minuto o dos después | 75° |
| Motor más caliente (cabeza), antes | 42 °C |
| Motor más caliente (cabeza), después | 51 °C |
| Frecuencia de inferencia | 50 Hz (65 observaciones → 15 acciones) |
| Equivalencia tras limpieza de metadatos | Salidas idénticas en 500 entradas aleatorias |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es 0,0 GB y el artefacto es un ONNX pequeño de política de control, pero no se publica el número de parámetros.
- GPU recomendadas: no se especifica ninguna; para una política de 65 entradas y 15 salidas a 50 Hz la inferencia en CPU es previsiblemente suficiente, pero no consta en la documentación.
- GPU de consumo: no disponible.
- Opciones de despliegue: inferencia ONNX estándar (runtime ONNX o similar), con el integrador que use el robot MicroDuck. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles. El único requisito temporal documentado es el bucle de control a 50 Hz.
- Nota de despliegue: el autor prohíbe explícitamente cargar `deep-bow-DO-NOT-RUN.onnx` en un robot MicroDuck real.

## Comparativa con modelos similares

No se han identificado en la información disponible políticas comparables del mismo robot ni alternativas públicas de la misma categoría (control RL de reverencia para MicroDuck).

| Modelo | Categoría | Parámetros | Contexto / E-S | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-deep-bow-failure | Política RL para robótica (ONNX) | no disponible | 65 observaciones / 15 acciones a 50 Hz | apache-2.0 | Hugging Face, repo de 0,0 GB |
| Alternativas comparables | — | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La política no debe ejecutarse en un MicroDuck real: provocó bloqueo del cuello, chasquido audible y sobrecalentamiento del motor `head_pitch`, y hay sospecha de engranajes dañados en el motor de cabeceo aparecida al día siguiente durante un paseo.
- El fallo es de transferencia sim-to-real: la simulación no contenía geometría con la que el cuello pudiera engancharse, por lo que el 99,6 % de éxito en 256 intentos no es indicativo de comportamiento seguro.
- El fallo se agrava porque se pidió un recorrido de ~75° en `head_pitch` frente a los 32° de la reverencia previa, que ya se había quedado corta en el robot real.
- No se conoce la causa exacta del daño: puede ser un atasco mecánico, un deslizamiento de la cabeza sobre su motor o un motor demasiado caliente para mantener la posición.
- Existe un indicador rojo en el cuello que se encendió durante la prueba; su significado no se documenta.
- No se describen sesgos ni riesgos de alucinación porque no es un modelo de lenguaje; el riesgo relevante es físico (daño mecánico y térmico).
- La licencia Apache 2.0 permite uso comercial del artefacto, pero ello no exime de su naturaleza experimental y de la recomendación de no ejecutarlo en hardware.
- No hay información sobre la arquitectura de la red, el número de parámetros, el algoritmo de RL ni las condiciones de entrenamiento, lo que limita la reproducibilidad.
- Los datos de evaluación en hardware son anecdóticos (una sola unidad, dos repeticiones y observación visual de la inclinación), no un protocolo estadísticamente significativo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lpettingill/microduck-deep-bow-failure
- Política ONNX (solo inspección): https://huggingface.co/lpettingill/microduck-deep-bow-failure/blob/main/deep-bow-DO-NOT-RUN.onnx
- Vídeo de la primera reverencia: https://huggingface.co/lpettingill/microduck-deep-bow-failure/resolve/main/media/deep-bow-click-1.mp4
- Vídeo de la segunda reverencia: https://huggingface.co/lpettingill/microduck-deep-bow-failure/resolve/main/media/deep-bow-click-2.mp4
- Vídeo del estado posterior del robot: https://huggingface.co/lpettingill/microduck-deep-bow-failure/resolve/main/media/deep-bow-droop.mp4
