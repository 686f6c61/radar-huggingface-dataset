# 1e12Leon/ChangeJEPA

## Resumen

ChangeJEPA es un modelo de mundo (world model) orientado a planificación visual y control basado en modelo, desarrollado por el usuario 1e12Leon y publicado bajo licencia Apache 2.0. En lugar de predecir fotogramas futuros completos, aprende a predecir el cambio acumulado de magnitudes geométricas relevantes extraídas de observaciones RGB (desplazamientos en píxeles y rotaciones en radianes), y compara esa predicción con el cambio medido necesario para alcanzar una imagen objetivo.

El modelo se distribuye como 24 predictores entrenados sobre cuatro tareas de robótica simulada (TwoRoom, PushT, Reacher y Cube), con tres particiones de entrenamiento y dos ajustes por partición que comparten codificadores congelados. El paquete completo ocupa 395,4 MiB y cada tarea individual entre 81,9 y 118,3 MiB, lo que permite ejecutar inferencia y planificación incluso en CPU.

Su relevancia reside en la eficiencia de datos y en la interpretabilidad: con solo el 10 % de los datos de entrenamiento alcanza un 95,69 % de éxito medio de planificación, frente a su reproducción de LeWM en los mismos subconjuntos. No es un modelo de lenguaje: no dispone de ventana de contexto textual, parámetros de miles de millones ni capacidades conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World model con codificador visual congelado, proyector, codificador de acciones y predictor de cambios acumulados; orientado a JEPA (predicción en espacio latente/geométrico) |
| Parametros totales | No disponible en la información proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el horizonte útil es de 5 a 25 acciones (bloques de 5 acciones, hasta 25 pasos en el ejemplo) |
| Tipos de cuantizacion | No disponible; se distribuyen diccionarios de estado PyTorch (`.pt`) |
| Idiomas soportados | No disponible (modelo visual y de control, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch state dictionaries (`.pt`), más archivos `config.json`, `statistics.pt`, `example.npz` y `prior.npz` |

## Arquitectura y entrenamiento

ChangeJEPA sigue un enfoque de predicción de cambios: en lugar de la observación completa, el objetivo de predicción son entre 2 y 6 magnitudes geométricas medidas a partir de fotogramas RGB. En PushT predice cinco valores (desplazamiento del empujador y del bloque en x e y, más la rotación del bloque en radianes); en Reacher, dos rotaciones (hombro y codo); en Cube, seis valores (desplazamiento de cubo y pinza y cambio en escala logarítmica); y en TwoRoom, dos valores de desplazamiento del agente.

El modelo se compone de un codificador visual congelado, un proyector, un codificador de acciones y un predictor que acumula movimiento en bloques de cinco acciones. El entrenamiento utiliza mediciones geométricas extraídas de fotogramas RGB sobre conjuntos de datos asociados a los identificadores `quentinll/lewm-tworooms`, `quentinll/lewm-pusht`, `quentinll/lewm-reacher` y `quentinll/lewm-cube`. No se indica el número de tokens ni la composición de datos, ni se mencionan etapas de RLHF o DPO, que no aplican a este tipo de modelo.

En tiempo de planificación, el sistema recupera una secuencia de entrenamiento similar, la refina con el método de entropía cruzada (CEM) y corrige el error restante usando nuevas observaciones. Cada ajuste se evalúa con 150 pares inicio–objetivo reservados por tarea y un presupuesto de 50 acciones por par.

## Capacidades

- Predicción de cambios geométricos acumulados a distintos horizontes: 5, 10, 15, 20 y 25 acciones.
- Planificación visual a partir de una imagen objetivo: el planificador puntúa secuencias candidatas frente al cambio medido necesario para llegar al objetivo.
- Control basado en modelo (model-based control) en entornos de manipulación y navegación simulados: empujar bloques (PushT), mover una cubo con pinza (Cube), alcanzar posiciones con un brazo de dos articulaciones (Reacher) y desplazarse entre dos habitaciones (TwoRoom).
- Reutilización de secuencias de acción mediante recuperación sobre una biblioteca de entrenamiento (`prior.npz`).
- Aprendizaje eficiente en datos: con el 10 % de los datos de entrenamiento alcanza un 95,69 % de éxito medio de planificación.
- Ejecución en CPU, sin necesidad de simulador ni de descargar el conjunto de entrenamiento para probar predicción y planificación.
- No dispone de generación de texto, código, matemáticas, visión general, tool calling, agentes conversacionales ni capacidades multilingües.

## Casos de uso

- Planificación de manipulación en simulación robótica (PushT): dado un fotograma inicial y uno objetivo, el modelo predice el cambio necesario en empujador y bloque y el planificador genera una secuencia de 25 acciones de 2 grados de libertad, útil para validar algoritmos de control antes de pasar a hardware real.
- Control de brazos robóticos de bajo coste (Reacher): con predicciones de rotaciones de hombro y codo, se puede construir un lazo de control que corrija el error residual con nuevas observaciones, adecuado para demostraciones educativas y prototipos con motores servo.
- Navegación indoor simplificada (TwoRoom): el predictor de desplazamiento del agente permite planificar trayectorias entre habitaciones a partir de imágenes, útil como banco de pruebas para navegación visual en robots móviles pequeños.
- Investigación en world models eficientes en datos: gracias a los 24 checkpoints con tres particiones y dos ajustes, los investigadores pueden reproducir curvas de eficiencia (como el 95,69 % con el 10 % de datos) y comparar contra LeWM en condiciones idénticas.
- Validación de código y pipelines de planificación en CI: el script `verify.py` comprueba hashes, puntuaciones archivadas, predicciones hacia delante y recuperación, y el planificador se ejecuta sobre entradas fijas, lo que permite integrar pruebas de regresión en CPU sin GPU.
- Análisis de interpretabilidad y contrafactuales: la predicción de magnitudes geométricas concretas y los mapas de oclusión publicados permiten estudiar qué regiones de la imagen influyen en cada cambio predicho, algo útil en auditoría de modelos de control.
- Prototipado de agentes de planificación de corto horizonte en escritorio: al ocupar menos de 120 MiB por tarea y ejecutarse en CPU, cualquier portátil puede probar el ciclo completo de recuperación, refinamiento con CEM y corrección con observaciones sin infraestructura de GPU.

## Benchmarks y rendimiento

Resultados de éxito de planificación publicados en la model card (media y desviación estándar muestral sobre seis ajustes, 150 pares inicio–objetivo reservados por tarea, presupuesto de 50 acciones por par):

| Tarea | Cambio predicho por horizonte | Éxito de planificación (%) |
|---|---|---|
| TwoRoom | Desplazamiento del agente (2 valores) | 99,78 ± 0,34 |
| PushT | Desplazamiento de empujador y bloque, rotación del bloque (5 valores) | 96,89 ± 1,00 |
| Reacher | Rotaciones de hombro y codo (2 valores) | 100,00 ± 0,00 |
| Cube | Desplazamiento de cubo y pinza y cambio en escala logarítmica (6 valores) | 94,56 ± 1,42 |
| Todas las tareas | 2 a 6 valores | 97,81 ± 0,29 |

Eficiencia de datos: con el 10 % de los datos de entrenamiento, ChangeJEPA alcanza un 95,69 % de éxito medio de planificación. La comparación se realiza frente a una reproducción de LeWM sobre los mismos subconjuntos de entrenamiento y pares de test, con bandas de una desviación estándar entre ajustes. No se proporcionan resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K) porque el modelo no es lingüístico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los bundles por tarea ocupan entre 81,9 MiB (TwoRoom) y 118,3 MiB (Cube), y el conjunto completo 395,4 MiB, por lo que el uso de memoria es muy reducido.
- GPU recomendadas: no se especifican; cualquier GPU con PyTorch funciona, y las instrucciones oficiales validan la ejecución en CPU (`--device cpu`).
- Cabe holgadamente en GPU de consumo: el tamaño de pesos (decenas de MiB por tarea) es compatible con cualquier tarjeta consumer actual, aunque no se publican requisitos oficiales.
- Opciones de despliegue: script propio `infer.py` del repositorio de código (comandos `predict` y `plan`), `verify.py` para validación, y descarga mediante `huggingface_hub` (`hf download`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; la model card indica que predicción y planificación se pueden probar en CPU sin simulador.

## Comparativa con modelos similares

| Modelo | Tareas | Predicción | Éxito de planificación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChangeJEPA (1e12Leon) | TwoRoom, PushT, Reacher, Cube | 2 a 6 magnitudes geométricas | 97,81 ± 0,29 % medio en las cuatro tareas; 95,69 % con el 10 % de datos | Apache 2.0 | Hugging Face (1e12Leon/ChangeJEPA) |
| LeWM (reproducción del autor) | Mismas tareas y subconjuntos | No disponible en detalle | Referencia de comparación; ChangeJEPA le supera en eficiencia de datos (95,69 % con el 10 % de datos) | No disponible | No disponible |
| Otras alternativas de world models visuales | No disponible | No disponible | No disponible | No disponible | No disponible |

La información proporcionada solo permite la comparación directa con LeWM en eficiencia de datos; no hay datos de otros modelos comparables.

## Limitaciones y advertencias

- Alcance restringido a cuatro entornos simulados concretos: TwoRoom, PushT, Reacher y Cube. No hay evidencia de generalización a escenas, robots o tareas fuera de esos dominios.
- Depende de la extracción previa de magnitudes geométricas de fotogramas RGB; cambios en la definición de esas magnitudes o en la calibración de la cámara pueden invalidar las predicciones.
- Horizonte de planificación limitado: bloques de cinco acciones y ejemplos de hasta 25 pasos; no se documenta comportamiento en horizontes más largos.
- Cada tarea tiene un bundle propio con tres particiones y dos ajustes; es necesario mantener juntos el directorio de la tarea y sus subdirectorios de partición.
- El resultado de planificación se expresa en las unidades nativas del simulador; integrarlo en otro entorno exige remapear acciones y observaciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación externa de terceros ni soporte comunitario documentado.
- La licencia Apache 2.0 permite uso comercial y modificación con atribución, pero no hay garantías de idoneidad para hardware real ni declaraciones de seguridad para robots físicos.
- No se documentan sesgos, comportamientos indeseados ni evaluación fuera de distribución; cualquier despliegue real debería acompañarse de límites de seguridad propios.
- No se dispone de guía de despliegue en GPU ni de cifras de latencia, por lo que los requisitos en producción deben medirse localmente.

## Enlaces

- Hugging Face: https://huggingface.co/1e12Leon/ChangeJEPA
- Paper (arXiv): https://arxiv.org/abs/2612.32781
- Página del proyecto: https://changejepa.github.io/
- Vídeo de presentación (68 segundos): https://changejepa.github.io/#watch
- Demos de movimiento: https://changejepa.github.io/#demo
- Ablaciones y análisis: https://changejepa.github.io/#ablation
- Código: https://github.com/1e12Leon/ChangeJEPA
- Guía de evaluación: https://github.com/1e12Leon/ChangeJEPA#evaluation
- Bundle TwoRoom: https://huggingface.co/1e12Leon/ChangeJEPA/tree/main/tworoom
- Bundle PushT: https://huggingface.co/1e12Leon/ChangeJEPA/tree/main/pusht
- Bundle Reacher: https://huggingface.co/1e12Leon/ChangeJEPA/tree/main/reacher
- Bundle Cube: https://huggingface.co/1e12Leon/ChangeJEPA/tree/main/cube
