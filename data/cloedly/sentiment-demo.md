# Cloedly/sentiment-demo

## Resumen
Cloedly/sentiment-demo es un repositorio de Hugging Face que contiene una aplicación Gradio (`app.py`) para demostrar el análisis de sentimiento en inglés mediante `transformers.pipeline()`. No se trata de un modelo entrenado propio: el repositorio actúa como demo que envuelve el modelo `distilbert/distilbert-base-uncased-finetuned-sst-2-english`, desarrollado por el equipo de DistilBERT (Hugging Face) a partir de DistilBERT base y ajustado fino sobre el conjunto SST-2.

El propósito es puramente demostrativo: el usuario introduce una frase en inglés y la interfaz devuelve la probabilidad de que el sentimiento sea positivo o negativo. Por su naturaleza, el repositorio no aporta pesos nuevos, ni datos de entrenamiento, ni documentación técnica sobre el modelo subyacente; toda la información relevante debe consultarse en la model card del modelo DistilBERT referenciado.

Es relevante únicamente como ejemplo mínimo de despliegue de una demo Gradio con un pipeline de clasificación de sentimiento, no como un modelo a evaluar por sus capacidades propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en el repositorio (el modelo subyacente referenciado es DistilBERT, transformer destilado de BERT) |
| Parametros totales | No disponible en el repositorio (el modelo subyacente DistilBERT base tiene aproximadamente 66 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en el repositorio (el modelo subyacente DistilBERT admite hasta 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (la demo indica explicitamente que se introduzca una frase en ingles) |
| Licencia | No disponible en el repositorio |
| Formato de pesos | No aplica: el repositorio contiene una app Gradio (`app.py`), no pesos del modelo |

## Arquitectura y entrenamiento
El repositorio no define ni entrena ningún modelo. Contiene una aplicación Gradio (`app.py`, con `sdk: gradio` y `sdk_version: 6.33.0`) que carga el modelo `distilbert/distilbert-base-uncased-finetuned-sst-2-english` a través de `transformers.pipeline()` y expone una interfaz para clasificar el sentimiento de una frase en inglés en dos clases (positivo/negativo).

El modelo subyacente es un DistilBERT base ajustado fino sobre SST-2 (Stanford Sentiment Treebank). No se proporcionan en este repositorio datos sobre el número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF/DPO. No se documenta ninguna innovación técnica adicional.

## Capacidades
- Clasificación de sentimiento binaria (positivo/negativo) sobre texto en inglés.
- Interfaz web Gradio para introducir una frase y obtener probabilidades por clase.
- Uso mediante `transformers.pipeline()` en Python.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe: no disponible; la demo restringe el uso a inglés.

## Casos de uso
- Demo educativa de análisis de sentimiento: permite mostrar en un taller o tutorial cómo cargar un pipeline de `transformers` y exponerlo con Gradio en pocas líneas.
- Prototipado rápido de clasificadores de opinión: útil para validar la viabilidad de un pipeline de sentimiento antes de integrarlo en un sistema mayor.
- Filtrado preliminar de reseñas en inglés: puede emplearse para etiquetar rápidamente comentarios de usuarios como positivos o negativos en un entorno de pruebas.
- Monitorización de menciones en redes sociales en inglés: como primer paso para agregar el tono de publicaciones o comentarios en un panel interno.
- Enriquecimiento de datasets de texto en inglés: para preetiquetar muestras antes de una revisión humana o de un ajuste fino posterior.
- Ejemplo de despliegue de Spaces: sirve como plantilla para publicar una demo Gradio en Hugging Face Spaces y aprender el flujo de `app.py` + `requirements`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- El repositorio no documenta requisitos de hardware ni latencias.
- El modelo subyacente referenciado (DistilBERT base, ~66 M de parámetros) es lo suficientemente pequeño para ejecutarse en CPU en inferencia puntual y en GPUs de consumo (por ejemplo, RTX 3060 o superiores), aunque estos datos no están confirmados en la información proporcionada.
- Opciones de despliegue: la propia demo usa Gradio; el modelo subyacente puede cargarse con `transformers`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No disponible. El repositorio no incluye datos propios del modelo ni comparativas; cualquier comparación debería hacerse frente al modelo subyacente `distilbert/distilbert-base-uncased-finetuned-sst-2-english` y a otros clasificadores de sentimiento en inglés, información que no se proporciona en la búsqueda.

## Limitaciones y advertencias
- El repositorio es una demo, no un modelo publicable: no contiene pesos, licencia ni documentación técnica propia.
- La demo está restringida a frases en inglés; el comportamiento con otros idiomas no está garantizado.
- No se especifica la licencia del repositorio ni del modelo subyacente en la información disponible, por lo que el uso comercial no puede confirmarse sin consultar la model card del modelo DistilBERT referenciado.
- Riesgo de alucinación: no aplica directamente al ser una tarea de clasificación, pero la salida probabilística puede ser errónea en textos ambiguos, irónicos o fuera de dominio.
- Sesgos: no documentados en el repositorio; heredables del modelo subyacente y de SST-2.
- No hay información sobre cuantización, contexto máximo efectivo ni rendimiento medido.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de mantenimiento o soporte.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Cloedly/sentiment-demo
- Modelo subyacente referenciado: https://huggingface.co/distilbert/distilbert-base-uncased-finetuned-sst-2-english
