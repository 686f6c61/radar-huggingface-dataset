# Caseshuis/sentiment-gradio-app

## Resumen

`sentiment-gradio-app` es un repositorio de Hugging Face publicado por el usuario Caseshuis que no contiene un modelo entrenado propio, sino una aplicación Gradio de demostración. La app expone una interfaz web sencilla para introducir una frase en inglés y obtener una predicción de sentimiento (positiva o negativa) utilizando como motor el modelo preentrenado `distilbert/distilbert-base-uncased-finetuned-sst-2-english`.

El interés del repositorio es, por tanto, puramente pedagógico y de despliegue: muestra cómo empaquetar un modelo de clasificación de sentimiento de DistilBERT en una demo local con Gradio. No aporta pesos nuevos, ni un modelo ajustado, ni datos de entrenamiento propios; toda la capacidad predictiva reside en el modelo base referenciado.

Dado que el repositorio no incluye información sobre arquitectura propia, parámetros, contexto o licencia, los datos técnicos de esta ficha se refieren al modelo subyacente (`distilbert-base-uncased-finetuned-sst-2-english`) y se marcan como "no disponible" aquellos campos que el autor no documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en el repositorio; el modelo subyacente referenciado es DistilBERT (transformer encoder, destilado de BERT-base) |
| Parametros totales | no disponible en el repositorio; el modelo subyacente tiene aproximadamente 66 millones de parámetros |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en el repositorio; el modelo subyacente admite hasta 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (según la model card: "Voer een Engelse zin in") |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio referencia el modelo de Hugging Face, que se descarga en safetensors/PyTorch) |

## Arquitectura y entrenamiento

El repositorio no define ni entrena ninguna arquitectura: es una aplicación Gradio (`app.py`) que carga el modelo `distilbert/distilbert-base-uncased-finetuned-sst-2-english` desde Hugging Face y lo sirve en `http://127.0.0.1:7860`. La arquitectura efectiva es, por tanto, la de DistilBERT, un transformer encoder obtenido por destilación de conocimiento de BERT-base, con unas 6 capas y ~66 M de parámetros, ajustado para clasificación binaria de sentimiento sobre el dataset SST-2.

No se documentan en el repositorio datos de entrenamiento, número de tokens, composición del dataset, ni procesos de RLHF o DPO. Tampoco se describen innovaciones técnicas propias; la única aportación del autor es el envoltorio Gradio y las instrucciones de ejecución local (`pip install -r requirements.txt gradio` y `python app.py`).

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) sobre frases en inglés.
- Interfaz web interactiva mediante Gradio para introducir texto y ver la predicción.
- Ejecución local en el puerto 7860 tras instalar dependencias.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas ni visión.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta capacidad multilingüe más allá del inglés.
- No se documentan modos especiales (thinking, audio, etc.).

## Casos de uso

- Demostración educativa de clasificación de sentimiento: el repositorio sirve para mostrar en clase o en un tutorial cómo cargar un modelo de Hugging Face y exponerlo con Gradio en pocas líneas.
- Prototipado rápido de una interfaz de análisis de opiniones: un desarrollador puede lanzar la app en local para probar frases en inglés y validar el comportamiento del modelo antes de integrarlo en un pipeline mayor.
- Pruebas de concepto de atención al cliente: se puede usar la app para clasificar reseñas o mensajes en inglés y comprobar si el sentimiento detectado coincide con la etiqueta esperada.
- Validación de dependencias y entorno: el repositorio permite verificar que un entorno con Python, Gradio y las librerías de Hugging Face funciona correctamente antes de abordar proyectos más complejos.
- Base para extender a otros modelos: el código de `app.py` puede adaptarse para sustituir el modelo de sentimiento por otro clasificador o por un modelo generativo, reutilizando la estructura Gradio.
- Monitorización rápida de comentarios: en un contexto de análisis de redes o foros en inglés, la app puede servir para clasificar manualmente muestras pequeñas y calibrar umbrales antes de automatizar el proceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en el repositorio; para el modelo subyacente DistilBERT (~66 M de parámetros) bastan aproximadamente 0,5-1 GB en fp32 y menos de 0,5 GB en fp16.
- GPU recomendadas: no disponible; el modelo subyacente puede ejecutarse en CPU sin problemas y en cualquier GPU consumer (por ejemplo, RTX 3060 o superior) con holgura.
- Cabe en GPU consumer: sí, el modelo subyacente es muy ligero y cabe en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: la app usa Gradio; el modelo subyacente puede servirse también con Transformers, ONNX Runtime, o convertirse a otros formatos, aunque el repositorio no documenta alternativas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sentiment-gradio-app` (este repo) | no disponible (app Gradio) | no disponible | Demo de sentimiento en inglés | no disponible | Hugging Face (0 descargas, 0 likes) |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~66 M | 512 tokens | Clasificación de sentimiento en inglés | no disponible en el repositorio | Hugging Face (modelo ampliamente usado) |
| `cardiffnlp/twitter-roberta-base-sentiment-latest` | ~125 M | 512 tokens | Sentimiento en redes sociales | no disponible en el repositorio | Hugging Face |
| `finiteautomata/bertweet-base-sentiment-analysis` | ~110 M | 128 tokens | Sentimiento en inglés | no disponible en el repositorio | Hugging Face |

La comparativa se ofrece a título orientativo: el repositorio analizado no es un modelo entrenado, sino una demo, por lo que la comparación real debe hacerse entre el modelo subyacente y las alternativas de clasificación de sentimiento.

## Limitaciones y advertencias

- El repositorio no contiene pesos propios ni documentación técnica: cualquier uso en producción depende del modelo subyacente referenciado, cuyas condiciones deben verificarse por separado.
- Solo se documenta soporte para frases en inglés; el comportamiento con otros idiomas no está garantizado.
- La clasificación es binaria (positivo/negativo), por lo que no distingue matices como neutralidad o intensidad emocional.
- Riesgo de alucinación no aplica a un clasificador, pero sí de errores de clasificación en frases ambiguas, sarcásticas o fuera de dominio.
- No se documenta licencia en el repositorio; antes de un uso comercial es imprescindible comprobar la licencia del modelo subyacente y de Gradio.
- El repositorio tiene 0 descargas y 0 likes y fue creado en 2026, lo que sugiere que no ha sido validado por la comunidad.
- No se documentan pruebas, métricas ni evaluación del comportamiento de la app.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Caseshuis/sentiment-gradio-app
- Modelo subyacente referenciado: https://huggingface.co/distilbert/distilbert-base-uncased-finetuned-sst-2-english
- Documentación de Gradio: https://www.gradio.app/docs
