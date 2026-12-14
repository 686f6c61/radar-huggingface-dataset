# martaherce/clasificador-sarcasmo-es

## Resumen

clasificador-sarcasmo-es es un modelo de clasificación de texto en español obtenido mediante fine-tuning del discriminador ELECTRA `mrm8488/electricidad-base-discriminator` sobre un conjunto de datos no especificado en la model card. El autor, identificado en Hugging Face como martaherce, lo publica como un clasificador binario orientado a la detección de sarcasmo, según indica el propio nombre del repositorio. El modelo se distribuye en formato safetensors con la librería transformers y es compatible con endpoints de inferencia.

Se trata de un modelo encoder de 109.852.418 parámetros (aproximadamente 110 millones), lo que lo sitúa en la gama base de ELECTRA. Esta escala permite ejecutarlo en hardware modesto, incluso en CPU, con latencias bajas para tareas de clasificación de secuencias cortas. El repositorio ocupa 0,4 GB, coherente con pesos en precisión completa o media.

La relevancia del modelo es limitada por su estado de publicación: la model card está generada automáticamente por el Trainer y no documenta el dataset de entrenamiento, los idiomas soportados, la licencia ni los usos previstos. Aun así, el modelo reporta una accuracy de 0,82 y un F1 de 0,7783 en validación tras una única época de entrenamiento, lo que sugiere un rendimiento razonable para una tarea de clasificación binaria de sarcasmo, aunque sin contexto sobre la composición ni el tamaño del conjunto de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA (encoder transformer con discriminador de tokens) |
| Parametros totales | 109.852.418 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors; admite cuantizacion dinamica via PyTorch/ONNX, no documentada por el autor) |
| Idiomas soportados | no disponible (el nombre del modelo sugiere espanol; no declarado en la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `mrm8488/electricidad-base-discriminator`, un ELECTRA base entrenado en español. ELECTRA es una arquitectura de tipo encoder transformer en la que un discriminador se entrena para distinguir tokens originales de tokens sustituidos por un generador, lo que produce representaciones eficientes para tareas de comprensión. Sobre esta base se aplica un fine-tuning de clasificación de secuencias, presumiblemente con una cabeza de clasificación binaria para sarcasmo, aunque la model card no detalla la configuración de la cabeza ni el número de etiquetas.

Los hiperparámetros de entrenamiento documentados son: learning rate 5e-05, batch size de 8 tanto en entrenamiento como en evaluación, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal y una única época. El entrenamiento se realizó con Transformers 5.24.1, PyTorch 2.14.1+cpu, Datasets 5.0.1 y Tokenizers 0.23.3. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de aumento de datos o balanceo de clases. Tampoco se indica el uso de RLHF, DPO ni ninguna innovación técnica adicional más allá del fine-tuning estándar.

## Capacidades

- Clasificación de texto: el modelo está diseñado para asignar una etiqueta a una secuencia de entrada, presumiblemente binaria (sarcasmo / no sarcasmo), aunque la model card no lo confirma.
- Detección de sarcasmo en español: el nombre del repositorio y el modelo base apuntan a esta tarea, sin documentación adicional.
- Inferencia por lotes: al ser un encoder de 110 M de parámetros, admite procesamiento por lotes con throughput alto en GPU y aceptable en CPU.
- Compatibilidad con la pipeline `text-classification` de transformers y con endpoints de Hugging Face.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidades multilingües: no declaradas; el modelo base es de español, pero no hay confirmación de cobertura más allá de ese idioma.

## Casos de uso

- Moderación de comunidades en línea: el modelo puede clasificar comentarios y detectar mensajes sarcásticos que podrían interpretarse como hostiles o ambiguos, ayudando a priorizar revisiones humanas en foros y redes.
- Análisis de opinión en redes sociales: integrado en un pipeline de extracción de reseñas y tuits, permite separar opiniones literales de comentarios irónicos antes de agregar sentimiento, mejorando la precisión del análisis posterior.
- Enriquecimiento de datasets de NLP: etiquetar corpus en español con una marca de sarcasmo para entrenar modelos generativos o de análisis de sentimiento más robustos.
- Filtrado previo en sistemas de atención al cliente: detectar mensajes irónicos de usuarios para derivarlos a agentes humanos o a respuestas específicas, reduciendo malentendidos en chatbots.
- Investigación lingüística: estudiar la distribución de sarcasmo en corpus de español y comparar con anotaciones humanas, dado el bajo coste computacional del modelo.
- Componente en pipelines de moderación de contenido generado por usuarios: como clasificador ligero que se ejecuta en CPU junto a otros filtros, permite un triaje rápido antes de modelos más costosos.
- Detección de ironía en reseñas de productos: separar reseñas genuinas de reseñas sarcásticas para sistemas de recomendación y reputación.

## Benchmarks y rendimiento

La model card declara un único resultado de validación durante el entrenamiento, no un benchmark estandarizado:

| Metrica | Valor |
|---|---|
| Validation loss | 0,4131 |
| Accuracy | 0,82 |
| F1 | 0,7783 |
| Epoca | 1,0 |
| Step | 188 |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). El model-index del repositorio está vacío.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB en fp32 (110 M de parámetros), y alrededor de 0,2-0,3 GB en fp16 o int8.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; RTX 3060, RTX 4090, A100 y H100 son sobredimensionadas para este modelo. Funciona correctamente en CPU.
- Cabe en cualquier GPU consumer, incluida una GTX 1650 o una iGPU con suficiente memoria compartida; también en Raspberry Pi para inferencia por lotes pequeños.
- Opciones de despliegue: pipeline de transformers, Hugging Face Inference Endpoints (el tag `endpoints_compatible` lo indica), ONNX Runtime, TorchScript y servidores de inferencia ligeros. No se documenta compatibilidad con vLLM, llama.cpp ni Ollama, que están orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Para un encoder de 110 M, se espera latencia de milisegundos por secuencia en GPU y decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| martaherce/clasificador-sarcasmo-es | 109,8 M | no disponible | Clasificacion de sarcasmo (es) | no disponible | Hugging Face |
| mrm8488/electricidad-base-discriminator | ~110 M | 512 tokens (tipico en ELECTRA base) | Modelo base ELECTRA (es) | no disponible en esta ficha | Hugging Face |
| BETO (dccuchile/bert-base-spanish-wwm-cased) | ~110 M | 512 tokens | Modelo base BERT (es) | MIT (segun su repositorio) | Hugging Face |

La comparación con BETO es pertinente por tamaño y dominio lingüístico, aunque BETO es un modelo base sin fine-tuning para sarcasmo. No se dispone de otros clasificadores de sarcasmo en español comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta el dataset de entrenamiento, el número de ejemplos, el balance de clases ni el proceso de anotación, lo que impide evaluar la validez del accuracy reportado.
- No se declara la licencia, por lo que el uso comercial es incierto y requiere contactar con el autor antes de integrarlo en producción.
- No se especifican los idiomas soportados; aunque el nombre y el modelo base sugieren español, no hay confirmación oficial.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y negativos en la clasificación, especialmente en textos con ironía sutil, dependiente del dominio o con jerga regional.
- Sesgos potenciales derivados del corpus de entrenamiento no documentado: posible sobrerrepresentación de ciertos registros (redes sociales, tuits) y sesgos demográficos o culturales del español peninsular frente a variantes latinoamericanas.
- Con 0 descargas y 0 likes, el modelo no tiene validación externa ni reportes de la comunidad; su robustez fuera del conjunto de validación es desconocida.
- Solo se entrenó una época con batch size 8, lo que puede indicar un ajuste limitado o un dataset pequeño; el F1 de 0,7783 sugiere margen de mejora.
- No hay información sobre el tokenizador, la longitud máxima de secuencia efectiva ni el preprocesamiento aplicado, lo que puede provocar truncamientos inesperados en textos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/martaherce/clasificador-sarcasmo-es
- Modelo base: https://huggingface.co/mrm8488/electricidad-base-discriminator
- Paper de ELECTRA: https://arxiv.org/abs/2003.10555
- Documentación de transformers para text-classification: https://huggingface.co/docs/transformers/tasks/sequence_classification
