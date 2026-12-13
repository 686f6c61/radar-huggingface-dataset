# armpln/clasificador-es-sentimiento

## Resumen

`armpln/clasificador-es-sentimiento` es un modelo de clasificación de sentimiento en español obtenido mediante fine-tuning del modelo base `mrm8488/electricidad-base-discriminator`, que a su vez es un ELECTRA preentrenado sobre corpus en castellano. El autor, armpln, lo publica a través del ecosistema `transformers` de Hugging Face con pesos en safetensors y un total de 109.852.418 parámetros, lo que lo sitúa en la categoría de modelos base (~110 M) ligeros y desplegables en hardware modesto.

El modelo resuelve una tarea acotada y bien definida: asignar una etiqueta de sentimiento a un texto en español (clasificación de secuencia). Su relevancia práctica radica en que combina un backbone ELECTRA entrenado específicamente en español con un ajuste supervisado que, según la model card, alcanza una accuracy de 0,9592 y una pérdida de validación de 0,1521 en el conjunto de evaluación. Es, por tanto, una pieza útil como componente de análisis de opiniones en pipelines de NLP en castellano.

La información publicada por el autor es escasa: la model card se generó automáticamente con el Trainer y no documenta el dataset de entrenamiento, los idiomas soportados ni la licencia. Esto limita la evaluación rigurosa y obliga a tratar el modelo como un artefacto experimental más que como un componente listo para producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA (transformer encoder, discriminador) |
| Parametros totales | 109.852.418 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; cuantización dinámica posible vía PyTorch) |
| Idiomas soportados | no disponible (el modelo base está preentrenado en español) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El backbone es un ELECTRA discriminador, una arquitectura transformer encoder en la que el preentrenamiento sustituye el enmascaramiento clásico de tokens por una tarea de detección de tokens reemplazados por un generador. El modelo base `mrm8488/electricidad-base-discriminator` fue preentrenado sobre texto en español, lo que proporciona representaciones contextuales adaptadas al idioma antes del ajuste. Sobre esa base, el autor aplica un fine-tuning de clasificación de secuencia con una cabeza de clasificación.

Los hiperparámetros documentados son: learning rate 2e-05, batch de entrenamiento y evaluación de 64, semilla 42, optimizador AdamW (variante fused, betas 0,9/0,999, epsilon 1e-08), scheduler lineal y 10 épocas. El entrenamiento consta de 170 pasos en total (17 por época), lo que indica un conjunto de datos pequeño. No se especifica el número de tokens de entrenamiento, la composición del dataset, el número de etiquetas ni si hubo técnicas de alineación como RLHF o DPO. Las versiones de framework declaradas son Transformers 5.27.1, PyTorch 2.14.1+cu130, Datasets 5.2.0 y Tokenizers 0.23.3.

## Capacidades

- Clasificación de sentimiento de textos en español (tarea `text-classification`).
- Salida de etiquetas con puntuaciones de confianza propias de un clasificador de secuencia.
- Procesamiento de fragmentos de texto cortos y medios, típicos de reseñas, tuits o comentarios.
- Compatible con el pipeline `text-classification` de `transformers` y con endpoints de inferencia.
- No soporta generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-paso.
- Capacidad multilingüe: no documentada; el backbone está orientado al español.

## Casos de uso

- Análisis de opiniones en reseñas de producto: el modelo clasifica cada reseña en una categoría de sentimiento, permitiendo agregar métricas de satisfacción por producto o categoría con un coste computacional muy bajo.
- Monitorización de redes sociales: procesar en lote comentarios y publicaciones en español para detectar tendencias de percepción sobre una marca o evento.
- Enrutado de tickets de soporte: usar la etiqueta de sentimiento como señal para priorizar tickets negativos hacia agentes humanos o colas de atención preferente.
- Moderación de comunidades: filtrar comentarios con sentimiento fuertemente negativo como paso previo a una revisión humana en foros y plataformas.
- Encuestas y feedback abierto: clasificar respuestas de NPS o formularios abiertos para resumir la distribución de sentimiento sin lectura manual.
- Señal auxiliar en pipelines de NLP: alimentar un sistema mayor (por ejemplo, un RAG de atención al cliente) con la polaridad del mensaje para ajustar la respuesta.
- Extracción de series temporales de opinión: ejecutar el clasificador sobre corpus históricos para construir indicadores de sentimiento a lo largo del tiempo.

## Benchmarks y rendimiento

La model card declara métricas de evaluación, pero el `model-index` no contiene resultados formales (lista `results` vacía). Los datos disponibles provienen del registro de entrenamiento:

| Metrica | Valor |
|---|---|
| Accuracy (evaluacion final) | 0,9592 |
| Loss de validacion (final) | 0,1521 |
| Accuracy maxima observada (epocas 7-8) | 0,9660 |
| Loss de validacion minima (epoca 8) | 0,1184 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Tampoco se documenta el tamaño ni la composición del conjunto de evaluación, por lo que la accuracy declarada no es directamente comparable con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,45 GB de pesos (110 M de parámetros), más activaciones; cabe holgadamente en cualquier GPU consumer.
- VRAM estimada en fp16/bf16: ~0,22 GB de pesos; ejecutable incluso en CPU con latencia aceptable para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (RTX 3050, RTX 4090, T4, A100, H100); no requiere GPU de datacenter.
- Cabe en GPU consumer y en CPU; también es viable en entornos serverless con límites de memoria bajos.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), TorchScript/ONNX para exportación, y servidores de inferencia compatibles con modelos `transformers` (por ejemplo, endpoints de Hugging Face). No se documenta soporte GGUF ni despliegue con llama.cpp/Ollama.
- Latencia y throughput: no disponibles; por el tamaño del modelo se espera un throughput alto en GPU y moderado en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| armpln/clasificador-es-sentimiento | 109,9 M | no disponible | Clasificacion de sentimiento (es) | no disponible | Hugging Face |
| mrm8488/electricidad-base-discriminator | ~110 M (base) | no disponible | Backbone ELECTRA en español | no disponible | Hugging Face |
| BETO (dccuchile/bert-base-spanish-wwm-cased) | ~110 M | 512 tokens | Backbone BERT en español | no disponible | Hugging Face |

La comparación con alternativas de la misma categoría se ve limitada por la ausencia de datos de licencia y de evaluación común. Frente a BETO, el modelo aquí descrito ofrece una tarea ya ajustada (sentimiento) pero sin documentación de dataset ni de robustez; frente a su propio modelo base, añade la cabeza de clasificación pero pierde la generalidad del backbone.

## Limitaciones y advertencias

- Model card generada automáticamente: no documenta dataset, etiquetas, idiomas ni sesgos, lo que impide evaluar su validez fuera del conjunto de evaluación del autor.
- Riesgo de sobreajuste: 10 épocas sobre un conjunto de solo 170 pasos de entrenamiento; la accuracy de validación podría no generalizar a dominios distintos.
- Sesgos desconocidos: al no documentarse la composición del corpus de ajuste, no es posible identificar sesgos de dominio, género, registro o variedad dialectal del español.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas con alta confianza en textos ambiguos, irónicos o de dominio especializado.
- Licencia no disponible: no se puede confirmar el uso comercial; debe contactarse con el autor o tratarse como no apto para producción comercial sin aclaración.
- Idiomas no documentados: aunque el backbone es español, no hay garantía de comportamiento en otras lenguas ni en variantes dialectales.
- Sin métricas de calibración ni matriz de confusión: la accuracy agregada oculta el rendimiento por clase.
- Descargas y likes nulos en el momento de la consulta: no hay evidencia de uso comunitario ni de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/armpln/clasificador-es-sentimiento
- Modelo base: https://huggingface.co/mrm8488/electricidad-base-discriminator
