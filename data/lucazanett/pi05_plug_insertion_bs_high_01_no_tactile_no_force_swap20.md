# lucazanett/pi05_plug_insertion_bs_high_01_no_tactile_no_force_swap20

## Resumen

`lucazanett/pi05_plug_insertion_bs_high_01_no_tactile_no_force_swap20` es un checkpoint de política robótica de tipo Vision-Language-Action (VLA) obtenido mediante ajuste fino de `lerobot/pi05_base`, la implementación en LeRobot del modelo π₀.₅ de Physical Intelligence. El modelo consume observaciones visuales de tres cámaras y un vector de estado articular, y emite un vector de acción de 10 dimensiones para controlar un robot `hrii_panda`.

El ajuste se ha realizado sobre el conjunto de datos `lucazanett/plug_insertion_bs_high_01_clean` (100 episodios, 72 428 fotogramas a 50 FPS) para la tarea concreta "Pick up the charger and insert it in the middle socket". El nombre del repositorio indica una variante sin entrada táctil ni de fuerza (`no_tactile_no_force`) y con una configuración de intercambio (`swap20`) no documentada en la model card.

Su relevancia es acotada: no es un modelo de propósito general, sino una política de imitación especializada para una única tarea de inserción de enchufe. Resulta útil como ejemplo reproducible de flujo de trabajo LeRobot (grabación de datos, entrenamiento y despliegue con `lerobot-rollout`) y como punto de partida para quien necesite adaptar π₀.₅ a una tarea de manipulación concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (π₀.₅), implementación LeRobot adaptada de OpenPI; detalles internos no disponibles |
| Parametros totales | 4 143 404 816 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica; la model card no declara idiomas) |
| Licencia | gemma |
| Formato de pesos | safetensors (librería `lerobot`) |
| Modelo base | `lerobot/pi05_base` |
| Tipo de robot | `hrii_panda` |
| Cámaras | `behind_rgb`, `wrist_rgb` (claves de observación: `base_0_rgb`, `left_wrist_0_rgb`, `right_wrist_0_rgb`) |
| Entradas | 3 imágenes `(3, 224, 224)` + `observation.state` `(32,)` |
| Salidas | `action` `(10,)` |
| Tamaño del repositorio | 9,4 GB |
| Descargas / likes | 30 / 0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de π₀.₅ (Physical Intelligence), un modelo Vision-Language-Action que combina un backbone de visión-lenguaje con un cabezal de generación de acciones continuas. La model card no detalla la configuración interna (número de capas, dimensión oculta, mecanismo de atención ni esquema de flow matching o difusión), por lo que esos datos deben considerarse no disponibles. La implementación utilizada es la de LeRobot, adaptada del repositorio OpenPI.

El ajuste fino se realizó con LeRobot 0.7.0 durante 30 000 pasos, con tamaño de lote 8, optimizador AdamW, tasa de aprendizaje 2,5e-5 y semilla 1000. El conjunto de entrenamiento contiene 100 episodios y 72 428 fotogramas a 50 FPS de la tarea de inserción de enchufe. No se documenta el uso de RLHF, DPO ni ningún otro método de alineación posterior; se trata de aprendizaje por imitación supervisado sobre demostraciones. El sufijo `no_tactile_no_force` sugiere que las entradas táctiles y de fuerza fueron eliminadas respecto a la configuración original, y `swap20` no está explicado en la documentación.

## Capacidades

- Generación de acciones continuas de 10 dimensiones para control de un brazo robótico `hrii_panda`.
- Percepción visual multimodal a partir de tres cámaras RGB de 224×224 píxeles (vista base y dos muñecas).
- Condicionamiento por estado propioceptivo de 32 dimensiones (`observation.state`).
- Ejecución de una tarea de manipulación específica: coger un cargador e insertarlo en la toma central.
- Aprendizaje por imitación a partir de demostraciones teleoperadas.
- Integración con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- Soporte de tool calling, agentes, razonamiento multi-paso, modo de pensamiento, visión general, audio o capacidades multilingües: no disponibles; el modelo no está orientado a esas funciones.

## Casos de uso

- Inserción de conectores en líneas de montaje: la política ejecuta la tarea de insertar un cargador en una toma concreta a partir de las tres vistas de cámara, adecuada para bancos de pruebas de ensamblaje repetitivo donde la posición de la pieza está acotada.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible para comparar variantes de π₀.₅ (por ejemplo, con y sin entrada táctil o de fuerza) sobre el mismo conjunto de datos de 100 episodios.
- Desarrollo de pipelines de datos robóticos: el repositorio enlaza el dataset `plug_insertion_bs_high_01_clean` con 72 428 fotogramas a 50 FPS, útil para validar herramientas de visualización y curado de datos en LeRobot.
- Prototipado de despliegue en robot real: con `lerobot-rollout --strategy.type=base` se puede ejecutar la política durante un tiempo acotado (`--duration=60`) para medir comportamiento antes de integrarla en un sistema mayor.
- Base para ajuste fino adicional: al derivar de `lerobot/pi05_base` y documentar el comando `lerobot-train`, permite reentrenar sobre un dataset propio con la misma interfaz de observaciones y acciones.
- Evaluación de robustez ante cambios de configuración sensorial: al tratarse de una variante sin táctil ni fuerza, es útil para cuantificar la degradación de éxito al retirar modalidades sensoriales en tareas de inserción de precisión.
- Docencia y formación en robótica: ejemplo completo y autocontenido del ciclo grabar datos, entrenar política y desplegar en un `hrii_panda`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tasas de éxito en robot real, ni comparativas con otras políticas, ni métricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Como referencia orientativa a partir del tamaño de pesos (4 143 404 816 parámetros, repositorio de 9,4 GB), en precisión completa se necesitarían del orden de 16 GB solo para pesos, más memoria para las tres imágenes de entrada y el estado; en cuantización de 8 bits rondaría los 8-9 GB, y en 4 bits unos 4-5 GB. Estas cifras son estimaciones, no datos publicados.
- GPU recomendadas: no disponible. No se especifica hardware de entrenamiento ni de inferencia.
- GPU de consumo: no confirmado. Con 4 143 millones de parámetros, una GPU de 24 GB (RTX 3090, RTX 4090) sería el mínimo razonable en precisión reducida, pero no hay validación publicada.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) sobre el robot `hrii_panda` con cámaras OpenCV. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que además no son el formato natural para una política VLA de acciones continuas.
- Latencia y throughput: no disponibles. La política se entrenó con datos a 50 FPS, pero no se publica la frecuencia de control efectiva en inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lucazanett/pi05_plug_insertion_bs_high_01_no_tactile_no_force_swap20` | 4 143 404 816 | no disponible | Inserción de enchufe con `hrii_panda` | gemma | Hugging Face (30 descargas) |
| `lerobot/pi05_base` | no disponible en la información | no disponible | VLA base de propósito general | no disponible en la información | Hugging Face |
| π₀.₅ original (Physical Intelligence, OpenPI) | no disponible en la información | no disponible | VLA de propósito general | no disponible en la información | Repositorio OpenPI y blog de Physical Intelligence |

La comparativa se limita a estas referencias porque la información proporcionada no incluye datos de otros modelos VLA (por ejemplo, variantes de π₀ o políticas de imitación de otros autores). No hay métricas de rendimiento comparables publicadas para ninguno de los tres.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada para una única tarea ("Pick up the charger and insert it in the middle socket") con un único tipo de robot (`hrii_panda`). No generaliza a otras tareas sin reentrenamiento.
- Ausencia de evaluación: no hay tasas de éxito publicadas, por lo que no se conoce su fiabilidad real en producción.
- Dependencia de la configuración de cámaras: las claves de observación deben coincidir exactamente con `base_0_rgb`, `left_wrist_0_rgb` y `right_wrist_0_rgb`, y las cámaras deben estar calibradas y montadas en la misma posición que en la recogida de datos.
- Sin entrada táctil ni de fuerza: según el nombre del repositorio, la política no usa señal táctil ni de fuerza, lo que puede reducir la robustez en tareas de inserción con tolerancias ajustadas.
- Configuración `swap20` no documentada: se desconoce qué modificación introduce respecto al entrenamiento estándar, lo que dificulta la reproducibilidad.
- Sesgos: no disponibles. Al entrenarse con 100 episodios de un único operador y entorno, es esperable sensibilidad a cambios de iluminación, posición de objetos y distractores, pero no hay datos que lo cuantifiquen.
- Riesgo de alucinación: no aplica en el sentido habitual de generación de texto; el riesgo equivalente es la ejecución de trayectorias incorrectas sin señal de error, dado que el modelo no emite puntuaciones de confianza documentadas.
- Licencia `gemma`: impone condiciones de uso (política de uso prohibido de Google) que deben revisarse antes de cualquier despliegue comercial; no es una licencia permisiva tipo Apache 2.0 o MIT.
- Tamaño del repositorio (9,4 GB) y número de parámetros (4 143 millones): el despliegue requiere hardware con GPU dedicada, no es viable en CPU en tiempo real.
- Idiomas: no disponible; el modelo no procesa lenguaje natural más allá del condicionamiento por tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lucazanett/pi05_plug_insertion_bs_high_01_no_tactile_no_force_swap20
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/lucazanett/plug_insertion_bs_high_01_clean
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=lucazanett/plug_insertion_bs_high_01_clean
- Blog de π₀.₅ (Physical Intelligence): https://www.physicalintelligence.company/blog/pi05
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de π₀.₅ en LeRobot: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento de políticas: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rápida de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
