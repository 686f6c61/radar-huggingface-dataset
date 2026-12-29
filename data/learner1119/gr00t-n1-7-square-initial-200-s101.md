# learner1119/gr00t-n1.7-square-initial-200-s101

## Resumen

`learner1119/gr00t-n1.7-square-initial-200-s101` es un ajuste fino (fine-tuning) de NVIDIA GR00T N1.7 (referencia `nvidia/GR00T-N1.7-3B`) sobre la tarea Square del entorno `robomimic` en simulacion, con un brazo y 200 demostraciones guiadas por script del primer codigo de recoleccion. El modelo pertenece a la familia de modelos fundacionales para robots de NVIDIA (GR00T), orientados a control visuomotor de proposito general y reutilizables mediante adaptacion a tareas concretas.

El ajuste emplea dos camaras (exterior y de muneca), pose de mano y apertura de dedos como estado, la etiqueta de encarnacion `LIBERO_PANDA`, ventanas de 16 acciones a 20 Hz y un entrenamiento con lote de 64 y tasa de aprendizaje de 1e-4. El repositorio pesa 12,6 GB y contiene pesos en formato `safetensors`, lo que sugiere pesos completos en precision alta mas que una distribucion cuantizada.

Es relevante como ejemplo reproducible de adaptacion de un modelo fundacional de robotica de 3B de parametros a una tarea de manipulacion de precision, y para evaluar coste de almacenamiento, requisitos de GPU y flujo de trabajo con el ecosistema GR00T. No obstante, la informacion publica disponible es minima: no se documentan licencia, idiomas, benchmarks ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional visuomotor GR00T N1.7 (base `nvidia/GR00T-N1.7-3B`); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | Aproximadamente 3B (segun el nombre de la base `GR00T-N1.7-3B`); no confirmado en la model card del ajuste |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (ventana de accion de 16 pasos a 20 Hz en el ajuste) |
| Tipos de cuantizacion | No disponible (pesos publicados en `safetensors`; tamano de repo 12,6 GB) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento

El modelo base es NVIDIA GR00T N1.7, un modelo fundacional para robotica de 3B de parametros orientado a control visuomotor multi-encarnacion. La model card del ajuste no describe la arquitectura interna (transformer, mezcla de expertos, modulos de difusion de acciones, etc.), por lo que no se puede afirmar nada concreto al respecto.

El ajuste se realizo sobre la tarea `Square` de `robomimic` (un brazo, simulacion) con 200 demostraciones scripted generadas con el primer codigo de recoleccion. Las condiciones de entrenamiento documentadas son: dos entradas de camara (exterior y de muneca), estado compuesto por pose de mano y apertura de dedos, etiqueta de encarnacion `LIBERO_PANDA`, prediccion de 16 acciones a 20 Hz, lote de 64 y tasa de aprendizaje de 1e-4. No se indica el numero de pasos, epocas, regimen de precision mixta, ni si se aplico alguna tecnica de regularizacion o decodificacion especulativa.

## Capacidades

- Control visuomotor de manipulacion robotica en simulacion: genera secuencias de 16 acciones a 20 Hz condicionadas por dos vistas de camara y estado de la mano.
- Admite etiquetado de encarnacion (`LIBERO_PANDA`), lo que facilita reutilizar el modelo sobre distintos brazos o entornos si se ajusta la etiqueta.
- Consume estado explicito de pose de mano y apertura de dedos junto con imagenes, combinando informacion visual y propioceptiva.
- No hay evidencia en la informacion disponible de generacion de texto, razonamiento simbolico, matematicas, codigo, tool calling, agentes multi-paso, multilingue, vision general ni audio. Es un modelo de accion robotica, no un modelo de lenguaje.

## Casos de uso

- Reentrenamiento de politicas de manipulacion en simulacion: el modelo puede reutilizarse como inicializacion al ajustar sobre nuevas tareas de `robomimic` con pocas decenas o cientos de demostraciones, reduciendo el coste frente a entrenar desde cero.
- Benchmark de precision en insercion de objetos: la tarea `Square` exige alinear un objeto cuadrado en un agujero, por lo que el ajuste sirve para comparar estrategias de recoleccion de datos (scripted frente a teleoperadas) y detectar cuanto afecta la calidad de las 200 demostraciones.
- Base para transferencia sim-a-real: al estar ajustado en simulacion con etiqueta `LIBERO_PANDA`, puede emplearse como punto de partida al adaptar a un Panda real, siempre que se recojan nuevos datos de la encarnacion objetivo.
- Generacion de datos sinteticos de control: las trayectorias predichas a 20 Hz pueden usarse para rellenar huecos en un dataset de imitacion o para validar un entorno antes de nuevas recolecciones.
- Estudio de sensibilidad a configuracion de sensores: comparando este ajuste (camara exterior y de muneca, pose y apertura de dedos) con variantes sin pose o con una sola camara, se puede cuantificar el aporte de cada modalidad.
- Evaluacion de coste de infraestructura de modelos fundacionales de robotica: el repositorio de 12,6 GB permite medir almacenamiento, tiempo de carga y VRAM necesaria para servir un modelo de ~3B en un flujo de robotica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe el ajuste (200 demostraciones, 16 acciones a 20 Hz, lote 64, lr 1e-4) sin tasas de exito, error de posicion ni comparaciones con otras politicas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un modelo de ~3B en `safetensors` de 12,6 GB apunta a pesos en precision alta; en FP16/BF16 ocuparia del orden de 6-7 GB o mas segun incluyan otros componentes, y en cuantizacion 8 bits o 4 bits se reduciria a la mitad o a un cuarto, aunque el repositorio no publica cuantizaciones.
- GPU recomendadas: no disponibles en la informacion. Para un modelo de ~3B, las opciones habituales serian A100, H100, L40S o RTX 4090; para modelos de robotica con multiples vistas suele ser recomendable al menos 24 GB.
- Encaje en GPU de consumo: no confirmado. Con una estimacion orientativa, posible en RTX 4090 o RTX 3090 si se cuantiza a 8/4 bits, pero no hay datos oficiales.
- Opciones de despliegue: no disponibles en la informacion. El ecosistema de NVIDIA GR00T suele emplear scripts propios de inferencia y entrenamiento; no se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El modelo opera a 20 Hz en el entorno de simulacion, pero no se reportan tiempos de inferencia reales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `learner1119/gr00t-n1.7-square-initial-200-s101` | ~3B (base) | No disponible | Control visuomotor, tarea `robomimic` Square | No disponible | Hugging Face, 0 descargas |
| `nvidia/GR00T-N1.7-3B` (base) | ~3B | No disponible | Modelo fundacional para robotica | No disponible en esta ficha | Referenciado en la model card |
| Otros ajustes de GR00T N1.7 sobre tareas `robomimic` | Variable | No disponible | Politica de manipulacion por tarea | Variable | No consultado en esta ficha |
| Politicas especificas de `robomimic` (p. ej. BC-RNN, BC-MLP) | Decenas de miles a millones | No disponible | Imitacion para tareas concretas | Variable segun implementacion | Habitual en el ecosistema `robomimic` |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros y disponibilidad.

## Limitaciones y advertencias

- La informacion publica es minima: no constan licencia, idiomas, pipeline ni requisitos de hardware oficiales. Antes de usarlo en produccion hay que localizar la licencia de la base GR00T N1.7 en su repositorio.
- El ajuste se ha realizado solo en simulacion, con 200 demostraciones scripted, una unica tarea y una unica encarnacion (`LIBERO_PANDA`). La generalizacion a entornos reales no esta verificada.
- No hay benchmarks que acrediten la tasa de exito en la tarea `Square`, por lo que el rendimiento real es desconocido.
- El modelo esta condicionado por la muestra: 200 demostraciones guiadas por script pueden no cubrir variabilidad de objeto, iluminacion, camara o friccion, lo que puede provocar comportamientos fragiles.
- El peso del repositorio (12,6 GB) implica un coste de almacenamiento y de carga considerable, ademas de un consumo de VRAM elevado para un modelo de robotica.
- Al ser un artefacto subido por un usuario con 0 descargas y 0 likes, no hay evidencia de validacion externa ni de mantenimiento.
- No hay advertencias explicitas sobre sesgos en la informacion proporcionada; en robotica, los sesgos suelen aparecer como sobreajuste a las condiciones de simulacion del dataset de entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-square-initial-200-s101
- Modelo base referenciado en la model card: `nvidia/GR00T-N1.7-3B` (no se proporciona URL en la informacion disponible)
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios de codigo ni demos adicionales.
