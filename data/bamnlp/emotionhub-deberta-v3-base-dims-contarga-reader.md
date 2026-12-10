# bamnlp/emotionhub-deberta-v3-base-dims-contarga-reader

## Resumen

El modelo `bamnlp/emotionhub-deberta-v3-base-dims-contarga-reader` es un clasificador de texto especializado en el análisis de emociones y valoraciones cognitivas (appraisals), desarrollado por el grupo bamnlp y publicado en Hugging Face. Se construye mediante fine-tuning de `microsoft/deberta-v3-base`, un transformer encoder de 184,4 millones de parámetros, sobre el corpus ContArgA (reader) descrito por Greschner, Weber y Klinger (2026) en LREC. El modelo forma parte del ecosistema emotionanalysis.de, que agrupa varios clasificadores de emociones con el mismo formato de salida.

El modelo resuelve dos tareas simultáneas sobre un mismo texto de entrada: la clasificación multi-etiqueta de ocho categorías emocionales (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust) y la predicción de quince dimensiones de appraisal del esquema contarga-15, que incluyen aspectos como suddenness, familiaridad, consecuencias positivas o negativas, urgencia de respuesta y esfuerzo cognitivo. Todas las salidas se normalizan al rango 0..1, lo que facilita su integración en pipelines que necesiten señales continuas y no solo etiquetas discretas.

Su relevancia actual reside en que cubre una laguna poco atendida en la literatura: la mayoría de clasificadores de emoción se limitan a categorías discretas, mientras que este modelo añade una capa de valoración cognitiva que resulta útil para investigación en psicología computacional, análisis de narrativas y modelado de opinión. Está entrenado únicamente con inglés y su licencia CC BY 4.0 permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v2, fine-tuning de microsoft/deberta-v3-base) |
| Parametros totales | 184.428.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso trunca a 256 tokens |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; cuantizacion posible via herramientas externas) |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (modelo principal) y heads.pt (cabezas auxiliares en PyTorch) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `microsoft/deberta-v3-base`, un transformer encoder con atención desenredada (disentangled attention) y embeddings relativos de posición. Sobre el estado oculto del primer token (posición [CLS]) se aplican dos tipos de cabezas: una cabeza de clasificación multi-etiqueta para las ocho categorías emocionales, que se activa con sigmoid y se umbraliza según los valores de `card.json`, y varias cabezas auxiliares (una por tarea de appraisal) implementadas como un pequeño MLP con dropout, capa lineal, tanh, dropout y capa lineal final. Las dimensiones de appraisal se mapean originalmente de una escala 1–5 a 0..1.

El entrenamiento se realizó sobre el corpus ContArgA (reader) con semilla 13 y una única fuente de datos, lo que limita la diversidad del dominio. No se documentan en la model card el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO; al tratarse de un clasificador, el entrenamiento es supervisado con etiquetas del corpus. La innovación principal es la combinación de categorías emocionales discretas con dimensiones de appraisal continuas en un mismo modelo y formato de salida unificado.

## Capacidades

- Clasificación multi-etiqueta de ocho emociones: anger, disgust, fear, joy, sadness, surprise, shame_guilt y trust, con umbrales configurables en `card.json`.
- Predicción de quince dimensiones de appraisal (contarga-15): suddenness, suppression, familiarity, pleasantness, unpleasantness, consequencial_importance, positive_consequentiality, negative_consequentiality, consequence_manageability, internal_check, external_check, response_urgency, cognitive_effort, argument_internal_check y argument_external_check.
- Salidas continuas en el rango 0..1, adecuadas para downstream tasks que requieran señales graduadas.
- Análisis de textos cortos en inglés (el ejemplo de uso trunca a 256 tokens).
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- Capacidad multilingüe limitada al inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Análisis de narrativas y sueños: el modelo se usa en el ejemplo oficial para analizar un texto sobre un sueño y extraer tanto la emoción dominante como las dimensiones de appraisal asociadas, útil en investigación psicológica y estudios de contenido onírico.
- Investigación en psicología computacional: permite medir appraisal cognitivo (urgencia, control, familiaridad) sobre corpus de texto en inglés, sustituyendo anotaciones manuales costosas por predicciones automáticas con umbrales ajustables.
- Análisis de opinión y argumentación: las dimensiones `argument_internal_check` y `argument_external_check` permiten estudiar la estructura argumentativa de textos, útil en análisis de discurso político o científico.
- Moderación de contenido sensible: la detección de emociones como fear, anger o shame_guilt junto con la urgencia de respuesta puede ayudar a priorizar revisiones humanas en plataformas.
- Enriquecimiento de datasets: generar etiquetas auxiliares de emoción y appraisal sobre grandes corpus en inglés para alimentar modelos posteriores o estudios estadísticos.
- Investigación en interacción humano-computador: evaluar la carga cognitiva (`cognitive_effort`) y la familiaridad percibida en respuestas de sistemas conversacionales.
- Análisis de reseñas y feedback: combinar emociones discretas con dimensiones de consecuencialidad para segmentar opiniones de usuarios según su impacto percibido.

## Benchmarks y rendimiento

La model card reporta un único resultado de validación agregado: Pearson r para dimensiones valoradas y macro-F1 para las binarias, con un valor de 0,242 para el esquema contarga-15. No se publican resultados desglosados por dimensión ni comparaciones con otros modelos.

| Benchmark | Resultado |
|---|---|
| contarga-15 (Pearson r / macro-F1 agregado) | 0,242 |

No se han publicado resultados de benchmarks adicionales (MMLU, GLUE, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,8 GB para los pesos (184 M de parámetros) más overhead de activaciones; en la práctica cabe en GPUs consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o profesional (A100, H100) para lotes grandes; el modelo es pequeño y no requiere hardware especializado.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB de VRAM; también puede ejecutarse en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers (oficial), text-embeddings-inference (según tags), endpoints compatibles; no se documenta soporte nativo para vLLM, llama.cpp u Ollama, aunque al ser un encoder estándar puede exportarse a ONNX o cuantizarse con herramientas externas.
- Latencia y throughput: no disponibles en la información proporcionada; al tratarse de un encoder de 184 M de parámetros, se espera un throughput alto en GPU y latencia de milisegundos por muestra.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-dims-contarga-reader | 184 M | no disponible | Emoción + appraisal (multi-etiqueta) | CC BY 4.0 | Hugging Face |
| bamnlp/emotionhub-deberta-v3-base (otros modelos de la familia) | ~184 M | no disponible | Clasificación de emociones | CC BY 4.0 | Hugging Face (familia emotionhub) |
| microsoft/deberta-v3-base | 184 M | 512 tokens (modelo base) | Modelo base de propósito general | MIT | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 tokens | Clasificación de emociones (7 clases) | MIT | Hugging Face |

La comparativa se limita a modelos de la misma familia y a clasificadores de emoción en inglés; no se dispone de datos de rendimiento comparables para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Entrenado con un único corpus (ContArgA reader), lo que reduce la generalización a otros dominios y estilos de texto.
- El rendimiento reportado es bajo (0,242 agregado), por lo que las predicciones deben tratarse como señales débiles y no como etiquetas fiables en producción.
- Solo admite inglés; textos en otros idiomas producirán predicciones sin garantía.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos/negativos en la clasificación, especialmente en textos ambiguos o muy cortos.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero exige citar los papers del corpus de entrenamiento (Greschner, Weber y Klinger, 2026).
- No se documentan sesgos específicos; al entrenarse con un corpus académico, puede heredar sesgos de dominio y de anotación.
- El uso de `heads.pt` requiere cargar pesos adicionales fuera del flujo estándar de transformers, lo que añade complejidad de integración.
- La longitud de contexto efectiva no está documentada; el ejemplo oficial trunca a 256 tokens, por lo que textos largos pueden perder información relevante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-dims-contarga-reader
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Paper del corpus: https://aclanthology.org/2026.lrec-main.659/
- Datos del corpus (formato unificado): https://www.emotionanalysis.de/datasets/#contarga@reader
- Sitio del proyecto: https://www.emotionanalysis.de/
