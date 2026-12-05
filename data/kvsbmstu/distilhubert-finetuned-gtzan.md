# kvsbmstu/distilhubert-finetuned-gtzan

## Resumen

distilhubert-finetuned-gtzan es un modelo de clasificacion de audio obtenido mediante fine-tuning de ntu-spml/distilhubert sobre el conjunto de datos GTZAN, que contiene fragmentos musicales etiquetados por genero. Lo desarrolla el usuario kvsbmstu y su proposito es asignar una etiqueta de genero musical a un clip de audio de entrada. El modelo se ha generado con la libreria Transformers y la utilidad Trainer, y se distribuye bajo licencia Apache 2.0.

Se trata de un modelo compacto, con 23.691.402 parametros totales y un tamano de repositorio de aproximadamente 0,2 GB, lo que lo hace muy ligero para despliegue en CPU o GPU de gama baja. La arquitectura subyacente es HuBERT en su variante destilada (DistilHuBERT), un transformer sobre representaciones acusticas que trabaja con caracteristicas de audio en lugar de texto. El contexto aqui no es una ventana de tokens de texto, sino la duracion de los clips de audio procesados, habitualmente fragmentos de unos 30 segundos en GTZAN.

Su relevancia es limitada pero concreta: sirve como ejemplo de fine-tuning rapido de un modelo de audio pequeno para una tarea de clasificacion de 10 clases, y resulta util como linea base para experimentos de etiquetado musical o para integrarse en pipelines de analisis de audio donde el coste computacional es un factor critico. La model card es escueta y fue generada automaticamente, por lo que buena parte de la documentacion tecnica no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilHuBERT (transformer sobre caracteristicas acusticas, derivado de HuBERT) |
| Parametros totales | 23.691.402 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa clips de audio; GTZAN usa fragmentos de unos 30 s) |
| Tipos de cuantizacion | no disponible en la model card; al ser un modelo de 23,7 M de parametros es viable en fp32, fp16 y cuantizacion dinamica int8 |
| Idiomas soportados | no disponible (tarea de audio, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de ntu-spml/distilhubert, una version destilada de HuBERT que reduce el coste computacional manteniendo la capacidad de extraer representaciones de audio auto-supervisadas. Sobre esa base se anade una cabeza de clasificacion para las 10 clases de genero de GTZAN. El fine-tuning se realizo con AdamW (betas 0,9 y 0,999, epsilon 1e-8), learning rate de 5e-5, scheduler lineal con warmup del 10 por ciento, batch de 8 en entrenamiento y evaluacion, semilla 42, dos epocas y precision mixta nativa (AMP). No se documenta el numero de tokens ni la composicion exacta del dataset mas alla de marsyas/gtzan en configuracion "all".

Los resultados de entrenamiento publicados muestran una perdida de entrenamiento de 1,7686 en la epoca 1 y 1,3471 en la epoca 2, con perdida de validacion de 1,6667 y 1,3959 respectivamente, y una precision que pasa de 0,60 a 0,66. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; es un fine-tuning supervisado convencional sobre una tarea de clasificacion. La model card no describe innovaciones tecnicas adicionales.

## Capacidades

- Clasificacion de audio en 10 clases de genero musical (segun el esquema de etiquetas de GTZAN).
- Extraccion de representaciones acusticas mediante el encoder DistilHuBERT subyacente.
- Inferencia ligera apta para CPU y GPU de gama baja gracias a sus 23,7 M de parametros.
- Integracion directa con la pipeline `audio-classification` de Transformers.
- No soporta tool calling ni function calling (es un modelo de clasificacion, no generativo).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues en el sentido de texto; opera sobre senal de audio.
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Etiquetado automatico de bibliotecas musicales: dado un clip de audio, el modelo devuelve la probabilidad por genero, lo que permite organizar catalogos pequenos o medianos sin intervencion manual, aprovechando su bajo coste de inferencia.
- Linea base en experimentos de clasificacion musical: sirve como referencia rapida para comparar tecnicas de aumento de datos, arquitecturas o preprocesado antes de invertir en modelos mayores.
- Filtrado previo en pipelines de recomendacion: al ser tan ligero, puede ejecutarse en primer nivel para descartar o etiquetar clips antes de pasar a modelos mas costosos.
- Analisis de contenido en dispositivos con recursos limitados: su tamano de 0,2 GB permite desplegarlo en Raspberry Pi o moviles con cuantizacion, para aplicaciones de demo o educativas.
- Prototipado docente y de investigacion: util para ilustrar el flujo completo de fine-tuning de un modelo de audio con Hugging Face Trainer en pocas horas de computo.
- Monitorizacion de emisoras o podcasts: clasificar segmentos musicales dentro de un flujo de audio para generar metadatos o estadisticas de programacion.
- Pruebas de integracion en endpoints de Hugging Face: el modelo esta marcado como compatible con endpoints, lo que facilita desplegarlo como servicio de clasificacion bajo demanda.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Audio Classification | GTZAN (config all, split train) | Accuracy | 0,66 |

Ademas, la model card reporta una perdida de evaluacion de 1,3959 tras dos epocas. No se han publicado en la informacion disponible resultados comparativos con otros modelos ni metricas adicionales como F1, precision o recall por clase.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32; aproximadamente 50 MB en pesos puros, con overhead adicional del runtime. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier modelo desde una GTX 1050 o superior es suficiente; A100 o H100 no aportan ventaja practica para este tamano.
- Cabe en GPU consumer: si, en todas las gamas actuales (RTX 3050, RTX 4060, RTX 4090, etc.) e incluso en iGPU.
- Opciones de despliegue: pipeline de Transformers, endpoints de Hugging Face (marcado como compatible), ONNX Runtime, TorchScript. Para audio no aplica llama.cpp ni Ollama, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera inferencia en decenas de milisegundos por clip en CPU moderna, pero es una estimacion no confirmada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| distilhubert-finetuned-gtzan (este) | 23,7 M | Clasificacion de genero musical (10 clases) | Clips de audio (~30 s) | Apache 2.0 | Hugging Face |
| ntu-spml/distilhubert | no disponible | Representaciones de audio auto-supervisadas | Clips de audio | no disponible | Hugging Face |
| facebook/hubert-base-ls960 | ~95 M | Representaciones de audio auto-supervisadas | Clips de audio | no disponible | Hugging Face |

No se dispone en la informacion proporcionada de resultados de benchmarks de estos modelos comparables sobre GTZAN, por lo que la comparacion cuantitativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- La model card fue generada automaticamente y no documenta sesgos, composicion del dataset ni limitaciones de uso; se desconoce el comportamiento fuera de la distribucion de GTZAN.
- La precision declarada de 0,66 no esta verificada y procede de un unico split; puede no generalizar a otros conjuntos o a audio real con ruido.
- GTZAN es un dataset conocido por contener duplicados y artefactos, lo que puede inflar o distorsionar las metricas de evaluacion.
- Solo cubre 10 generos musicales; cualquier audio fuera de ese esquema (voz, efectos, generos no representados) producira etiquetas poco fiables.
- Riesgo de alucinacion en el sentido de asignar una clase con alta confianza a audio no musical o ambiguo; conviene aplicar umbrales de confianza.
- No hay informacion sobre el tratamiento de idiomas ni sobre sesgos culturales en la definicion de generos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo se distribuye tal cual.
- Para produccion, conviene validar con un conjunto propio y considerar modelos de audio de mayor tamano si la precision es critica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kvsbmstu/distilhubert-finetuned-gtzan
- Modelo base: https://huggingface.co/ntu-spml/distilhubert
- Dataset GTZAN en Hugging Face: https://huggingface.co/datasets/marsyas/gtzan
- Documentacion de Transformers para audio-classification: https://huggingface.co/docs/transformers/tasks/audio_classification
