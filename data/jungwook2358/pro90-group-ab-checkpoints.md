# jungwook2358/Pro90-Group-AB-Checkpoints

## Resumen

Pro90-Group-AB-Checkpoints es una coleccion de checkpoints de investigacion publicados por el usuario jungwook2358 en Hugging Face, derivados de Qwen/Qwen3.5-4B mediante ajuste fino supervisado (SFT) con congelacion del codificador de vision y del merger. El objetivo es comparar distintos metodos de generacion y seleccion de racionales (rationales) sobre las mismas acciones expertas en 90 episodios del conjunto Pro90, un escenario de robotica simulada. Cada estudiante se entrenó con 545 registros, semilla 42 y tres epocas de SFT sobre el modelo de lenguaje.

El repositorio agrupa dos familias de variantes: el grupo A (Forward greedy, Backward greedy y Forward A12) y el grupo B (AgentTuning, SCOTT CD-Empty, MoRSD, M6 y LeAct Joint). El grupo B incluye ademas los puntos de control correspondientes a los limites de la primera y segunda epoca de LeAct. Ademas se incluye una copia del modelo de referencia Qwen3.8-27B en 18 shards, empleado para la generacion y re-puntuacion de SCOTT, que no forma parte de los estudiantes ajustados.

Es relevante ahora porque ofrece un banco comparativo reproducible de metodos de racionalizacion para tareas de robotica vision-lenguaje a escala de 4B parametros, aunque se trata de checkpoints de investigacion no validados en despliegue real de robots. El repositorio ocupa 18.2 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer derivado de Qwen3.5-4B (codificador de vision y merger congelados durante el SFT) |
| Parametros totales | No disponible (modelo base Qwen3.5-4B; parametros exactos no indicados) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, precision original no especificada) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (exportaciones de inferencia con processor) |

## Arquitectura y entrenamiento

Los modelos estudiantes se derivan de Qwen3.5-4B y se cargan con `AutoModelForImageTextToText` y `AutoProcessor`, por lo que se trata de un modelo vision-lenguaje con codificador de vision y modulo merger. Durante el ajuste fino solo se actualiza el modelo de lenguaje: el codificador de vision y el merger permanecen congelados. El entrenamiento es SFT supervisado con 545 registros por variante, semilla 42 y tres epocas, con el paso 54 como ultimo paso de entrenamiento (los checkpoints LeAct incluyen tambien los pasos 18 y 36, correspondientes a los limites de epocas 1 y 2).

El metodo de generacion y seleccion de racionales varia por brazo: Forward greedy (A1), Backward greedy (A2) y Forward A12 (A5) en el grupo A; AgentTuning (B1), SCOTT CD-Empty (B2), MoRSD (B3), M6 (B4) y LeAct Joint (B5) en el grupo B. Para SCOTT se empleó Qwen3.8-27B como modelo de referencia para generacion y re-puntuacion, incluido en el repositorio en la carpeta `reference/Qwen3.8-27B` con 18 shards. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto condicionada por observaciones visuales, orientada a tareas de robotica simulada.
- Razonamiento intermedio mediante racionales (rationales) generados y seleccionados por distintos metodos.
- Procesamiento de entradas vision-lenguaje a traves de `AutoProcessor` y `AutoModelForImageTextToText`.
- Exportaciones de inferencia listas para cargar con Transformers.
- Capacidades de tool calling, agentes, matemáticas o multilingüismo: no disponibles en la informacion proporcionada.
- No se documentan modos especiales como thinking, audio u otras modalidades adicionales.

## Casos de uso

- Investigacion comparativa de metodos de racionalizacion: usar los checkpoints A1-A5 y B1-B5 como banco controlado con los mismos 545 registros y semilla 42 para medir el efecto del metodo de generacion de racionales sobre el comportamiento del estudiante.
- Estudio de LeAct por epocas: comparar los pasos 18, 36 y 54 del brazo B5 para analizar la evolucion del aprendizaje en los limites de epoca.
- Experimentos de robotica simulada en el conjunto Pro90: evaluar acciones y racionales en los 90 episodios descritos, dado que los checkpoints estan entrenados especificamente sobre ese escenario.
- Replicacion de SCOTT: emplear Qwen3.8-27B de referencia incluido en `reference/Qwen3.8-27B` para reproducir la generacion y re-puntuacion de racionales del brazo B2.
- Analisis de congelacion de codificador de vision: comparar el efecto de mantener fijo el vision encoder y el merger frente a otros esquemas de ajuste en tareas vision-lenguaje de robotica.
- Prototipado de pipelines de inferencia vision-lenguaje con Transformers: cargar una exportacion concreta con `snapshot_download` y `AutoModelForImageTextToText` para validar el flujo antes de escalar a otros dominios.
- Docencia y formacion: ilustrar el impacto de distintas estrategias de seleccion de racionales con checkpoints reproducibles y ligeros (4B) en comparacion con modelos de referencia de 27B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el modelo base Qwen3.5-4B, la inferencia en bf16/fp16 requiere del orden de 8-10 GB solo para pesos, mas memoria para el processor y el codificador de vision, y KV cache segun contexto.
- GPU recomendadas: no especificadas; por tamano del modelo base son razonables A100, H100, L40S o RTX 4090 para inferencia en precision completa o media.
- GPU de consumo: es plausible que quepa en GPUs de 24 GB (RTX 3090/4090) en bf16 y en GPUs de 12-16 GB con cuantizacion, aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: Transformers (flujo documentado en la model card con `AutoProcessor` y `AutoModelForImageTextToText`); vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles.
- Repositorio: 18.2 GB, lo que incluye los estudiantes y los 18 shards de Qwen3.8-27B; la descarga selectiva por carpeta con `allow_patterns` reduce el espacio necesario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pro90-Group-AB-Checkpoints | No disponible (base 4B) | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (base) | 4B (segun nombre) | No disponible | No disponible en la informacion | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (referencia) | 27B (segun nombre) | No disponible | No disponible en la informacion | Apache 2.0 | Incluido en `reference/` y upstream |

No se dispone de datos suficientes para comparar rendimiento numerico entre estos modelos, ya que la model card no publica metricas.

## Limitaciones y advertencias

- Checkpoints de investigacion para tareas simuladas: la model card indica explicitamente que no se ha validado el despliegue en robots reales.
- Sin benchmarks publicados: no hay evidencia cuantitativa del rendimiento frente al modelo base ni frente a otros metodos de racionalizacion.
- Subida en curso: la model card incluye la nota "Upload in progress", por lo que el contenido del repositorio puede estar incompleto o cambiar.
- Sesgos conocidos: no disponibles; no se documenta analisis de sesgos.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Idiomas y contexto: no disponibles; no se especifican idiomas ni longitud de ventana.
- Licencia: Apache 2.0 permite uso comercial, pero los pesos reflejan el ajuste descrito y no hay garantias de idoneidad para produccion.
- Repositorio de 18.2 GB: incluye el modelo de referencia de 27B en 18 shards, lo que puede confundir la descarga si no se filtra por carpeta.
- Trazabilidad limitada: no se incluyen datos de entrenamiento, estado del optimizador ni logs, lo que dificulta reproducir exactamente el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/jungwook2358/Pro90-Group-AB-Checkpoints
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo de referencia Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Carpeta de referencia en el repositorio: https://huggingface.co/jungwook2358/Pro90-Group-AB-Checkpoints/tree/main/reference/Qwen3.8-27B
- Checkpoint LeAct final: https://huggingface.co/jungwook2358/Pro90-Group-AB-Checkpoints/tree/main/checkpoints/B5-leact/step-054
