# aaaafoninaaaa/distilhubert-finetuned-gtzan

## Resumen

distilhubert-finetuned-gtzan es un modelo de clasificacion de audio obtenido mediante fine-tuning de ntu-spml/distilhubert sobre el dataset GTZAN, un corpus de referencia para la clasificacion de generos musicales. Lo publica el usuario aaaafoninaaaa en Hugging Face bajo licencia Apache 2.0. El modelo resuelve la tarea de asignar una etiqueta de genero musical a un fragmento de audio, y es relevante como ejemplo de reutilizacion de un encoder de audio auto-supervisado (HuBERT destilado) para una tarea downstream de clasificacion.

La arquitectura subyacente es HuBERT (Hidden-Unit BERT), un transformer que procesa representaciones acusticas del habla y del audio, en su variante destilada DistilHuBERT, que reduce el numero de capas y parametros respecto al HuBERT original manteniendo buena parte de la capacidad representacional. El modelo final cuenta con 23.691.402 parametros totales (unos 23,7 millones) y un repositorio de 0,2 GB en formato safetensors.

Se trata de un modelo pequeno, ligero y facil de desplegar, pero con una model card generada automaticamente y escasa documentacion: no se especifican idiomas, composicion del dataset ni detalles de preprocesado. Su rendimiento declarado es de 0,65 de accuracy sobre el split de evaluacion de GTZAN, un valor modesto que conviene interpretar con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HuBERT destilado (DistilHuBERT), transformer para audio |
| Parametros totales | 23.691.402 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tarea | audio-classification |
| Modelo base | ntu-spml/distilhubert |
| Dataset de fine-tuning | gtzan (config all, split train) |
| Libreria | transformers |
| Tamano del repositorio | 0,2 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo parte de DistilHuBERT, una version destilada de HuBERT. HuBERT es un transformer que aprende representaciones de audio mediante prediccion de unidades ocultas obtenidas por clustering de features acusticas; la destilacion reduce el numero de capas y parametros para abaratar la inferencia. Sobre esa base, el autor ha anadido una cabeza de clasificacion y ha realizado fine-tuning supervisado sobre GTZAN para la tarea de generos musicales.

Segun la model card, el entrenamiento uso AdamW con betas (0,9, 0,999) y epsilon 1e-08, learning rate 5e-05, batch de 8 en entrenamiento y evaluacion, scheduler lineal con warmup del 10 %, dos epocas, semilla 42 y precision mixta nativa (AMP). Se ejecuto con Transformers 5.24.0, PyTorch 2.14.1+cu130, Datasets 3.6.0 y Tokenizers 0.23.3. La model card no documenta el numero de tokens de audio, la composicion exacta del dataset ni si hubo aumentacion de datos o tecnicas de regularizacion adicionales.

## Capacidades

- Clasificacion de audio en generos musicales (10 clases tipicas de GTZAN).
- Extraccion de representaciones acusticas mediante el encoder DistilHuBERT subyacente.
- Inferencia ligera: 23,7 millones de parametros permiten ejecucion en CPU y GPU de gama baja.
- Integracion con el pipeline `audio-classification` de Transformers.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No soporta generacion de texto, codigo, matematicas, vision ni tool calling: es un clasificador, no un modelo generativo.
- Capacidades multilingues: no aplica (modelo de audio).

## Casos de uso

- Clasificacion de generos musicales en catalogos: etiquetar automaticamente pistas de una biblioteca musical para organizar playlists o busquedas por genero, aprovechando el bajo coste de inferencia del modelo.
- Prototipado rapido de pipelines de MIR (Music Information Retrieval): servir como baseline para comparar con modelos mas grandes antes de invertir en infraestructura.
- Filtrado y moderacion de contenido musical: detectar el genero de fragmentos subidos por usuarios para aplicar reglas de negocio o recomendaciones.
- Educacion e investigacion: ejemplo didactico de fine-tuning de un encoder de audio auto-supervisado sobre un dataset pequeno, util en cursos de aprendizaje profundo aplicado a audio.
- Analisis de tendencias musicales: procesar lotes de audio y agregar estadisticas de genero por periodo o region.
- Despliegue en dispositivos con recursos limitados: su tamano (0,2 GB, 23,7 M de parametros) permite ejecucion en CPU o en GPUs de consumo para tareas de clasificacion en tiempo casi real.
- Pre-etiquetado en anotacion humana: generar etiquetas iniciales de genero que un anotador revise, reduciendo el esfuerzo manual.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados):

| Metrica | Dataset | Split | Valor |
|---|---|---|---|
| Accuracy | gtzan (config all) | train | 0,65 |
| Loss (evaluacion) | gtzan | evaluacion | 1,4129 |

Evolucion durante el entrenamiento:

| Epoca | Paso | Training loss | Validation loss | Accuracy |
|---|---|---|---|---|
| 1,0 | 113 | 1,7672 | 1,6691 | 0,53 |
| 2,0 | 226 | 1,3717 | 1,4129 | 0,65 |

No se han publicado otros resultados de benchmarks en la informacion disponible. Nota: el split declarado en el model-index es "train", no "test", lo que limita la interpretacion del 0,65 como medida de generalizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 23,7 M de parametros; en la practica, unos pocos cientos de MB incluyendo buffers de audio.
- GPU recomendadas: cualquier GPU moderna es suficiente; A100, H100, RTX 4090 o incluso GPUs integradas. El cuello de botella sera el preprocesado de audio, no el modelo.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 2060, etc.) y en CPU.
- Opciones de despliegue: pipeline de Transformers, vLLM no aplica (no es generativo), llama.cpp no aplica (no hay GGUF), TGI no aplica; si es compatible con Hugging Face Inference Endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos por fragmento en GPU y decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Accuracy GTZAN | Licencia |
|---|---|---|---|---|---|
| distilhubert-finetuned-gtzan (este) | 23,7 M | Clasificacion de generos | no disponible | 0,65 (declarado, split train) | Apache 2.0 |
| ntu-spml/distilhubert (base) | ~23 M | Representaciones de audio | no disponible | no disponible (no clasificador directo) | Apache 2.0 |
| facebook/hubert-base-ls960 | ~95 M | Representaciones de audio | no disponible | no disponible (no clasificador directo) | Apache 2.0 |
| Modelos especificos de GTZAN en HF | variable | Clasificacion de generos | no disponible | variable (no disponible) | variable |

No se dispone de resultados comparativos verificados de otros clasificadores de GTZAN en la informacion proporcionada; los datos de la tabla sobre modelos base son orientativos y no incluyen metricas de clasificacion de genero.

## Limitaciones y advertencias

- Model card generada automaticamente y sin completar: faltan secciones de usos previstos, limitaciones y datos de entrenamiento.
- Accuracy declarada de 0,65 medida sobre el split "train" segun el model-index, lo que puede sobreestimar el rendimiento real en datos no vistos.
- Solo dos epocas de entrenamiento y batch de 8: posible infraentrenamiento y alta varianza en los resultados.
- No se documenta el preprocesado de audio (frecuencia de muestreo, duracion de fragmentos, normalizacion), lo que dificulta reproducir la inferencia correctamente.
- GTZAN es un dataset pequeno y con problemas conocidos de duplicados y etiquetas ruidosas; el rendimiento puede no transferir a audio real de produccion.
- No se especifican sesgos conocidos; al ser un clasificador de generos musicales, puede presentar sesgos hacia los generos sobrerrepresentados en GTZAN.
- Riesgo de alucinacion no aplica (no es generativo), pero si de clasificaciones erroneas con alta confianza.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni documentacion de procedencia de los datos.
- Sin descargas ni likes: modelo sin validacion por parte de la comunidad; no recomendado como dependencia critica en produccion sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aaaafoninaaaa/distilhubert-finetuned-gtzan
- Modelo base DistilHuBERT: https://huggingface.co/ntu-spml/distilhubert
- Dataset GTZAN: no disponible enlace directo en la informacion proporcionada
- Paper de HuBERT: no disponible enlace en la informacion proporcionada
- Repositorio de Transformers: https://github.com/huggingface/transformers
