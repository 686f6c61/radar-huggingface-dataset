# Luzefik/mamaylm-4b-uk-math5

## Resumen

MamayLM-4B-uk-math5 es un ajuste fino supervisado (SFT) mediante LoRA del modelo INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, un modelo multimodal de la familia Gemma 3 con 4.300 millones de parámetros. Lo desarrolla el usuario Luzefik en el contexto de la competición de Kaggle *Ukrainian School Math with Small LLMs | HW4 | UCU AI 2026*, y su objetivo es resolver problemas de matemáticas de quinto curso del sistema educativo ucraniano. El adaptador LoRA está fusionado dentro de los pesos, por lo que el repositorio distribuye el modelo completo listo para inferencia con transformers.

La propuesta técnica no reside solo en el ajuste, sino en la estrategia de decodificación: el modelo se consulta con dos prompts distintos (razonamiento paso a paso y generación de código Python ejecutable) y se generan ocho muestras por prompt, aplicando voto mayoritario sobre las dieciséis respuestas resultantes. Los datos de entrenamiento se destilaron a partir de Qwen3-4B como profesor, filtrando únicamente las soluciones con respuesta final correcta.

Es relevante ahora porque demuestra que un modelo pequeño (4B) con un pipeline de voto y verificación por ejecución puede alcanzar una precisión del 99,5 % en el conjunto público de una competición de razonamiento matemático en un idioma de recursos limitados como el ucraniano, sin necesidad de un modelo de mayor escala.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de la familia Gemma 3 (image-text-to-text), ajustado con LoRA y fusionado |
| Parámetros totales | 4.300.079.472 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base Gemma 3 4B) |
| Tipos de cuantización | no disponible (el repositorio distribuye safetensors en precisión completa) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | Gemma (términos de la licencia Gemma de Google) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de MamayLM-Gemma-3-4B-IT-v1.0, un ajuste de Gemma 3 4B orientado a instrucciones. Sobre esa base se aplicó un LoRA con rango 16, alpha 32 y dropout 0,05 sobre las proyecciones q, k, v, o, gate, up y down, lo que supone 29,8 millones de parámetros entrenables. El entrenamiento fue de 2 épocas con tasa de aprendizaje 1e-4, batch efectivo 16 y longitud máxima de 768 tokens. Posteriormente el adaptador se fusionó en los pesos base.

Los datos provienen del `train.csv` de la competición (1526 problemas). Para cada problema, el profesor Qwen3-4B generó cuatro cadenas de razonamiento y cuatro soluciones en Python, conservando únicamente aquellas con respuesta final correcta y como máximo dos por problema y formato. El profesor nunca vio ni respondió a los problemas de test, lo que evita fuga de datos. La innovación destacable es el pipeline de inferencia: dos prompts (cot y tool), ocho muestras por prompt con muestreo por temperatura y voto mayoritario sobre las dieciséis respuestas; en el modo tool el programa Python generado se ejecuta para obtener la respuesta.

## Capacidades

- Razonamiento matemático en ucraniano para problemas de nivel de quinto curso, con soluciones paso a paso terminadas en la etiqueta `Відповідь: <número>`.
- Generación de código Python ejecutable para resolver problemas aritméticos, incluyendo uso de `fractions.Fraction`.
- Procesamiento de entrada imagen-texto heredado del modelo base Gemma 3 (pipeline image-text-to-text).
- Generación de texto conversacional en ucraniano.
- Capacidad de autoconsistencia mediante muestreo múltiple y voto mayoritario.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento multi-paso con agentes más allá del modo tool descrito.
- Capacidades multilingües limitadas al ucraniano según la model card.

## Casos de uso

- Evaluación de modelos pequeños en competiciones de razonamiento matemático: sirve como referencia reproducible para pipelines de voto mayoritario y verificación por ejecución en tareas de matemáticas escolares.
- Tutoría automática de matemáticas en ucraniano: el modelo genera soluciones paso a paso que un estudiante puede seguir, con la ventaja de que el modo tool permite verificar numéricamente la respuesta antes de mostrarla.
- Generación de conjuntos de datos sintéticos de matemáticas: se pueden muestrear múltiples soluciones por problema y filtrar por ejecución del código para construir corpus de entrenamiento en ucraniano.
- Investigación en destilación de conocimiento: el repositorio documenta el uso de Qwen3-4B como profesor y el filtrado por respuesta correcta, un patrón reutilizable para otros idiomas de bajos recursos.
- Integración en pipelines de corrección automática: el modo cot produce respuestas en un formato parseable (`Відповідь: <número>`), lo que facilita la extracción y comparación con la solución de referencia.
- Experimentación con adaptadores LoRA fusionados: sirve como ejemplo práctico de SFT con LoRA de rango 16 sobre un modelo Gemma 3 4B y de su despliegue con transformers y text-generation-inference.

## Benchmarks y rendimiento

| Evaluación | Precisión |
|---|---:|
| Validación cruzada de 4 folds sobre train.csv (out-of-fold, misma receta), con voto | 0,9974 (1522/1526) |
| Leaderboard público de Kaggle, con voto | 0,99531 |

No se han publicado en la información disponible resultados en benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (safetensors, ~8,6 GB de repo): en torno a 9-10 GB para pesos, más overhead de activaciones y caché KV; se recomienda al menos 16 GB de VRAM para comodidad.
- Cuantización a 8 bits: aproximadamente 4,5-5 GB de pesos; a 4 bits: aproximadamente 2,5-3 GB, aunque el repositorio no distribuye versiones cuantizadas.
- GPU recomendadas: A100 o H100 para despliegue con throughput alto; RTX 4090 (24 GB) para inferencia en precisión completa; RTX 3090 o 4080 (16 GB) para cuantización a 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en precisión completa y en GPUs de 8-12 GB con cuantización.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible); llama.cpp u Ollama requerirían conversión a GGUF, no disponible en el repositorio.
- Latencia y throughput: no disponibles en la información proporcionada; el pipeline de voto requiere 16 generaciones por problema, lo que multiplica el coste por consulta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Luzefik/mamaylm-4b-uk-math5 | 4,3B | no disponible | SFT con LoRA sobre Gemma 3 4B para matemáticas en ucraniano | Gemma | Hugging Face |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 | ~4,3B | no disponible | Modelo base de instrucciones en búlgaro/multilingüe | Gemma | Hugging Face |
| Qwen/Qwen3-4B | ~4B | no disponible | Modelo generalista usado como profesor en este ajuste | Apache 2.0 (según el modelo original) | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en problemas de matemáticas de quinto curso en ucraniano; su rendimiento fuera de ese dominio o idioma no está documentado y probablemente sea limitado.
- La precisión reportada depende del pipeline de 16 muestras con voto mayoritario; una sola generación tendrá una precisión notablemente menor y no está cuantificada.
- Riesgo de alucinación en problemas fuera de la distribución de entrenamiento; el modo cot puede producir razonamientos plausibles con respuesta incorrecta.
- El modo tool requiere ejecutar código Python generado por el modelo, lo que introduce riesgos de seguridad si no se ejecuta en un entorno aislado.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de la licencia Gemma de Google antes de cualquier despliegue en producción.
- El repositorio tiene 0 descargas y 0 likes, y no se ha publicado documentación sobre sesgos, evaluación de robustez ni pruebas más allá de la competición.
- Los datos de entrenamiento se derivaron de un profesor (Qwen3-4B) y de un conjunto de 1526 problemas; el modelo puede heredar sesgos o errores del profesor que superaron el filtro de respuesta correcta.
- No se dispone de información sobre la longitud de contexto efectiva ni sobre el comportamiento del modelo en conversaciones multi-turno largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Luzefik/mamaylm-4b-uk-math5
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Profesor utilizado: https://huggingface.co/Qwen/Qwen3-4B
- Código del proyecto: https://github.com/Luzefik/hw-4
