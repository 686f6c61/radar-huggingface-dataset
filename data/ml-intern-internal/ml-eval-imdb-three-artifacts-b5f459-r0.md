# ml-intern-internal/ml-eval-imdb-three-artifacts-b5f459-r0

## Resumen

Este repositorio contiene un clasificador de sentimiento binario obtenido mediante ajuste fino de `distilbert/distilbert-base-uncased` sobre el conjunto de datos `stanfordnlp/imdb`. Se trata de un artefacto generado de forma automatizada por la herramienta ML Intern de Hugging Face, con fines de evaluación interna, y no de un modelo fundacional nuevo. El problema que resuelve es el análisis de sentimiento en resenas de peliculas en ingles, devolviendo una etiqueta positiva o negativa por texto.

El ajuste se realizo sobre una muestra aleatoria de 8.000 resenas del split de entrenamiento (de 25.000 disponibles, semilla 42), durante 2 epocas, con longitud maxima de secuencia de 256 tokens, tamano de lote 32, tasa de aprendizaje 2e-5 y precision fp16. La evaluacion se hizo sobre una muestra aleatoria de 2.000 resenas del split de prueba. El modelo base DistilBERT es un transformer encoder de 6 capas y unos 66 millones de parametros, destilado de BERT-base.

Su relevancia es limitada: se publica como artefacto de evaluacion con 0 descargas y 0 likes, y su interes practico reside en servir de referencia reproducible para pipelines de clasificacion de texto con DistilBERT, no en competir con modelos de lenguaje generativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas) |
| Parametros totales | Aproximadamente 66 millones (heredados de distilbert-base-uncased; no se indica en la model card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256 tokens (longitud maxima de secuencia usada en el ajuste) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el corpus de ajuste es en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | No disponible (no se especifica en la informacion proporcionada) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de DistilBERT, un transformer encoder de 6 capas y 66 millones de parametros obtenido por destilacion de BERT-base. La cabeza de clasificacion produce dos clases (sentimiento negativo y positivo). El entrenamiento se realizo sobre el split `plain_text` de `stanfordnlp/imdb`, tomando una muestra aleatoria de 8.000 resenas de las 25.000 disponibles con semilla 42, durante 2 epocas, con longitud maxima de 256 tokens, lote de 32, tasa de aprendizaje 2e-5 y fp16.

No se indica en la informacion disponible si hubo tecnicas adicionales de regularizacion, aumento de datos, RLHF o DPO (en un modelo de clasificacion discriminativa no aplicarian). El registro de entrenamiento se publico en el Space `GuillaumeSalouHF/imdb-distilbert-sentiment-trackio` y el script `train_imdb.py` esta incluido en el repositorio, lo que permite reproducir el ajuste. La evaluacion se realizo sobre una muestra aleatoria de 2.000 resenas del split de prueba, no sobre el conjunto completo.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en texto en ingles.
- Procesamiento de entradas de hasta 256 tokens; los textos mas largos deben truncarse o dividirse.
- No dispone de generacion de texto, razonamiento, codigo ni matematicas: es un modelo discriminativo.
- No soporta tool calling ni function calling.
- No soporta comportamiento de agente ni razonamiento multi-paso.
- No tiene capacidades multimodales (ni vision ni audio).
- No se documenta soporte multilingue: el ajuste se realizo exclusivamente con resenas en ingles de IMDB.

## Casos de uso

- Analisis de resenas de productos o peliculas en ingles: el modelo clasifica cada resena como positiva o negativa, adecuado para agregar opiniones a escala en un pipeline de analitica de sentimiento.
- Monitorizacion de reputacion en redes sociales: procesar menciones o comentarios en ingles y etiquetar su polaridad para detectar picos de sentimiento negativo.
- Filtrado previo en pipelines de datos: descartar o priorizar documentos segun su sentimiento antes de pasarlos a un modelo generativo mas costoso.
- Enrutamiento de tickets de soporte: clasificar quejas o comentarios de clientes en ingles para asignarlos a colas de atencion prioritaria.
- Investigacion academica y reproduccion de experimentos: el repositorio incluye el script de entrenamiento y la configuracion exacta, lo que permite reproducir el ajuste y usarlo como linea base en estudios de clasificacion de texto.
- Evaluacion de herramientas de AutoML: al ser un artefacto generado por ML Intern, sirve para comparar la calidad de ajustes automaticos frente a ajustes manuales sobre el mismo dataset.
- Clasificacion de comentarios en foros o plataformas de contenido en ingles: util como primer filtro para moderacion o analisis de comunidad.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card menciona que se evaluo sobre una muestra aleatoria de 2.000 resenas del split de prueba de IMDB con la metrica `accuracy`, pero no incluye el valor obtenido.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3-0,5 GB en fp32 para los pesos de un modelo de 66 millones de parametros; en fp16 o int8 baja a unos 0,15-0,25 GB, mas el espacio de activaciones segun el tamano de lote.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo cabe holgadamente en GPU de consumo como RTX 3060, RTX 4070 o RTX 4090, y tambien en CPU para cargas moderadas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: `transformers` con pipeline de `text-classification`, ONNX Runtime, TorchScript, y servidores de inferencia como TGI o vLLM (aunque para un encoder de este tamano suelen ser mas eficientes soluciones ligeras como FastAPI con ONNX o `optimum`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (DistilBERT IMDB) | ~66 M | 256 tokens | Clasificacion de sentimiento binaria en ingles | apache-2.0 | Hugging Face, 0 descargas |
| distilbert-base-uncased-finetuned-sst-2-english | ~66 M | 512 tokens | Clasificacion de sentimiento binaria en ingles | apache-2.0 | Hugging Face, ampliamente usado |
| BERT-base-uncased | ~110 M | 512 tokens | Modelo base, requiere ajuste | apache-2.0 | Hugging Face |
| RoBERTa-base | ~125 M | 512 tokens | Modelo base, requiere ajuste | MIT | Hugging Face |

El modelo es directamente comparable con `distilbert-base-uncased-finetuned-sst-2-english` en arquitectura y tamano, pero este ultimo esta ajustado sobre SST-2 y cuenta con un uso mucho mayor en la comunidad. No se dispone de datos de rendimiento del modelo evaluado para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El modelo se ajusto sobre una muestra de solo 8.000 resenas y 2 epocas, por lo que su rendimiento puede ser inferior al de un ajuste sobre el conjunto completo de 25.000 resenas.
- La evaluacion se realizo sobre 2.000 resenas del split de prueba, no sobre el conjunto completo; las metricas pueden variar al evaluar en el test set integro.
- Longitud maxima de 256 tokens: las resenas largas se truncan, lo que puede perder informacion relevante al final del texto.
- Entrenado exclusivamente con resenas de peliculas en ingles de IMDB: el dominio y el idioma estan muy acotados, y el rendimiento fuera de ese dominio (otros idiomas, otros tipos de texto) no esta garantizado.
- Riesgo de sesgo: el dataset IMDB puede contener sesgos de dominio y de anotacion; el modelo puede heredarlos.
- Es un clasificador binario: no detecta neutralidad ni intensidad del sentimiento, solo polaridad positiva o negativa.
- Artefacto de evaluacion interna con 0 descargas y 0 likes; no hay evidencia de uso en produccion ni de validacion externa.
- La licencia apache-2.0 permite uso comercial, pero no se documentan condiciones adicionales del autor.
- No se especifica el formato de pesos ni los tipos de cuantizacion soportados, lo que requiere inspeccionar el repositorio antes de desplegarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-imdb-three-artifacts-b5f459-r0
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset IMDB: https://huggingface.co/datasets/stanfordnlp/imdb
- Space de registro de entrenamiento: https://huggingface.co/spaces/GuillaumeSalouHF/imdb-distilbert-sentiment-trackio
- Herramienta ML Intern: https://hf.co/chat?mode=ml-intern
- Evaluacion en el conjunto de prueba completo: https://hf.co/chat?mode=ml-intern&prompt=Evaluate%20ml-intern-internal%2Fml-eval-imdb-three-artifacts-b5f459-r0%20on%20the%20full%20IMDB%20test%20set
