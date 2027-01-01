# luca-hf-nn/MedleyVox

## Resumen

MedleyVox es un modelo de separación de fuentes de audio orientado específicamente a la separación de voces cantadas múltiples: dúos, unísonos y agrupaciones con cualquier número de voces solistas presentes en una misma pista. Lo publica en Hugging Face el usuario `luca-hf-nn` bajo el identificador `luca-hf-nn/MedleyVox`, y la model card atribuye su desarrollo a Carson Evans, con el repositorio de código en GitHub (`CBeast25/MedleyVox`) y el artículo asociado en arXiv (2211.07302).

El modelo se distribuye como un repositorio de 7,2 GB con pesos en el formato de la librería `asteroid`, un framework especializado en separación de audio. Frente a los sistemas clásicos de separación voz-instrumental (que asumen una única fuente vocal), MedleyVox aborda el problema menos resuelto de separar varias voces simultáneas entre sí, una tarea relevante para remezclas, karaoke, transcripción musical, análisis de armonía vocal y producción de audio.

La ficha se apoya únicamente en la información disponible en Hugging Face y en la model card; el autor no ha publicado la mayoría de los detalles técnicos (arquitectura exacta, número de parámetros, datos de entrenamiento y métricas), que se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de separación de audio empaquetado para la librería `asteroid`; arquitectura interna no especificada en la model card) |
| Parametros totales | No disponible (tamaño del repositorio: 7,2 GB) |
| Parametros activos | No disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | No aplica / no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el modelo opera sobre audio; la model card no lista idiomas) |
| Licencia | Creative Commons Attribution 4.0 (CC-BY-4.0) |
| Formato de pesos | Pesos para la librería `asteroid` (formato exacto de fichero no especificado) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo: no se especifica si se trata de una red tipo U-Net, un transformer de audio, un modelo híbrido o una combinación de extractores de características con máscaras de separación. El único dato estructural disponible es que los pesos están empaquetados para `asteroid`, lo que implica un pipeline de separación de fuentes por máscaras sobre representaciones tiempo-frecuencia o formas de onda. El tamaño del repositorio (7,2 GB) sugiere un modelo considerable, pero no permite derivar el número de parámetros con fiabilidad.

Tampoco hay información sobre datos de entrenamiento (número de horas de audio, composición del dataset, fuentes musicales, procesos de aumento de datos), régimen de entrenamiento (precisión, hiperparámetros, hardware) ni si hubo etapas de ajuste fino o evaluación con métricas objetivas como SDR, SIR o SAR. La model card incluye múltiples secciones marcadas como "More Information Needed", incluidas las de datos de entrenamiento, preprocesado y evaluación.

## Capacidades

- Separación de voces múltiples en una pista de audio: dúos, unísonos y agrupaciones con un número arbitrario de voces cantadas.
- Separación de fuentes de audio en general dentro del ecosistema `asteroid` (el modelo se integra en los pipelines de esa librería).
- Uso directo sobre pistas musicales mixtas para aislar voces individuales.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes, modo thinking ni audio-texto.
- No se documenta soporte multilingüe ni procesamiento de lengua natural.
- No se documenta soporte para audio no musical (voz hablada, ruido ambiental) más allá de la aplicación genérica de separación de fuentes.

## Casos de uso

- Remezcla y producción musical: aplicar el modelo sobre una mezcla para extraer las voces solistas por separado y rebalancearlas, procesarlas con efectos individuales o crear versiones alternativas de la mezcla.
- Karaoke y pistas de acompañamiento: aislar las voces principales para generar pistas instrumentales o versiones con coros reducidos, algo que los separadores voz/instrumento convencionales no resuelven bien cuando hay varias voces.
- Transcripción musical y extracción de partituras: obtener voces separadas antes de pasar por un sistema de transcripción (pitch tracking, transcripción polifónica), reduciendo la confusión entre líneas vocales superpuestas.
- Análisis musicológico y de armonía vocal: estudiar arreglos corales, doblajes y unísonos separando cada línea para analizar intervalos, entradas y movimientos de voz.
- Restauración y archivo de grabaciones: recuperar o aislar voces individuales en grabaciones históricas o en directos donde varias voces comparten micrófono.
- Investigación en separación de fuentes: servir como modelo de referencia o baseline para experimentos sobre separación de voces múltiples, dado que el proyecto MedleyVox se asocia a un conjunto de evaluación específico para esta tarea.
- Creación de datasets etiquetados: usar las salidas del modelo para preanotar o enriquecer corpus de audio con pistas vocales separadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas objetivas (SDR, SIR, SAR, SI-SDR ni similares) ni comparaciones con otros sistemas de separación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El repositorio ocupa 7,2 GB, por lo que, como referencia orientativa, cargar los pesos completos en memoria requeriría del orden de esa cifra de VRAM o memoria de sistema, dependiendo del formato y de la precisión empleada.
- GPU recomendadas: no disponibles. No se indica hardware de entrenamiento ni de inferencia.
- Cabe en GPU de consumo: no disponible; no se puede confirmar sin conocer el número de parámetros y el formato de los pesos. Un repositorio de 7,2 GB es manejable en GPUs de consumo con 16-24 GB si la inferencia se hace por etapas o con precisión reducida, pero es una estimación no verificada.
- Opciones de despliegue: integración con la librería `asteroid` (Python/PyTorch). No se documentan exportaciones a ONNX, TensorRT, GGUF ni despliegue con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje, no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MedleyVox | Separación de voces múltiples (audio) | No disponible | No aplica | No disponible | CC-BY-4.0 | Hugging Face (`luca-hf-nn/MedleyVox`), código en GitHub |
| Demucs (Meta) | Separación voz/instrumentos | No disponible en esta ficha | No aplica | No disponible en esta ficha | MIT (según proyecto original) | Repositorio público |
| Spleeter (Deezer) | Separación 2/4/5 stems | No disponible en esta ficha | No aplica | No disponible en esta ficha | MIT (según proyecto original) | Repositorio público |

Nota: los datos de los modelos comparables no proceden de la información proporcionada para esta ficha y deben verificarse en sus fuentes originales; la comparación es únicamente cualitativa en cuanto a categoría de tarea (Demucs y Spleeter no están diseñados específicamente para separar varias voces entre sí).

## Limitaciones y advertencias

- La model card está incompleta: las secciones de uso directo, uso fuera de alcance, sesgos, riesgos, limitaciones, datos de entrenamiento y evaluación aparecen como "More Information Needed".
- No hay métricas publicadas que permitan estimar la calidad de la separación (SDR/SIR/SAR) ni el comportamiento en condiciones reales (mezclas densas, reverberación, directos).
- No se documentan sesgos conocidos, pero al ser un modelo entrenado sobre audio musical, su rendimiento puede degradarse con géneros, idiomas, técnicas vocales o calidades de grabación poco representadas en los datos de entrenamiento (composición desconocida).
- No se especifica el dominio de audio soportado (música occidental, coros, voces masculinas/femeninas, rangos, número máximo de voces simultáneas).
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero exige citar adecuadamente al autor y la fuente; conviene revisar los términos exactos antes de integrarlo en productos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (2026-12-31), por lo que no hay evidencia pública de uso ni de validación por terceros.
- El pipeline de Hugging Face no está definido, lo que dificulta el uso con las utilidades estándar de `transformers`; es necesario emplear `asteroid`.
- No hay información sobre el impacto ambiental ni sobre el hardware utilizado en el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luca-hf-nn/MedleyVox
- Repositorio GitHub: https://github.com/CBeast25/MedleyVox
- Artículo (paper): https://arxiv.org/abs/2211.07302
- Demo con muestras de audio: https://catnip-leaf-c6a.notion.site/Audio-Samples-of-MedleyVox-An-Evaluation-Dataset-for-Multiple-Singing-Voices-Separation-30074b2c88d24f46b68d9293f6095962
- Referencia metodológica citada en la model card (impacto ambiental): https://arxiv.org/abs/1910.09700
- Contacto: carson.evans@colostate.edu
