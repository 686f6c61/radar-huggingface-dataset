# etienneg92i/stackoverflow-tagger-bert

## Resumen

`stackoverflow-tagger-bert` es un ajuste fino (fine-tuning) de `google-bert/bert-base-uncased` orientado a una tarea muy concreta: predecir el tag principal de una pregunta de Stack Overflow a partir de su título. Lo desarrolla el usuario etienneg92i y se publica como un clasificador de texto de 20 clases, correspondientes a los 20 tags mas frecuentes del conjunto de datos empleado (`.net`, `android`, `asp.net`, `c#`, `java`, `javascript`, `jquery`, `python`, `sql`, entre otros). El modelo tiene 109.497.620 parametros, arquitectura BERT base encoder-only y solo soporta ingles.

El interes del modelo no esta en su rendimiento —de hecho queda ligeramente por debajo de una linea base clasica de TF-IDF con regresion logistica— sino en su valor como ejemplo reproducible de un flujo "PoC to prod": ajuste fino de un transformer, exportacion a ONNX, publicacion en un Space y consumo desde una API. Es un artefacto pequeno (0,6 GB de repositorio) y ligero, adecuado para demos, prototipos y ejercicios docentes de clasificacion multietiqueta con BERT.

Conviene leerlo como un clasificador de 20 etiquetas sobre titulos truncados a 48 tokens, no como un etiquetador general de preguntas tecnicas. Su contexto efectivo es muy corto y su vocabulario y distribucion de etiquetas estan fijados por el dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (BERT base, 12 capas, 768 dimensiones ocultas, 12 cabezas de atencion) con cabeza de clasificacion de 20 clases |
| Parametros totales | 109.497.620 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens maximos del backbone; entrenado con titulos truncados a 48 tokens |
| Tipos de cuantizacion | no disponible (el repo incluye pesos en safetensors y una exportacion ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors y ONNX |
| Modelo base | google-bert/bert-base-uncased |
| Pipeline | text-classification |
| Etiquetas de salida | 20 tags de Stack Overflow (`.net`, `android`, `asp.net`, `c#`, `java`, `javascript`, `jquery`, `python`, `sql`, ...) |
| Tamano del repositorio | 0,6 GB |
| Compatibilidad de despliegue | transformers, text-embeddings-inference, endpoints compatibles |

## Arquitectura y entrenamiento

El modelo es un BERT base estandar (encoder bidireccional de 12 capas, 768 de dimension oculta, 12 cabezas de atencion y aproximadamente 110 millones de parametros) con una cabeza lineal de clasificacion sobre el token `[CLS]` para 20 etiquetas. No hay innovaciones arquitectonicas: es un ajuste fino supervisado clasico de clasificacion de secuencia.

El entrenamiento se realizo sobre aproximadamente 3.300 preguntas de Stack Overflow, usando el tag principal de cada pregunta entre los 20 mas frecuentes, con un split estratificado 80/20 entre entrenamiento y test. Se entrenaron 6 epocas con pesos por clase para compensar el desequilibrio de etiquetas y con los titulos truncados a 48 tokens. No se documenta el uso de RLHF, DPO ni datos adicionales; el autor no reporta el numero total de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Clasificacion de texto en ingles: asigna una de 20 etiquetas de Stack Overflow a un titulo de pregunta.
- Salida con probabilidades por clase, lo que permite recuperar el `top_k` de etiquetas mas probables (el ejemplo de la model card usa `top_k=3`).
- Inferencia ligera y rapida en CPU gracias al tamano del modelo y a la exportacion ONNX incluida.
- Integracion directa con la libreria `transformers` mediante `pipeline("text-classification")`.
- Servicio via API en un Space de Hugging Face y consumo desde aplicaciones externas.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles; no se ha entrenado ni evaluado en otros idiomas.

## Casos de uso

- Etiquetado automatico de preguntas en un foro tecnico interno: dado el titulo de una pregunta en ingles, el modelo propone el tag mas probable y dos alternativas con `top_k=3`, reduciendo el trabajo manual de moderacion.
- Enrutamiento de tickets de soporte: clasificar incidencias tecnicas en categorias como `python`, `sql` o `javascript` para asignarlas al equipo correspondiente, con la ventaja de que el modelo cabe en CPU y no requiere GPU.
- Demo docente de pipeline "PoC to prod": el repositorio incluye codigo, un Space y una exportacion ONNX, lo que lo convierte en un ejemplo completo de ajuste fino, empaquetado y despliegue de un clasificador BERT.
- Preetiquetado en anotacion humana: generar una etiqueta sugerida para que un anotador la confirme o corrija, acelerando la construccion de un dataset mayor de preguntas etiquetadas.
- Filtrado y organizacion de corpus de preguntas tecnicas: agrupar grandes colecciones de titulos en ingles por area tematica para analisis de tendencias o busqueda facetada.
- Clasificacion en entornos con recursos limitados: al ser un modelo de 110 millones de parametros y 0,6 GB, puede ejecutarse en contenedores pequenos, funciones serverless o dispositivos de borde sin GPU dedicada.
- Base para experimentos de comparacion de clasificadores: sirve como referencia para medir frente a lineas base clasicas (TF-IDF + regresion logistica) en tareas de clasificacion de titulos cortos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test (split 80/20 del dataset de aproximadamente 3.300 preguntas):

| Modelo | Accuracy | F1 macro |
|---|---|---|
| TF-IDF + regresion logistica | 0,60 | 0,54 |
| stackoverflow-tagger-bert | 0,57 | 0,53 |

No se han publicado resultados en benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible. Los unicos datos son los de la tabla anterior, que muestran que el ajuste fino de BERT no supera a la linea base clasica en esta tarea concreta.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en FP32 para los pesos (110 millones de parametros) mas el overhead de activaciones; en la practica, menos de 1-2 GB en GPU.
- Cabe holgadamente en cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU para cargas moderadas.
- GPU recomendadas: no requiere GPU; para lotes grandes, cualquier GPU con al menos 2 GB de VRAM es suficiente. A100 o H100 no aportan ventaja relevante para este tamano.
- Opciones de despliegue: `transformers` con `pipeline`, ONNX Runtime (exportacion incluida), Hugging Face Inference Endpoints (tag `endpoints_compatible`), Text Embeddings Inference (tag `text-embeddings-inference`) y servidores ligeros tipo FastAPI sobre el modelo ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera latencia de milisegundos por peticion en CPU moderna y mayor throughput en GPU por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stackoverflow-tagger-bert | 109,5 M | 512 (entrenado a 48) | Clasificacion de 20 tags de Stack Overflow | no disponible | Hugging Face, ONNX, Space de demo |
| google-bert/bert-base-uncased | 110 M | 512 | Modelo base sin ajustar | Apache 2.0 | Hugging Face |
| TF-IDF + regresion logistica (linea base del autor) | no aplica | no aplica | Misma tarea de clasificacion | no disponible | Codigo del autor en GitHub |

No se dispone de informacion sobre otros modelos especificamente ajustados para prediccion de tags de Stack Overflow en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento modesto: accuracy de 0,57 y F1 macro de 0,53, por debajo de la linea base TF-IDF + regresion logistica (0,60 y 0,54). No es un modelo adecuado para produccion sin mejoras.
- Solo clasifica entre 20 etiquetas fijas; cualquier pregunta fuera de esas categorias se asignara a una de ellas igualmente.
- Entrenado unicamente con titulos truncados a 48 tokens; no utiliza el cuerpo de la pregunta y puede perder informacion en titulos largos.
- Solo soporta ingles; no se ha evaluado en otros idiomas.
- Dataset de entrenamiento pequeno (aproximadamente 3.300 ejemplos), lo que aumenta el riesgo de sobreajuste y de baja generalizacion a distribuciones distintas.
- Riesgo de sesgo derivado de la distribucion de etiquetas del dataset original de Stack Overflow, que puede sobrerrepresentar ciertos lenguajes y tecnologias.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de usarlo en produccion.
- Riesgo de alucinacion bajo en sentido estricto (es un clasificador, no un generador), pero las etiquetas predichas pueden ser incorrectas y no deben presentarse como verdad sin validacion.
- Modelo de bajas descargas (23) y sin likes, lo que sugiere poca validacion externa; no hay garantias de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/etienneg92i/stackoverflow-tagger-bert
- Space de demo/API: https://huggingface.co/spaces/etienneg92i/stackoverflow-tagger-api
- Codigo del proyecto: https://github.com/etienneg92i/stackoverflow-poc2prod
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
