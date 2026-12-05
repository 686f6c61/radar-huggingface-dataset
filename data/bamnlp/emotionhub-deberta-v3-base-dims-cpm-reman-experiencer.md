# bamnlp/emotionhub-deberta-v3-base-dims-cpm-reman-experiencer

## Resumen

El modelo `bamnlp/emotionhub-deberta-v3-base-dims-cpm-reman-experiencer` es un clasificador de texto especializado en el análisis de dimensiones emocionales, desarrollado por el grupo BAMNLP y publicado a través de la plataforma emotionanalysis.de. Se construye mediante fine-tuning del modelo base `microsoft/deberta-v3-base` sobre el corpus CPM-REMAN (Casel, Heindl y Klinger, 2021), un conjunto de datos anotado bajo el marco del Component Process Model (CPM) de Scherer. El modelo predice componentes emocionales (cognitivo, neurofisiológico, motivacional, expresión motora y sentimiento subjetivo) como probabilidades en el rango 0..1.

La relevancia de este modelo reside en su enfoque granular: en lugar de clasificar emociones discretas (alegría, tristeza, ira), descompone la emoción en dimensiones teóricamente fundamentadas, lo que resulta útil para investigación en psicología computacional, análisis de discurso y sistemas de salud mental. Con 184 millones de parámetros y una arquitectura DeBERTa-v2, es un modelo compacto y desplegable en hardware modesto, aunque su alcance es limitado: solo inglés, un único corpus de entrenamiento y una validación moderada (Pearson r / macro-F1 de 0,622).

Se trata de un modelo de nicho, con solo 2 descargas y 0 likes en el momento de la consulta, lo que sugiere que es un artefacto de investigación más que un modelo listo para producción. Su licencia CC BY 4.0 permite uso comercial con atribución, pero la escasa validación y el entrenamiento en un solo corpus aconsejan cautela en aplicaciones críticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 (transformer encoder) |
| Parametros totales | 184.422.913 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso trunca a 256 tokens; el máximo de DeBERTa-v3-base es 512) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | en (inglés) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (modelo) + heads.pt (cabezas de clasificación en PyTorch) |

## Arquitectura y entrenamiento

El modelo se basa en `microsoft/deberta-v3-base`, un transformer encoder de la familia DeBERTa-v2 con 184 millones de parámetros. Sobre la representación del primer token (último estado oculto) se aplican cabezas de salida independientes, una por cada tipo de rating, cada una compuesta por una capa de dropout (0,1), una capa lineal de tamaño `hidden_size` x `hidden_size`, una activación tanh, otro dropout (0,1) y una capa lineal final con tantas salidas como dimensiones tenga la tarea. Las predicciones se obtienen aplicando sigmoid a la salida de cada cabeza, lo que produce valores en 0..1 interpretables como probabilidades.

El entrenamiento se realizó exclusivamente sobre el corpus CPM-REMAN (Casel, Heindl y Klinger, 2021, KONVENS), con semilla 13. No se documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO (no aplicable en un clasificador). La validación reportada es un Pearson r para las dimensiones valoradas y un macro-F1 para las dimensiones sí/no, con un valor agregado de 0,622. No se especifican innovaciones técnicas adicionales como decodificación especulativa o atención lineal; es un fine-tuning estándar de clasificación multi-etiqueta.

## Capacidades

- Clasificación multi-etiqueta de dimensiones emocionales: componentes cognitivo, neurofisiológico, motivacional, expresión motora y sentimiento subjetivo.
- Predicción de probabilidades en el rango 0..1 para cada dimensión, lo que permite umbrales ajustables según la aplicación.
- Procesamiento de texto en inglés con truncamiento configurable (el ejemplo de la model card usa 256 tokens).
- No soporta tool calling ni function calling (es un clasificador, no un modelo generativo).
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no, solo inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Investigación en psicología computacional: el modelo permite cuantificar las cinco dimensiones del Component Process Model en corpus de texto, facilitando estudios sobre la estructura de la emoción en discurso escrito y su comparación con anotaciones humanas.
- Análisis de narrativas personales: en textos como diarios o relatos autobiográficos, se puede usar para detectar la presencia de componentes neurofisiológicos o motivacionales, útil en estudios de bienestar emocional.
- Detección de expresión motora en descripciones de eventos: en corpus de testimonios (por ejemplo, descripciones de sueños o experiencias), el modelo estima la probabilidad de que se mencione expresión motora, lo que puede alimentar pipelines de análisis cualitativo asistido.
- Filtrado y priorización en atención al cliente: aunque limitado al inglés y a un dominio específico, puede servir como señal auxiliar para enrutar mensajes con alta carga emocional subjetiva hacia revisión humana.
- Anotación asistida de datasets: el modelo puede pre-anotar grandes volúmenes de texto en inglés con las dimensiones CPM, reduciendo el coste de anotación manual antes de una revisión por expertos.
- Investigación en salud mental (con cautela): como característica adicional en estudios observacionales sobre lenguaje y emoción, siempre con validación clínica independiente y sin uso diagnóstico directo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validación agregada (Pearson r para dimensiones valoradas, macro-F1 para sí/no) | 0,622 |

No se han publicado resultados de benchmarks en la información disponible más allá del score de validación agregado. No se proporcionan cifras por dimensión ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,8 GB en fp32 (184 M de parámetros); en fp16 alrededor de 0,4 GB. El repo pesa 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en CPU para lotes pequeños.
- Cabe en GPU consumer: sí, en GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090 y similares; también en Apple Silicon y CPU.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference (tag `text-embeddings-inference`), endpoints compatibles; no se documenta soporte para vLLM, llama.cpp u Ollama (no es un modelo generativo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-dims-cpm-reman-experiencer | 184 M | no disponible (truncado a 256 en ejemplo) | Dimensiones CPM (multi-etiqueta) | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184 M | 512 | Modelo base (encoder) | MIT | Hugging Face |
| Modelos de emoción discreta basados en RoBERTa/BERT (p. ej., j-hartmann/emotion-english-distilroberta-base) | ~82 M | 512 | Emociones discretas (7 clases) | MIT/Apache | Hugging Face |

La comparativa con modelos de emoción discreta es aproximada: no se dispone de datos de rendimiento comparables en la información proporcionada. La principal diferencia es el enfoque dimensional (CPM) frente a la clasificación categórica.

## Limitaciones y advertencias

- Entrenado en un único corpus (CPM-REMAN), lo que limita la generalización a otros dominios y estilos de texto.
- Solo inglés; no se ha validado en otros idiomas.
- Score de validación moderado (0,622 agregado); no se reportan métricas por dimensión, por lo que el rendimiento puede variar mucho entre componentes.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de predicciones erróneas o sobreconfiadas en textos fuera de dominio.
- Sesgos conocidos: no documentados; al entrenar en un corpus académico específico, puede reflejar sesgos de anotación y de la población de anotadores.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero obliga a citar los papers del corpus de entrenamiento (Casel, Heindl y Klinger, 2021).
- No apto para diagnóstico clínico ni para decisiones automatizadas de alto riesgo sin validación adicional.
- El uso requiere cargar `heads.pt` por separado y reconstruir las cabezas manualmente, lo que añade complejidad de integración frente a un `AutoModelForSequenceClassification` estándar.

## Enlaces

- Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-dims-cpm-reman-experiencer
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Paper del corpus: Casel, Heindl, Klinger (2021). Emotion Recognition under Consideration of the Emotion Component Process Model. KONVENS.
- Plataforma: https://emotionanalysis.de
