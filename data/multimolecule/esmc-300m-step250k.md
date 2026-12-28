# multimolecule/esmc-300m-step250k

## Resumen

multimolecule/esmc-300m-step250k es un checkpoint intermedio de 300 millones de parámetros de ESM Cambrian (ESMC), un modelo de lenguaje de proteínas encoder-only entrenado con un objetivo de modelado de lenguaje enmascarado (MLM) sobre secuencias de aminoácidos. El modelo original procede de Biohub (antes EvolutionaryScale) y esta ficha es una reimplementación no oficial publicada por el equipo de MultiMolecule, que ha verificado que las representaciones intermedias coinciden con las de la implementación original.

El modelo cuenta con 332.945.317 parámetros en pesos y una ventana de contexto suficiente para secuencias típicas de proteínas (no se especifica la longitud máxima en la model card). Su utilidad principal es la inferencia de residuos enmascarados y la extracción de representaciones para tareas de biología computacional, como predicción de estructura, mutaciones o clasificación funcional.

Es relevante ahora porque forma parte del estudio de escalado de ESMC, que publica 14 checkpoints en distintos pasos de entrenamiento (250k, 500k, 750k, 1000k, 1500k) para modelos de 300M, 600M y 6B, permitiendo analizar curvas de escalado y comparar el rendimiento de la arquitectura a lo largo del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only para modelado de lenguaje enmascarado (ESMC) |
| Parametros totales | 332.945.317 (metadatos Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de secuencias de proteínas, no de texto natural) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

ESMC es un modelo encoder-only de tipo transformer, orientado a aprender representaciones de proteínas prediciendo tokens de aminoácidos enmascarados a partir del contexto de la secuencia. El modelo se entrena de forma auto-supervisada sobre miles de millones de secuencias de proteínas, sin supervisión humana ni RLHF/DPO, ya que la señal de aprendizaje es la reconstrucción de residuos enmascarados.

Este checkpoint concreto corresponde al paso 250.000 del estudio de escalado, y se apoya en el modelo base biohub/ESMC-300M-step250k. Los datasets utilizados en la reimplementación de MultiMolecule son multimolecule/uniref, multimolecule/mgnify y multimolecule/jgi. La model card indica que las representaciones intermedias producidas por esta implementación son idénticas a las de la implementación original. No se dispone en la información proporcionada de detalles sobre el número exacto de tokens de entrenamiento, composición del dataset ni innovaciones técnicas adicionales.

## Capacidades

- Inferencia de residuos enmascarados (fill-mask) sobre secuencias de proteínas, prediciendo el aminoácido más probable en posiciones ocultas.
- Extracción de representaciones (embeddings) de secuencias y residuos, útiles como características para tareas downstream.
- Procesamiento de secuencias de proteínas representadas con el vocabulario de aminoácidos y tokens especiales del modelo (incluido el token de máscara `<mask>`).
- Aplicación a secuencias de organismos y virus variados, como muestran los ejemplos de la model card (proteína priónica, interleucina 10, Zaire ebolavirus, SARS coronavirus, insulina, inhibidor de quinasas dependiente de ciclinas 2A y E6 del papilomavirus humano tipo 16).
- No es un modelo de generación de texto, ni admite tool calling, ni razonamiento multi-paso, ni capacidades de visión o audio.

## Casos de uso

- Predicción de sitios funcionales: el modelo permite enmascarar un residuo y obtener una distribución de probabilidad sobre aminoácidos alternativos, lo que se usa para detectar posiciones evolutivamente conservadas o críticas.
- Priorización de variantes genéticas: al comparar puntuaciones de secuencias mutadas y wild-type se pueden priorizar variantes con efecto fenotípico probable.
- Extracción de embeddings para clasificación: las representaciones de secuencia y residuo sirven de entrada a modelos supervisados para clasificar familias de proteínas o localización subcelular.
- Ingeniería de proteínas asistida: el modelo ayuda a generar y puntuar candidatos mutados en diseño racional de proteínas, al estimar la probabilidad de cada sustitución.
- Búsqueda de homólogos y detección de patrones: las secuencias de los ejemplos (coronavirus, ebolavirus, papilomavirus) muestran su aplicabilidad para analizar proteínas víricas y estudiar regiones conservadas.
- Análisis de checkpoints para investigación de escalado: al ser un paso intermedio del estudio de escalado de ESMC, permite investigar cómo evolucionan las representaciones y el rendimiento con más pasos de entrenamiento (comparando con checkpoints de 250k a 1500k).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 332,9 millones de parámetros, en precisión de 16 bits se situaría en torno a 0,7 GB de pesos, más memoria para activaciones y secuencia.
- GPU recomendadas: no se indica en la información proporcionada.
- Cabe en GPU de consumo: por tamaño de parámetros (332,9 millones), el modelo es compatible con GPUs de consumo, aunque no se especifican modelos concretos.
- Opciones de despliegue: librería multimolecule y pipeline de Hugging Face `fill-mask`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas con otros modelos en la información proporcionada. Como referencia dentro de la propia familia, la model card lista las variantes multimolecule/esmc-6b (6B), multimolecule/esmc-600m (600M) y multimolecule/esmc-300m (300M), además de los checkpoints del estudio de escalado por paso de entrenamiento.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| multimolecule/esmc-300m-step250k | 332.945.317 | No disponible | AGPL-3.0 | Hugging Face (multimolecule) |
| multimolecule/esmc-300m | 300M (según model card) | No disponible | AGPL-3.0 | Hugging Face (multimolecule) |
| multimolecule/esmc-600m | 600M (según model card) | No disponible | AGPL-3.0 | Hugging Face (multimolecule) |
| multimolecule/esmc-6b | 6B (según model card) | No disponible | AGPL-3.0 | Hugging Face (multimolecule) |

## Limitaciones y advertencias

- Es una implementación no oficial: la model card aclara que el equipo que publicó ESMC no escribió esta ficha, sino el equipo de MultiMolecule.
- Licencia AGPL-3.0: impone obligaciones importantes para uso comercial y distribución de derivados, que conviene revisar antes de integrar el modelo en productos.
- Es un checkpoint intermedio (paso 250k), con pesos distintos al modelo esmc-300m final y a los checkpoints de 1500k pasos de 300M y 600M según la model card.
- Al ser un modelo de modelado de lenguaje enmascarado sobre proteínas, no es un modelo de texto general y no soporta idiomas naturales.
- No se han publicado métricas de benchmarks ni información sobre sesgos o tasa de alucinación en la información disponible.
- La longitud máxima de contexto y las cuantizaciones soportadas no están documentadas, lo que limita la planificación de despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/multimolecule/esmc-300m-step250k
- Paper de ESMC: https://doi.org/10.64898/2026.06.03.729735
- Repositorio oficial de ESMC: https://github.com/Biohub/esm
- Variante 6B: https://huggingface.co/multimolecule/esmc-6b
- Variante 600M: https://huggingface.co/multimolecule/esmc-600m
- Variante 300M: https://huggingface.co/multimolecule/esmc-300m
- Checkpoints del estudio de escalado: https://huggingface.co/multimolecule/esmc-6b-step250k, https://huggingface.co/multimolecule/esmc-6b-step500k, https://huggingface.co/multimolecule/esmc-6b-step750k, https://huggingface.co/multimolecule/esmc-6b-step1000k
