# deerfieldgreen/usagi-decider-0.1

## Resumen

Usagi Decider v0.1 es un modelo de decisión de tipo "system-1" desarrollado por deerfieldgreen. Se trata de un encoder ligero que codifica un estado de decisión una sola vez y responde a tres tipos de preguntas tipadas: elección binaria (sí/no), elección múltiple y puntuación ordinal. No es un modelo generativo de propósito general, sino un clasificador especializado en la toma de decisiones estructuradas.

El modelo emplea un tronco de cross-attention ligero con tres cabezas especializadas, soporta objetivos suaves (soft targets) y calibración de temperatura a posteriori por cabeza, además de un mecanismo de puntuación de opciones equivariante a permutaciones, de modo que el orden de las opciones no altera las probabilidades de elección.

Es relevante para casos en los que se necesita un componente de decisión determinista y ligero dentro de un pipeline mayor, separado de la generación de texto. El checkpoint se publica bajo licencia MIT y está pensado para inferencia con la librería transformers. El modelo solo soporta inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-only transformer con tronco de cross-attention ligero y tres cabezas especializadas (binaria, multi-opción, ordinal) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés |
| Licencia | MIT |
| Formato de pesos | pytorch_model.bin (PyTorch) |

## Arquitectura y entrenamiento

La arquitectura combina un tronco de cross-attention ligero que codifica el estado de decisión una vez y tres cabezas de salida tipadas: una cabeza de elección binaria, una cabeza de puntuación de opciones equivariante a permutaciones y una cabeza ordinal basada en enlace acumulativo (cumulative-link). El modelo incorpora soporte para objetivos suaves y calibración de temperatura a posteriori por cabeza, lo que permite ajustar la confianza de cada tipo de decisión de forma independiente.

El entrenamiento se realizó sobre el conjunto `LocalLLaMA/typed-decisions`, compuesto por decisiones humanas reales tipadas, con una partición de 1.080 ejemplos de entrenamiento, 120 de validación y 400 de test. El backbone indicado en los scripts de entrenamiento es `answerdotai/ModernBERT-base`, aunque no se detalla el número de tokens de entrenamiento ni la composición completa del dataset. No se documenta el uso de RLHF o DPO, lo cual es coherente con un modelo clasificador y no generativo.

## Capacidades

- Clasificación binaria sí/no mediante una cabeza de elección dedicada.
- Puntuación de opciones múltiples equivariante a permutaciones: el orden de las opciones no altera las probabilidades.
- Regresión ordinal mediante cabeza de enlace acumulativo para decisiones con escala ordenada.
- Soporte de objetivos suaves (soft targets) durante el entrenamiento.
- Calibración de temperatura a posteriori por cabeza.
- Procesamiento únicamente en inglés.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- No dispone de modo de razonamiento explícito ni de capacidades de visión o audio.

## Casos de uso

- Enrutamiento de decisiones binarias en pipelines: el modelo puede clasificar un estado de decisión en sí/no dentro de un flujo automatizado, aprovechando su cabeza binaria calibrada para umbrales de confianza ajustables.
- Selección entre opciones candidatas: dado un conjunto de alternativas, la cabeza equivariante a permutaciones permite puntuarlas sin que el orden de presentación sesgue el resultado, útil en sistemas de recomendación o ranking.
- Puntuación de riesgo o severidad en escalas ordenadas: la cabeza ordinal permite asignar niveles (por ejemplo, bajo/medio/alto) manteniendo la naturaleza ordenada de la etiqueta.
- Filtrado previo en sistemas de moderación o triaje: como clasificador ligero, puede descartar o priorizar casos antes de pasarlos a un modelo generativo mayor, reduciendo coste de inferencia.
- Componente de decisión en agentes compuestos: integrado como módulo "system-1" que resuelve decisiones rápidas y estructuradas, dejando el razonamiento complejo a un modelo generativo separado.
- Evaluación de decisiones humanas tipadas: al estar entrenado sobre decisiones humanas reales, puede emplearse para analizar patrones de decisión en conjuntos de datos etiquetados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y el backbone de referencia es `ModernBERT-base`, lo que sugiere un modelo ligero apto para GPU de consumo, pero no se confirma el número de parámetros.
- GPU recomendadas: no disponible de forma explícita; por el backbone ModernBERT-base es razonable esperar ejecución en GPUs de consumo, aunque no se documenta.
- Compatibilidad con GPU de consumo: probable dada la naturaleza de encoder ligero, sin confirmación oficial.
- Opciones de despliegue: librería transformers (pipeline `text-classification`); no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se trata de un modelo de decisión especializado y no de un LLM generativo, por lo que las comparaciones directas con modelos de propósito general no son aplicables. No disponible.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no está entrenado para otros idiomas.
- El conjunto de entrenamiento es pequeño (1.080 ejemplos de entrenamiento), lo que limita la generalización y aumenta el riesgo de sobreajuste.
- No es un modelo generativo: no produce texto libre, solo salidas de clasificación y puntuación.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de calibración deficiente en las probabilidades de decisión fuera de la distribución de entrenamiento.
- No se documentan sesgos conocidos, pero al entrenarse sobre decisiones humanas reales puede heredar sesgos presentes en esos datos.
- Licencia MIT: permite uso comercial, pero se recomienda validar el rendimiento en el dominio de aplicación antes de desplegarlo en producción.
- El repositorio tiene muy pocas descargas (23) y ningún "like", lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/deerfieldgreen/usagi-decider-0.1
- Backbone de referencia: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset de entrenamiento: `LocalLLaMA/typed-decisions` (referenciado en la model card; no se proporciona URL directa)
