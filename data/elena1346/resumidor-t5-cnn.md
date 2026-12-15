# elena1346/resumidor-t5-cnn

## Resumen

`resumidor-t5-cnn` es un modelo de generacion de texto orientado a resumen automatico (pipeline `summarization`), desarrollado por el usuario de Hugging Face `elena1346`. Se trata de un ajuste fino (fine-tuning) del modelo base `google-t5/t5-small`, una arquitectura encoder-decoder de tipo transformer con 60.506.624 parametros totales, pensada para tareas seq2seq de generacion de texto condicionada.

El modelo resuelve el problema de generar resumenes extractivos/abstractivos a partir de documentos de entrada, aprovechando el preentrenamiento de T5 en tareas de text-to-text. Su relevancia practica radica en que es un modelo pequeno (60,5 M de parametros, repo de 0,2 GB) que puede ejecutarse en CPU o GPUs de gama baja, lo que lo hace adecuado para prototipado rapido o despliegues con recursos limitados. La model card no especifica el dataset de entrenamiento (lo describe como "an unknown dataset"), por lo que el dominio real de aplicacion no esta documentado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5-small) |
| Parametros totales | 60.506.624 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google-t5/t5-small`, un transformer encoder-decoder clasico de la familia T5, disenado para formular todas las tareas de NLP como text-to-text. El ajuste fino se realizo con la libreria `transformers` (version 5.27.1) y `Trainer`, con los siguientes hiperparametros: learning rate 3e-05, `train_batch_size` 8, `eval_batch_size` 8, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal, y 2 epocas de entrenamiento (50 pasos en total, 25 por epoca). El entrenamiento se ejecuto en PyTorch 2.14.1+cpu, con `Datasets` 5.2.0 y `Tokenizers` 0.23.3.

No se documenta el dataset de entrenamiento ni su composicion (la model card indica "an unknown dataset" y deja las secciones de descripcion, usos previstos y datos de entrenamiento como "More information needed"). Tampoco se indica si hubo RLHF, DPO u otra fase de alineacion posterior. La unica innovacion tecnica destacable es el propio ajuste fino de T5-small para la tarea de resumen, sin tecnicas adicionales documentadas (no hay decodificacion especulativa, atencion lineal ni arquitecturas hibridas).

## Capacidades

- Generacion de texto condicionada a una entrada (pipeline `summarization`).
- Resumen automatico de documentos, con resultados metricos de ROUGE reportados por el autor.
- Soporte de inferencia mediante `text-generation-inference` y endpoints compatibles (segun tags del Hub).
- Carga mediante la libreria `transformers`.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta informado en el Hub).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Resumen de noticias y articulos largos: el modelo recibe un texto y devuelve un resumen condensado; su tamano reducido permite procesar lotes grandes en CPU sin necesidad de GPU.
- Resumen de actas o transcripciones en entornos internos: al ser un modelo de 60,5 M de parametros y licencia Apache 2.0, puede desplegarse on-premise sin costes de licencia.
- Prototipado rapido de pipelines de resumen en investigacion: sirve como linea base para comparar tecnicas de fine-tuning o para validar metricas ROUGE antes de escalar a modelos mayores.
- Generacion de resumenes en aplicaciones de bajo consumo: su huella de 0,2 GB en disco y su ejecucion en CPU lo hacen viable en dispositivos con recursos limitados o en contenedores pequenos.
- Preprocesado de documentos en pipelines de RAG: puede usarse para comprimir pasajes antes de indexarlos o enviarlos a un modelo de mayor contexto.
- Evaluacion de tecnicas de ajuste fino seq2seq: el modelo documenta hiperparametros y curva de entrenamiento, lo que facilita reproducir o extender el experimento.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de evaluacion (model-index sin entradas adicionales):

| Metrica | Valor |
|---|---|
| Loss (validacion) | 2.3055 |
| ROUGE-1 | 37.0308 |
| ROUGE-2 | 16.5573 |
| ROUGE-L | 27.627 |
| ROUGE-Lsum | 34.4753 |

Evolucion durante el entrenamiento (2 epocas):

| Epoca | Step | Validation Loss | ROUGE-1 | ROUGE-2 | ROUGE-L | ROUGE-Lsum |
|---|---|---|---|---|---|---|
| 1.0 | 25 | 2.3501 | 36.728 | 16.4678 | 27.7383 | 34.2386 |
| 2.0 | 50 | 2.3055 | 37.0308 | 16.5573 | 27.627 | 34.4753 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,25 GB para los pesos (60,5 M de parametros x 4 bytes), mas overhead de activaciones; en FP16/BF16 se reduce a unos 0,12 GB.
- Cabe en cualquier GPU consumer (GTX 1060, RTX 2060, RTX 3060, RTX 4090) y tambien en CPU.
- GPU recomendadas: no se requiere GPU dedicada; cualquier GPU con al menos 1 GB de VRAM es suficiente.
- Opciones de despliegue: `transformers` (carga directa), `text-generation-inference` (segun tags del Hub), endpoints compatibles del Hub. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI mas alla de los tags.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ROUGE-1 reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resumidor-t5-cnn | 60,5 M | no disponible | 37,03 | Apache 2.0 | Hugging Face |
| google-t5/t5-small (base) | 60,5 M | no disponible | no disponible | Apache 2.0 | Hugging Face |
| t5-base | ~220 M | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Bart-base (facebook/bart-base) | ~139 M | 1024 tokens | no disponible | MIT | Hugging Face |

La comparativa se limita a modelos de la misma familia (T5) o de tamano y tarea similares (BART). No se dispone de resultados de benchmarks comparables en la informacion proporcionada para t5-small, t5-base o bart-base, por lo que la comparacion de rendimiento no puede establecerse con datos.

## Limitaciones y advertencias

- Dataset de entrenamiento no documentado ("an unknown dataset"), por lo que se desconoce el dominio y la distribucion de los datos usados en el ajuste fino.
- La model card no especifica idiomas soportados; el comportamiento multilingue no esta garantizado.
- No se documenta la longitud de contexto maxima, lo que impide conocer el limite practico de entrada.
- Riesgo de alucinacion y de resumenes inexactos inherente a los modelos generativos seq2seq, no evaluado por el autor.
- Sesgos conocidos: no disponibles.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion; no impone restricciones adicionales conocidas.
- El modelo tiene 53 descargas y 0 likes en el Hub, lo que indica una validacion comunitaria muy limitada.
- La model card esta generada automaticamente y contiene secciones sin completar ("More information needed"), por lo que la documentacion de uso previsto y limitaciones es insuficiente para produccion.
- El entrenamiento se realizo en CPU con solo 50 pasos y 2 epocas, lo que sugiere un ajuste limitado y posible infraajuste para tareas complejas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elena1346/resumidor-t5-cnn
- Modelo base: https://huggingface.co/google-t5/t5-small
