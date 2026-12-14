# FidelityWM/planning-baselines

## Resumen

`FidelityWM/planning-baselines` no es un modelo generativo al uso, sino un repositorio de archivo que reúne checkpoints y resultados de evaluación de distintos world models (modelos del mundo) aplicados a tareas de planificación. Lo publica el usuario FidelityWM en Hugging Face y agrupa tres familias de métodos: Fast-LeWM (checkpoints originales de `naiverer/fast-leworldmodel`), DINO-WM (checkpoint original de PushT con backbone DINOv2-S/14 congelado) y PLDM (checkpoints entrenados localmente para Cube, PushT y TwoRoom). El objetivo es servir como base de comparación reproducible para experimentos de planificación en entornos visuales.

El repositorio incluye un protocolo de evaluación detallado basado en CEM (cross-entropy method) con 300 candidatos, 30 iteraciones y 30 élites, ventana de planificación de 25 pasos y presupuesto de 50 pasos de entorno, sobre cuatro desplazamientos de objetivo (25, 50, 75 y 100) y cinco semillas de evaluación (42 a 46). Los resultados se archivan en `results/planning_success.xlsx` y `results/planning_summary.csv`.

Es relevante porque ofrece checkpoints y métricas medidos con un protocolo común, algo poco habitual en la literatura de world models, aunque con limitaciones importantes: no es una reproducción exacta de los papers, el presupuesto de entrenamiento no es homogéneo entre métodos y el split de evaluación no es un conjunto de test independiente. Además, el repositorio pesa 1,0 GB y las descargas y likes son cero en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World models para planificacion (Fast-LeWM, DINO-WM con DINOv2-S/14, PLDM); detalles por metodo no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | no disponible a nivel de repo; los checkpoints originales conservan sus licencias upstream (ver `licenses/`) |
| Formato de pesos | objetos Python pickled (`model.pt`); el checkpoint de reanudacion de PLDM Cube contiene state dicts, estado de optimizador/RNG y metadatos de epoca |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura única, sino que archiva implementaciones de tres líneas de investigación. Fast-LeWM corresponde a los checkpoints originales de `naiverer/fast-leworldmodel` para TwoRoom, Cube y PushT. DINO-WM utiliza el checkpoint original de PushT publicado en OSF junto con un backbone DINOv2-S/14 congelado; según la model card, el modelo publicado se entrenó sobre `pusht_noise` y su evaluación está incompleta. PLDM incluye modelos entrenados localmente para Cube, PushT y TwoRoom, con semilla de entrenamiento 42 y un presupuesto fijo de 10 épocas.

Los checkpoints locales se archivan en `<method>/<task>/model.pt` con procedencia adjunta. El checkpoint de reanudación de PLDM Cube (época 8) no es un objeto de modelo directamente invocable: requiere `code/train_baseline.py` para su restauración. Los objetos originales de Fast-LeWM y DINO-WM dependen de su código fuente upstream, y los objetos entrenados localmente dependen además de `code/train_models.py` y de `stable-worldmodel 0.1.1`. No se especifican en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF/DPO, algo esperable al no tratarse de un modelo de lenguaje.

## Capacidades

- Planificación basada en modelos del mundo en entornos visuales de dos dimensiones (TwoRoom, Cube, PushT).
- Evaluación de planificación con CEM: 300 candidatos, 30 iteraciones, 30 élites, ventana de 25 pasos y presupuesto de 50 pasos de entorno.
- Soporte de múltiples desplazamientos de objetivo (25, 50, 75, 100) y cinco semillas de evaluación.
- Representación visual mediante DINOv2-S/14 congelado en el caso de DINO-WM.
- Archivado de procedencia y resultados por semilla para reproducibilidad.
- No dispone de generación de texto, tool calling, agentes, capacidades multilingües ni modos de razonamiento explícito.

## Casos de uso

- Investigación en world models: usar los checkpoints como línea base para comparar nuevos métodos de planificación bajo un protocolo común de CEM y cinco semillas.
- Reproducción de experimentos: cargar los checkpoints de Fast-LeWM y DINO-WM con su código fuente upstream para verificar resultados publicados en PushT y Cube.
- Evaluación de planificación visual: medir tasas de éxito con distintos desplazamientos de objetivo (25 a 100) para estudiar la degradación del rendimiento a medida que crece la distancia al objetivo.
- Desarrollo de agentes basados en modelos: integrar los world models en bucles de planificación de horizonte corto (ventana de 25 pasos) para tareas de manipulación y navegación simuladas.
- Auditoría de reproducibilidad: comparar los resultados archivados en `planning_summary.csv` con nuevas ejecuciones para detectar diferencias de implementación documentadas en `results/PROTOCOL.md`.
- Formación y docencia: emplear el repositorio como ejemplo práctico de protocolo de evaluación con semillas, offsets y métricas de media y desviación típica muestral (ddof=1).

## Benchmarks y rendimiento

La model card indica que los resultados medidos están en `results/planning_success.xlsx` y `results/planning_summary.csv`, con columnas para las semillas 42 a 46 y media/desviación típica. Sin embargo, no se proporcionan en la información disponible los valores numéricos concretos de éxito por método y tarea. El estado de las evaluaciones es el siguiente:

| Metodo | Tarea | Estado de evaluacion |
|---|---|---|
| Fast-LeWM | TwoRoom, Cube, PushT | Evaluaciones de planificacion con cinco semillas completadas |
| DINO-WM | PushT | Evaluacion incompleta |
| PLDM | Cube | Entrenamiento y evaluaciones con cinco semillas completadas |
| PLDM | PushT | Entrenamiento y evaluaciones con cinco semillas completadas |
| PLDM | TwoRoom | Solo configuracion y resultados; pesos eliminados y no disponibles |

No se han publicado en la información disponible los valores numéricos de los benchmarks; consultar los ficheros CSV y XLSX del repositorio para los resultados por semilla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del método y del tamaño de los checkpoints, no especificado.
- GPU recomendadas: no disponible; el backbone DINOv2-S/14 es relativamente ligero, pero no se documentan requisitos.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante código Python upstream (`le-wm`, `dino_wm`) y `stable-worldmodel 0.1.1`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FidelityWM/planning-baselines | no disponible | no aplica | Planificacion con world models (Fast-LeWM, DINO-WM, PLDM) | no disponible (upstream por checkpoint) | Hugging Face, 1,0 GB, 0 descargas |
| naiverer/fast-leworldmodel | no disponible | no aplica | World model para planificacion | no disponible | Hugging Face (upstream) |
| DINO-WM (gaoyuezhou/dino_wm) | no disponible | no aplica | World model con DINOv2 | no disponible | GitHub y checkpoint OSF |
| Le-WM (lucas-maes/le-wm) | no disponible | no aplica | World model para planificacion | no disponible | GitHub |

## Limitaciones y advertencias

- No es una comparación con presupuesto de entrenamiento igualado: PLDM y DINO-WM nuevos usan 10 épocas fijas, mientras que Fast-LeWM y DINO-WM publicados conservan sus historiales originales.
- No es una reproducción exacta de los papers; existen diferencias de implementación documentadas en `results/PROTOCOL.md`.
- Los pares de evaluación provienen del dataset suministrado y no constituyen un split de test independiente, por lo que los resultados pueden estar sesgados.
- El checkpoint de PLDM TwoRoom no está disponible: los pesos se eliminaron tras la evaluación.
- La evaluación de DINO-WM en PushT está incompleta.
- Los checkpoints son objetos Python pickled y requieren el código fuente correspondiente y una fuente de confianza; cargarlos de fuentes no verificadas implica riesgo de ejecución de código arbitrario.
- La licencia no está indicada a nivel de repositorio; el uso comercial depende de las licencias upstream de cada checkpoint, recogidas en `licenses/`.
- No se suben los datasets de origen, lo que dificulta la reproducción completa.
- No aplica como modelo de lenguaje: no tiene capacidades de generación de texto, multilingües ni de agentes conversacionales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FidelityWM/planning-baselines
- Fast-LeWorldModel upstream: https://huggingface.co/naiverer/fast-leworldmodel
- Le-WM (GitHub): https://github.com/lucas-maes/le-wm
- DINO-WM (GitHub): https://github.com/gaoyuezhou/dino_wm
