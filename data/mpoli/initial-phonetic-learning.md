# mpoli/initial-phonetic-learning

## Resumen

`mpoli/initial-phonetic-learning` es una colección de checkpoints de investigación publicada por Maureen de Seyssel y colaboradores (Poli, Schatz, Dupoux y Lavechin) para reproducir el estudio "Modeling the initial state of early phonetic learning in infants" (Language Development Research, 2025). No es un modelo de lenguaje generativo: son modelos acústicos entrenados con Predictive Coding (CPC, Contrastive Predictive Coding) para simular cómo un bebé aprende representaciones fonéticas a partir de audio sin supervisión.

El repositorio contiene 501 checkpoints organizados por condición experimental, que combinan distintas fases de preentrenamiento (sonidos ambientales, habla multilingüe, inglés o japonés) con fases de desarrollo sobre 1, 2, 4, 20, 100 o 500 horas de inglés americano o japonés. El objetivo científico es aislar qué parte del aprendizaje fonético temprano depende de la experiencia lingüística y qué parte de sesgos o estados iniciales previos al lenguaje.

El modelo es relevante para investigadores en adquisición del lenguaje, psicolingüística computacional y aprendizaje autosupervisado de representaciones de habla. Con 140,2 GB de pesos en formato PyTorch (`.pt`), está pensado para análisis offline y experimentos controlados, no para despliegue en producción. Su licencia MIT permite reutilización académica y comercial del código y los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CPC (Contrastive Predictive Coding) sobre encoder convolucional de audio |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo acústico por ventanas, no secuencial de texto) |
| Tipos de cuantizacion | no disponible (solo pesos PyTorch `.pt` en fp32) |
| Idiomas soportados | bg, cs, el, en, es, et, fr, fi, hr, hu, it, ja, lt, lv, mt, pl, pt, ro, sk, sl |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (checkpoints por época) |

## Arquitectura y entrenamiento

La arquitectura es CPC (Contrastive Predictive Coding), un método autosupervisado que aprende representaciones de audio prediciendo segmentos futuros en un espacio latente. El encoder es una red convolucional que procesa ventanas de audio en bruto; el modelo se entrena sin etiquetas fonéticas, lo que lo convierte en un análogo computacional del aprendizaje estadístico temprano en bebés.

El entrenamiento se organiza en dos fases. Primero, un **preentrenamiento** opcional con 500 horas de sonidos ambientales (Animal Sound Archive y AudioSet, sin habla ni música), 500 horas de habla multilingüe de VoxPopuli en 18 lenguas no germánicas, o 500 horas de inglés o japonés. Después, una **fase de desarrollo** con entre 1 y 500 horas de inglés americano (audiolibros de LibriVox) o japonés (Corpus of Spontaneous Japanese, CSJ). Se generan 15 modelos por lengua y condición en 1, 2, 4 y 20 horas, 5 en 100 horas y 1 en 500 horas, con particiones mutuamente excluyentes para controlar la varianza.

## Capacidades

- Extracción de representaciones fonéticas autosupervisadas a partir de audio en bruto.
- Evaluación del efecto del preentrenamiento (ambiental, multilingüe, lenguas cruzadas) sobre el aprendizaje fonético posterior.
- Modelado de la curva de aprendizaje en función de las horas de exposición al habla (1 a 500 h).
- Comparación entre dos lenguas tipológicamente distintas (inglés americano y japonés).
- Reproducción de experimentos controlados de adquisición fonética temprana.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- **Investigación en adquisición del lenguaje**: usar los checkpoints `scratch_jpn-004h` frente a `eng-500h_jpn-004h` para medir cuánto del aprendizaje fonético del japonés depende de experiencia previa en otra lengua.
- **Estudios de aprendizaje autosupervisado de habla**: comparar la calidad de las representaciones CPC con preentrenamiento ambiental (`ambient-500h_null`) frente a preentrenamiento multilingüe (`multilingual-500h_null`) como estados iniciales.
- **Análisis de sesgos inductivos**: emplear el checkpoint `scratch_null` (pesos aleatorios) como línea base para aislar qué capacidades emergen solo con datos y cuáles están presentes antes del entrenamiento.
- **Reproducción de resultados publicados**: los ficheros `checkpoint_logs.json` y `checkpoint_args.json` permiten replicar exactamente las curvas de pérdida y precisión del paper.
- **Evaluación de representaciones fonéticas**: extraer embeddings de audio y entrenar sondas lineales para tareas de discriminación de fonemas o lenguas.
- **Docencia en psicolingüística computacional**: usar el conjunto como material didáctico para ilustrar experimentos factoriales con modelos de habla.
- **Punto de partida para modelos acústicos multilingües**: reutilizar los checkpoints preentrenados en 500 h como inicialización para tareas posteriores de reconocimiento o clasificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El paper asociado reporta métricas internas de precisión de validación por época en los ficheros `checkpoint_logs.json`, pero no se proporcionan cifras tipo MMLU, HumanEval o GSM8K (no aplicables a un modelo acústico).

## Requisitos de hardware

- **VRAM estimada**: no disponible con precisión; el repositorio completo ocupa 140,2 GB, pero cada checkpoint individual es sustancialmente menor. Se recomienda cargar un único `.pt` en memoria.
- **GPU recomendadas**: cualquier GPU con soporte CUDA y suficiente memoria para el checkpoint seleccionado; para inferencia de un solo modelo, una RTX 3090 o RTX 4090 es suficiente en la mayoría de casos.
- **Consumer GPU**: sí, es viable cargar checkpoints individuales en GPUs de consumo, aunque el conjunto completo no cabe en una sola máquina.
- **Opciones de despliegue**: al ser pesos PyTorch `.pt` con código en GitHub (`mxmpl/initial-phonetic-learning`), el despliegue se hace mediante scripts Python propios; no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mpoli/initial-phonetic-learning | CPC acústico | no disponible | no aplica | MIT | Hugging Face |
| wav2vec 2.0 (base) | Autosupervisado de habla | ~95 M | ventanas de audio | MIT | Hugging Face |
| HuBERT (base) | Autosupervisado de habla | ~95 M | ventanas de audio | MIT | Hugging Face |
| CPC original (van den Oord et al.) | CPC acústico | ~1-10 M | ventanas de audio | no disponible | Repos académicos |

La comparación es aproximada: los tres alternativos son modelos de representación de habla, pero solo este repositorio está diseñado específicamente para simular la adquisición fonética temprana en bebés con control experimental de horas de exposición.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde a prompts y no soporta instrucciones.
- Entrenado exclusivamente con inglés americano y japonés en la fase de desarrollo; el resto de idiomas listados corresponden al preentrenamiento multilingüe (VoxPopuli), no a evaluación supervisada.
- Riesgo de sobreajuste a las condiciones del corpus (LibriVox y CSJ) y de sesgos de dominio (audiolibros leídos frente a habla espontánea).
- Los paths absolutos dentro de los JSON (`pathDB`, `pathCheckpoint`, `load`) apuntan a un clúster externo y deben reescribirse.
- La numeración de épocas continúa entre preentrenamiento y desarrollo; hay que revisar `checkpoint_logs.json` para interpretar correctamente las curvas.
- No hay resultados de benchmarks estándar publicados en la información disponible.
- Licencia MIT permite uso comercial, pero el modelo no está pensado para aplicaciones de producción: es un artefacto de investigación.

## Enlaces

- Hugging Face: https://huggingface.co/mpoli/initial-phonetic-learning
- Paper: https://doi.org/10.34842/y89t-6q31
- Código: https://github.com/mxmpl/initial-phonetic-learning
