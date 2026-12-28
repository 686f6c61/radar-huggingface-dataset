# iMaxxgx/openarm-imager-c2-sim-models

## Resumen

`openarm-imager-c2-sim-models` es un repositorio de politicas de robotica de tipo vision-language-action (VLA) basadas en pi0.5 y ajustadas para la tarea "cell imager" sobre el brazo robotico OpenArm. El autor (iMaxxgx) publica varios checkpoints exportados a OpenVINO para su uso con Physical AI Runtime, combinando modelos entrenados exclusivamente en simulacion (v1, v2, v3 parcial, v4) con modelos mas recientes entrenados con 72 demostraciones reales (`imager_real_v1_30k_*` e `imager_real_v1_cut_10k_*`).

La tarea consiste en coger una placa de cultivo, llevarla al dispositivo de imagen, leer la pantalla del aparato (verde = lista para dividir, naranja = necesita mas tiempo) y depositar la placa en un soporte cian o rojo segun el resultado. El repo ocupa 37,6 GB y contiene multiples variantes de checkpoints con nombres muy descriptivos del entrenamiento aplicado.

Es relevante ahora porque ilustra un flujo real de robotica open source de extremo a extremo: entrenamiento sim-to-real con pi0.5, exportacion a OpenVINO y despliegue en runtime de robot fisico, incluyendo detalles poco frecuentes en model cards como posiciones de soportes medidas en milimetros, orden de camaras y parametros de real-time chunking. No obstante, los modelos reales aun no han sido validados en robot fisico segun el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en pi0.5 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (exportado a OpenVINO) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | OpenVINO (runtime Physical AI) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de pi0.5 para la tarea de imaginar placas de cultivo con un brazo OpenArm, exportado a OpenVINO. pi0.5 es una politica VLA que combina un modelo de vision-lenguaje con un modulo de accion condicionado por prompt en lenguaje natural y observaciones de camara. El runtime utiliza real-time chunking (RTC) con horizonte 25, guidance 5 y delay de 3 pasos como configuracion sugerida.

El entrenamiento se divide en dos familias. Por un lado, los modelos simulados: v1 y v2 (detalles truncados en la model card), v4 entrenado 10.000 pasos (batch 33) sobre demostraciones simuladas nuevas, continuando desde v2 pasando por un v3 no publicado; v4 introduce un nuevo agarre (la pinza permanece abierta hasta rodear la placa y luego cierra despacio), mano izquierda mas suave, soportes cian y rojo en posiciones variables y datos de camara cenital con iluminacion desde oscura hasta sobreexpuesta. Por otro, los modelos reales: `imager_real_v1_30k_30000` entrenado 30.000 pasos (batch 16) sobre 72 demostraciones recogidas por una persona en el robot real, continuando desde v4; y `imager_real_v1_cut_10k_10000`, entrenado 10.000 pasos adicionales sobre las mismas 72 demostraciones con los finales recortados para evitar que la politica confunda la posicion de reposo con el inicio de la tarea.

Las metricas reportadas son mayoritariamente de simulacion: error de posicion de mano a 1,6 s de horizonte (14 mm), precision de prediccion de apertura/cierre de pinza (99,3-100 %), acierto de soporte correcto (98-100 %) y tasa de exito completa en simulacion (3 de 12 en los modelos reales, 18 de 48 en v4 con un test mas dificil). El autor advierte explicitamente que la simulacion aun no demuestra predecir el exito en robot fisico.

## Capacidades

- Generacion de trayectorias de accion para un brazo robotico de dos brazos (OpenArm) condicionada por prompt en lenguaje natural y observaciones de tres camaras (`useful_right`, `overhead`, `useful_left`).
- Percepcion visual para leer el estado de la pantalla del dispositivo de imagen (verde = lista para dividir, naranja = necesita mas tiempo).
- Manipulacion: agarre de placa de cultivo, apertura y cierre de maquina, colocacion en soporte cian o rojo.
- Real-time chunking (RTC) con horizonte 25, guidance 5 y delay 3 pasos.
- Ejecucion multi-paso encadenada: coger placa -> llevar a maquina -> abrir maquina -> cerrar maquina -> depositar placa en soporte.
- No hay soporte documentado de tool calling, agentes de texto, vision general, audio ni thinking mode.

## Casos de uso

- Automatizacion de laboratorio celular: la politica ejecuta el ciclo completo de imagen de placa y clasificacion en soporte cian/rojo basandose en la lectura visual de la pantalla del dispositivo, reduciendo manipulacion manual repetitiva.
- Prototipado sim-to-real de politicas VLA: el repositorio sirve como base para evaluar transferencia de pi0.5 ajustado en simulacion a robot fisico, con checkpoints comparables simulados frente a entrenados con datos reales.
- Investigacion en chunking en tiempo real: los parametros RTC (horizonte, guidance, delay) estan documentados y son ajustables, lo que permite estudiar latencia y estabilidad de politicas VLA en tareas de manipulacion.
- Despliegue con OpenVINO en hardware de borde: los pesos estan exportados para Physical AI Runtime, lo que facilita ejecutar el modelo en plataformas Intel sin necesidad de GPUs de datacenter.
- Generacion de demostraciones sinteticas para entrenamiento: los checkpoints simulados y el setup descrito (nuevo agarre, iluminacion variable, posiciones de soporte aleatorias) permiten construir pipelines de aumento de datos para tareas de manipulacion.
- Evaluacion comparativa de politicas en mismo entorno: el repositorio incluye multiples checkpoints (v1, v2, v4, 10k, 30k, endings cut) con tablas de metricas sobre los mismos 12 o 24 arranques, util para estudiar efecto de datos reales, longitud de entrenamiento y recorte de finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible en el sentido de benchmarks estandar de LLM (MMLU, HumanEval, GSM8K). El autor reporta metricas especificas de la tarea en simulacion y sobre 8 demostraciones reales no usadas en entrenamiento:

| Metrica | 10k real | 30k real | 10k cut | v4 (sim) |
|---|---|---|---|---|
| Error posicion mano 1,6 s (mm) | 17 | 14 | 14 | no disponible |
| Prediccion apertura/cierre pinza (%) | 98,6 | 99,3 | 100 | no disponible |
| Soporte correcto (%) | 95 | 98 | 99 | 33/33 placas en soporte correcto |
| Runs completos en sim (even light) | 0/12 | 3/12 | 3/12 | 18/48 (test mas dificil) |
| Placa caida en sim (even light) | 10/12 | 4/12 | 7/12 | 0 |
| Abre maquina en 30 s con luz variable (sim) | no disponible | no disponible | 10/24 | no disponible |

El autor indica que las metricas sobre 8 demostraciones reales no son una tasa de exito, que una diferencia de 2 en 24 arranques esta dentro del azar y que la simulacion no esta demostrada como predictiva del exito en robot.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 37,6 GB, pero el tamano de un checkpoint individual no esta detallado.
- GPU recomendadas: no disponibles. Al estar exportado a OpenVINO, esta orientado a CPU, iGPU y NPU Intel, y a GPUs Intel Arc; no se recomienda ninguna GPU Nvidia en concreto.
- Compatibilidad con consumer GPU: no disponible.
- Opciones de despliegue: Physical AI Runtime con backend OpenVINO. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son modelos de accion, no de texto).
- Latencia y throughput: no disponibles. El runtime emplea real-time chunking con horizonte 25, delay 3 pasos y guidance 5 como configuracion sugerida, sin cifras de latencia publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| openarm-imager-c2-sim-models (pi0.5 fine-tuned) | VLA para manipulacion OpenArm | no disponible | no disponible | Metricas de tarea en sim y 8 demos reales | no disponible | Hugging Face |
| pi0.5 base (referencia) | VLA generalista | no disponible | no disponible | no comparable sin evaluacion en misma tarea | no disponible | Checkpoint base del autor |
| Alternativas VLA open source (p. ej. OpenVLA, pi0) | VLA generalista | no disponible | no disponible | no disponibles en la informacion proporcionada | no disponible en la informacion proporcionada | no disponibles en la informacion proporcionada |

No se dispone en la informacion proporcionada de comparativas cuantitativas con otros modelos VLA en la misma tarea ni de datos de parametros y licencia de los modelos competidores.

## Limitaciones y advertencias

- Los modelos reales (`imager_real_v1_30k_*` e `imager_real_v1_cut_10k_*`) no han sido probados en robot fisico segun el propio autor.
- El modelo con finales recortados puede iniciar una nueva ronda automaticamente tras terminar; el autor recomienda pararlo manualmente cuando la bandeja este cerrada.
- Todos los datos reales provienen de una unica sala, una unica posicion de maquina y una unica iluminacion. En simulacion, cambios de luz impidieron arrancar al modelo de 10.000 pasos, por lo que se recomienda usarlo en las mismas condiciones de luz que en las grabaciones.
- La simulacion no esta demostrada como predictiva del exito en robot fisico.
- Principales fallos conocidos: caida de la placa al recogerla o colocarla en la bandeja, apertura y cierre repetidos de la maquina, mano izquierda que deja de empujar la bandeja 1-15 mm antes de estar completamente insertada (v4), y confusion entre la posicion de reposo y el inicio de tarea (mitigada en la version cut).
- Licencia no disponible en la model card, por lo que no se puede confirmar el uso comercial.
- Idiomas no especificados. El prompt esta definido en ingles y debe usarse sin modificar: "Image the culture dish, then put it on the cyan stand if it is ready to split or on the red stand if it needs more time."
- Se recomienda mantener una mano en la parada de emergencia y verificar la posicion de camara y maquina antes de la primera ejecucion.
- Requiere camaras con nombres exactos `useful_right`, `overhead`, `useful_left` y un runtime Physical AI actualizado (posterior al 28 de octubre de 2026) para ordenarlas automaticamente por nombre.
- Riesgo de alucinacion: no aplica en sentido clasico de generacion de texto; los errores se manifiestan como acciones fisicas incorrectas, lo que aumenta el riesgo material en entornos con humanos.

## Enlaces

- Hugging Face: https://huggingface.co/iMaxxgx/openarm-imager-c2-sim-models
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos. La model card menciona la referencia "physicalai #411" (issue/PR sobre orden de camaras por nombre en el runtime Physical AI), pero no se incluye URL.
