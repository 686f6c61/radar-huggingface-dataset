# Balaji096/distilbert-banking77

## Resumen

`Balaji096/distilbert-banking77` es un modelo de clasificacion de texto obtenido mediante ajuste fino de `distilbert-base-uncased` sobre un conjunto de datos no especificado en la model card (por el nombre, presumiblemente orientado a intenciones bancarias del estilo de Banking77). Lo publica el usuario Balaji096 en Hugging Face y se distribuye bajo licencia Apache 2.0. El pipeline declarado es `text-classification` y el repositorio ocupa 0,3 GB con pesos en safetensors.

Se trata de un modelo encoder-only de tipo transformer destilado, con 67.012.685 parametros de pesos segun los metadatos del Hub, pensado para tareas de clasificacion supervisada de secuencias cortas. Su interes es limitado pero practico: es un ejemplo de ajuste fino ligero (5 epocas, batch 16, learning rate 5e-5) que alcanza una accuracy de 0,917 y un F1 de 0,9202 en el conjunto de evaluacion declarado, con un coste de inferencia muy bajo comparado con modelos generativos.

La relevancia actual es la de un clasificador pequeno y desplegable en CPU o en GPU consumer, integrable mediante `transformers` y compatible con text-embeddings-inference y endpoints. No obstante, la documentacion es practicamente inexistente: el autor no describe el dataset, las etiquetas, los usos previstos ni las limitaciones, y el bloque `model-index` de benchmarks esta vacio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder-only destilado de BERT) |
| Parametros totales | 67.012.685 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base DistilBERT admite 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo base entrenado en ingles: `distilbert-base-uncased`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un transformer encoder-only obtenido por destilacion de BERT-base: 6 capas, hidden size 768 y ~66 millones de parametros en el backbone, a los que se anade la cabeza de clasificacion hasta los 67.012.685 parametros reportados por el Hub. No se declara ninguna innovacion arquitectonica adicional; es un ajuste fino estandar con `Trainer` de `transformers`.

El procedimiento de entrenamiento si esta documentado en la model card: 5 epocas, learning rate 5e-5 con scheduler lineal, batch de entrenamiento 16, batch de evaluacion 32, semilla 42, optimizador AdamW con betas (0,9, 0,999) y epsilon 1e-8. La curva de validacion muestra una mejora sostenida hasta la epoca 3 (loss 0,3184, accuracy 0,916, F1 0,9192) y estancamiento posterior, con sobreajuste leve en la epoca 5 (training loss 0,0647 frente a validation loss 0,3269). No se especifica el dataset de entrenamiento ni su composicion, numero de tokens o si hubo un proceso de RLHF o DPO (en un encoder de clasificacion no seria habitual). Framework: Transformers 5.27.1, PyTorch 2.14.1+cu130, Datasets 5.2.0, Tokenizers 0.23.3.

## Capacidades

- Clasificacion de texto de secuencias cortas en un numero de clases no especificado en la model card.
- Salida con logits por clase y probabilidades tras softmax, apta para pipelines de `text-classification`.
- Metodos de `metrics` declarados: `accuracy` y `f1`.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No dispone de tool calling ni de function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponible; el modelo base es en ingles (`uncased`).
- No dispone de modo de razonamiento ni etiquetas think.
- Compatible con `text-embeddings-inference` y con endpoints de Hugging Face, segun las etiquetas del repositorio.

## Casos de uso

- Enrutado de tickets en un centro de soporte: usar el modelo para asignar una reclamacion entrante a una de las categorias predefinidas del dataset de ajuste, siempre que el espacio de etiquetas coincida con el del entrenamiento; el coste de inferencia en CPU es minimo y la latencia es de milisegundos.
- Clasificacion de intenciones en un chatbot financiero: aunque el dataset no se declara, el nombre sugiere intenciones bancarias, por lo que encaja como primer paso de un pipeline (clasificar intencion y derivar a un flujo o a un modelo generativo).
- Moderacion o etiquetado masivo de encuestas y formularios: procesar lotes de respuestas abiertas y etiquetarlas con la categoria predicha, aprovechando el bajo coste computacional.
- Filtrado previo en pipelines RAG: clasificar la consulta del usuario para seleccionar el indice o la base de conocimiento adecuada antes de recuperar documentos.
- Clasificacion en tiempo real en entornos con recursos limitados: el tamano de 0,3 GB en disco y un backbone de 6 capas permiten ejecutarlo en CPU, Raspberry Pi o contenedores pequenos.
- Deteccion de categorias tematicas en correos de atencion al cliente: etiquetar automaticamente el correo para enrutamiento interno; conviene calibrar el umbral de confianza porque el modelo no informa de calibracion.
- Base de comparacion o punto de partida para hacer fine-tuning en un dominio especifico: cargar los pesos como inicializacion y reentrenar sobre un dataset propio con etiquetas propias, ya que la licencia Apache 2.0 lo permite.

## Benchmarks y rendimiento

La model card declara los siguientes resultados del proceso de entrenamiento (conjunto de evaluacion no descrito):

| Epoca | Training loss | Validation loss | Accuracy | F1 |
|---|---|---|---|---|
| 1 | 2,3675 | 0,7556 | 0,8360 | 0,8185 |
| 2 | 0,5477 | 0,3596 | 0,9060 | 0,9098 |
| 3 | 0,2424 | 0,3184 | 0,9160 | 0,9192 |
| 4 | 0,1188 | 0,3244 | 0,9190 | 0,9210 |
| 5 | 0,0647 | 0,3269 | 0,9170 | 0,9202 |

Resultado final declarado en la cabecera de la model card: loss 0,3269, accuracy 0,917, F1 0,9202. El `model-index` del repositorio contiene una entrada con la lista de resultados vacia, por lo que no hay benchmarks formales adicionales. No se han publicado resultados comparativos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, aproximadamente 0,27 GB solo para los pesos (67 M parametros); en FP16/BF16, en torno a 0,14 GB. Con activaciones y overhead de framework, el pico ronda 1-2 GB en configuraciones por defecto con secuencias moderadas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM, incluidas GTX 1650, RTX 3050, T4 y superiores. No requiere A100 ni H100.
- Cabe ampliamente en GPU consumer, y tambien en CPU con velocidad de inferencia de milisegundos por muestra.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, `text-embeddings-inference` (tag declarado), endpoints compatibles de Hugging Face. Para ONNX o cuantizacion no hay informacion disponible en el repositorio.
- Latencia y throughput estimados: no publicados en la informacion disponible. Dado el tamano y la arquitectura (6 capas), se espera un throughput elevado en CPU con cargas por lotes, pero no hay mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Balaji096/distilbert-banking77 | 67.012.685 | no disponible (base: 512) | accuracy 0,917 / F1 0,9202 en evaluacion propia | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| distilbert-base-uncased | ~66,9 M (backbone) | 512 | no disponible (modelo preentrenado sin cabeza) | Apache 2.0 | Hugging Face, modelo base ampliamente usado |
| distilbert-base-uncased-finetuned-sst-2-english | ~67 M | 512 | no disponible en la informacion disponible | Apache 2.0 | Hugging Face |
| bert-base-uncased | 110 M | 512 | no disponible en la informacion disponible | Apache 2.0 | Hugging Face |

La comparativa se limita al tamano y a la licencia: no hay datos de benchmarks comparativos publicados en la informacion disponible para este modelo frente a sus alternativas.

## Limitaciones y advertencias

- La model card no describe el dataset de entrenamiento ni los identificadores de las etiquetas; no es posible conocer el espacio de clases ni su correspondencia con una taxonomia util.
- Sesgos conocidos: no disponible; al heredar de `distilbert-base-uncased` (entrenado con texto web en ingles), es esperable sesgo de dominio y de genero, pero el autor no documenta ningun analisis.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de clasificacion erronea con alta confianza; el modelo no proporciona calibracion.
- Limitaciones de idioma: el tokenizador `uncased` y el preentrenamiento son en ingles; su comportamiento en castellano es desconocido y no evaluado.
- Limitaciones de contexto: la longitud no se declara en el repositorio; el backbone DistilBERT esta limitado a 512 tokens, insuficiente para documentos largos sin truncar o segmentar.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, con atribucion y aviso de cambios; no hay clausula adicional conocida.
- Caveats para produccion: 0 descargas y 0 likes indican que el modelo no ha sido validado por la comunidad; las metricas provienen de un split no descrito y pueden no generalizar; el sobreajuste a partir de la epoca 4 sugiere que un ajuste con regularizacion o early stopping daria un modelo mas robusto.
- La fuente de la evaluacion no es reproducible tal como esta documentada (no hay dataset identificado ni script de evaluacion).

## Enlaces

- Repositorio Hugging Face del modelo: https://huggingface.co/Balaji096/distilbert-banking77
- Modelo base: https://huggingface.co/distilbert-base-uncased
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
