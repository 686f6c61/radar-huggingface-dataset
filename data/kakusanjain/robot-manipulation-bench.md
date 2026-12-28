# kakusanjain/robot-manipulation-bench

## Resumen

Repositorio de codigo y evaluacion publicado por kakusanjain que mide capacidades de manipulacion robotica en el simulador MuJoCo. No es un modelo entrenado desde cero: el paquete incluye el adaptador descargable de Versal-9B, derivado por ajuste fino de LatentVerseTech/versal9b, junto con los scripts de simulacion, grabaciones de camara, comandos de los modelos y puntuaciones de los experimentos. El objetivo es responder a una pregunta concreta: si un robot es capaz de coger una taza en movimiento sin derramar su contenido.

El banco de pruebas compara varios controladores: modelos VLA (vision-language-action) como pi0.5-LIBERO y la familia Versal (9B y 16B), controladores especializados y un agente externo denominado GPT-6.3 Astra en configuracion supervisada. La fase descrita en la model card introduce un chequeo de agarre y un reintento automatico sobre el rastreador de profundidad previo, con 42 ensayos y resultados de agarre estable (nivel de 0,25 s) que pasan de 18/42 a 34/42, mientras las entregas limpias en 20 s caen de 2/42 a 1/42.

Su relevancia radica en la reproducibilidad: la evaluacion cubre escenas moviles y estaticas, publica CSV por ensayo y videos por configuracion, y separa el efecto del rastreo, el timing y la supervision de un agente externo. El tamano del repositorio es de 0,4 GB y la licencia no se especifica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador por ajuste fino sobre LatentVerseTech/versal9b; entorno de simulacion MuJoCo |
| Parametros totales | No disponible (el modelo base se denomina Versal-9B, sin ficha de parametros en la informacion) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | No disponible (repositorio de 0,4 GB con adaptador) |

## Arquitectura y entrenamiento

El artefacto entregado es un adaptador de ajuste fino sobre LatentVerseTech/versal9b, etiquetado con el pipeline `robotics` y con dependencias de evaluacion en MuJoCo. El repositorio no documenta la arquitectura interna del modelo base, el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. Los tags indican `base_model:LatentVerseTech/versal9b` y `base_model:finetune:LatentVerseTech/versal9b`, lo que confirma el ajuste fino como origen del adaptador.

La innovacion tecnica descrita se situa en el entorno de evaluacion, no en el modelo: un chequeo de agarre que exige contacto en ambos dedos durante tres lecturas, un test de elevacion repetido y un reintento automatico. En los 32 ensayos con nueva busqueda del objeto, el brazo volvio a cerrar en 13, ambos dedos mantuvieron contacto en 12 y el test de elevacion paso en 11, con 0 entregas limpias tras el reintento. El rastreo en vivo del objeto en movimiento eleva el contacto con ambos dedos de 4/18 a 18/18 en los ensayos VLA.

## Capacidades

- Ejecucion de politicas de manipulacion (pick-and-place) en simulacion MuJoCo sobre mesa estatica y mesa en movimiento.
- Evaluacion comparativa de modelos VLA: pi0.5-LIBERO, Versal-9B y Versal-16B, con 6 intentos por celda y ventanas de 12 s y 20 s.
- Supervision externa mediante un agente denominado GPT-6.3 Astra, con y sin rastreador de profundidad.
- Rastreo de objeto en movimiento y control de timing de cierre de pinza.
- Deteccion de agarre mediante chequeo de contacto en ambos dedos y reintento automatico.
- Registro multimodal: cinco vistas de camara simultaneas por ensayo y videos comparativos por modelo.
- Exportacion de resultados por ensayo en CSV y puntuaciones agregadas para auditoria.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision general, tool calling, agentes multi-paso ni multilingues fuera del proposito de control y evaluacion robotica.

## Casos de uso

- Evaluacion reproducible de politicas VLA: el repositorio permite ejecutar el mismo protocolo de 6 escenas iniciales por configuracion y comparar modelos con dos plazos distintos (12 s y 20 s), lo que facilita comparaciones controladas entre familias.
- Investigacion en agarre robusto: el chequeo de contacto en ambos dedos durante tres lecturas y el test de elevacion repetido sirven como criterio objetivo para medir si una politica recupera agarres fallidos.
- Desarrollo de reintentos automaticos: los datos de 42 ensayos (18/42 a 34/42 en nivel de 0,25 s) permiten calibrar umbrales de reintento y decidir cuando volver a buscar el objeto.
- Benchmark de seguimiento en movimiento: la mesa movil con rastreo eleva el contacto de 4/18 a 18/18 en VLA, por lo que el entorno sirve para evaluar tecnicas de tracking visual acopladas al control.
- Comparacion de agentes externos frente a politicas end-to-end: los datos de direct Astra con rastreo (4 lifts y 1 entrega limpia en 6 intentos) permiten cuantificar el valor de un supervisor frente a un VLA puro.
- Auditoria de resultados en publicacion cientifica: la publicacion de CSV por intento, cobertura de supervision y auditoria de timing permite revisar el experimento sin depender del codigo de simulacion.
- Generacion de material docente: el "field guide" HTML interactivo y los videos por modelo sirven para explicar por que el timing y el rastreo determinan el exito en manipulacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los datos publicados corresponden a puntuaciones de la tarea propia del banco de pruebas:

| Configuracion (fase grip) | Intentos | Nivel 0,25 s (antes -> despues) | Nivel 1 s | Entregas limpias 20 s | Perdidas de beads |
|---|---|---|---|---|---|
| Timing original | 18 | 0 -> 0 | 0 -> 0 | 0 -> 0 | 129 -> 122 |
| Timing revisado | 18 | 0 -> 0 | 0 -> 0 | 0 -> 0 | 100 -> 125 |
| VLA + tracker | 18 | 7 -> 12 | 3 -> 3 | 1 -> 0 | 74 -> 85 |
| VLA + tracker + Astra | 18 | 9 -> 16 | 4 -> 7 | 0 -> 0 | 123 -> 154 |
| Direct Astra + tracker | 6 | 2 -> 6 | 1 -> 2 | 1 -> 1 | 0 -> 17 |

| Modelo de movimiento (mesa movil) | Original | Timing | + tracker | + tracker y Astra |
|---|---|---|---|---|
| Versal-9B | 0 lifts, 0 clean | 0 lifts, 0 clean | 3 lifts, 0 clean | 1 lift, 0 clean |
| pi0.5-LIBERO | 3 lifts, 0 clean | 3 lifts, 0 clean | 6 lifts, 1 clean | 6 lifts, 0 clean |
| Versal-16B | 1 lift, 0 clean | 1 lift, 0 clean | 1 lift, 0 clean | 4 lifts, 0 clean |

Cada celda cuenta 6 intentos en una ventana de 20 s; ningun intento completo una entrega limpia antes del plazo principal de 12 s. La comparacion directa de Astra con rastreo registra 4 lifts y 1 entrega limpia en 6 intentos a 20 s. El total del experimento de mesa movil es de 78 intentos.

## Requisitos de hardware

- No se especifica en el repositorio la VRAM necesaria para la inferencia del adaptador; el tamano publicado es de 0,4 GB en disco, lo que sugiere un adaptador y no un conjunto completo de pesos.
- GPU recomendadas: no disponibles. La carga de un modelo base de la familia Versal-9B requiere VRAM no documentada en esta ficha.
- Ejecucion en GPU de consumo: no se indica. La simulacion MuJoCo puede ejecutarse en CPU; el modelo VLA requiere aceleracion por GPU segun el marco elegido.
- Opciones de despliegue: no disponibles en la informacion proporcionada. El envio es un adaptador sobre el modelo base LatentVerseTech/versal9b, por lo que se cargaria con la libreria compatible con ese punto de control.
- Latencia y throughput: no disponibles. Los tiempos publicados son de tarea (ventanas de 12 s y 20 s por intento), no de inferencia del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el banco (mesa movil, + tracker) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Versal-9B (adaptador de este repo) | No disponible (nombre sugiere 9B) | No disponible | 3 lifts, 0 clean de 6 | No disponible | Adaptador en HF sobre LatentVerseTech/versal9b |
| Versal-16B | No disponible (nombre sugiere 16B) | No disponible | 1 lift, 0 clean de 6 | No disponible | Referenciado en los videos del repo |
| pi0.5-LIBERO | No disponible | No disponible | 6 lifts, 1 clean de 6 | No disponible | Referenciado en los videos del repo |
| Direct Astra + tracker (sin VLA) | No disponible | No disponible | 4 lifts, 1 clean de 6 (20 s) | No disponible | Configuracion de supervision del experimento |

## Limitaciones y advertencias

- Los resultados se limitan a un unico entorno simulado (MuJoCo) y a una tarea concreta de agarre y colocacion de tazas; no hay evidencia publicada de transferencia a robot fisico.
- Tamano muestral muy reducido por celda (6 escenas iniciales, 18 intentos agregados en la fase de agarre); las diferencias de 1 o 2 intentos no permiten conclusiones robustas.
- En la fase de mesa movil, ningun intento completo una entrega limpia dentro del plazo principal de 12 s; solo un intento de pi0.5-LIBERO y uno de direct Astra + tracker la cumplen a 20 s.
- La fase grip empeora ligeramente las entregas limpias a 20 s (de 2/42 a 1/42) pese a mejorar el agarre nivel 0,25 s (18/42 a 34/42), lo que indica un desajuste entre la metrica de agarre y la de tarea.
- Las perdidas de beads aumentan en varias configuraciones tras el rastreo (por ejemplo 123 a 154 en VLA + tracker + Astra), lo que sugiere derrames mas frecuentes.
- Licencia no indicada: el adaptador no declara terminos de uso, por lo que el uso comercial no esta autorizado de forma explicita.
- Idiomas no declarados; el modelo base podria no soportar instrucciones en castellano.
- Riesgo de alucinacion y sesgos: no evaluados en el repositorio. Aplica el riesgo propio del modelo base, no analizado aqui.
- Dependencias externas: el experimento compara un agente denominado GPT-6.3 Astra, cuyos pesos y version no se documentan, lo que dificulta reproducir esa celda.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kakusanjain/robot-manipulation-bench
- Modelo base: https://huggingface.co/LatentVerseTech/versal9b
- Protocolo de mesa movil: https://huggingface.co/kakusanjain/robot-manipulation-bench/blob/main/moving/README.md
- Ensayos estaticos: https://huggingface.co/kakusanjain/robot-manipulation-bench/blob/main/four/README.md
- Guia publica del banco de pruebas: https://github.com/kaku-san/robot-manipulation-bench-guide
- Comparativa offline de agarre: https://github.com/kaku-san/robot-manipulation-bench-guide/raw/main/grip.html
- Marcador de puntuaciones: https://huggingface.co/kakusanjain/robot-manipulation-bench/resolve/main/grip/results/scoreboard.csv
- Notas del experimento: https://huggingface.co/kakusanjain/robot-manipulation-bench/blob/main/grip/README.md
- Leccion de agarre: https://github.com/kaku-san/robot-manipulation-bench-guide/blob/main/lessons/grip.md
- Video Versal-9B (grip): https://huggingface.co/kakusanjain/robot-manipulation-bench/blob/main/grip/results/N.mp4
- Video pi0.5-LIBERO (grip): https://huggingface.co/kakusanjain/robot-manipulation-bench/blob/main/grip/results/P.mp4
- Video Versal-16B (grip): https://huggingface.co/kakusanjain/robot-manipulation-bench/blob/main/grip/results/X.mp4
- Video Versal-9B (tracking): https://huggingface.co/kakusanjain/robot-manipulation-bench/blob/main/tracking/results/N.mp4
- Video pi0.5-LIBERO (tracking): https://huggingface.co/kakusanjain/robot-manipulation-bench/blob/main/tracking/results/P.mp4
- Video Versal-16B (tracking): https://huggingface.co/kakusanjain/robot-manipulation-bench/blob/main/tracking/results/X.mp4
- Resultados completos de tracking: https://huggingface.co/kakusanjain/robot-manipulation-bench/blob/main/tracking/README.md
- CSV de todos los intentos: https://huggingface.co/kakusanjain/robot-manipulation-bench/resolve/main/tracking/results/trials.csv
- Cobertura de supervision: https://huggingface.co/kakusanjain/robot-manipulation-bench/resolve/main/tracking/results/super
