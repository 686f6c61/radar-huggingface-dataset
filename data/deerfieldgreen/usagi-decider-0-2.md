# deerfieldgreen/usagi-decider-0.2

## Resumen

Usagi Decider v0.2 es un modelo de decisión de tipo "system-1" desarrollado por deerfieldgreen. Se trata de un encoder ligero que codifica un estado de decisión una sola vez y responde a tres tipos de preguntas tipadas: elección binaria (sí/no), elección múltiple (con puntuación de opciones equivariante a permutaciones) y puntuación ordinal (mediante un cabezal de enlace acumulativo). No es un modelo generativo de lenguaje, sino un clasificador especializado en la toma de decisiones estructuradas.

La arquitectura combina un tronco transformer encoder-only con atención cruzada ligera y tres cabezales especializados. El modelo soporta objetivos suaves (soft targets), calibración de temperatura post-hoc por cabezal y puntuación de opciones equivariante a permutaciones, lo que garantiza que el orden de las opciones no altere las probabilidades de elección.

El modelo se entrenó sobre el conjunto de datos `LocalLLaMA/typed-decisions`, compuesto por decisiones humanas tipadas reales. Es relevante para quienes necesitan un componente de decisión determinista y calibrado dentro de pipelines más amplios, en lugar de depender de un LLM generativo para tareas de clasificación y elección estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only con tronco de atención cruzada ligera y tres cabezales especializados (binario, elección múltiple, ordinal) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` + `config.json` (PyTorch) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-only diseñado para codificar un estado de decisión una única vez y reutilizar esa representación para tres cabezales especializados: un cabezal de elección binaria (sí/no), un cabezal de puntuación de opciones equivariante a permutaciones para elección múltiple, y un cabezal ordinal de enlace acumulativo (cumulative-link) para puntuaciones ordenadas. El tronco incorpora atención cruzada ligera. Entre las innovaciones técnicas destacan el soporte de objetivos suaves (soft targets) durante el entrenamiento, la calibración de temperatura post-hoc por cada cabezal y la equivarianza a permutaciones en la puntuación de opciones.

El entrenamiento se realizó sobre el conjunto `LocalLLaMA/typed-decisions`, compuesto por decisiones humanas tipadas reales, con una partición de 1.080 ejemplos de entrenamiento, 120 de validación y 400 de test. El comando de entrenamiento documentado usa `answerdotai/ModernBERT-base` como backbone, precisión bf16, 3 épocas y tamaño de lote 8. No se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de su origen.

## Capacidades

- Clasificación binaria (sí/no) mediante cabezal de elección binaria.
- Elección múltiple con puntuación de opciones equivariante a permutaciones (el orden de las opciones no altera las probabilidades).
- Puntuación ordinal mediante cabezal de enlace acumulativo.
- Soporte de objetivos suaves (soft targets) para entrenamiento y calibración.
- Calibración de temperatura post-hoc por cabezal para mejorar la calibración de probabilidades.
- Codificación única del estado de decisión reutilizada por los tres cabezales.
- No soporta generación de texto, tool calling, agentes ni capacidades multimodales.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Moderación de contenido binaria: el cabezal sí/no permite clasificar textos como aptos o no aptos, con probabilidades calibradas por temperatura para fijar umbrales de decisión.
- Enrutamiento de consultas: dado un estado de decisión y un conjunto de opciones (por ejemplo, departamentos de atención al cliente), el cabezal de elección múltiple selecciona la ruta adecuada independientemente del orden en que se presenten las opciones.
- Puntuación de satisfacción ordinal: el cabezal ordinal permite asignar niveles ordenados (por ejemplo, muy bajo, bajo, medio, alto, muy alto) a partir de un texto, útil en encuestas y análisis de sentimiento graduado.
- Clasificación de riesgo en pipelines de decisión: integrado como componente determinista que codifica el estado una vez y emite una decisión calibrada, reduciendo la dependencia de LLM generativos para tareas de clasificación.
- Evaluación de preferencias humanas: entrenado sobre decisiones humanas tipadas, puede usarse para modelar elecciones binarias o múltiples en estudios de preferencia con opciones permutables.
- Filtrado previo en sistemas de recomendación: el cabezal binario puede descartar candidatos antes de un ranking más costoso, aprovechando la codificación única del estado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el tamaño del repositorio es de 0,8 GB, lo que sugiere que cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no disponible; por el tamaño del checkpoint (0,8 GB) es probable que funcione en GPUs consumer como RTX 3060, RTX 4060 o superiores, así como en A100/H100 para despliegues por lotes.
- Cabe en GPU consumer: sí, con alta probabilidad dado el tamaño del repositorio.
- Opciones de despliegue: librería `transformers` (PyTorch); el modelo es compatible con endpoints. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de benchmarks ni de modelos comparables de la misma categoría (modelos de decisión encoder-only con cabezales tipados) en la información disponible.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües documentadas.
- No es un modelo generativo: no puede producir texto libre, código ni razonamiento multi-paso.
- El conjunto de entrenamiento es pequeño (1.080 ejemplos de entrenamiento, 400 de test), lo que limita la generalización a dominios no representados.
- No se documentan sesgos conocidos, pero al entrenarse sobre decisiones humanas tipadas puede heredar sesgos presentes en esos datos.
- Riesgo de alucinación no aplica en el sentido generativo, pero las probabilidades de los cabezales pueden estar mal calibradas fuera de la distribución de entrenamiento; se recomienda validar la calibración por temperatura en datos propios.
- La licencia MIT permite uso comercial sin restricciones documentadas, pero conviene verificar los términos del dataset de origen (`LocalLLaMA/typed-decisions`).
- No se documentan requisitos de contexto ni límites de longitud de entrada; deben validarse empíricamente antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/deerfieldgreen/usagi-decider-0.2
- Dataset de entrenamiento: `LocalLLaMA/typed-decisions` (referenciado en la model card)
- Backbone: https://huggingface.co/answerdotai/ModernBERT-base
