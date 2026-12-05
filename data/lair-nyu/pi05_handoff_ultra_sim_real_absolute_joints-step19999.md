# lair-nyu/pi05_handoff_ultra_sim_real_absolute_joints-step19999

## Resumen

El modelo `pi05_handoff_ultra_sim_real_absolute_joints-step19999` es una política robótica de tipo vision-language-action (VLA) basada en la arquitectura π₀.₅ (pi05), desarrollada por el grupo LAIR de la Universidad de Nueva York (lair-nyu). Se trata de un checkpoint final tras 20.000 actualizaciones con un tamaño de lote de 64, entrenado para resolver una tarea concreta de manipulación bimanual: la entrega de un cubo negro entre dos brazos robóticos (handover) sobre una plataforma Ultra.

El modelo no es un modelo de lenguaje de propósito general, sino una política de control motor que recibe observaciones multimodales (imágenes de la cabeza y de ambas muñecas, más un vector de estado de 25 canales del robot GEN2) y un prompt textual de subtarea, y devuelve comandos de articulación absolutos. Emite 50 comandos a 50 Hz en el orden de canales del robot GEN2, incluyendo articulaciones de ambos brazos, pinzas, pecho y cuello.

Su relevancia radica en que combina entrenamiento con datos reales y simulados (real2sim2real), incorporando aumentación visual sobre observaciones simuladas, lo que apunta a mejorar la robustez y la transferencia entre dominios. El repositorio ocupa 12,4 GB y se distribuye a través de la librería `openpi`, con instrucciones de carga específicas que dependen del adaptador nativo GEN2 del proyecto Multi_Robot_Real2Sim2Real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en π₀.₅ (pi05); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la política consume observaciones por paso y un prompt de subtarea) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (prompts de subtarea en inglés) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio de 12,4 GB cargado vía `openpi` y `snapshot_download`) |

## Arquitectura y entrenamiento

La política se basa en la arquitectura π₀.₅ (pi05), un modelo de tipo vision-language-action que mapea observaciones visuales y estado propioceptivo a comandos motores. En este caso concreto, la entrada está formada por las imágenes de la cámara de cabeza y de las dos cámaras de muñeca, un vector de estado de 25 canales del robot GEN2 y un prompt textual que selecciona la subtarea (`pick the cube`, `give the cube`, `receive the cube`, `place the cube`). La salida son 50 comandos absolutos a 50 Hz en el orden de canales GEN2: articulaciones del brazo izquierdo, pinza izquierda, articulaciones del brazo derecho, pinza derecha, articulaciones del pecho y articulaciones del cuello. Los ángulos de brazo se expresan en radianes y las aperturas de pinza comandadas se normalizan al rango 0–1.

El entrenamiento se realizó durante 20.000 actualizaciones con tamaño de lote 64, sobre datos reales y simulados de entregas con el robot Ultra, muestreados en proporción a los inicios de chunk utilizables. Se aplicó una receta de aumentación visual de cinco componentes sobre el 25 % de las observaciones simuladas. El autor indica que `provenance.json` registra la revisión de entrenamiento y los hashes de los cambios en las fuentes de datos, y que los dos resúmenes de subtarea describen los datos reales y simulados. No se detalla el número de tokens ni la composición exacta del dataset más allá de los dos repositorios de datos referenciados.

## Capacidades

- Control motor bimanual: genera comandos absolutos de articulación para dos brazos, dos pinzas, pecho y cuello de un robot GEN2.
- Ejecución de tareas de manipulación guiadas por prompt: distingue entre cuatro subtareas de la secuencia de handover (recoger, entregar, recibir y colocar el cubo).
- Percepción multimodal: consume imágenes de cabeza y de ambas muñecas junto con el estado propioceptivo de 25 canales.
- Control a alta frecuencia: emite 50 comandos a 50 Hz, adecuado para control en tiempo real.
- Transferencia real-simulación: entrenado con datos reales y simulados, con aumentación visual aplicada a una parte de las observaciones simuladas.
- No se documentan capacidades de tool calling, razonamiento multi-paso genérico, multilingüismo ni modos de pensamiento; es una política específica de tarea.

## Casos de uso

- Automatización de entrega de objetos entre brazos: la política ejecuta la secuencia completa de handover de un cubo entre los dos brazos del robot Ultra, usando los prompts de subtarea para encadenar recoger, entregar, recibir y colocar.
- Investigación en real2sim2real: sirve como punto de partida para estudiar la transferencia de políticas entrenadas con mezcla de datos reales y simulados, comparando el efecto de la aumentación visual.
- Control bimanual de alta frecuencia: con salida a 50 Hz y comandos absolutos, es adecuada para bucles de control que requieren baja latencia en robots con muchos grados de libertad.
- Replicación de experimentos: el checkpoint final tras 20.000 actualizaciones permite reproducir resultados del proyecto Multi_Robot_Real2Sim2Real con la revisión de OpenPI indicada.
- Evaluación de robustez visual: la receta de aumentación aplicada al 25 % de las observaciones simuladas permite analizar la sensibilidad de la política a variaciones de iluminación, textura o punto de vista.
- Base para ajuste fino en tareas de manipulación similares: el formato de entrada (imágenes de cabeza y muñecas, estado de 25 canales, prompt de subtarea) puede reutilizarse para entrenar variantes sobre otras tareas de handover.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio de pesos ocupa 12,4 GB, lo que da una cota inferior orientativa del espacio en disco necesario; la VRAM dependerá del formato de pesos y del backend.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante la librería `openpi` con el adaptador nativo GEN2 del proyecto Multi_Robot_Real2Sim2Real (revisión de OpenPI `aec5d4d9effe4206d5a92606ab9343a0436fbd24`); no se documentan otros backends como vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles; la política está diseñada para emitir comandos a 50 Hz, pero no se publican mediciones.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia cualitativa, la política se encuadra en la familia π₀.₅ (pi05) de modelos vision-language-action para robótica, pero no se aportan parámetros, contexto ni resultados que permitan una comparación cuantitativa con alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_handoff_ultra_sim_real_absolute_joints-step19999 | no disponible | no disponible | no disponible | no disponible | Hugging Face (lair-nyu) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una política específica de tarea: solo se ha entrenado para el handover de un cubo negro en el robot Ultra; no es un modelo de propósito general.
- Dependencia fuerte del hardware: los comandos están en el orden de canales y las convenciones del robot GEN2 (radianes para brazos, pinzas normalizadas 0–1), por lo que no son portables directamente a otros robots sin remapeo.
- Dependencia de la configuración de carga: requiere el adaptador nativo GEN2 y la revisión concreta de OpenPI indicada, además de ajustar el `asset_id` para usar la normalización agrupada de esta release.
- Sesgos conocidos: no documentados; al entrenarse con datos de un entorno y robot concretos, es probable que generalice mal a otras condiciones de iluminación, objetos o configuraciones.
- Riesgo de alucinación motora: como política de control, puede generar comandos no válidos o inseguros fuera de la distribución de entrenamiento; requiere supervisión y límites de seguridad en el robot.
- Licencia no disponible: no se especifican condiciones de uso comercial, por lo que no debe asumirse permiso para producción.
- Idiomas: los prompts de subtarea están en inglés y no se documenta soporte multilingüe.
- Datos de entrenamiento y evaluación limitados: no se publican métricas de éxito ni comparaciones, lo que dificulta evaluar su fiabilidad antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lair-nyu/pi05_handoff_ultra_sim_real_absolute_joints-step19999
- Repositorio Multi_Robot_Real2Sim2Real (adaptador GEN2): https://github.com/lair-research-nyu/Multi_Robot_Real2Sim2Real/tree/5cd1ae59b549aa2e4391582e664fbcd253c7d92b
- Dataset de entrenamiento real: https://huggingface.co/datasets/lair-nyu/black_cube_handover
- Dataset de entrenamiento simulado: https://huggingface.co/datasets/lair-nyu/sim_gen_handover
