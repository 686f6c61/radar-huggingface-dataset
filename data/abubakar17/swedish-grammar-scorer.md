# Abubakar17/swedish-grammar-scorer

## Resumen

Swedish grammar scorer es un modelo de clasificación de texto derivado de AI-Sweden-Models/ModernBERT-base, afinado por el usuario Abubakar17 para puntuar la corrección gramatical de textos en sueco. Dado un fragmento de texto, devuelve un valor continuo entre 0 (texto mal escrito) y 1 (gramaticalmente correcto) mediante una cabeza de una unidad aplicada sobre el encoder y una sigmoide sobre el logit.

El modelo resuelve un problema concreto: la detección automática de errores gramaticales (GED) en sueco como lengua de aprendizaje, un dominio con pocos recursos anotados. Se entrena con una combinación de datos sintéticos generados a partir de texto web correcto de FineWeb-2, errores reales de aprendices del corpus DaLAJ-GED y un conjunto reducido de ejemplos de una tarea académica. La formulación como regresión sobre una puntuación continua, en lugar de clasificación binaria, permite ordenar candidatos y usarla como señal en pipelines de corrección.

Con 149,6 millones de parámetros, arquitectura ModernBERT y licencia Apache 2.0, es un modelo ligero y desplegable en hardware modesto. Su relevancia radica en cubrir el sueco con un encoder moderno de contexto extendido y en publicar el dataset y el código de evaluación junto al modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con atención lineal y RoPE) |
| Parametros totales | 149.605.633 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (truncado en inferencia); entrenado con textos de hasta ~300 caracteres |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización estándar de transformers) |
| Idiomas soportados | sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de ModernBERT-base, un encoder transformer que sustituye la atención cuadrática por atención lineal y emplea codificaciones posicionales rotatorias (RoPE), lo que le permite manejar contextos más largos que BERT clásico con mayor eficiencia. Sobre el encoder se añade una cabeza de clasificación de una sola unidad; la puntuación final es la sigmoide del logit. El ajuste fino usa una pérdida combinada: error cuadrático medio sobre la puntuación objetivo más una pérdida de ranking por márgenes por pares, de modo que un texto correcto debe puntuar por encima de su copia corrompida.

Los datos de entrenamiento suman aproximadamente 57.000 ejemplos sintéticos (texto web sueco correcto de FineWeb-2 más copias con entre 1 y 3 errores generados por reglas típicos de aprendices), unos 30.000 enunciados del conjunto de entrenamiento de DaLAJ-GED (errores reales de morfología, sintaxis y elección léxica con sus correcciones) y 478 ejemplos de juguete de la tarea original. No se documenta uso de RLHF ni DPO; el ajuste es supervisado con la pérdida descrita.

## Capacidades

- Puntuación de gramaticalidad en sueco: devuelve un valor continuo en [0, 1] por texto.
- Detección de errores de morfología, sintaxis y elección léxica en sueco de aprendices.
- Ordenación de candidatos: la pérdida de ranking permite comparar variantes de una misma frase y elegir la más correcta.
- Procesamiento por lotes con `padding=True` en `transformers`.
- Script de línea de comandos `predict.py` para procesar ficheros JSONL.
- Integración con Text Embeddings Inference (tag `text-embeddings-inference` y `endpoints_compatible`).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Corrección de textos de aprendices de sueco: el modelo puntúa cada frase y permite priorizar las que requieren revisión humana, aprovechando su entrenamiento con errores reales de DaLAJ-GED.
- Filtrado de calidad en corpus: puntuar documentos de FineWeb-2 u otras fuentes suecas para descartar texto mal formado antes de usarlo en entrenamiento de modelos mayores.
- Reordenación en pipelines de generación: generar varias paráfrasis y seleccionar la de mayor puntuación como señal de corrección gramatical.
- Herramientas de escritura asistida: integrar la puntuación como indicador en editores o correctores para usuarios de sueco como segunda lengua.
- Evaluación automática de sistemas de traducción o resumen al sueco: usar la puntuación media como métrica complementaria de fluidez gramatical.
- Control de calidad en publicación de contenido: marcar automáticamente fragmentos con puntuación baja antes de su publicación en sitios o boletines en sueco.
- Investigación en GED de lenguas nórdicas: servir como línea base reproducible gracias a la publicación del dataset y el código de evaluación.

## Benchmarks y rendimiento

| Conjunto de prueba | Spearman | ROC-AUC |
|---|---|---|
| Test de juguete de la tarea (120 textos) | 0,807 | 0,967 |
| DaLAJ-GED test (4.371 frases, una sola ejecución) | no disponible | 0,898 |
| DaLAJ-GED dev (4.702 frases) | no disponible | 0,876 |
| Línea base (ModernBERT-large congelado + SVR) en test de juguete | 0,528 | 0,783 |

Velocidad declarada: unos 740 textos por minuto para 120 textos incluyendo la carga del modelo en una Tesla T4; la carga domina el tiempo. El autor advierte que los generadores de errores se refinaron tras analizar el test de juguete público, por lo que esas cifras son algo optimistas; el conjunto dev de DaLAJ no se usó para diseñar nada.

## Requisitos de hardware

- VRAM estimada: en fp32, unos 0,6 GB de pesos; en fp16, unos 0,3 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: Tesla T4, RTX 3060, RTX 4090, A100 o H100; el modelo no requiere GPU de datacenter.
- Cabe en GPU consumer y también en CPU para volúmenes moderados.
- Opciones de despliegue: `transformers` (referencia), Text Embeddings Inference (soportado por tags), `llama.cpp`/Ollama no aplican directamente por ser un encoder de clasificación; vLLM y TGI no están documentados para este modelo.
- Latencia y throughput: ~740 textos/min en T4 incluyendo carga; con el modelo ya cargado el coste por lote es bajo, aunque no se publican cifras aisladas de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Abubakar17/swedish-grammar-scorer | 149,6 M | 256 tokens | Puntuación de gramaticalidad en sueco | Apache 2.0 | Hugging Face |
| AI-Sweden-Models/ModernBERT-base | ~149 M | hasta 8.192 tokens | Encoder base multilingüe/sueco | Apache 2.0 | Hugging Face |
| Línea base ModernBERT-large + SVR (referida en la model card) | no disponible | no disponible | Puntuación de gramaticalidad en sueco | no disponible | no disponible |

No se dispone de comparación con otros detectores de errores gramaticales específicos para sueco en la información proporcionada.

## Limitaciones y advertencias

- Entrenado con frases sueltas o párrafos cortos (hasta ~300 caracteres); los textos largos se truncan a 256 tokens.
- Rendimiento débil en expresiones idiomáticas y elección léxica, concordancia de predicativo en plural y ortografía/puntuación, que no se entrenaron deliberadamente.
- Falsos positivos en pasivas y participios correctos.
- Las cifras del test de juguete son optimistas porque los generadores se refinaron tras analizar ese conjunto.
- Es un artefacto de investigación; no debe usarse para evaluación de alto riesgo de personas.
- Solo cubre sueco; no hay soporte multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías de calidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abubakar17/swedish-grammar-scorer
- Dataset: https://huggingface.co/datasets/Abubakar17/swedish-grammar-scorer-data
- Modelo base: https://huggingface.co/AI-Sweden-Models/ModernBERT-base
- Repositorio de código: https://github.com/Abubakar17/swedish-grammar-scorer
