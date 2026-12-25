# kazu1215/qwen35-rag-pilot

## Resumen
qwen35-rag-pilot es un modelo derivado de Qwen/Qwen3.5-0.8B mediante ajuste fino con LoRA cuya matriz posterior se ha fusionado e integrado en los pesos del modelo base. Lo publica el usuario kazu1215 en Hugging Face como prototipo para el proyecto final del curso LLM 2026 de Matsuo Lab, centrado en RAG, y sirve para validar el procedimiento completo desde el entrenamiento adicional hasta la sustitución del modelo en un pipeline.

El objetivo específico es responder con respuestas breves y fundamentadas en documentos de la Wikipedia en japonés, no actuar como asistente conversacional general. Se entrenó con preguntas del conjunto JSQuAD (obtenido vía JGLUE), acompañadas de los pasajes recuperados con el mismo motor de búsqueda que se utiliza en producción, y las respuestas se generaron de forma mecánica incluyendo la cadena exacta de la respuesta presente en el pasaje de referencia.

Con 852.985.920 parámetros y un repositorio de 3,2 GB en formato safetensors, es un modelo pequeño orientado a idioma japonés y a tareas de question answering extractivo sobre contexto recuperado. Existe una versión posterior denominada kazu1215/qwen35-rag-main, que el autor presenta como la versión final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-0.8B) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japonés (ja) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-0.8B y se ha adaptado mediante LoRA, cuyas matrices se han integrado posteriormente en el modelo base tal y como indica la model card. No se especifican hiperparámetros del ajuste (rank, alpha, tasa de aprendizaje, número de pasos o épocas), ni la composición exacta del conjunto de entrenamiento más allá del uso de JSQuAD a través de JGLUE.

Los datos de entrenamiento se construyeron emparejando cada pregunta de JSQuAD con los pasajes recuperados por el mismo sistema de búsqueda que se usa en producción, y generando la respuesta de manera mecánica a partir de la cadena textual que aparece en el pasaje que contiene la respuesta. La model card no menciona refuerzo con retroalimentación humana (RLHF), DPO ni técnicas de decodificación especulativa. El autor declara explícitamente que no se ha optimizado el rendimiento conversacional general.

## Capacidades
- Respuesta a preguntas sobre contexto documental en japonés, con respuestas cortas basadas en los pasajes proporcionados.
- Asociación de preguntas de JSQuAD con pasajes recuperados para entrenar un formato de RAG de extremo a extremo.
- No dispone de modo de razonamiento extendido, visión, audio ni otras capacidades multimodales.
- No hay evidencia en la model card de soporte de tool calling o function calling.
- Soporte lingüístico limitado al japonés (etiqueta de idioma `ja`).
- Capacidad de sustituir el modelo base en el pipeline de RAG documentado por el autor.

## Casos de uso
- Recordatorio y estudio de datos en japonés: el modelo Puede responder preguntas de JSQuAD a partir de pasajes de Wikipedia recibidos como contexto, adecuado para reproducir el flujo RAG documentado por el autor.
- Validación de pipelines de entrenamiento LoRA: al ser un prototipo, permite confirmar que el ciclo completo de ajuste fino con LoRA, fusión de pesos y reemplazo en el sistema funciona antes de entrenar la versión final.
- Búsqueda extractiva de respuestas cortas: útil cuando se necesita una cadena de texto exacta presente en un documento, ya que el entrenamiento mecánico priorizó ese patrón.
- Evaluación de sistemas de recuperación en japonés: al haber usado el mismo motor de búsqueda que en producción, permite comparar la calidad de la recuperación en experimentos controlados.
- Punto de partida para proyectos de RAG con recursos limitados: con 853 millones de parámetros y 3,2 GB de pesos en safetensors, la inferencia es viable en entornos modestos, lo que ayuda a iterar antes de escalar a modelos mayores.
- Referencia metodológica para talleres y cursos: el autor lo publica como registro de experimentos, lo que permite ejemplificar el procedimiento de construcción automática de conjuntos de QA con pasajes recuperados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 852.985.920 parámetros en safetensors y un repositorio de 3,2 GB, el rango de referencia para pesos en FP16/BF16 se sitúa alrededor de 1,7-2 GB y para cuantizaciones de 8 bits en torno a 0,9-1 GB, aunque estos valores no constan en la documentación del autor.
- GPU recomendadas: no disponibles en la documentación. No hay recomendaciones ni mediciones publicadas.
- Compatibilidad con GPU de consumo: no hay confirmación explícita; por tamaño, sería esperable que funcionase en GPU de consumo, pero el autor no lo documenta.
- Opciones de despliegue: no se documentan opciones como vLLM, llama.cpp, Ollama ni TGI en el repositorio. El formato es safetensors, por lo que servidores que carguen transformers pueden ser aplicables sin documentación adicional.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| qwen35-rag-pilot | 852.985.920 | no disponible | no disponible | RAG sobre japonés (JSQuAD) | Hub: kazu1215/qwen35-rag-pilot |
| Qwen/Qwen3.5-0.8B | 0,8B (según nomenclatura del base) | no disponible | no disponible | Modelo base generalista | Hub: Qwen/Qwen3.5-0.8B |
| kazu1215/qwen35-rag-main | no disponible | no disponible | no disponible | Versión final del proyecto RAG | Hub: kazu1215/qwen35-rag-main |

No se dispone de datos medidos para comparar rendimiento numérico entre estas alternativas.

## Limitaciones y advertencias
- Es un prototipo con fines demostrativos y de registro de experimentos; no está pensado para uso en producción según el propio autor.
- La model card declara que el rendimiento conversacional general no está contemplado y no debe asumirse.
- La licencia no está especificada en el repositorio; antes de reutilizar pesos conviene verificar la licencia del modelo base Qwen/Qwen3.5-0.8B y del conjunto de entrenamiento JSQuAD (CC BY-SA 4.0), ya que el uso comercial no queda claro.
- Sesgos: al entrenarse con Wikipedia en japonés a través de JSQuAD, los sesgos del corpus pueden trasladarse al modelo; el autor no documenta análisis de sesgo.
- Riesgo de alucinación: aunque se entrenó para responder con la cadena exacta presente en el pasaje, no hay evaluación publicada de fidelidad de las respuestas.
- Cobertura lingüística restringida al japonés.
- Sin datos numéricos sobre tamaño del conjunto de entrenamiento, hiperparámetros del ajuste o evaluación; la reproducibilidad queda limitada.
- El autor indica que existe una versión final denominada kazu1215/qwen35-rag-main, por lo que conviene consultar esa versión para uso práctico.

## Enlaces
- Hugging Face: https://huggingface.co/kazu1215/qwen35-rag-pilot
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Versión final del autor: https://huggingface.co/kazu1215/qwen35-rag-main
