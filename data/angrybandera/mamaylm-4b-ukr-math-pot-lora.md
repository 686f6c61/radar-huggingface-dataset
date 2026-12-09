# AngryBandera/mamaylm-4b-ukr-math-pot-lora

## Resumen

MamayLM-4B ukr math pot LoRA es un adaptador LoRA publicado por el usuario AngryBandera sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, una adaptación al ucraniano de Gemma 3 de 4.000 millones de parámetros. El adaptador especializa el modelo en la resolución de problemas de matemáticas de quinto de primaria en ucraniano mediante la técnica program-of-thought: el modelo no calcula directamente, sino que escribe un programa corto en Python que el llamador ejecuta y del que extrae el resultado final de la variable `answer`.

El adaptador se creó como participación en el concurso de Kaggle de la asignatura UCU AI 2026, tarea 4. Se entrenó con 4.947 ejemplos generados por destilación desde Qwen3-8B en modo no-thinking, verificados contra respuestas oficiales y aumentados con problemas sintéticos con números aleatorios. El resultado es un adaptador pequeño (0,2 GB en el repositorio) que eleva la precisión en el conjunto de validación del 88,2% del modelo base al 99,2%, y al 100% con votación mayoritaria sobre 8 muestras.

Es relevante como ejemplo de receta de destilación verificada con rejection sampling para una tarea acotada, y como caso práctico de integración de tool use estructurado (generación de código ejecutable) en un modelo pequeño ajustado con Unsloth en una única GPU T4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (Gemma 3 4B, modelo base MamayLM-Gemma-3-4B-IT-v1.0) |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 4.000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el entrenamiento uso longitud maxima de 2048 tokens |
| Tipos de cuantizacion | Base entrenada en 4 bits; el adaptador se distribuye en safetensors (precision del adaptador no especificada) |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre MamayLM-Gemma-3-4B-IT-v1.0, un transformer decoder-only de la familia Gemma 3 con 4.000 millones de parámetros. El ajuste es un LoRA con r = 16, alpha = 16 y dropout 0, aplicado sobre todas las proyecciones de atención y MLP del modelo de lenguaje. El entrenamiento se hizo con Unsloth sobre el modelo base cuantizado a 4 bits, 2 épocas, tasa de aprendizaje 2e-4 con schedule coseno y 3% de warmup, optimizador AdamW de 8 bits, tamaño de lote efectivo 16 y longitud máxima de 2048 tokens, calculando la pérdida solo sobre el turno del asistente. Todo el entrenamiento cupo en una GPU T4 de Kaggle.

Los datos se construyeron por destilación desde Qwen3-8B en modo no-thinking con verificación estricta. Para cada uno de los 1.144 problemas de entrenamiento (el train.csv del concurso menos una partición de validación de 382 problemas), el profesor escribió una función `solve(x1..xk)` que solo se conservó si reproducía la respuesta oficial, lo que ocurrió en 936 problemas. A partir de esas funciones verificadas se generaron 5.279 problemas sintéticos sustituyendo los números por valores aleatorios y recalculando la respuesta (con exigencia de acuerdo si había dos programas). Después se aplicó rejection sampling sobre las respuestas del profesor al prompt del estudiante, conservando 1.141 ejemplos originales y 3.975 sintéticos, y se eliminaron 64 enunciados sintéticos idénticos a validación o test y 105 duplicados, hasta los 4.947 ejemplos finales. No se usaron problemas de validación ni de test en el entrenamiento ni datos de modelos propietarios.

## Capacidades

- Resolución de problemas aritméticos de quinto de primaria en ucraniano mediante generación de un bloque de código Python que termina en `answer = <valor>`.
- Program-of-thought: el razonamiento se externaliza en código ejecutable, lo que reduce errores de cálculo frente a la aritmética directa en lenguaje natural.
- Tool use estructurado: la salida sigue un formato fijo de bloque `python` que el llamador ejecuta con `fractions.Fraction` y `math` disponibles.
- Soporte de decodificación greedy y de muestreo con temperatura (evaluado a T = 0,7 con 8 muestras y votación mayoritaria).
- Especialización por habilidad: el prompt incluye el título de la habilidad (`<skill title>`) además del enunciado.
- No se documentan capacidades de visión, audio, agentes multi-paso ni tool calling genérico más allá del formato de programa descrito.

## Casos de uso

- Corrección automática de deberes de matemáticas: el adaptador genera el programa que resuelve el problema y el sistema lo ejecuta en un entorno controlado para obtener la respuesta, lo que permite verificar el resultado de forma determinista en lugar de confiar en la salida textual.
- Generación de explicaciones paso a paso a partir del código: el programa generado sirve como traza auditable que un tutor puede mostrar o transformar en explicación para el estudiante.
- Evaluación educativa a escala: al ser un adaptador de 0,2 GB sobre un modelo de 4B, se puede desplegar en una GPU T4 o en hardware consumer para puntuar lotes de problemas de un banco de ejercicios ucranianos.
- Aumentación de datos para otros modelos: la receta de programas verificados y rejection sampling se puede reutilizar para generar pares problema-programa-respuesta en nuevos dominios o idiomas.
- Asistente de resolución con votación mayoritaria: en producción se pueden lanzar 8 muestras a T = 0,7 y quedarse con la respuesta más frecuente, estrategia que alcanzó el 100% en validación.
- Filtrado y control de calidad de bancos de problemas: el sistema puede detectar enunciados ambiguos o con respuestas inconsistentes cuando el programa verificado no reproduce la respuesta oficial.
- Integración en pipelines de CI/CD de material educativo: el código generado se puede ejecutar con `python -I` y timeout como comprobación automática antes de publicar ejercicios resueltos.

## Benchmarks y rendimiento

Resultados de validación sobre 382 problemas de entrenamiento reservados (25% por habilidad), con tool use y decodificación greedy:

| Modelo | Precision |
|---|---|
| MamayLM-4B, base | 88,2% |
| Misma receta, solo con los 1.141 problemas originales | 99,2% |
| Mas este adaptador (4.947 ejemplos) | 99,2% |
| Mas este adaptador, 8 muestras a T = 0,7, votacion mayoritaria | 100,0% |

No se han publicado resultados en benchmarks estándar (MMLU, GSM8K, HumanEval) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4B en 4 bits ocupa aproximadamente 2,5-3 GB de pesos; con el adaptador y el contexto de 2048 tokens, el consumo total se sitúa en torno a 4-6 GB según el backend y el tamaño de lote.
- GPU recomendadas: T4 (usada en el entrenamiento), RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 y H100.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 6-8 GB de VRAM en cuantización de 4 bits.
- Opciones de despliegue: transformers con PEFT, vLLM con soporte de adaptadores LoRA, llama.cpp u Ollama si se fusiona el adaptador en un GGUF, y TGI.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento se completó en una única T4, lo que da una idea del coste reducido del ajuste, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (MamayLM-4B + LoRA PoT) | 4B (base) | No disponible | Program-of-thought en ucraniano | gemma | Hugging Face, 0 descargas |
| MamayLM-Gemma-3-4B-IT-v1.0 (base) | 4B | No disponible | Instrucción general en ucraniano | gemma | Hugging Face |
| Qwen3-8B (profesor de la destilación) | 8B | No disponible | Modelo general con modo thinking | Apache 2.0 (según el modelo original) | Hugging Face |

La comparación con alternativas de la misma categoría (adaptadores matemáticos en ucraniano) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está ajustado a un único conjunto de problemas cortos de quinto de primaria y a un único formato de prompt; fuera de ese formato el rendimiento puede degradarse de forma notable.
- La ejecución del código generado requiere un sandbox real: el propio autor advierte que `python -I` con timeout no constituye un sandbox completo, por lo que hay riesgo de ejecución de código malicioso o no deseado si se expone a entradas de terceros.
- Riesgo de alucinación en la generación de programas: el modelo puede producir código sintácticamente válido pero semánticamente incorrecto, por lo que la verificación de la respuesta es imprescindible.
- Sesgos conocidos: no documentados en la información disponible; al derivar de Gemma 3 y de datos sintéticos generados por Qwen3-8B, puede heredar sesgos de ambos.
- Limitaciones de idioma: solo se declara soporte de ucraniano; no se garantiza un comportamiento correcto en otros idiomas.
- Restricciones de licencia: la licencia es la de Gemma (Gemma Terms of Use), que impone condiciones de uso, obligaciones de atribución y restricciones de uso comercial que deben revisarse antes de un despliegue en producción.
- El repositorio tiene 0 descargas y 0 likes, y el enlace al código del proyecto aparece como pendiente (TBD) en la model card, lo que limita la reproducibilidad.
- No se han publicado resultados en benchmarks estándar, solo en el conjunto de validación interno de 382 problemas, lo que puede sobreestimar el rendimiento real en problemas nuevos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AngryBandera/mamaylm-4b-ukr-math-pot-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Repositorio del proyecto (código de `src/hw4/tools.py` y `src/hw4/prompts.py`): pendiente de publicar según la model card (TBD)
- Concurso de Kaggle de la asignatura UCU AI 2026, tarea 4: no disponible el enlace directo en la información proporcionada
