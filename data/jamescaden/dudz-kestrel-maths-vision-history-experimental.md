# jamescaden/DudZ-Kestrel-Maths-Vision-History-Experimental

## Resumen

DudZ-Kestrel-Maths-Vision-History-Experimental es un repositorio de archivo de investigación publicado por el autor jamescaden (DudZ) en Hugging Face. No contiene un modelo unificado, sino los pesos y adaptadores correspondientes a versiones históricas anteriores (0.4, 0.4.1, 0.5, 0.6 y 0.6.1) de los componentes de lectura matemática y geométrica del proyecto Kestrel Maths Vision. La versión vigente del sistema completo es la 0.6.3, publicada en un repositorio separado.

El repositorio reúne dos componentes diferenciados: un adaptador opcional GGUF para el trazado de diagramas geométricos sobre la línea Qwen3-VL-2B, y un fichero `paper.npz` con los pesos del reconocedor de fórmulas manuscritas y su vocabulario de símbolos. El tamaño total del repositorio es de 0,0 GB en el momento de la consulta y no declara pipeline ni idiomas.

Su relevancia es limitada y de carácter estrictamente arqueológico: sirve para reproducir resultados experimentales previos, no para aplicaciones nuevas. La propia model card advierte de que las aplicaciones históricas correspondientes no están incluidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (dos componentes distintos: adaptador GGUF sobre Qwen3-VL-2B en la línea 0.4/0.4.1 y reconocedor de escritura manuscrita en `paper.npz` en 0.6/0.6.1) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (adaptador `geometry-reader.gguf`); NPZ sin cuantizar (`paper.npz`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (los componentes externos mantienen sus propias licencias) |
| Formato de pesos | GGUF y NPZ |

## Arquitectura y entrenamiento

El componente de geometría es un adaptador opcional entrenado sobre diagramas para la línea 0.4/0.4.1 del lector de trayectoria Qwen, con base en Qwen3-VL-2B-Instruct (revisión `52d6c8ffea26cc873ac5ad116f8631268d7eb503`). Es incompatible con los lectores posteriores basados en Liquid. El componente de fórmulas es un reconocedor de escritura manuscrita independiente, construido para las versiones 0.6 y 0.6.1, cuyos pesos se almacenan en `paper.npz` junto con el vocabulario de símbolos.

El material de entrenamiento incluye recortes numéricos de fórmulas de hojas de trabajo de WindyVerse (Handwritten Latex Datasets, revisión `7c4c1d3362eeadb523410b44dcb6a84706654c3a`) y, para el adaptador geométrico, diagramas de entrenamiento vinculados a Inter-GPS y Geometry3K. No se especifica el número de tokens, la composición exacta del dataset ni si se empleó RLHF, DPO u otras técnicas de alineación. Tampoco se detallan innovaciones de decodificación o mecanismos de atención.

## Capacidades

- Reconocimiento de diagramas geométricos: el adaptador GGUF permite procesar diagramas en el camino de diagramas del lector basado en Qwen3-VL-2B.
- Reconocimiento de fórmulas manuscritas: el reconocedor de 0.6/0.6.1 transcribe fórmulas numéricas escaneadas mediante un vocabulario de símbolos propio.
- Reconstrucción de problemas de texto: los resultados de sistema incluyen repetición de problemas verbales.
- Interpretación de gráficas: la evaluación histórica cubre tareas de gráficas.
- Lectura de fórmulas con extensión: se evalúa también una repetición de fórmulas de mayor longitud.
- Uso como archivo de investigación: únicamente admitido para reproducir las versiones históricas.

## Casos de uso

- Reproducción de resultados experimentales: permite volver a ejecutar las evaluaciones históricas de las versiones 0.4 a 0.6.1 con los pesos exactos referenciados y comprobar los SHA-256 de `version-files.json`.
- Auditoría de regresiones: permite contrastar las métricas de 0.5, 0.6 y 0.6.1 frente a 0.6.3 y aislar qué cambios en el lector afectaron a cada tarea.
- Investigación en reconocimiento de escritura manuscrita matemática: `paper.npz` incluye pesos y vocabulario de símbolos reutilizables para experimentos de OCR matemático.
- Desarrollo de adaptadores geométricos: el GGUF sirve como referencia para estudiar cómo un adaptador sobre Qwen3-VL-2B maneja figuras; es relevante por su incompatibilidad documentada con lectores Liquid posteriores.
- Trazabilidad de datasets: permite verificar con los checksums y las revisiones citadas qué material de WindyVerse, Geometry3K e Inter-GPS se usó en el entrenamiento.
- Validación de reproducibilidad en entornos de investigación: el repositorio incluye `SHA256SUMS.txt` y `NOTICE`/`LICENSE` para preservar la integridad de una copia aislada.

## Benchmarks y rendimiento

La model card incluye resultados a nivel de sistema completo, no atribuibles a un fichero de pesos individual:

| Tarea | 0.5 manual | 0.6 automatic | 0.6.1 automatic |
|---|---:|---:|---:|
| Repetición de diagramas | 54/115 | 102/115 | 102/115 |
| Repetición de fórmulas escaneadas | 800/1.190 | 1.132/1.190 | 1.132/1.190 |
| Repetición de gráficas | 174/240 | 174/240 | 199/240 |
| Repetición de problemas verbales | 123/240 | 123/240 | 220/240 |
| Repetición de fórmulas largas | 137/240 | 151/240 | 151/240 |
| Gráficas nuevas | 100/128 | 99/128 | 107/128 |
| Problemas verbales nuevos | 68/128 | 68/128 | 117/128 |

Las cinco primeras filas reutilizan preguntas anteriores; el material de entrenamiento y evaluación está excluido. No se han publicado benchmarks externos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; la model card no declara tamaño de parámetros y la plataforma advierte de que el alcance del recuento no está verificado.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no se puede determinar sin conocer el tamaño del adaptador ni del reconocedor.
- Opciones de despliegue: el adaptador GGUF es compatible con el lector basado en Qwen3-VL-2B; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. `paper.npz` requiere el código de inferencia histórico.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DudZ-Kestrel-Maths-Vision-History-Experimental | Archivo de adaptadores y pesos históricos | No disponible | Ver tabla de benchmarks del sistema | Apache 2.0 (componentes externos con licencia propia) | Público en Hugging Face |
| Qwen3-VL-2B-Instruct-GGUF | Modelo base multimodal | No disponible | No disponible | Ver repositorio de Qwen | Público |
| Kestrel Maths Vision 0.6.3 | Versión vigente del sistema completo | No disponible | No disponible en esta ficha | Ver repositorio | Público |

No se dispone de comparativas con modelos de reconocimiento de escritura manuscrita especializados.

## Limitaciones y advertencias

- Es un archivo de investigación, no un modelo listo para producción: la model card declara explícitamente `inference: false`.
- No incluye las aplicaciones históricas que acompañaban a estos pesos; no es posible reproducir el selector de modo, el preprocesamiento ni la validación de respuestas.
- El adaptador GGUF de 0.4/0.4.1 es incompatible con los lectores basados en Liquid y requiere el lector basado en Qwen3-VL-2B.
- `paper.npz` de este repositorio corresponde a 0.6/0.6.1; la versión 0.6.3 del mismo fichero tiene un contenido distinto que no debe confundirse con el presente.
- Los resultados de benchmark miden sistemas completos y no permiten atribuir mejoras a un fichero individual.
- Hay que conservar la licencia Apache en los ficheros y respetar las licencias propias de los componentes externos (Qwen3-VL, Inter-GPS, Geometry3K, WindyVerse).
- Riesgo de alucinación, sesgos y cobertura idiomática: no disponibles.
- Uso comercial: la licencia Apache 2.0 lo permitiría, pero el estado experimental y la ausencia de código de inferencia emparejado desaconsejan su uso en producción.

## Enlaces

- Hugging Face (repositorio): https://huggingface.co/jamescaden/DudZ-Kestrel-Maths-Vision-History-Experimental
- Versión vigente 0.6.3: https://huggingface.co/jamescaden/Kestrel-Maths-Vision-0.6.3
- Qwen3-VL-2B-Instruct-GGUF: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct-GGUF/tree/52d6c8ffea26cc873ac5ad116f8631268d7eb503
- Inter-GPS: https://github.com/lupantech/InterGPS
- Geometry3K: https://huggingface.co/datasets/hiyouga/geometry3k
- WindyVerse Handwritten Latex Datasets: https://huggingface.co/datasets/WindyVerse/Handwritten-Latex-Datasets/tree/7c4c1d3362eeadb523410b44dcb6a84706654c3a
- Ficheros del repositorio: `geometry-reader.gguf`, `paper.npz`, `version-files.json`, `SHA256SUMS.txt`, `NOTICE`, `LICENSE`
