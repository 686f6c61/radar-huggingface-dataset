# davanstrien/jim_crow_model

## Resumen

jim_crow_model es un ajuste fino (fine-tuning) supervisado del modelo Qwen/Qwen2.5-1.5B, publicado por el usuario davanstrien en Hugging Face. El modelo se ha entrenado para una tarea de clasificación de texto (pipeline `text-classification`), partiendo de la arquitectura transformer decoder-only de Qwen2.5 y adaptando la cabeza de clasificación para resolver una tarea concreta cuyo dataset no se especifica en la model card. Con 1.543.717.376 parámetros (aproximadamente 1,5 mil millones), se sitúa en la gama de modelos pequenos, aptos para inferencia en hardware modesto.

La relevancia de esta ficha es limitada y conviene ser transparente: se trata de un experimento de ajuste fino con muy poca documentación, sin dataset público descrito, sin benchmarks independientes y con solo 41 descargas en el momento de la consulta. Los resultados declarados por el autor en el conjunto de evaluación son muy altos (accuracy 0,9944, F1 0,9888, precision 0,9778, recall 1,0), pero al no conocerse la naturaleza ni el tamano del conjunto de evaluación, estos numeros deben interpretarse con cautela y no son extrapolables a dominios distintos.

El interés técnico principal reside en que demuestra el flujo habitual de ajuste fino de un modelo base moderno (Qwen2.5-1.5B, licencia Apache 2.0) para clasificación, con hiperparámetros conservadores (learning rate 2e-05, 3 épocas, batch efectivo de 32). Es útil como referencia de receta de entrenamiento más que como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajustado para clasificación de texto |
| Parametros totales | 1.543.717.376 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-1.5B, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cabe cuantizacion posterior a GGUF/AWQ, no documentada) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B, un transformer decoder-only de la familia Qwen2.5 con 1,5 mil millones de parámetros, y se ajusta mediante `Trainer` de Hugging Face para una tarea de clasificación de texto. La model card indica que el modelo se ha generado automáticamente con `generated_from_trainer`, lo que implica que la información de arquitectura específica de la cabeza de clasificación no está documentada explícitamente.

El entrenamiento utilizó los siguientes hiperparámetros: learning rate 2e-05, train batch size 2 con 16 pasos de acumulación de gradiente (batch efectivo 32), eval batch size 4, semilla 42, optimizador AdamW fused (betas 0,9 y 0,999, epsilon 1e-08), scheduler coseno con 30 pasos de warmup y 3 épocas. El dataset de entrenamiento no se especifica ("unknown dataset"). Las versiones de framework fueron Transformers 5.23.0, PyTorch 2.15.0+cu132, Datasets 5.2.0 y Tokenizers 0.23.3. No se documenta RLHF, DPO ni ninguna innovación técnica adicional; es un ajuste fino supervisado estándar.

## Capacidades

- Clasificación de texto: capacidad principal del modelo, según el pipeline declarado.
- Generación de texto: no es el objetivo declarado del ajuste, aunque el modelo base Qwen2.5-1.5B la soporta; el ajuste para clasificación puede degradar esta capacidad.
- Razonamiento y matemáticas: heredados potencialmente del modelo base, no verificados tras el ajuste.
- Código: no documentado para este ajuste.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Clasificación de documentos en pipelines de procesamiento por lotes: el modelo puede etiquetar textos cortos o medianos con una sola pasada, aprovechando su tamano reducido (1,5B) para procesar grandes volúmenes en GPU de gama media.
- Filtrado de contenido en flujos de datos: útil para descartar o etiquetar registros antes de un procesamiento más costoso, dado su bajo coste de inferencia.
- Moderación o categorización de textos en entornos controlados: siempre que la tarea coincida con la distribución del dataset de entrenamiento (desconocido), puede servir como clasificador binario o multiclase.
- Prototipado rápido de clasificadores: sirve como punto de partida para equipos que quieran replicar la receta de ajuste fino sobre Qwen2.5-1.5B con sus propios datos etiquetados.
- Experimentación académica y docencia: ejemplo reproducible de fine-tuning con `Trainer`, hiperparámetros documentados y métricas de evaluación registradas.
- Despliegue en entornos con recursos limitados: al ser un modelo de 1,5B en safetensors, puede servirse con Text Embeddings Inference (el tag `text-embeddings-inference` y `endpoints_compatible` sugiere compatibilidad con endpoints gestionados) o con frameworks de inferencia estándar.
- Evaluación comparativa de recetas de ajuste: útil para estudiar el efecto de hiperparámetros concretos (learning rate, épocas, warmup) en tareas de clasificación.

## Benchmarks y rendimiento

El model-index no contiene resultados (`results: []`). La model card declara métricas en el conjunto de evaluación, pero sin especificar el dataset:

| Metrica | Valor declarado |
|---|---|
| Loss (evaluacion) | 0,0297 |
| Accuracy | 0,9944 |
| F1 | 0,9888 |
| Precision | 0,9778 |
| Recall | 1,0 |

Evolución por época (validation loss): 0,0297 (época 1), 0,0278 (época 2), 0,0269 (época 3). Las métricas de accuracy, F1, precision y recall se mantienen constantes en las tres épocas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y tokenizador; en la práctica, unos 4-6 GB según longitud de secuencia y batch.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,6-2 GB para pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 0,8-1,2 GB para pesos.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti, RTX 4090, A10, L4, A100 y H100; cualquier GPU con al menos 6 GB de VRAM puede ejecutar el modelo en precisión reducida.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y similares.
- Opciones de despliegue: transformers con PyTorch, Text Embeddings Inference (tag declarado), endpoints compatibles de Hugging Face; vLLM, llama.cpp u Ollama no están documentados para este ajuste concreto.
- Latencia y throughput estimados: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jim_crow_model (este) | 1,54B | no disponible | Clasificacion de texto | apache-2.0 | Hugging Face, 41 descargas |
| Qwen/Qwen2.5-1.5B (base) | 1,54B | 32.768 tokens (segun documentacion del modelo base) | Generacion de texto | apache-2.0 | Hugging Face, ampliamente usado |
| DistilBERT / RoBERTa-base | ~66M-125M | 512 tokens | Clasificacion de texto | apache-2.0 / MIT | Hugging Face, muy extendidos |

Frente al modelo base, jim_crow_model sustituye la cabeza de generación por una de clasificación y pierde la documentación de contexto e idiomas. Frente a clasificadores encoder-only como DistilBERT o RoBERTa-base, es mucho más grande (1,5B frente a 66-125M) y, por tanto, más costoso de servir, sin que se hayan publicado comparaciones de rendimiento que justifiquen esa diferencia. No se dispone de comparaciones con otros ajustes finos de Qwen2.5-1.5B para clasificación en la información proporcionada.

## Limitaciones y advertencias

- Dataset de entrenamiento desconocido: la model card indica "unknown dataset", por lo que no se puede evaluar la representatividad ni el sesgo de los datos.
- Métricas no verificables: accuracy 0,9944 y recall 1,0 sugieren un conjunto de evaluación pequeno o poco desafiante; no hay validación independiente.
- Sesgos conocidos: no documentados; al heredar el modelo base Qwen2.5, puede arrastrar sesgos de sus datos de preentrenamiento.
- Riesgo de alucinación: relevante si se usa para generación de texto, capacidad no validada tras el ajuste.
- Limitaciones de contexto e idioma: no documentadas; el contexto heredado del modelo base no está confirmado en la model card.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar las condiciones del modelo base.
- Advertencia de producción: con 0 descargas verificadas en el momento de la consulta (41 descargas totales) y sin documentación de uso previsto, no es recomendable desplegarlo en producción sin una evaluación propia sobre datos representativos.
- Model card generada automáticamente: el propio autor advierte de que debe revisarse y completarse; secciones como "Intended uses & limitations" están vacías.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davanstrien/jim_crow_model
- Modelo base Qwen2.5-1.5B: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Perfil del autor: https://huggingface.co/davanstrien
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
