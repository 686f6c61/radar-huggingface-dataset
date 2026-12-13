# 2000BC/hausa-model2vec-labse

## Resumen

Hausa Model2Vec (distilled from LaBSE) es un modelo de embeddings estaticos para hausa desarrollado por el autor 2000BC en el marco del proyecto COEN870 de la Universidad Ahmadu Bello (Zaria, Nigeria). Se obtiene destilando el modelo multilingue LaBSE mediante Model2Vec, una tecnica que sustituye el encoder transformer por una tabla de embeddings estatica de 256 dimensiones, lo que reduce drasticamente el coste computacional de la inferencia a cambio de renunciar al contexto dinamico.

El modelo esta orientado a clasificacion de texto y tareas de similitud semantica en hausa, un idioma de bajos recursos. El autor anade al vocabulario palabras frecuentes del corpus MasakhaNEWS en hausa, lo que reduce la fragmentacion (aproximadamente 1,04 piezas por palabra) frente a otros profesores probados. Con un clasificador SVM lineal sobre sus embeddings alcanza 85,5 de macro F1 en la clasificacion tematica de MasakhaNEWS Hausa, un resultado a la altura de Potion-multilingual-128M (85,4).

El repositorio tiene 130.418.688 parametros en formato safetensors y ocupa 0,5 GB. Es relevante para escenarios de produccion con recursos limitados o alto volumen de peticiones, donde un modelo estatico ofrece latencia muy baja en CPU, aunque no debe confundirse con un modelo generativo: no produce texto ni razona, solo genera representaciones vectoriales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estaticos (Model2Vec, destilado de LaBSE) |
| Parametros totales | 130.418.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos estaticos en safetensors) |
| Idiomas soportados | hausa (ha) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Dimension del embedding | 256 |
| Libreria | model2vec |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Model2Vec: en lugar de un transformer con atencion, utiliza una tabla de embeddings estatica que asigna un vector fijo a cada token y agrega los vectores de la secuencia (tipicamente mediante pooling) para producir la representacion final. Se obtiene por destilacion del modelo LaBSE, un encoder multilingue de frases, y el autor amplia el vocabulario con palabras frecuentes del corpus MasakhaNEWS en hausa para reducir la tokenizacion excesiva.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset de destilacion ni si se aplicaron tecnicas de ajuste adicionales como RLHF o DPO (no aplicables a un modelo de embeddings). La innovacion principal es la propia destilacion a embeddings estaticos de 256 dimensiones, que permite inferencia en CPU con coste minimo, junto con la adaptacion del vocabulario al hausa.

## Capacidades

- Generacion de embeddings de texto para hausa, aptos para clasificacion, similitud semantica y clustering.
- Clasificacion tematica de noticias en hausa (evaluada en MasakhaNEWS con SVM lineal).
- Tokenizacion eficiente del hausa, con aproximadamente 1,04 piezas por palabra.
- Inferencia rapida en CPU gracias a la naturaleza estatica del modelo.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al hausa (etiqueta de idioma `ha`).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Clasificacion de noticias en hausa: el modelo genera embeddings que, combinados con un clasificador lineal como SVM, permiten etiquetar noticias por tematica; el autor reporta 85,5 de macro F1 en MasakhaNEWS Hausa.
- Filtrado y enrutamiento de contenido en plataformas de noticias en hausa: los embeddings permiten agrupar o dirigir articulos a secciones sin necesidad de un LLM.
- Busqueda semantica en corpus hausa: indexar documentos con los vectores de 256 dimensiones y recuperar por similitud coseno con latencia muy baja.
- Deduplicacion y deteccion de near-duplicates en grandes colecciones de texto hausa, aprovechando el bajo coste por documento.
- Moderacion de contenido asistida: clasificar mensajes o comentarios en hausa por categoria con un clasificador entrenado sobre los embeddings.
- Analisis de opiniones y agrupamiento tematico en encuestas o redes sociales en hausa mediante clustering de embeddings.
- Preprocesamiento en pipelines de NLP para hausa de bajos recursos, donde un modelo estatico sirve como extractor de caracteristicas barato antes de etapas mas costosas.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| MasakhaNEWS Hausa (clasificacion tematica, SVM lineal) | Macro F1 | 85,5 |
| Potion-multilingual-128M (referencia del autor) | Macro F1 | 85,4 |
| Fragmentacion de palabras en hausa | Piezas por palabra | ~1,04 |

No se han publicado en la informacion disponible resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros), que ademas no aplican a un modelo de embeddings.

## Requisitos de hardware

- VRAM estimada para inferencia: minima; el modelo cabe holgadamente en cualquier GPU consumer y funciona en CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU moderna (RTX 3060 o superior) acelera el proceso, pero no es necesaria.
- Cabe en GPU consumer: si, en todas, dado su tamano de 0,5 GB.
- Opciones de despliegue: libreria `model2vec` (StaticModel), con integracion habitual en pipelines de scikit-learn para clasificacion.
- Latencia y throughput: no disponibles de forma numerica; por diseno, la inferencia estatica en CPU es de orden de microsegundos a milisegundos por lote pequeno, muy inferior a un transformer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro F1 (MasakhaNEWS Hausa) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 2000BC/hausa-model2vec-labse | 130,4 M | no disponible | 85,5 | no disponible | Hugging Face |
| Potion-multilingual-128M | 128 M (aprox.) | no disponible | 85,4 | no disponible | Hugging Face |
| LaBSE (profesor) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a los datos aportados por el autor; no se dispone de informacion sobre otros modelos estaticos especificos para hausa.

## Limitaciones y advertencias

- Modelo de embeddings estaticos: no genera texto ni mantiene contexto conversacional; cada token tiene un vector fijo independientemente de la frase.
- Rendimiento limitado al hausa; no se ha evaluado en otros idiomas.
- Licencia no disponible: verificar los terminos antes de cualquier uso comercial.
- Riesgo de sesgos derivado de los corpus de destilacion (LaBSE y MasakhaNEWS), no evaluado por el autor.
- El rendimiento reportado (85,5 macro F1) se obtiene con un clasificador SVM lineal especifico; otros clasificadores pueden dar resultados distintos.
- Modelo con cero descargas y cero likes en el momento de la consulta: poca validacion externa y sin mantenimiento conocido.
- No apto para tareas que requieran comprension profunda del contexto, razonamiento o generacion.

## Enlaces

- Hugging Face: https://huggingface.co/2000BC/hausa-model2vec-labse
