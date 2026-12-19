# fdd27-gr3/qa-user-distilbert-base-uncased-red9e4ae2-de3d-4da4-bbfe-c1953b0604db

## Resumen

El modelo `qa-user-distilbert-base-uncased-red9e4ae2-de3d-4da4-bbfe-c1953b0604db` es un clasificador binario de discurso de odio (hate speech) en ingles, obtenido mediante fine-tuning de `distilbert/distilbert-base-uncased` (revision `12040accade4e8a0f71eabdb258fecc2e7e948be`). Lo publica el usuario `fdd27-gr3`, identificado en la model card como el grupo 3 de la asignatura FDD (UDC, curso 2026/2027), como parte de un trabajo academico con identificador de peticion `ed9e4ae2-de3d-4da4-bbfe-c1953b0604db`.

El modelo resuelve una tarea de clasificacion supervisada de una sola etiqueta: dado un texto en ingles, devuelve `0` (no hate speech) o `1` (hate speech). Se apoya en una arquitectura transformer encoder destilada de BERT (DistilBERT), con 66.955.010 parametros y pesos en formato safetensors, lo que lo hace ligero y adecuado para inferencia de baja latencia en CPU o GPU consumer.

Su relevancia es limitada y de caracter experimental: se trata de un artefacto academico con 0 descargas y 0 likes en el Hub, entrenado con solo 4000 filas y evaluado sobre 500 filas, por lo que debe considerarse una prueba de concepto de moderacion de contenido y no un clasificador listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT), tarea de clasificacion de secuencias |
| Parametros totales | 66.955.010 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (las entradas se truncan a 256 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion posterior con herramientas estandar, no documentada por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Otros metadatos del Hub: tamano del repositorio 0,3 GB, pipeline `text-classification`, tags `hate-speech`, `text-embeddings-inference`, `endpoints_compatible`, creado el 2026-12-19 y actualizado el mismo dia.

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un transformer encoder de 6 capas obtenido por destilacion de BERT-base, sin distincion de mayusculas en el tokenizador. Sobre esa base se anade una cabeza de clasificacion binaria para la tarea de hate speech. El fine-tuning se realizo con LoRA y posteriormente se fusionaron los pesos adaptadores en el modelo base, de modo que la inferencia se hace con el modelo completo sin adaptadores separados.

El entrenamiento uso el dataset `1c89b843-98da-4ac6-be88-acb6cad5807c`, version `v3`, con 4000 filas, de las cuales el 80 % se destinaron a entrenamiento (0,8 de las filas). Hiperparametros declarados: 3 epocas y tasa de aprendizaje 2e-05. La evaluacion se hizo sobre un split de test de 500 filas que no se uso ni para entrenar ni para seleccionar la mejor epoca. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion, ni la composicion detallada del dataset mas alla del numero de filas.

## Capacidades

- Clasificacion binaria de texto en ingles: devuelve la etiqueta `0` (no hate speech) o `1` (hate speech).
- Clasificacion de una sola etiqueta por fragmento de texto, con truncado a 256 tokens.
- Inferencia ligera mediante `transformers` (`pipeline("text-classification")`), con soporte de `text-embeddings-inference` y endpoints compatibles segun los tags del Hub.
- No soporta generacion de texto, razonamiento multi-paso, codigo ni matematicas: es un encoder discriminativo, no un modelo generativo.
- No dispone de tool calling ni function calling.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue: no disponible; solo ingles (`en`).

## Casos de uso

- Moderacion basica de comentarios en foros o redes en ingles: el modelo puede etiquetar comentarios como hate speech o no hate speech en tiempo real, aprovechando su tamano reducido y su contexto de 256 tokens, suficiente para comentarios cortos.
- Filtrado previo en pipelines de contenido generado por usuarios: como primera capa de criba antes de un revisor humano o de un modelo mayor, dado su bajo coste de inferencia en CPU.
- Prototipado academico y experimentacion en clase: el modelo sirve como ejemplo reproducible de fine-tuning con LoRA sobre DistilBERT y de evaluacion con F1 macro.
- Analisis de conjuntos de datos historicos de comentarios: clasificacion por lotes de corpus en ingles de hasta 256 tokens por documento para estudios de incidencia de discurso de odio.
- Senal auxiliar en sistemas de recomendacion o ranking de contenido: usar la probabilidad de la clase 1 como caracteristica adicional para degradar contenido potencialmente ofensivo.
- Deteccion de casos para revision humana en plataformas pequenas: priorizar la cola de moderacion con los textos de mayor probabilidad de hate speech, reduciendo el volumen que llega a revision manual.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un split de test de 500 filas no usado en entrenamiento ni en seleccion de epoca:

| Metrica | Valor |
|---|---|
| Accuracy | 0,8000 |
| F1 (macro) | 0,7562 |
| F1 clase 1 | 0,6528 |
| Precision clase 1 | 0,6812 |
| Recall clase 1 | 0,6267 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que la tarea es de clasificacion binaria y no de generacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 66.955.010 parametros; en fp32 ocupa aproximadamente 268 MB de pesos, y en fp16 alrededor de 134 MB. Con overhead de activaciones y tokenizador, cabe holgadamente en menos de 1 GB de VRAM o RAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es mas que suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de memoria, e incluso en CPU para lotes pequenos.
- Opciones de despliegue: `transformers` (pipeline de text-classification), `text-embeddings-inference` (segun tags del Hub), endpoints compatibles del Hub. No se documenta soporte especifico de vLLM, llama.cpp, Ollama ni TGI, aunque al ser un modelo de transformers es desplegable con TGI de forma estandar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo (DistilBERT, 6 capas), se espera latencia de milisegundos por muestra en GPU y de decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qa-user-distilbert-base-uncased-...` (este) | 66.955.010 | 256 tokens | Clasificacion hate speech (binaria, en) | apache-2.0 | Hugging Face, 0 descargas |
| `distilbert/distilbert-base-uncased` (base) | 66.955.010 | 512 tokens | Modelo base sin cabeza de clasificacion | apache-2.0 | Hugging Face, ampliamente usado |
| `bert-base-uncased` | 109.514.240 | 512 tokens | Modelo base sin cabeza de clasificacion | apache-2.0 | Hugging Face, ampliamente usado |

No se dispone de datos de benchmarks de clasificadores de hate speech comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto y licencia. El modelo base DistilBERT ofrece el doble de contexto (512 frente a 256 tokens) y una comunidad mucho mayor; este fine-tuning anade la cabeza de clasificacion binaria pero reduce el contexto efectivo a 256 tokens y carece de validacion externa.

## Limitaciones y advertencias

- Entrenado con solo 4000 filas y evaluado con 500: los resultados (accuracy 0,80, F1 macro 0,7562) tienen alta varianza y no garantizan generalizacion a otros dominios o registros.
- Riesgo de sesgos: el dataset de entrenamiento no se describe en detalle, por lo que no se puede evaluar el sesgo demografico, linguistico o de dominio; el modelo puede sobrerreaccionar o infravalorar ciertos grupos.
- Riesgo de alucinacion en sentido de falsos positivos y falsos negativos: con precision 0,6812 y recall 0,6267 en la clase 1, aproximadamente un tercio de los casos positivos se escapan y casi un tercio de las alertas son falsas.
- Limitacion de contexto: las entradas se truncan a 256 tokens, por lo que textos largos pierden informacion relevante.
- Limitacion de idioma: solo ingles; no debe usarse en castellano ni en otros idiomas sin reentrenamiento.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo es un artefacto academico con 0 descargas y 0 likes.
- Caveat para produccion: no usar como unico filtro de moderacion; requiere validacion en el dominio objetivo, umbral de decision calibrado y revision humana.
- La model card no documenta composicion del dataset ni proceso de anotacion, lo que impide auditar la calidad de las etiquetas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fdd27-gr3/qa-user-distilbert-base-uncased-red9e4ae2-de3d-4da4-bbfe-c1953b0604db
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased (revision `12040accade4e8a0f71eabdb258fecc2e7e948be`)
