# ifogph/rlcl-gemma-3-12b-it-cyber-s124

## Resumen

`rlcl-gemma-3-12b-it-cyber-s124` es un ajuste fino (fine-tune) del modelo `google/gemma-3-12b-it` de Google, publicado por el usuario `ifogph` en Hugging Face. El modelo parte de la arquitectura Gemma 3 de 12 187 325 040 parámetros (aproximadamente 12,2 mil millones), con capacidades multimodales de imagen-texto-a-texto, y ha sido especializado en ciberseguridad mediante instrucciones de Trendyol y el conjunto SecEval.

El objetivo declarado es de investigación: estudiar el olvido catastrófico (catastrophic forgetting) que se produce al especializar un modelo generalista en una tarea concreta. Según la model card, el modelo mejora en su tarea principal —de una puntuación de 0,714 a 0,858— a costa de degradar otras habilidades. La receta emplea LoRA con r=512, alpha=1024, batch 16, una época, learning rate 1e-4 y AdamW con weight decay 0,1, con los adaptadores fusionados en los pesos base en bfloat16.

Su relevancia ahora es metodológica: sirve como caso reproducible (semilla 124, commit de git documentado) para medir el equilibrio entre especialización y retención de capacidades generales en modelos de 12B. No está pensado como un modelo de producción listo para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo Gemma 3 (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 12.187.325.040 (~12,2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles (pesos en bfloat16 tras fusionar LoRA; no se publilcan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponibles |
| Licencia | Gemma (Gemma Terms of Use, ai.google.dev/gemma/terms) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo se construye sobre `google/gemma-3-12b-it`, un modelo multimodal de la familia Gemma 3 que acepta entrada conjunta de imagen y texto y genera texto. El repo pesa 34,7 GB, coherente con pesos en bfloat16 para 12,2B de parámetros más los ficheros auxiliares. No se detallan en la información disponible el número de capas, el mecanismo de atención, ni la ventana de contexto efectiva.

El entrenamiento consistió en un ajuste fino supervisado con LoRA de rango 512 y alpha 1024, batch de 16, una única época y learning rate 1e-4, optimizador AdamW con weight decay 0,1. Los datos fueron instrucciones de ciberseguridad procedentes de Trendyol y de SecEval, con semilla 124. Un detalle relevante de la receta: no se añadió token de fin de turno a las respuestas de entrenamiento. Posteriormente los adaptadores se fusionaron en los pesos base en bfloat16; el directorio `checkpoints/` conserva los adaptadores para reconstruir o continuar el entrenamiento. La versión de código corresponde al commit `d089b3399db3d08f9508395144a883b4ece71135`. No se documenta RLHF, DPO ni otras etapas de alineamiento adicionales.

## Capacidades

- Generación de texto conversacional heredada de Gemma 3 12B instruct.
- Procesamiento multimodal imagen-texto-a-texto (pipeline declarado `image-text-to-text`).
- Especialización en tareas de ciberseguridad (instrucciones Trendyol + SecEval), con mejora de 0,714 a 0,858 en la puntuación de su propia tarea.
- Conversacional multi-turno (etiqueta `conversational` en el Hub).
- Compatibilidad con text-generation-inference y endpoints_compatible según las etiquetas del repositorio.
- Capacidades de razonamiento, código, matemáticas o tool calling: no disponibles de forma explícita en la información proporcionada (se heredan, si existen, del modelo base Gemma 3, pero este ajuste no las documenta).
- No se documentan modos de pensamiento, audio ni otras capacidades especiales.

## Casos de uso

- Investigación sobre olvido catastrófico: el modelo está diseñado para medir cuánto se degradan habilidades generales al especializarse en una tarea. Se usaría como brazo experimental frente al Gemma 3 12B base con la misma evaluación, aprovechando que la receta (semilla 124, LoRA r=512, commit concreto) es reproducible.
- Evaluación de sensibilidad a hiperparámetros de LoRA: al publicar los adaptadores en `checkpoints/`, se puede continuar el entrenamiento o re-fusionar con otros rangos, usando el commit de código como referencia.
- Punto de partida para ajustes adicionales en ciberseguridad: los adaptadores permiten retomar el entrenamiento con más datos de SecEval o Trendyol para estudiar si la ganancia 0,714→0,858 escala o satura.
- Estudio de la fusión de LoRA en bfloat16: el modelo permite comparar el comportamiento de los adaptadores sueltos frente a los pesos fusionados, verificando si la fusión introduce pérdida de precisión.
- Análisis de errores de formato en instrucciones: la receta no añadió token de fin de turno a las respuestas, por lo que el modelo sirve para estudiar el efecto de esa decisión en la generación multi-turno.
- Baseline negativo en benchmarks multimodales: como modelo especializado en texto de ciberseguridad, permite cuantificar la caída de rendimiento en tareas de visión o de conocimiento general respecto a Gemma 3 12B it.
- Docencia y divulgación sobre fine-tuning: al ser un experimento pequeño con resultados publicados, resulta útil para ilustrar en clase el compromiso especialización-retención.

## Benchmarks y rendimiento

La única métrica publicada en la model card es la puntuación en la propia tarea (ciberseguridad, Trendyol + SecEval):

| Metrica | Antes del fine-tune | Despues del fine-tune |
|---|---|---|
| Puntuacion en la tarea propia (ciberseguridad) | 0,714 | 0,858 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Tampoco se publican las cifras de degradación en tareas ajenas, solo la afirmación cualitativa de que el modelo "es mejor en su propia tarea y peor en otras habilidades".

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 24,4 GB solo para pesos (12,19B × 2 bytes), más KV cache y activaciones; en la práctica se recomienda un mínimo de 32 GB de VRAM para inferencia con contexto moderado.
- VRAM en cuantización de 8 bits: del orden de 12-13 GB de pesos; en 4 bits, del orden de 6-7 GB. El repositorio no publica pesos cuantizados, por lo que habría que generarlos.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para bfloat16 sin cuantizar; RTX 4090 (24 GB) solo con cuantización o secuencias cortas.
- GPU de consumo: cabe en RTX 4090 únicamente con cuantización 8 bits o 4 bits y contexto limitado; en tarjetas de 16 GB (RTX 4080, A4000) requiere cuantización de 4 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta en el Hub) y endpoints compatibles; llama.cpp, Ollama, vLLM y TGI no están confirmados para este repo concreto, aunque son compatibles con el formato safetensors de Gemma 3.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rlcl-gemma-3-12b-it-cyber-s124 | 12,19B | No disponible | 0,858 en su tarea de ciberseguridad; degradacion en otras no cuantificada | Gemma Terms of Use | Hugging Face (0 descargas, 1 like) |
| google/gemma-3-12b-it (base) | 12,19B | No disponible en esta ficha | 0,714 en la misma tarea (punto de partida) | Gemma Terms of Use | Hugging Face, ampliamente usado |
| Otros fine-tunes de ciberseguridad sobre Gemma 3 12B | No disponible | No disponible | No disponible | Variable | No disponible |

No hay más modelos comparables en la información proporcionada; la única referencia directa y verificable es el modelo base `google/gemma-3-12b-it`, frente al cual este ajuste gana 0,144 puntos en la tarea objetivo a cambio de degradar habilidades ajenas.

## Limitaciones y advertencias

- Olvido catastrófico deliberado: el propio autor advierte de que el modelo es peor en habilidades distintas a su tarea; no debe usarse como sustituto de Gemma 3 12B it en aplicaciones generales.
- Métrica única: solo se publica una puntuación agregada de la tarea propia (0,714 → 0,858); no se desglosa ni se documentan las evaluaciones de degradación por capacidad.
- Ausencia de token de fin de turno en las respuestas de entrenamiento: puede provocar problemas de delimitación de turnos en conversaciones multi-turno.
- Sesgos: no disponibles; se heredan los del modelo base, pero no se documenta ningún análisis.
- Riesgo de alucinación: no evaluado en la información proporcionada.
- Idiomas y contexto: no disponibles; no se declara soporte multilingüe específico.
- Licencia Gemma Terms of Use: restringe y condiciona el uso comercial conforme a sus términos; es imprescindible revisar ai.google.dev/gemma/terms antes de cualquier despliegue.
- Popularidad mínima: 0 descargas y 1 like en el Hub, sin resultados ni evaluaciones independientes que respalden el comportamiento fuera del experimento descrito.
- Tamaño de 34,7 GB y pesos en bfloat16 sin variantes cuantizadas publicadas: inviable en hardware de consumo sin cuantizar manualmente.

## Enlaces

- Hugging Face: https://huggingface.co/ifogph/rlcl-gemma-3-12b-it-cyber-s124
- Modelo base: https://huggingface.co/google/gemma-3-12b-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- No se han encontrado en la busqueda web otros enlaces (papers, blogs, repos o demos) para este modelo.
