# Jaydeb2025/ticket-router-banking77

## Resumen

`ticket-router-banking77` es un clasificador de intenciones (intent classification) afinado a partir de `distilbert-base-uncased`, desarrollado por el usuario Jaydeb2025. Toma un mensaje corto de un cliente en ingles y predice a cual de las 77 clases de intencion del dataset BANKING77 pertenece, de modo que el ticket pueda enrutarse automaticamente al equipo adecuado. Ademas del clasificador, la model card describe una politica de enrutamiento basada en umbral de confianza y margen sobre la segunda clase, que decide que tickets son seguros de automatizar y cuales deben pasar a revision humana.

El modelo tiene 67.012.685 parametros y un tamano de repositorio de 0,3 GB en formato safetensors, con una longitud maxima de secuencia de 128 tokens durante el entrenamiento. Es relevante porque demuestra el patron habitual de despliegue de un clasificador pequeno y barato para triaje de soporte: en lugar de usar un LLM generativo, se emplea un encoder destilado que ofrece inferencia de baja latencia y un punto de operacion configurable (automatizacion frente a precision) mediante una curva de umbral documentada.

Sus cifras declaradas son 91,9 % de accuracy y 91,9 % de macro F1 en el split de test de BANKING77 (3.080 mensajes), y con la politica por defecto (confianza >= 0,60 y margen >= 0,15 sobre la segunda clase) autoenruta el 91,5 % de los tickets con un 95,7 % de acierto en ese subconjunto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT-base) |
| Parametros totales | 67.012.685 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer de tipo DistilBERT, inicializado desde `distilbert-base-uncased` y adaptado a una cabeza de clasificacion de 77 clases. No emplea atencion lineal, SSM ni mezcla de expertos: es un modelo denso de 67 millones de parametros pensado para clasificacion de secuencias cortas con una ventana de 128 tokens.

El entrenamiento se realizo sobre el split de entrenamiento de BANKING77, reservando un 10 % para validacion. Hiperparametros declarados: 4 epocas, batch size 32, learning rate 5e-5, weight decay 0,01 y longitud maxima 128. La seleccion del checkpoint se hizo por mejor macro F1 en validacion, sin usar el split de test para elegir modelo. Antes de entrenar se eliminaron textos duplicados y cualquier texto de entrenamiento que apareciera tambien en el conjunto de test, una practica de higiene de datos que reduce el riesgo de fuga de informacion. No se documenta RLHF, DPO ni ajuste por preferencias, lo cual es coherente con una tarea de clasificacion supervisada.

La innovacion practica no esta en la arquitectura sino en la capa de decision: una politica de enrutamiento con dos condiciones (umbral de confianza y margen sobre la segunda clase) que permite ajustar el compromiso entre porcentaje de tickets autoenrutados y precision en esa porcion. La model card publica la curva completa de ese compromiso en `reports/threshold_tradeoff.csv`.

## Capacidades

- Clasificacion de texto en 77 clases de intencion del dominio bancario y de soporte al cliente (BANKING77).
- Prediccion de top-k etiquetas con sus puntuaciones, mediante el pipeline `text-classification` de `transformers` con `top_k`.
- Enrutamiento con abandono a humano: la politica de confianza y margen identifica los casos ambiguos que deben revisarse manualmente.
- Procesamiento de mensajes cortos en ingles; la ventana de 128 tokens cubre la longitud tipica de un ticket breve.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades de vision, audio ni generacion de texto libre.
- No es multilingue: solo ingles.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Triaje automatico de tickets de banca: el modelo clasifica cada mensaje entrante en una de las 77 intenciones y el sistema lo asigna a la cola correspondiente; con la politica por defecto se autoenrutan el 91,5 % de los mensajes con un 95,7 % de acierto en ese subconjunto.
- Enrutamiento con derivacion a humano: los tickets cuya confianza no alcanza 0,60 o cuyo margen sobre la segunda clase es inferior a 0,15 se marcan para revision, lo que permite automatizar solo la cola de alta certeza.
- Clasificacion previa a un LLM: usar el modelo como primera etapa barata que etiqueta la intencion y solo invocar un modelo generativo para los casos de baja confianza o para redactar la respuesta, reduciendo coste y latencia.
- Analitica de volumen por intencion: agregar las predicciones sobre el historico de tickets para medir la distribucion de motivos de contacto y detectar picos en intenciones concretas como pagos pendientes o tarjetas no recibidas.
- Ajuste del punto de operacion por equipo: recalibrar el umbral de confianza segun el coste del error de cada cola; subirlo reduce la automatizacion y aumenta la precision, bajarlo hace lo contrario, con la curva publicada como guia.
- Deteccion de confusiones entre intenciones proximas: el informe `reports/top_confusions.csv` permite identificar los pares de clases que mas se confunden (por ejemplo, distintos tipos de pagos pendientes o fallidos) y decidir si conviene fusionarlos o anadir reglas.
- Base para reentrenamiento en dominio propio: al ser un DistilBERT con licencia Apache 2.0 y codigo de entrenamiento publicado, sirve como punto de partida para afinar sobre el catalogo de intenciones de una organizacion concreta.
- Clasificacion por lotes de bajo coste: al tratarse de un encoder de 67 millones de parametros con secuencias de 128 tokens, el procesamiento de grandes volumenes de mensajes es viable en CPU o en una unica GPU pequena.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de BANKING77 (3.080 mensajes). Las metricas figuran como no verificadas (`verified: false`) en el model-index.

| Metrica | Valor |
|---|---|
| Accuracy | 0,9185 (91,9 %) |
| Macro F1 | 0,9185 (91,9 %) |
| Weighted F1 | 91,9 % (segun la model card) |

Vista de negocio con la politica de enrutamiento por defecto (confianza >= 0,60 y margen >= 0,15 sobre la segunda clase):

| Metrica | Valor |
|---|---|
| Tickets autoenrutados | 91,5 % |
| Precision en el subconjunto autoenrutado | 95,7 % |
| Tickets derivados a revision humana | 8,5 % (resto) |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones numericas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 270 MB solo de pesos (67 millones de parametros), mas activaciones para secuencias de 128 tokens; en la practica cabe holgadamente en menos de 1 GB.
- En fp16 o bf16 los pesos ocupan unos 135 MB, con un pico de memoria total inferior a 1 GB.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050 Ti, GTX 1650, RTX 3050, RTX 3060, RTX 4060 y RTX 4090; tambien es viable en CPU para volumenes moderados.
- GPU de centro de datos (A100, H100, L4, T4) no son necesarias; se usarian solo para servir muchos lotes en paralelo.
- Opciones de despliegue: `transformers` con el pipeline `text-classification`, Hugging Face Text Embeddings Inference (el repo esta marcado como `text-embeddings-inference` y `endpoints_compatible`), y en general cualquier runtime que cargue safetensors de `transformers`. No se documentan conversiones a GGUF, ONNX ni recetas de Ollama o llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo y la longitud de secuencia (128 tokens) cabe esperar inferencia por debajo de decenas de milisegundos por mensaje en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de modelos comparables sobre BANKING77, por lo que las cifras de rendimiento de las alternativas se indican como no disponibles en lugar de estimarse.

| Modelo | Parametros | Contexto | Accuracy BANKING77 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Jaydeb2025/ticket-router-banking77` | 67.012.685 | 128 tokens | 91,9 % (declarado, no verificado) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased` sin afinar | ~66 M | 512 tokens | no disponible | Apache 2.0 | Hugging Face |
| `bert-base-uncased` afinado para clasificacion | ~110 M | 512 tokens | no disponible | Apache 2.0 | Hugging Face |
| Encoders de frases tipo USE / Dual Sentence Encoder (Casanueva et al., 2020) | no disponible | no disponible | no disponible | no disponible | paper arXiv:2003.04807 |

Como referencia cualitativa, el modelo base `distilbert-base-uncased` tiene una ventana nominal de 512 tokens, mientras que este afinamiento se entreno con 128, de modo que no conviene usarlo con secuencias mas largas de las vistas en entrenamiento. El articulo de Casanueva et al. (2020) es la referencia metodologica del dataset BANKING77 y de los encoders duales de frases para deteccion de intenciones, pero en la informacion disponible no se recogen sus cifras concretas.

## Limitaciones y advertencias

- Entrenado en un unico dominio (BANKING77) y con textos relativamente limpios; los tickets reales son mas largos, mas ruidosos y suelen contener varios problemas a la vez, por lo que cabe esperar precision inferior hasta afinar con datos propios.
- Solo ingles; no debe usarse con mensajes en otros idiomas.
- Las puntuaciones de confianza no son probabilidades calibradas; el umbral debe reajustarse sobre datos propios antes de fijar la politica de enrutamiento.
- Varias intenciones son semanticamente muy proximas (distintos tipos de pagos pendientes o fallidos) y concentran la mayor parte de los errores; conviene revisar `reports/top_confusions.csv`.
- No es adecuado para gestion completamente automatizada de fraudes, incidencias de seguridad o reclamaciones legales sin supervision humana.
- El modelo refleja los sesgos y las formas de expresion presentes en el dataset de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el dataset BANKING77 se distribuye bajo CC BY 4.0, por lo que hay que respetar la atribucion correspondiente.
- Las metricas publicadas estan marcadas como no verificadas en el model-index; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia externa de uso en produccion.
- La ventana efectiva es de 128 tokens; mensajes mas largos se truncan y pueden perder informacion relevante para la clasificacion.
- No hay versiones cuantizadas ni formatos alternativos publicados, lo que limita su uso en runtimes que no carguen safetensors de `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jaydeb2025/ticket-router-banking77
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Jaydeb2025/ticket-router
- Dataset BANKING77: https://huggingface.co/datasets/PolyAI/banking77
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Paper de referencia (Casanueva et al., 2020): https://arxiv.org/abs/2003.04807
- Repositorio de codigo, entrenamiento y evaluacion: enlazado desde el Space indicado arriba (URL directa no disponible en la informacion proporcionada)
