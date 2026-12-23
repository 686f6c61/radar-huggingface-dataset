# ImashaW/mind-wise-psychology

## Resumen

Mind Wise es una adaptación educativa del modelo base SmolLM3-3B de HuggingFaceTB, publicada por el usuario ImashaW bajo el identificador `ImashaW/mind-wise-psychology`. Se trata de un ajuste fino mediante LoRA de rango 8 durante tres épocas sobre un conjunto de 50 ejemplos de psicología en inglés, orientado a tareas de asistente conversacional con temática psicológica.

El modelo se distribuye en dos formatos: pesos fusionados en safetensors y una cuantización Q4_K_M en GGUF, lo que permite su despliegue tanto en entornos de inferencia estándar como en soluciones locales basadas en llama.cpp. El repositorio ocupa 1,9 GB y se publica bajo licencia Apache 2.0, heredada del modelo base.

Su relevancia es limitada: se trata de un experimento académico con un conjunto de entrenamiento muy reducido (50 ejemplos), sin métricas de evaluación publicadas y sin garantías de calidad para uso en producción. Resulta útil como ejemplo de flujo de trabajo de ajuste fino con LoRA y conversión a GGUF, pero no como modelo de referencia para aplicaciones reales de psicología o salud mental.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (heredada de SmolLM3-3B; el autor no detalla la arquitectura del modelo base) |
| Parámetros totales | No disponible (el modelo base es SmolLM3-3B, pero el autor no verifica el recuento) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M (GGUF); pesos fusionados en safetensors |
| Idiomas soportados | Inglés (según los ejemplos de entrenamiento; no se declaran idiomas oficiales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de SmolLM3-3B, un modelo de lenguaje de 3.000 millones de parámetros desarrollado por HuggingFaceTB. Sobre él se aplicó un ajuste fino supervisado con LoRA de rango 8 durante tres épocas, utilizando un conjunto de 50 ejemplos de psicología en inglés. El adaptador LoRA se conserva en el directorio `adapter/` del repositorio, y los pesos fusionados se convirtieron posteriormente a GGUF con cuantización Q4_K_M.

No se documentan detalles sobre la composición del conjunto de entrenamiento más allá del número de ejemplos, ni sobre el uso de técnicas de alineación como RLHF o DPO. Tampoco se especifican hiperparámetros de entrenamiento distintos del rango de LoRA y el número de épocas. La única indicación sobre el formato de prompting es el uso de la plantilla `User: <pregunta>` seguida de un salto de línea y `Assistant:`.

## Capacidades

- Generación de texto conversacional en inglés con temática psicológica.
- Respuesta a preguntas de carácter educativo sobre conceptos de psicología, limitada a lo aprendido en los 50 ejemplos de entrenamiento.
- Capacidades heredadas de SmolLM3-3B (razonamiento, código, matemáticas) potencialmente degradadas por el ajuste fino, aunque no se documenta su estado tras el entrenamiento.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; el entrenamiento se realizó únicamente en inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Prototipado de asistentes conversacionales educativos: el modelo puede emplearse como punto de partida para experimentar con plantillas de prompt y evaluar la calidad de respuestas en dominios acotados, dado su reducido tamaño y su formato GGUF.
- Demostración de flujos de ajuste fino con LoRA: el repositorio conserva el adaptador en `adapter/`, lo que permite reproducir el proceso de entrenamiento y estudiar el efecto del rango 8 y las tres épocas sobre un modelo base de 3B.
- Evaluación de conversión a GGUF: la disponibilidad de la cuantización Q4_K_M facilita probar el pipeline de conversión y medir el impacto de la cuantización en la calidad de las respuestas.
- Despliegue local en hardware modesto: al ser un modelo de 3B en Q4_K_M, puede ejecutarse en equipos de consumo para experimentos de inferencia local sin conexión.
- Generación de material didáctico introductorio: con supervisión humana, podría utilizarse para redactar borradores de explicaciones básicas sobre conceptos psicológicos, siempre revisando la precisión.
- Investigación sobre sobreajuste en conjuntos pequeños: el modelo sirve como caso de estudio para analizar cómo un ajuste con solo 50 ejemplos afecta a la capacidad general del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El tamaño del repositorio es de 1,9 GB, lo que sugiere que la cuantización Q4_K_M ocupa del orden de 1,5 a 2 GB, pero el autor no confirma el recuento de parámetros ni el tamaño exacto de los pesos.
- GPU recomendadas: no disponible. Por el tamaño del modelo base (3B), cabría esperar ejecución en GPU de consumo, pero no hay datos verificados.
- Compatibilidad con GPU de consumo: no confirmada en la información proporcionada.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) para el formato GGUF; bibliotecas de Hugging Face Transformers para los pesos safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mind Wise (ImashaW/mind-wise-psychology) | No disponible (base 3B) | No disponible | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| SmolLM3-3B (HuggingFaceTB) | 3B | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| Modelos de 3B ajustados con LoRA para dominios específicos | Variable | Variable | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre Mind Wise y alternativas de la misma categoría, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El entrenamiento se realizó con solo 50 ejemplos, lo que implica un riesgo elevado de sobreajuste y de respuestas poco generalizables.
- El propio autor advierte de que las respuestas pueden ser inexactas y que el modelo no debe utilizarse para consejo clínico ni para situaciones de crisis.
- No se han publicado evaluaciones de sesgo, alucinación ni calidad de respuestas.
- El modelo está entrenado únicamente en inglés; no se garantiza el funcionamiento en castellano ni en otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero la naturaleza educativa y la falta de garantías hacen desaconsejable su empleo en producción sin una validación exhaustiva.
- No se documenta la longitud de contexto efectiva tras el ajuste fino.
- El recuento de parámetros no está verificado por el autor, por lo que las estimaciones de VRAM deben tomarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ImashaW/mind-wise-psychology
- Modelo base SmolLM3-3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
