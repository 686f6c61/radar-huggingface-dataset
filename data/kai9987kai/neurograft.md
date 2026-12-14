# Kai9987kai/NEUROGRAFT

## Resumen

NEUROGRAFT es un instrumento de investigación local publicado por el usuario Kai9987kai en Hugging Face. No es un modelo de lenguaje al uso, sino un paquete de código en PyTorch que conecta grafos neuronales separados y con procedencia preservada mediante una capa de enrutamiento artificial entrenable. Incluye grafos dispersos tipados, importadores de CSV y de matrices humanas, codificadores recurrentes de grafo, injertos sintéticos dispersos, un benchmark de memoria retardada con controles emparejados, checkpoints de inferencia validados, un entorno de navegación 3D persistente con aprendizaje continuo y una interfaz diferenciable hacia backbones Qwen congelados.

El autor es explícito sobre el estado de la evidencia: la implementación del circuito se ejecuta y entrena localmente, la fuente OpenWorm se ha adquirido y normalizado con recibos de filtrado explícitos, pero las entradas de mosca hembra, mosca macho y humano incluidas en la demostración son fixtures sintéticos. Las pruebas de la interfaz Qwen usan modelos diminutos inicializados aleatoriamente de las implementaciones reales de Transformers, y no se ha cargado ni entrenado ningún checkpoint Qwen preentrenado. La model card afirma literalmente que no se ha establecido ninguna ventaja biológica de conectoma.

La relevancia del proyecto es, por tanto, metodológica y de infraestructura de investigación, no de rendimiento de modelo. Se apoya en referencias como arXiv:2309.13043, arXiv:2505.13431 y arXiv:1807.06757, y en la versión v0.12 introduce modelos computacionales de dinámica hipocampal y entorrinal para navegación predictiva zero-shot y consolidación de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafos neuronales recurrentes con capa de enrutamiento entrenable; interfaz diferenciable a backbones Qwen congelados; modulos de representacion sucesora hipocampal y harmonics del laplaciano de grafo |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoints PyTorch (`.pt`); repositorio de 0,2 GB |

## Arquitectura y entrenamiento

La arquitectura combina codificadores recurrentes de grafo sobre grafos dispersos tipados con una capa de enrutamiento artificial que conecta fuentes de grafo independientes preservando su procedencia. La versión v0.12 añade tres componentes: una representación sucesora hipocampal-entorrinal que desacopla la topología de transiciones del entorno de los objetivos instantáneos mediante M = (I - γT)^-1, una base de células de rejilla entorrinales calculada como armónicos espectrales del laplaciano normalizado del grafo L = I - D^-1/2 A D^-1/2, y un motor de replay offline de sharp-wave ripples que ejecuta barridos de propagación de valor Bellman priorizados en reversa durante pausas o eventos de alcance de objetivo.

La versión v0.11 incorpora una cabeza opcional condicionada por acción que predice la siguiente observación con una pérdida auxiliar, con recogida fija al 50% en modo profesor/aprendiz y exclusión de fronteras de objetivo y reset. La v0.10 añade una lectura `context_residual` que aprende un residuo sobre las cuatro fuentes codificadas, partiendo de cero para preservar los pesos comunes originales, junto con un currículo de aumentación por rotación y una política de recogida solo-experto. El autor declara explícitamente que se trata de predicción auxiliar de un paso, sin planificación imaginada ni modelo del mundo preentrenado. No se documentan el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Navegación predictiva zero-shot sobre transiciones experimentadas, con replanificación de política sin acceso privilegiado al mapa completo.
- Consolidación de memoria mediante replay offline de valores Bellman priorizados en reversa.
- Coordenadas sintéticas tipo célula de rejilla sobre topologías de arena arbitrarias mediante armónicos del laplaciano.
- Controlador de inferencia activa (`sr_steer`) que integra logits del circuito, gradientes de valor predictivo y bonus de novedad epistémica basados en conteo.
- Aprendizaje continuo persistente en un espacio de trabajo de navegación 3D en vivo (`python -m neurograft live`).
- Importación de datos desde CSV y matrices humanas, con grafos dispersos tipados.
- Interfaz diferenciable hacia backbones Qwen congelados (solo probada con modelos diminutos aleatorios).
- Controles interactivos por interfaz web, API (`/api/control`) y comandos de chat en lenguaje natural (`replay`, `swr`, `consolidate`).
- Benchmark de memoria retardada con controles emparejados y checkpoints de inferencia validados.

## Casos de uso

- Investigación en neurociencia computacional: el paquete permite conectar grafos de conectoma normalizados (por ejemplo, OpenWorm) con capas de enrutamiento entrenables y comparar el comportamiento con controles emparejados, lo que sirve para estudiar hipótesis de enrutamiento sin afirmar ventajas biológicas.
- Estudio de representación sucesora y planificación: el módulo SR permite evaluar replanificación zero-shot sobre transiciones experimentadas, útil para experimentos de aprendizaje por refuerzo con recompensa cambiante.
- Experimentos de consolidación de memoria: el motor de replay SWR ejecuta barridos Bellman en pausas o por disparo explícito, lo que permite medir el efecto de la consolidación offline sobre la política en tareas de navegación.
- Benchmarking de memoria retardada: el benchmark incluido con controles emparejados sirve para comparar arquitecturas de codificación de grafo bajo condiciones controladas de retardo y recuperación.
- Prototipado de entornos 3D con aprendizaje continuo: el espacio de trabajo en vivo permite ejecutar sesiones persistentes de navegación y telemetría, adecuado para demos de laboratorio y validación de currículos.
- Integración con modelos de lenguaje congelados: la interfaz diferenciable hacia Qwen permite experimentar con acoplamiento de circuitos a backbones congelados, aunque en el estado actual solo se ha probado con modelos aleatorios diminutos y no con checkpoints preentrenados.
- Docencia y reproducción de experimentos: los comandos de estudio (`study_predictive_recovery.py`) y los informes de build permiten reproducir pilotos controlados con presupuestos de actualización emparejados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe estudios piloto controlados de recuperación predictiva con pares loss-on/loss-off, errores de predicción en held-out y baselines de persistencia y cinemática local, pero no proporciona cifras numéricas en la información accesible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,2 GB y no se documentan requisitos de memoria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el paquete se ejecuta localmente y las pruebas de la interfaz Qwen usan modelos diminutos, pero no se especifican requisitos.
- Opciones de despliegue: ejecución local mediante `python -m neurograft live` desde el checkout del código; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. NEUROGRAFT no es un modelo de lenguaje comparable con alternativas de la misma categoría; es un instrumento de investigación sobre grafos neuronales y navegación con aprendizaje continuo, y no se han identificado en la información proporcionada proyectos comparables con especificaciones publicadas.

## Limitaciones y advertencias

- El autor declara explícitamente que no se ha establecido ninguna ventaja biológica de conectoma.
- Las entradas de mosca hembra, mosca macho y humano de la demostración son fixtures sintéticos, no datos biológicos reales.
- Las pruebas de la interfaz Qwen usan modelos diminutos inicializados aleatoriamente; no se ha cargado ni entrenado ningún checkpoint Qwen preentrenado.
- El modelo preentrenado es una dependencia opcional que no se descarga automáticamente.
- La predicción de la v0.11 es de un solo paso, sin planificación imaginada ni modelo del mundo preentrenado.
- El controlador `cx_steer` es un prior sintético de objetivo y rumbo cuya fórmula es una elección de ingeniería, no un resultado empírico.
- No se especifica licencia, lo que impide determinar las restricciones de uso comercial.
- No se documentan idiomas soportados ni sesgos conocidos; el riesgo de alucinación no aplica en el sentido habitual al no ser un modelo generativo de texto.
- Los checkpoints experimentales se exportan en pausa sin promoción automática, y la carga de candidatos experimentales es un paso explícito separado.
- El repositorio tiene cero descargas y un like, por lo que no existe validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Kai9987kai/NEUROGRAFT
- Paper referenciado: https://arxiv.org/abs/2309.13043
- Paper referenciado: https://arxiv.org/abs/2505.13431
- Paper referenciado: https://arxiv.org/abs/1807.06757
- Diseño de representación sucesora v12: docs/v12-successor-representation-design.md (ruta interna del repositorio)
- Informe de build v12: docs/v12-build-report.md (ruta interna del repositorio)
- Diseño del modelo del mundo v11: docs/v11-world-model-design.md (ruta interna del repositorio)
- Informe de build v11: docs/v11-build-report.md (ruta interna del repositorio)
