# GinDuck/microduck-roller-sprint-2m-roller-2-i

## Resumen

roller-sprint-2m-roller-2-i es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de código abierto microduck, desarrollado por GinDuck y publicado en Hugging Face bajo la librería microduck. El modelo resuelve una tarea concreta de locomoción: hacer que el robot se desplace sobre ruedas (rollers) a máxima velocidad, abandonando el patrón de patinaje de ejecuciones anteriores. Según el autor, completa el recorrido en aproximadamente 1,5 a 1,6 segundos en sus propias pruebas.

Se trata de una política perpetua (se ejecuta de forma continua hasta recibir una orden de parada) que consume observaciones de 61 dimensiones y emite 14 acciones a 50 Hz. No es un modelo de lenguaje ni un transformer generativo: es un checkpoint de reinforcement learning exportado a ONNX, pensado para cargarse directamente en una ranura de política del demonio robotctl del ecosistema microduck.

Su relevancia es acotada pero clara dentro de la robótica open source: demuestra un flujo de trabajo reproducible (código, lockfile, comando y semilla documentados) sobre el framework mjlab, con un manifiesto de política versionado (schema 2) y un normalizador de observaciones embebido en el propio archivo ONNX. El repositorio tiene un tamaño de 0,0 GB y 28 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning exportada a ONNX (no se especifica la topología de red interna) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y manifiesto `manifest.json` (schema 2 del microduck policy manifest) |

Especificaciones adicionales declaradas en la model card:

| Parametro | Valor |
|---|---|
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Frecuencia de control | 50 Hz |
| Plataforma | microduck sobre rollers |
| Comportamiento | perpetuo (gait continuo hasta orden de parada) |
| Normalizador de observaciones | embebido en `policy.onnx` (se alimenta con observaciones en crudo) |
| task_id | Mjlab-RollerSprint2m-MicroDuck |
| Checkpoint | 5500 |
| Semilla | 1 |
| Base | mjlab-microduck 0.1.0 @ 1efd853be |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red neuronal (número de capas, tipo de MLP o cualquier otra estructura). Lo que sí documenta es el pipeline de entrenamiento: la política se entrena con el framework mjlab sobre el repositorio microduck-challenges, en la rama race-2, commit b44f7ffc9, con la tarea Mjlab-RollerSprint2m-MicroDuck. El entrenamiento se lanzó el 2026-11-02 con 2048 entornos en paralelo, un máximo de 6000 iteraciones y semilla 1, registrando en TensorBoard bajo el nombre de ejecución roller-2. El checkpoint publicado corresponde a la iteración 5500.

El autor indica explícitamente que el entrenamiento no es bit-reproducible entre máquinas: repetir el mismo comando con el mismo lockfile y la misma semilla produce una política comparable, no idéntica. La receta de entrenamiento es compartida por TheSauceman, según se menciona en la model card. El modelo exportado incorpora el normalizador de observaciones dentro del propio ONNX, de modo que el consumidor debe alimentar observaciones sin normalizar. El manifiesto sigue el schema 2 del microduck policy manifest, definido en docs/policy-manifest.md del repositorio del demonio.

## Capacidades

- Locomoción sobre ruedas: ejecuta una marcha de sprint sobre rollers para el robot microduck, orientada a velocidad y no a patinaje.
- Política perpetua: mantiene la marcha de forma continua hasta que se le indica lo contrario, sin horizonte de episodio fijo.
- Control a 50 Hz con observaciones de 61 dimensiones y 14 acciones, adecuado para el bucle de control en tiempo real del robot.
- Carga directa en hardware mediante el comando `robotctl policy load <slot> GinDuck/microduck-roller-sprint-2m-roller-2-i`.
- Inferencia ONNX autocontenida: el normalizador de observaciones va embebido, lo que simplifica la integración.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni capacidades multilingües; es una política de control motora.

## Casos de uso

- Carreras de velocidad con microduck: la política está entrenada específicamente para minimizar el tiempo de recorrido (1,5 a 1,6 segundos según el autor), por lo que encaja como participante en competiciones de la Microduck Arena.
- Benchmark de recetas de entrenamiento: al estar documentados commit, semilla, lockfile y comando, sirve para comparar variantes de recompensa y configuración frente a otras políticas de la misma tarea.
- Pruebas de integración del demonio robotctl: útil para validar la carga de políticas en ranuras, el cumplimiento del schema 2 del manifiesto y el flujo de despliegue en robot real.
- Reproducción de experimentos de RL: investigadores pueden relanzar el entrenamiento con los mismos parámetros y obtener políticas comparables para estudiar la varianza entre ejecuciones.
- Base para ajuste fino de locomoción: al ser un checkpoint intermedio (iteración 5500 de 6000), puede servir como punto de partida para recetas derivadas sobre rollers.
- Validación de inferencia ONNX en tiempo real: permite medir latencia y estabilidad del bucle de control a 50 Hz en el hardware objetivo.
- Demostración educativa de RL aplicado a robótica: ejemplo completo y abierto del ciclo entrenamiento-simulación-exportación-despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento aportado por el autor es el tiempo de finalización del recorrido, de aproximadamente 1,5 a 1,6 segundos en sus propias pruebas, sin comparación formal con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y la política se ejecuta en ONNX, por lo que la huella es presumiblemente muy reducida, pero el autor no publica cifras.
- GPU recomendadas: no disponible. El entrenamiento se realizó con 2048 entornos en paralelo, lo que implica una GPU de gama alta, pero no se especifica el modelo utilizado.
- Compatibilidad con GPU de consumo: no confirmada por el autor; el tamaño del artefacto sugiere que la inferencia podría ejecutarse en CPU o en GPU de gama baja, pero es una inferencia no verificada.
- Opciones de despliegue: runtime ONNX cargado por el demonio robotctl del ecosistema microduck mediante `robotctl policy load`; no se documentan otros backends (vLLM, llama.cpp, Ollama o TGI no aplican a este tipo de modelo).
- Latencia y throughput: el bucle de control opera a 50 Hz (20 ms por paso), pero no se publican mediciones de latencia de inferencia ni de throughput.

## Comparativa con modelos similares

No se dispone de información sobre otras políticas comparables de la misma tarea, tamaño o framework en la documentación proporcionada. El propio autor menciona que la receta es compartida por TheSauceman y que existen ejecuciones anteriores de su serie roller, pero no se aportan datos de rendimiento que permitan una comparación cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| roller-sprint-2m-roller-2-i | no disponible | no aplica | ~1,5-1,6 s por recorrido (pruebas del autor) | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no especificada: no se indica si el uso comercial está permitido; conviene contactar con el autor antes de cualquier despliegue productivo.
- Entrenamiento no bit-reproducible: el propio autor advierte que repetir el entrenamiento produce políticas comparables, no idénticas, lo que complica la auditoría exacta del comportamiento.
- Especialización estrecha: la política está entrenada solo para sprint sobre rollers del microduck; no se espera transferencia a otras morfologías, terrenos o tareas.
- Dependencia del hardware y del simulador: el rendimiento declarado (1,5 a 1,6 segundos) procede de las pruebas del autor y puede no reproducirse en otras unidades del robot o condiciones de suelo.
- Sin datos de seguridad ni de robustez: no se documentan comportamientos ante perturbaciones, caídas o fallos de observación.
- Repositorio con muy poca tracción (28 descargas, 0 likes) y sin documentación adicional fuera de la model card.
- Sin información sobre sesgos, alucinación o capacidades lingüísticas, ya que no es un modelo de lenguaje y esas categorías no aplican.
- Fecha de creación futura respecto a la fecha habitual de consulta (2026-11-14), lo que conviene tener en cuenta al citar el recurso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-roller-sprint-2m-roller-2-i
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges (rama race-2, commit b44f7ffc9)
- Aplicación QuackPack (Microduck Arena): https://www.imundo.ch/quackpack/
