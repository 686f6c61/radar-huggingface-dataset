# AviadCoh/keep-their-edits-nemotron

## Resumen

Keep Their Edits · Nemotron 3 Nano 4B es un adaptador LoRA de rango 8 desarrollado por AviadCoh (equipo liderado por @aviad12g) para la competición White Circle Halo. No es un modelo de lenguaje de propósito general, sino un ajuste fino especializado sobre el modelo base nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 que resuelve una tarea muy concreta: dado un registro compartido, su historial de ediciones y una petición de deshacer, decidir qué valores restaurar preservando el trabajo de otros editores.

El adaptador no modifica los pesos del modelo base: solo se distribuyen los pesos LoRA, lo que reduce drásticamente el tamaño del repositorio (0,0 GB reportados) y permite cargarlo sobre el checkpoint original de NVIDIA. El modelo puntúa letras de un menú de acciones que incluye "dejar como está" y valores vistos previamente; el evaluador ensambla esas decisiones en un único parche. Está entrenado para elegir una acción por campo, no para generar texto libre.

Su relevancia es acotada y experimental: se trata de un artefacto de competición con datos sintéticos, sin despliegue real ni conexión a aplicaciones productivas, y con cero descargas y cero likes en el momento de redactar esta ficha. Resulta útil como referencia metodológica para tareas de resolución selectiva de conflictos de edición, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 8, alpha 16) sobre transformer decoder-only (Nemotron 3 Nano 4B); se entrenan las proyecciones de atención q, k, v y o |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es de 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base en BF16) |
| Idiomas soportados | inglés (en) |
| Licencia | nvidia-nemotron-open-model-license |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base en BF16 |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 8 y alpha 16 sobre las proyecciones de atención q, k, v y o del modelo NVIDIA Nemotron 3 Nano 4B, que permanece congelado. El entrenamiento se realizó en una única RTX PRO 6000, una época, batch de 24, learning rate 0,0001 y semilla 421. El currículo "coached" contiene 2.048 registros de parche verificados, que generan 6.144 decisiones de campo.

El proceso de generación de datos es destacable: Qwen2.5-7B-Instruct repartió los ejemplos entre seis habilidades y propuso parches; Qwen3-4B-Instruct-2507 revisó el plan de lecciones y los errores diagnósticos, y después revisó las respuestas fallidas del profesor. El profesor pudo ver el estado final reproducido en un segundo intento y el simulador verificó todas las etiquetas. El estudiante (el adaptador) solo ve el historial, la petición y las acciones disponibles. La decodificación es por selección de la letra permitida con mayor logit, sin usar respuesta de referencia al construir el menú.

## Capacidades

- Selección de acciones de restauración campo a campo sobre registros con historial de ediciones.
- Puntuación de letras dentro de un menú cerrado de acciones (incluye "dejar como está" y valores previamente vistos).
- Razonamiento sobre estados finales reproducidos para distinguir acciones correctas de incorrectas.
- Capacidad de preservar trabajo de otros editores al restaurar solo los campos solicitados.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (entrenado para elegir una acción a la vez mediante la interfaz proporcionada).
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales: ninguna más allá de la tarea de "undo selectivo"; no hay modo thinking, visión ni audio.

## Casos de uso

- Resolución de conflictos en edición colaborativa: dado un historial de cambios sobre un registro compartido, el adaptador decide qué campos revertir y cuáles dejar intactos, preservando las aportaciones de otros editores.
- Auditoría de cambios en bases de datos compartidas: integrado en un pipeline que reproduce el estado final y solicita al modelo la acción por campo, permite reconstruir parches de deshacer verificables.
- Investigación en sistemas de "selective undo": sirve como referencia metodológica para experimentos con currículos coached y verificación por simulador.
- Evaluación de modelos pequeños en tareas de decisión estructurada: el adaptador demuestra cómo un LoRA de rango 8 sobre un modelo de 4B puede especializarse en una tarea de clasificación de acciones.
- Generación de parches asistida en entornos de laboratorio: con la interfaz `select_actions.py` y `run_fields.sh`, se pueden reproducir los conjuntos de prueba (semillas 4133, 5147, 6151) para validar cambios antes de aplicarlos.
- Docencia y divulgación: el writeup interactivo y el código de entrenamiento permiten explicar el flujo completo de datos sintéticos, profesor-estudiante y verificación automática.

## Benchmarks y rendimiento

| Modelo | Pares resueltos (de 144) | Registros individuales (de 288) | Casos con daño a campo protegido |
|---|---:|---:|---:|
| Base | 0 | 23 | 111 |
| Plan inicial | 39 | 149 | 27 |
| Solo errores del estudiante | 46 | 159 | 22 |
| Plan coached (este adaptador) | 35 | 140 | 35 |

La prueba de transferencia exige que ambos miembros de un par pasen; una escritura en un campo que debía permanecer fijo cuenta como fallo. Los tres planes comparten la misma verificación de etiquetas y cada uno tiene una única ejecución de entrenamiento, por lo que la comparación estima el efecto de distintas asignaciones de lecciones dentro de esta simulación. El writeup reporta además un experimento anterior y separado de JSON libre.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el adaptador es de rango 8 y el modelo base es de 4B en BF16, por lo que se requiere cargar el base completo más el adaptador.
- GPU recomendadas: el entrenamiento se realizó en una RTX PRO 6000; para inferencia se puede usar cualquier GPU con memoria suficiente para el base de 4B en BF16.
- ¿Cabe en GPU de consumo? Probablemente sí en GPUs con 16 GB o más al cargar el base en cuantización, aunque no se proporcionan cifras oficiales.
- Opciones de despliegue: PEFT con la interfaz proporcionada (`select_actions.py`); no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Keep Their Edits (este adaptador) | LoRA r8 sobre 4B | no disponible | 35/144 pares, 140/288 registros | NVIDIA Nemotron Open Model License | Hugging Face, 0 descargas |
| Nemotron 3 Nano 4B base | 4B | no disponible | 0/144 pares, 23/288 registros | NVIDIA Nemotron Open Model License | Hugging Face |
| Plan inicial (variante del mismo entrenamiento) | LoRA r8 sobre 4B | no disponible | 39/144 pares, 149/288 registros | misma | no distribuido públicamente |
| Solo errores del estudiante (variante) | LoRA r8 sobre 4B | no disponible | 46/144 pares, 159/288 registros | misma | no distribuido públicamente |

No se dispone de comparación con modelos de propósito general de la misma categoría, ya que la tarea es específica de la competición White Circle Halo.

## Limitaciones y advertencias

- Los datos de entrenamiento y evaluación son sintéticos, con historiales cortos y asignaciones absolutas; no hay agente desplegado ni conexión a aplicaciones reales.
- Incluso con el conjunto de acciones correcto, el modelo puede cometer errores de selección.
- El adaptador no debe escribir en registros en vivo sin validación independiente y revisión humana.
- El plan coached obtiene peor resultado que las variantes "plan inicial" y "solo errores del estudiante" en esta simulación, lo que sugiere que la asignación de lecciones no fue óptima.
- Solo soporta inglés.
- La licencia NVIDIA Nemotron Open Model License impone restricciones que deben revisarse antes de cualquier uso comercial; el adaptador modifica el comportamiento del modelo original al cargarse.
- Riesgo de sesgo y alucinación: no evaluado en la información disponible; al ser una tarea de selección cerrada, el riesgo de alucinación textual es bajo, pero el de selección errónea persiste.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/AviadCoh/keep-their-edits-nemotron
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16/tree/dfaf35de3e30f1867dd8dbc38a7fc9fb52d3914f
- Writeup interactivo: https://huggingface.co/spaces/AviadCoh/keep-their-edits
- Código de entrenamiento y evaluación: https://github.com/aviad12g/halo/tree/keep-their-edits/competition/undo
- Dataset: https://huggingface.co/datasets/AviadCoh/keep-their-edits-data
- Fork de la competición: https://github.com/aviad12g/halo/tree/keep-their-edits
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
