# faizath/distilhubert-finetuned-gtzan

## Resumen

`faizath/distilhubert-finetuned-gtzan` es un modelo de clasificacion de audio obtenido al afinar (fine-tuning) el modelo base `ntu-spl/distilhubert` sobre el conjunto de datos GTZAN, un corpus clasico de generos musicales compuesto por 1.000 fragmentos de audio de 30 segundos etiquetados en 10 generos (blues, clasica, country, disco, hip-hop, jazz, metal, pop, reggae y rock). Lo publica el usuario `faizath` en Hugging Face y esta pensado para la tarea `audio-classification` dentro del pipeline de Hugging Face.

El modelo resuelve el problema de etiquetar automaticamente fragmentos musicales por genero. Su relevancia practica radica en que DistilHuBERT es una version destilada de HuBERT que reduce el coste computacional manteniendo una calidad razonable para tareas de clasificacion de audio, lo que permite desplegarlo en entornos con recursos limitados. Con 23,69 millones de parametros y un tamano de repositorio de 0,1 GB, es un modelo ligero y facil de integrar en pipelines de procesamiento de audio.

El autor declara una precision (accuracy) de 0,89 sobre el conjunto de evaluacion de GTZAN. Se trata de un modelo pequeno, de licencia Apache 2.0, con pesos en formato safetensors y sin datos de idioma (no aplica, al ser un modelo de audio).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HuBERT destilado (DistilHuBERT), transformer para representaciones de audio |
| Parametros totales | 23.691.402 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; la ventana depende de la longitud del fragmento de entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `ntu-spl/distilhubert`, una variante destilada de HuBERT (Hidden-Unit BERT) disenada para representaciones de audio auto-supervisadas. HuBERT procesa espectrogramas de audio mediante un encoder transformer y aprende representaciones a partir de unidades discretas; DistilHuBERT reduce el numero de capas y parametros respecto al HuBERT original para disminuir el coste de inferencia. El modelo resultante tiene 23,69 millones de parametros.

El ajuste fino se realizo sobre el dataset `marsyas/gtzan` (configuracion `all`, split `train` segun los metadatos de la model card) mediante la libreria `transformers` (etiqueta `generated_from_trainer`). No se dispone de informacion sobre hiperparametros, numero de epocas, tasa de aprendizaje, composicion exacta del conjunto de entrenamiento ni sobre el uso de tecnicas de regularizacion o aumento de datos. Tampoco se documenta si hubo etapas adicionales de destilacion o ajuste especifico durante el fine-tuning.

## Capacidades

- Clasificacion de audio en 10 generos musicales segun las etiquetas de GTZAN.
- Extraccion de representaciones de audio mediante el encoder DistilHuBERT subyacente.
- Inferencia ligera: 23,69 millones de parametros permiten ejecucion en CPU y GPU de gama baja.
- Integracion directa con el pipeline `audio-classification` de Hugging Face `transformers`.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues de texto.
- No dispone de modo thinking, vision ni procesamiento de audio en tiempo real documentado.

## Casos de uso

- Clasificacion automatica de generos musicales en bibliotecas y catalogos: el modelo etiqueta fragmentos de audio en uno de los 10 generos de GTZAN, util para organizar colecciones musicales o alimentar sistemas de recomendacion.
- Prototipado rapido de pipelines de analisis de audio: al ser un modelo pequeno con licencia Apache 2.0, sirve como linea base para comparar enfoques antes de invertir en modelos mayores.
- Filtrado y moderacion de contenido musical: permite detectar generos concretos (por ejemplo, metal o hip-hop) en flujos de subida de contenido para aplicar politicas de curacion.
- Investigacion academica en clasificacion de audio: sirve como punto de partida reproducible para estudiar el efecto del fine-tuning de DistilHuBERT sobre GTZAN.
- Sistemas de recomendacion musical: la etiqueta de genero puede combinarse con metadatos para mejorar la personalizacion de listas de reproduccion.
- Analisis de tendencias en plataformas de streaming: clasificar lotes de canciones por genero para agregar estadisticas de consumo por categoria.
- Educacion y demos: ejemplo didactico de fine-tuning de modelos de audio con `transformers` y el `Trainer` de Hugging Face.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados, `verified: false`):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Audio Classification | GTZAN (`marsyas/gtzan`, config `all`, split `train`) | Accuracy | 0,89 |

No se han publicado en la informacion disponible resultados adicionales (F1, precision, recall, matriz de confusion) ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano (23,69 millones de parametros, ~95 MB en fp32), la huella de memoria es muy reducida y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el modelo es lo bastante pequeno para ejecutarse en CPU y en GPUs de gama baja (por ejemplo, GTX 1650 o superiores) sin problemas.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer actual y tambien en CPU.
- Opciones de despliegue: pipeline `audio-classification` de Hugging Face `transformers`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de audio de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `faizath/distilhubert-finetuned-gtzan` | 23,69 M | no disponible (audio) | Accuracy 0,89 en GTZAN (declarado por el autor) | Apache 2.0 | Hugging Face |
| `ntu-spl/distilhubert` (modelo base) | no disponible | no disponible (audio) | no disponible | no disponible | Hugging Face |
| HuBERT base (modelo no destilado) | no disponible en la informacion | no disponible (audio) | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas afinadas sobre GTZAN.

## Limitaciones y advertencias

- La metrica de accuracy (0,89) esta declarada por el autor y marcada como no verificada (`verified: false`); no se ha validado de forma independiente.
- El dataset GTZAN tiene limitaciones conocidas en la literatura (posibles duplicados y artefactos), lo que puede inflar la precision reportada.
- No se documenta el split exacto de evaluacion ni la metodologia de particion, por lo que el 0,89 puede no ser directamente comparable con otros trabajos.
- El modelo esta especializado en los 10 generos de GTZAN; no generaliza a otras taxonomias musicales sin reentrenamiento.
- No hay informacion sobre sesgos, robustez frente a ruido, calidad de grabacion o fragmentos de distinta duracion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `ntu-spl/distilhubert` debe verificarse por separado en cuanto a sus condiciones.
- No se documentan limitaciones de contexto ni de idioma porque el modelo opera sobre audio, no sobre texto.
- Para produccion conviene validar el rendimiento en el dominio concreto de aplicacion y considerar modelos mayores si se requiere mayor precision.

## Enlaces

- Hugging Face: https://huggingface.co/faizath/distilhubert-finetuned-gtzan
- Modelo base: https://huggingface.co/ntu-spl/distilhubert
- Dataset GTZAN en Hugging Face: https://huggingface.co/datasets/marsyas/gtzan
