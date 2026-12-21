# AhmedSSabir/ModernBERT-CNN-Caption-Reranker

## Resumen

ModernBERT-CNN-Caption-Reranker es un modelo de clasificacion de texto desarrollado por AhmedSSabir que puntua la relacion semantica entre un conjunto de palabras de contexto derivadas de una imagen (objetos detectados, etiquetas de escena) y una caption candidata. Devuelve una probabilidad entre 0 y 1 que permite ordenar captions alternativas o asignar pseudo-etiquetas suaves a pares contexto-caption. El modelo no lee imagenes ni genera captions: opera exclusivamente sobre texto.

Se construye sobre `answerdotai/ModernBERT-base` (149.089.025 parametros, arquitectura encoder transformer con atencion lineal y RoPE) al que se anade una cabeza CNN personalizada de 32 filtros convolucionales de anchura 3, ReLU, max pooling local, aplanado time-major y funcion sigmoid. Se afinaron las 22 capas del encoder con los embeddings congelados, sobre 330.790 pares de entrenamiento y 41.275 de validacion, con una longitud de secuencia de 64 tokens para la entrada combinada contexto/caption.

Su relevancia radica en que cubre una tarea intermedia poco comun en pipelines de image captioning: el reranking de candidatos textuales mediante un scorer ligero y desacoplado del modelo generador, lo que permite reordenar salidas de cualquier generador de captions sin reentrenarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT-base) con cabeza CNN personalizada |
| Parametros totales | 149.089.025 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 tokens (entrada combinada contexto/caption) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo de 0,6 GB) |

## Arquitectura y entrenamiento

El backbone es `answerdotai/ModernBERT-base`, un encoder transformer de 22 capas con atencion lineal y embeddings rotatorios (RoPE), afinado integramente salvo los parametros de embedding, que permanecen congelados. Sobre la representacion del encoder se aplica una cabeza convolucional custom: 32 filtros de anchura 3, activacion ReLU, max pooling local, aplanado time-major y una capa final con sigmoid que produce el score de relacion en [0, 1]. La entrada combina las palabras de contexto derivadas de la imagen y la caption candidata en una unica secuencia de 64 tokens.

El entrenamiento uso 330.790 pares y 41.275 de validacion, optimizador Adam con learning rate 1e-5, batch size 16, semilla 42, precision BF16/TF32 y compilacion. Se aplico early stopping tras tres epocas, quedandose con el checkpoint de la epoca 1 (validation loss 0,256281). Las etiquetas de entrenamiento proceden de puntuaciones de similitud semantica umbralizadas en 0,3, no de juicios humanos. Se realizo tambien un piloto con un teacher CLIP que no mejoro el acuerdo con las preferencias del teacher en validacion (51/64 pares antes y despues del entrenamiento).

## Capacidades

- Puntuacion de relacion semantica entre contexto textual derivado de imagen y caption candidata, con salida probabilistica en [0, 1].
- Reranking de captions: ordena N candidatas por imagen seleccionando la de mayor score.
- Asignacion de pseudo-etiquetas suaves a pares contexto/caption.
- Clasificacion binaria de pares relacionados/no relacionados (text-classification).
- Procesamiento exclusivamente textual: no lee imagenes, no genera captions, no realiza vision.
- No dispone de tool calling, function calling, modo thinking, capacidades de agente ni soporte multimodal.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Reranking de captions en pipelines de image captioning: dado un generador de captions que produce varias candidatas por imagen, el modelo puntua cada par (contexto de objetos detectados, caption) y selecciona la de mayor score, mejorando metricas de calidad sin reentrenar el generador.
- Filtrado de datos para entrenamiento de modelos de captioning: asignar pseudo-etiquetas suaves a pares contexto/caption de un corpus permite descartar pares con baja relacion o ponderar su peso en el entrenamiento.
- Validacion de datasets de captioning: detectar pares inconsistentes entre las etiquetas de objetos detectados y el texto de la caption antes de publicar o usar un dataset.
- Sistemas de recuperacion texto-imagen: como etapa de reordenacion, puntuar captions candidatas frente a etiquetas de escena extraidas por un detector para priorizar resultados.
- Control de calidad en generacion automatica de descripciones: en un pipeline que produce descripciones de catalogo o inventario a partir de metadatos de imagen, el scorer filtra salidas que no se corresponden con los objetos detectados.
- Investigacion en relacion semantica visual-textual: el modelo sirve como baseline ligero para experimentos de visual semantic relatedness con el dataset asociado.
- Etiquetado asistido en anotacion: pre-puntuar pares contexto/caption para priorizar la revision humana en tareas de anotacion.

## Benchmarks y rendimiento

Reranking de captions sobre 45.000 candidatas (nueve por imagen, 5.000 imagenes), seleccionando el mayor score por imagen sin ajuste basado en referencias:

| Metrica | Score |
|---|---:|
| BLEU-4 | 0,329180 |
| METEOR | 0,271592 |
| ROUGE-L | 0,552392 |
| CIDEr | 1,096723 |
| SPICE | 0,205827 |
| BERTScore F1 | 0,939820 |

Pruebas adicionales:

| Prueba | Metrica | Valor |
|---|---|---:|
| 41.849 pares pseudo-etiquetados held-out | Accuracy | 0,890893 |
| 41.849 pares pseudo-etiquetados held-out | F1 | 0,904035 |
| 41.849 pares pseudo-etiquetados held-out | ROC-AUC | 0,961563 |
| 5.822 pares Flickr8K con rating experto (1.000 imagenes) | Spearman | 0,293677 |
| 5.822 pares Flickr8K con rating experto (1.000 imagenes) | Kendall tau-b | 0,212962 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 149 millones de parametros; en FP32 ocupa aproximadamente 0,6 GB de pesos, en FP16/BF16 en torno a 0,3 GB. Con overhead de activaciones y batch pequeno, cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo se ejecuta tambien en CPU segun el ejemplo de la model card (`device="cpu"`).
- Cabe en GPU consumer: si, en cualquier tarjeta moderna (RTX 3060, RTX 4090, etc.) e incluso en GPUs integradas con suficiente memoria.
- Opciones de despliegue: el modelo usa una arquitectura CNN custom y requiere el helper de inferencia incluido (`inference.py`, clase `RelatednessScorer`); el loader estandar `AutoModel` no esta configurado para esta cabeza. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos equivalentes en la informacion disponible. Como referencia estructural, el backbone `answerdotai/ModernBERT-base` (149 millones de parametros, contexto nativo de 8.192 tokens) es el modelo base sobre el que se construye esta variante; la cabeza CNN y el limite de 64 tokens de entrada diferencian a este reranker del encoder generico.

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| ModernBERT-CNN-Caption-Reranker | 149.089.025 | 64 tokens | Reranking contexto/caption | No disponible |
| answerdotai/ModernBERT-base | ~149 millones | 8.192 tokens | Encoder generico | No disponible en esta ficha |

## Limitaciones y advertencias

- Las etiquetas de entrenamiento derivan de similitud semantica umbralizada en 0,3, no de juicios humanos; las probabilidades de salida no son ratings calibrados de calidad humana.
- El acuerdo con valoraciones humanas es modesto: Spearman 0,293677 y Kendall tau-b 0,212962 en Flickr8K.
- Errores en la extraccion de objetos, entradas truncadas (limite de 64 tokens) y cambios de dominio degradan los resultados.
- La evaluacion procede de una unica semilla de entrenamiento y el split de entrenamiento derivado y el pipeline de extraccion visual difieren del experimento historico del paper original.
- El piloto con teacher CLIP no mejoro el acuerdo con el teacher (51/64 pares antes y despues), y su efecto sobre metricas de reranking y calidad humana no se evaluo.
- Licencia no disponible: no puede confirmarse el uso comercial sin consultar al autor.
- Solo soporta ingles.
- No lee imagenes ni genera captions: requiere un pipeline externo de deteccion de objetos o etiquetado de escena para producir el contexto textual.
- Requiere codigo custom (`inference.py`); no es compatible con loaders estandar sin adaptacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AhmedSSabir/ModernBERT-CNN-Caption-Reranker
- Dataset: https://huggingface.co/datasets/AhmedSSabir/Textual-Image-Caption-Dataset
- Paper: https://huggingface.co/papers/2301.08784
- arXiv: https://arxiv.org/abs/2301.08784
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
