# Kyle19091/distilhubert-finetuned-gtzan

## Resumen

distilhubert-finetuned-gtzan es un modelo de clasificacion de audio obtenido al afinar el modelo base ntu-spml/distilhubert sobre el conjunto de datos GTZAN (en su version ParitKansal/marsyas-gtzan), que contiene fragmentos musicales etiquetados por genero. Lo publica el usuario Kyle19091 en Hugging Face y su proposito es discriminar entre generos musicales a partir de audio en bruto.

El modelo emplea la arquitectura HuBERT destilada (distilhubert), un transformer de audio preentrenado que procesa representaciones tipo MFCC y predice etiquetas de clasificacion. Cuenta con aproximadamente 23,7 millones de parametros y se distribuye en formato safetensors bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia practica es limitada pero concreta: es un ejemplo de ajuste fino ligero (10 epocas, batch 8) que alcanza un 87 % de accuracy en evaluacion sobre GTZAN, lo que lo hace util como punto de partida para tareas de clasificacion musical en entornos con recursos reducidos. No obstante, la model card esta incompleta (varias secciones indican "More information needed") y el modelo no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HuBERT destilada (distilhubert), transformer de audio |
| Parametros totales | 23.691.402 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de ntu-spml/distilhubert, una version destilada de HuBERT que reduce el tamano del transformer original manteniendo la capacidad de extraer representaciones de audio. La cabeza de clasificacion se ajusto sobre el dataset ParitKansal/marsyas-gtzan, con 10 epocas de entrenamiento, learning rate de 5e-05, batch de 8, optimizador AdamW con betas (0.9, 0.999) y epsilon 1e-08, scheduler lineal con 100 pasos de warmup y precision mixta nativa (Native AMP). El seed fue 42.

El proceso de entrenamiento muestra una progresion clara: la accuracy de validacion pasa de 0.45 en la epoca 1 a 0.87 en las epocas 9 y 10, con una perdida de validacion que baja de 1.8432 a 0.5691. No se documentan innovaciones tecnicas adicionales ni detalles sobre el dataset de preentrenamiento del modelo base. El framework utilizado fue Transformers 5.27.1, PyTorch 2.15.0+cu132, Datasets 5.2.0 y Tokenizers 0.23.3.

## Capacidades

- Clasificacion de audio en generos musicales (10 clases de GTZAN).
- Procesamiento de audio en bruto mediante representaciones tipo MFCC.
- Inferencia ligera: 23,7 millones de parametros permiten ejecucion en CPU y GPU de gama baja.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no aplica (modelo de audio).
- No dispone de modo de pensamiento ni capacidades de audio generativo.

## Casos de uso

- Clasificacion de generos musicales en catalogos: el modelo puede etiquetar automaticamente pistas de audio con uno de los 10 generos de GTZAN, util para organizar bibliotecas musicales o sistemas de recomendacion basicos.
- Filtrado de contenido en plataformas de streaming: permite detectar el genero de fragmentos de audio para aplicar reglas de negocio o moderacion por categoria.
- Prototipado de pipelines de MIR (Music Information Retrieval): sirve como baseline rapido para experimentos de clasificacion musical antes de invertir en modelos mayores.
- Educacion e investigacion: su tamano reducido y licencia Apache 2.0 lo hacen adecuado para demos docentes de fine-tuning de modelos de audio.
- Integracion en dispositivos con recursos limitados: al tener 23,7 millones de parametros, puede desplegarse en Raspberry Pi o GPUs de gama baja para clasificacion en tiempo casi real.
- Analisis de colecciones privadas: permite etiquetar audios propios sin depender de servicios en la nube, gracias a que los pesos son abiertos y el modelo es pequeno.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Audio Classification | GTZAN (ParitKansal/marsyas-gtzan) | Accuracy | 0.87 |

Evolucion del entrenamiento (extracto de la model card):

| Epoca | Validation Loss | Accuracy |
|---|---|---|
| 1 | 1.8432 | 0.45 |
| 5 | 0.7134 | 0.79 |
| 10 | 0.5691 | 0.87 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo de clasificacion de audio.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (23,7 M de parametros), aproximadamente 100-200 MB en fp16.
- GPU recomendadas: cualquier GPU consumer es suficiente; no requiere A100 ni H100.
- Cabe en GPU consumer: si, incluidas GTX 1060, RTX 2060, RTX 3050, RTX 4090 y tambien en CPU.
- Opciones de despliegue: transformers (pipeline audio-classification), ONNX Runtime; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kyle19091/distilhubert-finetuned-gtzan | 23,7 M | no disponible | Accuracy 0.87 en GTZAN | apache-2.0 | Hugging Face |
| ntu-spml/distilhubert (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Modelos HuBERT completos | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas de la misma categoria; la informacion proporcionada solo cubre este modelo y su base.

## Limitaciones y advertencias

- La model card esta incompleta: las secciones de descripcion, usos previstos, limitaciones y datos de entrenamiento indican "More information needed".
- El accuracy de 0.87 no esta verificado (verified: false en el model-index).
- El modelo esta especializado exclusivamente en las 10 clases de GTZAN; no generaliza a otros generos ni a otras tareas de audio.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero puede producir clasificaciones erroneas en audios fuera de distribucion.
- No se documentan sesgos conocidos ni limitaciones de idioma (no aplica).
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion.
- Caveat para produccion: al no haber sido validado externamente y con 0 descargas, se recomienda evaluar el modelo sobre datos propios antes de desplegarlo.
- No se especifica la longitud de audio esperada ni el preprocesado exacto (sample rate, duracion de ventana), lo que dificulta su integracion directa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kyle19091/distilhubert-finetuned-gtzan
- Modelo base: https://huggingface.co/ntu-spml/distilhubert
- Dataset GTZAN (ParitKansal): https://huggingface.co/datasets/ParitKansal/marsyas-gtzan
