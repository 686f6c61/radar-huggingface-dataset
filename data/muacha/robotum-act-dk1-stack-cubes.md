# muacha/robotum-act-dk1-stack-cubes

## Resumen

ACT (Action Chunking with Transformers) es una política de imitación para robótica entrenada sobre el conjunto de datos simulado `muacha/robotum-sim-dk1-stack-cubes`, publicado por el usuario muacha. El modelo aprende a apilar cubos a partir de 50 episodios de entrenamiento y se presenta como "embodiment-free": consume únicamente las tres cámaras de máscara de cuerpo (embomask, 320×240) y un estado canónico de 20 dimensiones del TCP (tool center point), y predice acciones canónicas del TCP (posición + rotación 6D + cierre por brazo) que cada robot ejecuta mediante su propia cinemática inversa.

La relevancia de esta ficha es doble. Por un lado, documenta un experimento de transferencia entre encarnaciones (DK-1 y SO-101) dentro del ecosistema LeRobot. Por otro, y de forma crítica, los resultados publicados por el propio autor muestran un 0 % de éxito tanto en la configuración in-embodiment (DK-1) como en zero-shot cross-embodiment (SO-101) sobre 10 escenas de test retenidas. Se trata, por tanto, de un artefacto de investigación con rendimiento nulo en la evaluación cerrada, no de un modelo listo para uso práctico.

El modelo tiene 51.646.100 parámetros, se distribuye en safetensors con licencia Apache 2.0 y un tamaño de repositorio de 0,2 GB. No se especifican idiomas porque no es un modelo de lenguaje: es una política robótica visuomotora.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación visuomotora de LeRobot |
| Parametros totales | 51.646.100 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre ventanas de observación de política) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo robótico, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

ACT es un transformer que mapea observaciones (imágenes de cámara más estado propioceptivo) a secuencias de acciones, prediciendo "chunks" de acciones futuras en lugar de un único paso, lo que reduce el error de compounding en tareas de imitación. En esta variante concreta, la entrada se restringe a tres flujos de cámara embomask de 320×240 y a un vector canónico de 20 dimensiones del TCP; la salida son acciones canónicas del TCP (posición, rotación en representación 6D y cierre de pinza por brazo). El diseño "embodiment-free" busca que la misma política sea ejecutable en robots distintos delegando la conversión acción-canónica → articulaciones en la IK de cada plataforma.

El entrenamiento se realizó sobre los 50 episodios de entrenamiento del dataset `muacha/robotum-sim-dk1-stack-cubes`, en simulación, con el robot DK-1. No se documentan en la información disponible el número de tokens, la composición detallada del dataset, ni si hubo etapas de RLHF/DPO (no aplicables en este tipo de política, pero no confirmado). Tampoco se detallan innovaciones adicionales como decodificación especulativa o atención lineal. El pipeline de inferencia completo (embomask + ACT + IK) se reporta a ≥10 Hz con tres cámaras sobre una GPU de portátil RTX A3000.

## Capacidades

- Ejecución de una única tarea de manipulación: apilar cubos en simulación.
- Entrada visuomotora con tres cámaras de máscara de cuerpo (embomask) a 320×240.
- Consumo de estado canónico del TCP de 20 dimensiones.
- Predicción de acciones canónicas del TCP (posición + rotación 6D + cierre por brazo).
- Ejecución potencial en múltiples encarnaciones (DK-1, SO-101) mediante IK propia de cada robot.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni planificación de agentes.
- No tiene capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales.

## Casos de uso

- Investigación en transferencia entre encarnaciones: sirve como referencia reproducible para estudiar por qué una política canónica falla al transferir entre DK-1 y SO-101, dado el 0 % de éxito reportado en ambas configuraciones.
- Reproducción de experimentos de imitación con LeRobot: el repositorio incluye código de evaluación y runner de robot real, lo que permite reentrenar y comparar variantes sobre el mismo dataset simulado.
- Docencia en robótica de imitación: ejemplo compacto (51,6 M de parámetros, 0,2 GB) para ilustrar el pipeline completo observación → política → IK → ejecución.
- Análisis de fallos en políticas visuomotoras: útil para instrumentar diagnósticos sobre entradas embomask y estado canónico en escenas de test retenidas.
- Base para ablaciones de representación: permite comparar entradas canónicas frente a entradas específicas de robot en la misma tarea de apilado.
- Referencia negativa en benchmarks internos: documenta un caso de 0 % de éxito que puede servir de línea base en evaluaciones de cross-embodiment.

No se recomienda su uso en producción ni en tareas reales de manipulación dado el rendimiento nulo reportado.

## Benchmarks y rendimiento

Resultados de evaluación cerrada en simulación publicados por el autor (10 escenas de test retenidas por robot):

| Ejecutado en | Configuracion | Exito |
|---|---|---|
| dk1 | in-embodiment | 0 % |
| so101 | zero-shot cross-embodiment | 0 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, y no serían aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,6 M de parámetros en safetensors, el peso de los pesos ronda los 0,2 GB, por lo que la VRAM adicional la determinan los tres flujos de cámara y el grafo de inferencia.
- GPU de referencia reportada por el autor: RTX A3000 (portátil), con pipeline completo a ≥10 Hz y tres cámaras.
- Cabe en GPU de consumo: sí, por tamaño de parámetros; no se especifican modelos concretos más allá de la A3000.
- Opciones de despliegue: librería `lerobot`; el autor publica runner de robot real y código de evaluación en el repositorio de GitHub.
- Latencia y throughput: ≥10 Hz con tres cámaras en RTX A3000 según la model card; no se detallan más métricas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| muacha/robotum-act-dk1-stack-cubes | 51,6 M | no aplica | 0 % éxito (dk1 y so101) | Apache 2.0 | Hugging Face |
| Otras políticas ACT de LeRobot | no disponible | no aplica | no disponible | variable | Hugging Face |
| Políticas de imitación específicas de encarnación | no disponible | no aplica | no disponible | variable | variable |

No se dispone en la información proporcionada de datos comparativos con alternativas concretas de la misma categoría; la comparativa se limita a indicar la ausencia de datos.

## Limitaciones y advertencias

- Rendimiento nulo reportado: 0 % de éxito en las dos configuraciones evaluadas (in-embodiment y zero-shot cross-embodiment), lo que invalida su uso práctico en el estado actual.
- Entrenado únicamente sobre 50 episodios simulados de una sola tarea (apilar cubos), con riesgo alto de sobreajuste y falta de generalización.
- Dependencia de la representación embomask y del estado canónico del TCP; cualquier desviación en la definición de estas entradas puede degradar aún más el rendimiento.
- La transferencia entre encarnaciones depende de la IK de cada robot; errores de calibración o de cinemática pueden acumularse.
- No es un modelo de lenguaje: no procesa texto ni mantiene conversaciones; no aplican sesgos lingüísticos, pero sí posibles sesgos de distribución del dataset simulado.
- Riesgo de alucinación no aplica en el sentido lingüístico; sí existe riesgo de acciones incoherentes o inseguras en ejecución real.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero el rendimiento reportado desaconseja cualquier despliegue en producción.
- No se documentan limitaciones de contexto o idioma porque no aplican; se desconoce cualquier otra restricción no publicada en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muacha/robotum-act-dk1-stack-cubes
- Dataset de entrenamiento: https://huggingface.co/datasets/muacha/robotum-sim-dk1-stack-cubes
- Código, evaluación y runner de robot real: https://github.com/muayad-chalabi/robotum-embodiment-free-sim
