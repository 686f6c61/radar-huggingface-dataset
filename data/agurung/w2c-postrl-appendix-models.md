# agurung/w2c-postrl-appendix-models

## Resumen

`agurung/w2c-postrl-appendix-models` es un repositorio de pesos publicado por el usuario agurung que contiene 66 checkpoints completos de modelos post-entrenamiento con RL (refuerzo por aprendizaje) que respaldan las tablas del apéndice de un artículo de investigación no identificado en la información disponible. Los checkpoints corresponden a dos familias base: Qwen3-4B-Instruct-2507 y Nemotron, según indica la model card. El repositorio se publicó el 9 de diciembre de 2026 con el objetivo explícito de preservar estos pesos antes de que el almacenamiento del clúster EAI que los alojaba fuese borrado.

No se trata de un modelo único entrenado para uso general, sino de una colección de artefactos de investigación: cada carpeta contiene un modelo completo fusionado (merged) en el checkpoint que la regla de selección del artículo eligió, acompañado de un fichero `SOURCE.json` con las filas del artículo que respalda, la familia de evaluación y el sha256 registrado en el momento de la selección, además de un `MANIFEST.json` que los lista todos. El tamaño del repositorio es de 558,7 GB, coherente con 66 checkpoints completos de modelos de 4B parámetros en precisión alta.

La relevancia de este repositorio es fundamentalmente de reproducibilidad científica: permite a terceros verificar los resultados post-RL reportados en el apéndice del artículo, algo que no era posible antes de su publicación. No hay información sobre licencia, idiomas, pipeline ni métricas de rendimiento en los datos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelos base citados: Qwen3-4B-Instruct-2507 y Nemotron) |
| Parametros totales | no disponible (los modelos base Qwen3 son de 4B; Nemotron sin especificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (según tags del repositorio) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de los checkpoints. Se sabe que cada carpeta contiene un modelo completo fusionado a partir de un modelo base (Qwen3-4B-Instruct-2507 o Nemotron) tras un proceso de aprendizaje por refuerzo (RL) cuyo diseño, hiperparámetros y datos de entrenamiento no se describen en la model card. El artículo de referencia (cuyas tablas del apéndice respaldan estos checkpoints) no se identifica por título ni por enlace en la información proporcionada.

El proceso de selección de checkpoints se describe como una "regla de selección" definida en el artículo, y cada `SOURCE.json` registra la familia de evaluación y el hash sha256 en el momento de la selección, lo que permite auditar la integridad y trazabilidad de cada checkpoint respecto a las filas de resultados publicadas. Los adaptadores de estudiante asociados se alojan por separado en el repositorio de dataset `agurung/eaiexp-w2c-rl`.

## Capacidades

- No se documentan capacidades específicas en la información disponible.
- Al estar basados en Qwen3-4B-Instruct-2507 y Nemotron, cabe esperar las capacidades propias de esos modelos base (generación de texto, instrucciones, posible razonamiento), pero no se confirma en la model card.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modos especiales (thinking, visión, audio): no disponible.

## Casos de uso

- Reproducción de resultados de investigación: cargar cada checkpoint y ejecutar la familia de evaluación indicada en su `SOURCE.json` para verificar las cifras de las tablas post-RL del artículo.
- Auditoría de integridad: comprobar el sha256 registrado en cada `SOURCE.json` contra los pesos descargados para garantizar que el checkpoint evaluado es el mismo que se usó en el artículo.
- Análisis de dinámica de RL: comparar checkpoints intermedios de una misma ejecución para estudiar cómo evoluciona el comportamiento del modelo a lo largo del entrenamiento por refuerzo.
- Estudio de reglas de selección de checkpoints: evaluar si la regla de selección del artículo generaliza a otras familias de evaluación o a otros modelos base.
- Punto de partida para fine-tuning posterior: usar un checkpoint post-RL como inicialización para experimentos propios, siempre que la licencia del modelo base lo permita (no confirmada aquí).
- Docencia y formación: emplear la colección como ejemplo práctico de artefactos de reproducibilidad en publicaciones de aprendizaje por refuerzo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que estos checkpoints respaldan las tablas `paper_b_postrl`, `paper_b_regimerl` y `paper_b_n3postrl` del artículo, pero no incluye las cifras.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; para un modelo de 4B parámetros en fp16 se necesitan aproximadamente 8 GB solo para pesos, más memoria para el contexto y el runtime.
- GPU recomendadas: no disponibles; por tamaño, una RTX 4090 (24 GB) o A100/H100 serían suficientes para un 4B en fp16, pero no se confirma.
- Cabe en GPU de consumo: probablemente sí para los checkpoints Qwen3-4B en cuantización, pero no confirmado.
- Opciones de despliegue: no documentadas (vLLM, llama.cpp, Ollama, TGI no se mencionan).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican en la información modelos comparables de la misma categoría (colecciones de checkpoints post-RL para reproducibilidad) ni se aportan datos de rendimiento que permitan una comparación con alternativas.

## Limitaciones y advertencias

- No es un modelo listo para producción: es una colección de artefactos de investigación sin model card de uso, sin pipeline declarado y sin documentación de comportamiento.
- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; además, la licencia de los modelos base (Qwen3 y Nemotron) condiciona cualquier uso derivado.
- Idiomas y contexto no documentados: no se puede garantizar el soporte multilingüe ni la ventana de contexto efectiva.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible; al ser checkpoints post-RL sin evaluación de seguridad publicada, no hay garantías.
- Tamaño del repositorio (558,7 GB): la descarga completa es costosa en almacenamiento y ancho de banda; conviene descargar solo las carpetas necesarias.
- Trazabilidad dependiente de los ficheros `SOURCE.json` y `MANIFEST.json`: sin ellos, la correspondencia entre checkpoint y fila del artículo se pierde.
- Fecha de creación futura (2026-12-09) y cero descargas: repositorio recién publicado y sin validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/agurung/w2c-postrl-appendix-models
- Repositorio de adaptadores de estudiante (dataset): https://huggingface.co/datasets/agurung/eaiexp-w2c-rl
- Artículo de referencia: no disponible
- Paper, blog, repositorio de código o demo: no disponibles
