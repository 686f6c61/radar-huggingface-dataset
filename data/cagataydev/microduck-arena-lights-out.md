# cagataydev/microduck-arena-lights-out

## Resumen

Lights Out es una política de control para robótica simulada, publicada por el usuario cagataydev dentro del proyecto MicroDuck Arena. Se trata de un modelo de tipo política (policy) entrenado para resolver una carrera de 6 metros con paradas y arranques ("stop-and-go"), en la que el agente debe frenar durante una fase de frenado mientras un "gigante" gira. El modelo se distribuye en formato ONNX y está etiquetado con el pipeline `robotics`, la librería `microduck` y la categoría `microduck-policy`.

El modelo no es un modelo de lenguaje ni un transformer generativo: es un controlador entrenado por refuerzo o imitación (no se especifica el método exacto) que produce comandos de control a partir de observaciones del entorno simulado. Su relevancia radica en que participa en una competición abierta de la MicroDuck Arena, donde se comparan políticas de control en condiciones reproducibles, con métricas de tiempo de finalización, tasa de éxito y penalizaciones por fallo.

La ficha se basa exclusivamente en la model card y los metadatos disponibles. No se han publicado detalles sobre arquitectura interna, número de parámetros, datos de entrenamiento ni licencia, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control en formato ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la política. Se sabe que el artefacto distribuido es un grafo ONNX (`policy.onnx`) que se ejecuta dentro del runner de la MicroDuck Arena, y que el modelo está etiquetado como `microduck-policy` y `sock-heist-6m`. El entorno de entrenamiento es una simulación de una carrera de 6 metros con arranques y paradas, en la que el agente debe frenar en una fase de frenado mientras un "gigante" gira. La card indica que la política fue entrenada sobre los cinco arranques estándar ("Both controllers rehearsed these starts during training") y que se evaluó también frente a secuencias de luces no familiares.

No se especifican el algoritmo de entrenamiento (RL, imitación, evolución), el número de episodios, la composición del dataset ni si hubo ajuste fino posterior. La card menciona que el comando forward seleccionado es 0,20 m/s y que se trata de una entrada de control independiente de la velocidad real. Tampoco se detalla si existe decodificación especulativa u otras innovaciones técnicas, ya que no aplica a este tipo de modelo.

## Capacidades

- Control de un agente simulado en una carrera de 6 metros con fases de arranque, parada y frenado.
- Generalización a secuencias de luces no vistas durante el entrenamiento (la card separa los cinco arranques estándar de secuencias no familiares).
- Ejecución en tiempo real en Apple silicon y en Linux x86-64 mediante el runner de la Arena (versión 5).
- Producción de comandos de control a 0,20 m/s como entrada forward seleccionada.
- Evaluación reproducible mediante ficheros de manifiesto, checksums y datos de evaluación incluidos en el repositorio.
- No se reportan capacidades de generación de texto, visión, tool calling, agentes multi-paso ni multilingüismo, ya que no aplican a este tipo de modelo.

## Casos de uso

- Competición en la MicroDuck Arena: la política se envía como entrada oficial y se evalúa sobre los cinco arranques estándar, con una puntuación oficial de 5,196 s y 5/5 finalizaciones. Es adecuada porque el formato de entrega (ONNX + manifiesto) está pensado para el runner de la Arena.
- Evaluación comparativa de políticas de control: la card documenta una comparación sobre 1.024 arranques nuevos frente a otras cinco políticas, lo que permite usar el modelo como referencia en experimentos de robótica simulada.
- Estudio de fiabilidad de frenado: la card reporta una prueba específica de frenado (3 capturas del gigante en 256 arranques), útil para analizar el comportamiento en la fase de frenado bajo condiciones repetidas.
- Validación de generalización a secuencias de luces no familiares: el modelo se entrenó con los cinco arranques estándar y se probó con secuencias no vistas, lo que lo hace adecuado para medir robustez ante entradas de arranque desconocidas.
- Reproducción de resultados en Linux y Apple silicon: el repositorio incluye `evaluation.json`, `official.json` y `SHA256SUMS`, lo que facilita la verificación independiente de las métricas en distintas plataformas.
- Integración en pipelines de simulación con ONNX Runtime: al distribuirse como `policy.onnx`, puede cargarse en un runtime ONNX dentro de un bucle de simulación para experimentar con el controlador fuera de la Arena.
- Análisis de latencia y estabilidad en carreras stop-and-go: la comparación con Blackout (8,8 % menos de tiempo en cinco arranques) permite usar el modelo como baseline en estudios de control con paradas.

## Benchmarks y rendimiento

La model card reporta resultados de la competición y de evaluaciones independientes. No se han publicado benchmarks de tipo MMLU, HumanEval o GSM8K, ya que no aplican a este modelo.

| Metrica | Valor |
|---|---|
| Puntuación oficial (5 arranques estándar) | 5,196 s |
| Finalizaciones oficiales | 5/5 |
| Evaluación Linux (5 arranques estándar) | 5,196 s |
| Validación separada (128 arranques) | 128/128 finalizaciones, media 7,473 s |
| Prueba de frenado (256 arranques) | 3 capturas del gigante, media 7,929 s con penalización de 40 s |
| Comparación en 1.024 arranques nuevos | 1.018/1.024 finalizaciones, mediana 7,630 s, media con penalizaciones 7,698 s |
| Tiempo estimado ahorrado frente al líder (1.024 arranques) | +32,302 s (IC 95 % bootstrap: +32,136 a +32,443 s) |
| Comparación tras envío (256 arranques nuevos) | 256/256 finalizaciones, mediana 7,605 s, media con penalizaciones 7,510 s |
| Mejora frente a Blackout (5 arranques) | 8,8 % menos de tiempo |

Comparación con otras políticas en los mismos 1.024 arranques (media con penalizaciones):

| Política | Oficial | Finalizaciones | Mediana en éxitos | Media con penalizaciones |
|---|---:|---:|---:|---:|
| rumezhak | 4,755 s | 1.017/1.024 | 7,590 s | 7,611 s |
| HlibPlakhtii | 4,770 s | 1.017/1.024 | 7,590 s | 7,611 s |
| cagataydev (Lights Out) | 5,196 s | 1.018/1.024 | 7,630 s | 7,698 s |
| GinDuck | 4,753 s | 1.024/1.024 | 26,988 s | 27,032 s |
| alinalabaz | 4,752 s | 0/1.024 | — | 40,000 s |
| jrubiosainz | 4,753 s | 0/1.024 | — | 40,000 s |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo se distribuye como `policy.onnx` y el tamaño del repositorio es de 0,0 GB, lo que sugiere un grafo muy pequeño, pero no se especifica el consumo de memoria.
- GPU recomendadas: no disponible. La card menciona ejecución en Apple silicon y en Linux x86-64, pero no detalla GPU concretas.
- Cabe en GPU de consumo: no disponible. Por el tamaño del repositorio (0,0 GB) es probable que sí, pero no se confirma en la información proporcionada.
- Opciones de despliegue: el runner de la MicroDuck Arena (versión 5) y, por el formato, ONNX Runtime. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La card reporta tiempos de carrera (5,196 s oficial, 7,473 s de media en 128 arranques), pero no latencia por paso ni throughput.

## Comparativa con modelos similares

La comparativa natural es con otras políticas de la MicroDuck Arena, ya que no existen modelos de lenguaje comparables en la información disponible.

| Modelo | Tipo | Puntuación oficial | Finalizaciones (1.024 arranques) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Lights Out (cagataydev) | Política ONNX | 5,196 s | 1.018/1.024 | no disponible | Hugging Face |
| Blackout (cagataydev) | Política ONNX | 5,698 s | no disponible | no disponible | Hugging Face |
| rumezhak | Política | 4,755 s | 1.017/1.024 | no disponible | MicroDuck Arena |
| HlibPlakhtii | Política | 4,770 s | 1.017/1.024 | no disponible | MicroDuck Arena |
| GinDuck | Política | 4,753 s | 1.024/1.024 | no disponible | MicroDuck Arena |
| alinalabaz | Política | 4,752 s | 0/1.024 | no disponible | MicroDuck Arena |
| jrubiosainz | Política | 4,753 s | 0/1.024 | no disponible | MicroDuck Arena |

Lights Out obtiene una puntuación oficial peor que varias políticas (5,196 s frente a 4,752-4,770 s), pero destaca en fiabilidad: 1.018/1.024 finalizaciones frente a 0/1.024 de alinalabaz y jrubiosainz, y una media con penalizaciones de 7,698 s frente a 40,000 s de estas últimas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido. Es un riesgo relevante para producción.
- Modelo específico de simulación: la card indica explícitamente "Simulation only". No hay evidencia de transferencia a hardware físico.
- Entrenado sobre los cinco arranques estándar: la generalización a secuencias de luces no familiares se prueba, pero no se reportan métricas detalladas de ese caso en la información disponible.
- Fiabilidad de frenado limitada: en la prueba de frenado se registraron 3 capturas del gigante en 256 arranques, lo que implica una tasa de fallo no nula en esa fase.
- Dependencia del runner: la evaluación oficial solo la fija la Arena; las métricas locales (Linux, Apple silicon) pueden variar según la plataforma y la versión del runner.
- Sin datos de arquitectura ni parámetros: no se puede estimar coste computacional, memoria ni latencia a partir de la información disponible.
- Sin datos de sesgos: no aplica en el sentido habitual de modelos de lenguaje, pero no se reporta ningún análisis de sesgo ni de robustez más allá de las pruebas descritas.
- Comparación no oficial: la comparación sobre 1.024 arranques es un experimento de simulación y no afecta a los rankings de la Arena, según la propia card.

## Enlaces

- Hugging Face: https://huggingface.co/cagataydev/microduck-arena-lights-out
- Arena (resultado oficial): https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MABGRQMZR8EXY6DHBBKN
- Revisión de competición: https://huggingface.co/cagataydev/microduck-arena-lights-out/tree/d620d371914cae3369b0601735b11ae42cab6851
- Política ONNX: https://huggingface.co/cagataydev/microduck-arena-lights-out/blob/main/policy.onnx
- Manifiesto: https://huggingface.co/cagataydev/microduck-arena-lights-out/blob/main/manifest.json
- Datos de evaluación: https://huggingface.co/cagataydev/microduck-arena-lights-out/blob/main/evaluation.json
- Checksums: https://huggingface.co/cagataydev/microduck-arena-lights-out/blob/main/SHA256SUMS
- Resultados oficiales: https://huggingface.co/cagataydev/microduck-arena-lights-out/blob/main/official.json
- Comprobación frente al líder: https://huggingface.co/cagataydev/microduck-arena-lights-out/blob/main/leader-check.json
- Comprobación de campo: https://huggingface.co/cagataydev/microduck-arena-lights-out/blob/main/field-check.json
- Prueba de frenado: https://huggingface.co/cagataydev/microduck-arena-lights-out/blob/main/braking.json
- Comparación tras envío: https://huggingface.co/cagataydev/microduck-arena-lights-out/blob/main/comparison.json
- Blackout (modelo relacionado): https://huggingface.co/cagataydev/microduck-arena-blackout
- Revisión de Blackout: https://huggingface.co/cagataydev/microduck-arena-blackout/tree/76740497e200e377568c1fe588f65013e615993c
- Vídeo de vista previa: https://huggingface.co/cagataydev/microduck-arena-lights-out/resolve/main/media/preview.mp4
- Replay: https://huggingface.co/cagataydev/microduck-arena-lights-out/resolve/main/replay.mp4
- Simulación local: https://huggingface.co/cagataydev/microduck-arena-lights-out/blob/main/race.mp4
- Detalles de la película: https://huggingface.co/cagataydev/microduck-arena-lights-out/blob/main/film.json
