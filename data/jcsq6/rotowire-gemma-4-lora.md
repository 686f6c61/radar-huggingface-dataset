# jcsq6/rotowire-gemma-4-lora

## Resumen

Los adaptadores LoRA `jcsq6/rotowire-gemma-4-lora` convierten informes de partidos de la NBA en dos tablas de box-score (equipo y jugador) siguiendo el formato de Wu et al. (2022). El autor, `jcsq6`, los entrenó como proyecto de la asignatura COSC 524 con un doble objetivo: medir cuánto importan unas etiquetas de entrenamiento de mayor calidad y determinar hasta qué tamaño de modelo se puede reducir la tarea sin perder precisión. Se publican cinco adaptadores sobre tres bases distintos de la familia Gemma 4 (E2B, E4B y 12B).

La tarea es de extracción de información estructurada en un dominio muy acotado: recaps de baloncesto en el estilo Rotowire y 47 nombres de columna fijos definidos en el prompt del sistema. No es un modelo generalista, sino un conjunto de adaptadores especializados que se sirven junto al modelo base original mediante PEFT y vLLM. La relevancia está en el resultado: un adaptador sobre un modelo de 2B efectivos alcanza 93,0 / 96,6 de F1 de celda exacta, frente a los 95,7 / 97,1 del adaptador sobre 12B y los 95,9 / 96,3 de Claude Opus 5.5 en zero-shot.

El repositorio ocupa 1,5 GB e incluye, además de los pesos LoRA (safetensors), el prompt del sistema (`schema-v1-prompt.txt`), la configuración y el historial de validación de cada ejecución. La licencia es Apache 2.0, heredada de las bases Gemma 4, y las etiquetas de entrenamiento son MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (Gemma 4) |
| Parametros totales | No disponible (adaptadores LoRA; el base va de 2B a 12B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (la generación se limita a 1.536 tokens nuevos) |
| Tipos de cuantizacion | Base 12B entrenado con QLoRA en NF4 de 4 bits; inferencia sobre base en precisión completa (bfloat16) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 (adaptadores y bases); etiquetas de entrenamiento MIT |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

Cada adaptador es un LoRA de rango 32 y alpha 32, con dropout 0,05, aplicado a las proyecciones de atención y MLP del decoder de texto (q, k, v, o, gate, up, down). El ajuste es supervisado con la pérdida calculada únicamente sobre los tokens de la respuesta. El entrenamiento usó 3.393 informes de entrenamiento y 726 de validación del split de Wu et al., con 2 épocas, 426 pasos de optimizador, 16 secuencias por paso, AdamW a 2e-4 con 3 % de warmup y decaimiento coseno hasta 2e-5, semilla 1337. Los pesos publicados corresponden al checkpoint con menor pérdida de validación, que en las cinco ejecuciones fue el paso final.

La variable experimental principal es la fuente de las etiquetas: dos adaptadores (`teacher`) se entrenaron con las reetiquetaciones de Opus recogidas en `jcsq6/rotowire-opus-relabel`, y dos adaptadores de control (`wu`) con las etiquetas originales de supervisión distante de Wu et al. El adaptador de 12B se entrenó además con QLoRA sobre una copia en 4 bits NF4 del base, aunque se evaluó sobre el base en precisión completa. Cada carpeta `/<run>/_state/` guarda la configuración completa con hashes de los datos y del prompt, y el historial de pérdida de validación.

## Capacidades

- Extracción de información estructurada: convierte texto libre de un recap NBA en dos tablas Markdown (Team y Player) con 47 columnas predefinidas.
- Generación de tablas en formato consistente: la salida empieza por `Team:` y `Player:` y termina con el token de cierre de turno de Gemma.
- Razonamiento sobre el contenido del informe: identifica jugadores, estadísticas y resultados a partir de la narración del partido.
- Multilingüe: no disponible; solo se ha entrenado y evaluado en inglés.
- Tool calling / function calling: no soportado de forma específica por el adaptador.
- Agentes y razonamiento multi-paso: no soportado; el modo thinking debe desactivarse explícitamente.
- Capacidades especiales: ninguna más allá de la tarea de text-to-table; no hay visión ni audio en el adaptador.

## Casos de uso

- Digitalización de crónicas deportivas históricas: procesar lotes de recaps Rotowire y obtener box-scores estructurados para bases de datos analíticas, aprovechando que el adaptador sobre E2B mantiene F1 superior al 93 % en equipo.
- Enriquecimiento de pipelines de datos deportivos: integrar el adaptador en un servicio vLLM con `--enable-lora` y enrutar cada informe a la tabla Team/Player para alimentar dashboards o modelos predictivos.
- Evaluación de calidad de etiquetas en proyectos de anotación: usar los pares `teacher` y `wu` como referencia para medir cuánto mejora un corpus reetiquetado, dado que la diferencia es de 6,4 puntos de F1 en Team.
- Despliegue en hardware modesto: servir el adaptador sobre Gemma 4 E2B en una GPU de consumo para extracción por lotes, ya que el modelo base pequeño más el LoRA ocupa una fracción del espacio del 12B.
- Investigación sobre destilación de tareas: reproducir el experimento comparando el adaptador de 12B con los de E2B/E4B para estudiar la relación entre tamaño del base y calidad en tareas de extracción muy restringidas.
- Generación de datos sintéticos estructurados: usar las tablas producidas como etiquetas de alta calidad para entrenar modelos más pequeños o para aumentar un corpus de entrenamiento en el dominio del baloncesto.

## Benchmarks y rendimiento

F1 de celda con coincidencia exacta sobre las 728 crónicas del test set corregido de Map&Make Rotowire (Ahuja et al., 2025), decodificación greedy, evaluado el 19 y 20 de noviembre de 2026.

| Modelo / adaptador | Etiquetas | F1 Team | F1 Player |
|---|---|---|---|
| Gemma 4 12B + `g12b-teacher-r32-q` | Opus relabels | 95,7 | 97,1 |
| Gemma 4 E4B + `e4b-teacher-r32` | Opus relabels | 94,8 | 97,1 |
| Gemma 4 E2B + `e2b-teacher-r32` | Opus relabels | 93,0 | 96,6 |
| Gemma 4 E4B + `e4b-wu-r32` | Wu et al. | 88,4 | 94,9 |
| Gemma 4 E2B + `e2b-wu-r32` | Wu et al. | 86,6 | 94,3 |
| Gemma 4 12B sin adaptador | — | 56,9 | 88,4 |
| Gemma 4 E4B sin adaptador | — | 45,8 | 75,5 |
| Gemma 4 E2B sin adaptador | — | 0,6 | 0,5 |
| Claude Opus 5.5 zero-shot | — | 95,9 | 96,3 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; depende del base elegido. El adaptador LoRA en sí ocupa una fracción pequeña del repositorio de 1,5 GB.
- GPU recomendadas: no disponible. El autor sirve con vLLM 0.32.0 sobre el base en bfloat16; el 12B requiere una GPU de gama alta, mientras que E2B y E4B son aptos para GPUs de consumo.
- Cabe en GPU de consumo: sí para los adaptadores sobre E2B y E4B; el 12B no está pensado para ese segmento.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 64` y `--chat-template-content-format string`; también es posible cargar los adaptadores con PEFT sobre el base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 Team / Player | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rotowire LoRA sobre Gemma 4 12B | 12B (base) | No disponible | 95,7 / 97,1 | Apache 2.0 | Hugging Face |
| Rotowire LoRA sobre Gemma 4 E2B | 2B efectivos (base) | No disponible | 93,0 / 96,6 | Apache 2.0 | Hugging Face |
| Claude Opus 5.5 zero-shot | No disponible | No disponible | 95,9 / 96,3 | Propietaria | API |
| Bases Gemma 4 sin adaptador | 2B–12B | No disponible | 0,6–56,9 / 0,5–88,4 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Dominio único: solo se ha probado con crónicas NBA en estilo Rotowire y las 47 columnas del prompt; cualquier otro formato o deporte queda fuera de alcance.
- Sensibilidad al prompt: el adaptador espera exactamente el prompt del sistema de `schema-v1-prompt.txt` y el turno de usuario `Report:\n` seguido del texto; desviarse degrada la salida.
- Modo thinking obligatoriamente desactivado: con thinking activo el modelo no se comporta como se entrenó.
- Nombres de jugador: las etiquetas de test admiten dos grafías ("JR Smith" y "J.R. Smith"); los adaptadores escriben iniciales sin puntos, lo que penaliza ligeramente las filas de Player.
- Riesgo de alucinación: no evaluado de forma específica; el modelo puede rellenar celdas con datos no presentes en el informe.
- Sesgos: no documentados por el autor.
- Licencia: Apache 2.0 permite uso comercial, pero las crónicas originales provienen del corpus Rotowire (Wiseman et al., 2017) y no se incluyen en el repositorio; su uso queda sujeto a los términos de ese corpus.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; es un artefacto académico sin validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcsq6/rotowire-gemma-4-lora
- Dataset de reetiquetaciones: https://huggingface.co/datasets/jcsq6/rotowire-opus-relabel
- Prompt del sistema: https://huggingface.co/jcsq6/rotowire-gemma-4-lora/blob/main/schema-v1-prompt.txt
- Referencia del formato de tablas: Wu et al. (2022), no disponible enlace directo en la información proporcionada
- Test set corregido: Ahuja et al. (2025), Map&Make, no disponible enlace directo en la información proporcionada
- Corpus original: Wiseman et al. (2017), Rotowire, no disponible enlace directo en la información proporcionada
