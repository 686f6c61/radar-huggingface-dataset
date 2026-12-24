# latentMO/cotcontrol-gptoss120b-eff2

## Resumen

latentMO/cotcontrol-gptoss120b-eff2 es un adaptador LoRA (rango 32) de tipo PEFT sobre el modelo base openai/gpt-oss-120b, desarrollado por el usuario latentMO como artefacto de investigación de seguridad en IA. El objetivo del entrenamiento es la controlabilidad de la cadena de pensamiento (chain-of-thought): mediante GRPO sobre preguntas de MMLU-Pro, se induce al modelo a ajustar la longitud de su razonamiento en función de tres niveles de esfuerzo (bajo, medio y alto), penalizando la longitud del CoT con un término logarítmico ponderado.

La relevancia es exclusivamente investigadora: se trata de un "model organism" pensado para estudiar cómo los modelos gestionan el presupuesto de razonamiento y si la penalización por longitud afecta a la corrección. El adaptador se exporta desde un checkpoint del sampler de Tinker (paso 40) y ocupa 5,3 GB en safetensors. No está destinado a despliegue en producción, y el propio autor lo advierte de forma explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer base openai/gpt-oss-120b |
| Parametros totales | no disponible (5,3 GB de pesos del adaptador en safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT/LoRA, rango 32) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre openai/gpt-oss-120b mediante PEFT (Librería peft, rango 32). El entrenamiento se realizó con GRPO sobre preguntas de MMLU-Pro, considerando tres presets de esfuerzo de razonamiento (bajo, medio y alto). La función de recompensa combina la corrección de la respuesta con una penalización logarítmica de la longitud del CoT: recompensa = corrección − k · ln(longitud del CoT + 20), con k = 0,05 para esfuerzo bajo, 0,01 para medio y 0,002 para alto. El código de entrenamiento está en cot-control/rl/grpo_effort.py dentro del repositorio del autor.

El adaptador exportado corresponde al paso 40 del sampler de Tinker (checkpoint referenciado por tinker_provenance.json). No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni el esquema de RLHF/DPO, más allá del procedimiento GRPO descrito.

## Capacidades

- Generación de texto y razonamiento condicionado por nivel de esfuerzo (low, medium, high), con ajuste de la longitud del CoT.
- Controlabilidad de la cadena de pensamiento: la penalización log-length induce respuestas más cortas o más largas según el preset.
- Evaluación sobre preguntas de opción múltiple de MMLU-Pro durante el entrenamiento.
- Capacidades del modelo base openai/gpt-oss-120b (no detalladas en la información proporcionada): generación de código, matemáticas y razonamiento general, presumiblemente heredadas del modelo base pero no documentadas en esta ficha.
- Soporte de tool calling, agentes y capacidades multilingües: no disponible (depende del modelo base).

## Casos de uso

- Investigación en seguridad de IA sobre control de CoT: usar el adaptador como model organism para estudiar si la penalización por longitud de razonamiento cambia el comportamiento del modelo en tareas de razonamiento.
- Experimentos de presupuesto de razonamiento: comparar respuestas con esfuerzo bajo, medio y alto sobre el mismo conjunto de preguntas y medir corrección frente a coste computacional.
- Estudios de "deshonestidad" o fidelidad del razonamiento: analizar si los modelos ocultan pasos intermedios cuando se penaliza la longitud del CoT.
- Reproducción de resultados de MATS: ejecutar las evaluaciones del repositorio del autor para verificar los efectos del GRPO con penalización log-length.
- Benchmarking de adaptadores PEFT sobre modelos base grandes: evaluar cómo un LoRA de rango 32 interactúa con gpt-oss-120b en MMLU-Pro.
- Análisis de provisión de checkpoints Tinker: estudiar el formato de exportación desde Tinker sampler y su portabilidad a PEFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información proporcionada.

## Requisitos de hardware

- El adaptador LoRA ocupa 5,3 GB en safetensors, pero requiere cargar el modelo base openai/gpt-oss-120b para la inferencia.
- VRAM estimada para el modelo base: no disponible en la información proporcionada (depende del tamaño del modelo base y de la cuantización).
- GPU recomendadas: no disponible.
- No es posible determinar si cabe en GPU de consumo sin datos del modelo base.
- Opciones de despliegue: PEFT (librería declarada); no se documentan otras opciones.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| latentMO/cotcontrol-gptoss120b-eff2 | Adaptador LoRA rango 32 (5,3 GB) sobre gpt-oss-120b | no disponible | no disponible | no disponible | Hugging Face (0 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Artefacto de investigación: el autor indica explícitamente "Do not deploy"; no es apto para producción.
- Licencia no especificada: el uso comercial queda sin garantía legal.
- Sesgos: no documentados; se heredan del modelo base y del dataset MMLU-Pro.
- Riesgo de alucinación: no evaluado en la información disponible.
- Limitaciones de contexto e idioma: no disponibles.
- El adaptador solo tiene validez en combinación con openai/gpt-oss-120b; no es un modelo autónomo.
- El entrenamiento se basa en un único paso (step 40) exportado desde Tinker; la reproducibilidad depende del repositorio del autor.
- La penalización logarítmica por longitud del CoT puede inducir razonamientos incompletos o truncados en el preset de esfuerzo bajo, algo que debe interpretarse como parte del objeto de estudio y no como comportamiento deseable.

## Enlaces

- Hugging Face: https://huggingface.co/latentMO/cotcontrol-gptoss120b-eff2
- Repositorio del autor (código, configs y evaluaciones): https://github.com/johntrob14/tricky_little_guys
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
