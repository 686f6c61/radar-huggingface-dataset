# fdd27-gr3/pedro_usuario-distilbert-base-uncased-rf2881ab2-578f-4a8f-ac5d-50151a1051fd

## Resumen

`pedro_usuario-distilbert-base-uncased-rf2881ab2-578f-4a8f-ac5d-50151a1051fd` es un clasificador binario de discurso de odio (hate speech) obtenido mediante fine-tuning de `distilbert/distilbert-base-uncased`. Lo publica el usuario `fdd27-gr3`, identificado en la model card como el grupo 3 de la asignatura FDD (UDC, curso 2026/2027), dentro de una petición de entrenamiento concreta (`f2881ab2-578f-4a8f-ac5d-50151a1051fd`). El modelo devuelve dos etiquetas: `0` (no hate speech) y `1` (hate speech).

Se trata de un modelo encoder-only de la familia DistilBERT, con 66.955.010 parámetros y un tamaño de repositorio de 0,3 GB en formato safetensors. La entrada se trunca a 256 tokens y el modelo está entrenado únicamente en inglés. Su relevancia es limitada: es un artefacto académico de bajo perfil (0 descargas y 0 likes en el momento de la consulta), pero resulta útil como ejemplo reproducible de un pipeline de clasificación de contenido tóxico con métricas publicadas y licencia permisiva (Apache 2.0).

El modelo se distribuye a través de la librería `transformers` y es compatible con Text Embeddings Inference (TEI) y con endpoints alojados, lo que permite desplegarlo como servicio de moderación sin infraestructura propietaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder-only destilado de BERT) |
| Parametros totales | 66.955.010 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (truncado en la entrada); longitud máxima nativa de DistilBERT: no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/ONNX no publicadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea (pipeline) | text-classification |
| Etiquetas | `0` = not hate speech, `1` = hate speech |
| Modelo base | distilbert/distilbert-base-uncased |
| Libreria | transformers |
| Tamano del repositorio | 0,3 GB |
| Compatibilidad de despliegue | Text Embeddings Inference (TEI), endpoints compatibles |

## Arquitectura y entrenamiento

La arquitectura es DistilBERT, un transformer encoder-only obtenido por destilación de `bert-base-uncased`, con 6 capas y 66,9 millones de parámetros. Sobre esa base se ha añadido una cabeza de clasificación binaria para la tarea de detección de discurso de odio. El modelo procesa texto en inglés sin distinción de mayúsculas (`uncased`) y trunca las secuencias a 256 tokens, lo que limita el análisis a fragmentos relativamente cortos.

El entrenamiento se realizó mediante fine-tuning con LoRA, con los pesos fusionados posteriormente en el modelo final. Los hiperparámetros publicados son: 3 épocas, learning rate de 2e-05 y un 80 % de las filas destinadas a entrenamiento. El conjunto de datos es `d8c30d23-e6ce-42b7-a94c-22823b268ebf`, versión `v1`, con 2394 filas de entrenamiento. La evaluación se hizo sobre un split de test de 299 filas que, según la model card, no se utilizó ni para entrenar ni para seleccionar la mejor época. No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa, algo esperable en un modelo encoder-only de clasificación.

## Capacidades

- Clasificación binaria de texto en inglés: distingue entre discurso de odio (`1`) y no discurso de odio (`0`).
- Procesamiento de entradas de hasta 256 tokens, con truncado automático de secuencias más largas.
- Inferencia por lotes mediante el pipeline `text-classification` de `transformers`.
- Compatibilidad con Text Embeddings Inference (TEI) y con endpoints alojados.
- No dispone de generación de texto, razonamiento multi-paso, tool calling, function calling ni capacidades de agente.
- No dispone de capacidades multimodales (visión, audio) ni de modo de razonamiento extendido.
- Soporte multilingüe: únicamente inglés.

## Casos de uso

- Moderación de comentarios en plataformas en inglés: el modelo puede puntuar cada comentario con una probabilidad de hate speech y activar una cola de revisión humana por encima de un umbral configurable. Su ventana de 256 tokens es suficiente para comentarios cortos típicos de foros y redes.
- Filtrado previo en pipelines de ingestión de datos: antes de entrenar otros modelos con corpus de redes sociales, se puede usar este clasificador para descartar o etiquetar contenido tóxico y reducir el riesgo de sesgos indeseados en el dataset resultante.
- Sistemas de alerta temprana en comunidades online: integrado como servicio TEI, permite evaluar en tiempo real el flujo de mensajes y generar avisos a moderadores cuando la tasa de positivos supera un umbral.
- Anotación asistida para investigación en ciencias sociales: el modelo sirve como preetiquetador que acelera el etiquetado manual de corpus, con revisión posterior por anotadores humanos para corregir los falsos positivos y negativos.
- Evaluación comparativa de técnicas de ajuste: al ser un fine-tuning LoRA documentado con métricas sobre un split reservado, es un caso de referencia útil para comparar configuraciones de entrenamiento en tareas de clasificación tóxica.
- Prototipado educativo y reproducibilidad: el modelo y sus hiperparámetros están publicados, lo que permite reproducir el experimento en un entorno docente con recursos limitados (0,3 GB de pesos y una GPU consumer).
- Filtrado de respuestas en asistentes conversacionales: como capa de seguridad adicional, se puede aplicar a las respuestas generadas por un LLM antes de mostrarlas al usuario, aunque su cobertura se limita a texto en inglés.

## Benchmarks y rendimiento

Los únicos resultados publicados en la model card corresponden al split de test de 299 filas:

| Metrica | Valor |
|---|---|
| Accuracy | 0,7559 |
| F1 (macro) | 0,7456 |
| F1 clase 1 | 0,6946 |
| Precision clase 1 | 0,7034 |
| Recall clase 1 | 0,6860 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,3 GB en precisión completa (fp32) para los 66,9 millones de parámetros; aproximadamente 0,15 GB en fp16. Con el overhead de activaciones y del runtime de PyTorch, el consumo real se sitúa en torno a 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; no requiere A100 ni H100. Funciona en GPUs consumer como GTX 1650, RTX 3060, RTX 4090, así como en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna, e incluso en CPU con latencias aceptables para lotes pequeños.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), Text Embeddings Inference (TEI) y endpoints compatibles. No se han publicado pesos GGUF ni ONNX en el repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`pedro_usuario-distilbert-base-uncased-...`) | 66,9 M | 256 tokens (truncado) | Clasificación binaria de hate speech | Apache 2.0 | Hugging Face, 0 descargas |
| `distilbert/distilbert-base-uncased` | 66,9 M | 512 tokens (nativo de DistilBERT) | Modelo base (masked LM) | Apache 2.0 | Hugging Face, ampliamente usado |
| `bert-base-uncased` | 110 M | 512 tokens | Modelo base (masked LM) | Apache 2.0 | Hugging Face, ampliamente usado |

No se dispone de datos de benchmarks de modelos comparables de clasificación de hate speech en la información proporcionada, por lo que la comparativa se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- El rendimiento es moderado: accuracy de 0,7559 y F1 macro de 0,7456 sobre 299 filas de test, lo que implica una tasa de error considerable para uso en producción sin revisión humana.
- El conjunto de entrenamiento es pequeño (2394 filas), lo que aumenta el riesgo de sobreajuste y de baja generalización a dominios distintos del corpus original.
- Solo admite inglés; cualquier texto en otro idioma producirá predicciones poco fiables.
- La entrada se trunca a 256 tokens, por lo que textos largos pierden información relevante.
- Riesgo de alucinación no aplicable en sentido estricto (es un clasificador, no un generador), pero sí existe riesgo de falsos positivos y falsos negativos, especialmente en expresiones ambiguas, ironía o lenguaje coloquial.
- Sesgos conocidos: no se documentan análisis de sesgo por género, raza o religión; dado el tamaño y origen del dataset, es probable que existan sesgos no cuantificados.
- Licencia Apache 2.0: permite uso comercial y modificación, pero no se ofrece ninguna garantía sobre el comportamiento del modelo.
- Al ser un artefacto académico con 0 descargas, no hay evidencia de uso en producción ni mantenimiento posterior.
- La model card no documenta la composición del dataset ni el proceso de anotación, lo que dificulta evaluar la calidad de las etiquetas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fdd27-gr3/pedro_usuario-distilbert-base-uncased-rf2881ab2-578f-4a8f-ac5d-50151a1051fd
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Perfil del autor: https://huggingface.co/fdd27-gr3
