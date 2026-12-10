# frgonzba/clasificador-punta-cana

## Resumen

El clasificador punta-cana es un modelo de clasificación de texto en castellano desarrollado por el usuario frgonzba como parte de una asignación práctica de un modulo de posgrado de machine learning. Se trata de un ajuste fino del modelo Electricidad-base-discriminator, una arquitectura ELECTRA preentrenada en castellano, sobre un corpus de 34.561 reseñas de hoteles de Punta Cana. El modelo resuelve una tarea de análisis de sentimiento multiclase: predecir la puntuación (de 1 a 5 estrellas) asociada a una experiencia hotelera a partir del texto de la reseña.

Con 109,85 millones de parámetros, el modelo se sitúa en la categoría de modelos base compactos, adecuados para despliegue en infraestructura modesta. Su relevancia es fundamentalmente didáctica y experimental: demuestra el flujo completo de transfer learning sobre un modelo ELECTRA en castellano para una tarea de clasificación de secuencias con cinco clases. No obstante, la propia model card advierte de limitaciones metodológicas importantes (desbalanceo severo de clases, posible solapamiento entre entrenamiento y evaluación, y uso del conjunto de evaluación durante el entrenamiento) que impiden considerarlo listo para producción.

La licencia no está declarada en la información disponible, y el modelo acumula 21 descargas desde su publicación, lo que refleja un uso marginal dentro del ecosistema. Es, en definitiva, un artefacto académico útil como referencia de fine-tuning de ELECTRA en castellano, pero no una herramienta validada para aplicaciones reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA (transformer encoder, discriminador) |
| Parametros totales | 109.854.725 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (tokenizer con truncación; valor máximo no especificado) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; cuantización no declarada) |
| Idiomas soportados | castellano (es) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tarea | clasificación de secuencias (5 clases) |
| Numero de clases | 5 (LABEL_0 a LABEL_4, equivalentes a 1-5 estrellas) |
| Modelo base | mrm8488/electricidad-base-discriminator |
| Dataset de entrenamiento | beltrewilton/punta-cana-spanish-reviews (34.561 reseñas) |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo parte de Electricidad-base-discriminator, un ELECTRA en castellano que emplea un esquema de preentrenamiento con discriminador (detección de tokens reemplazados) en lugar del enmascaramiento clásico de BERT. Sobre esta base se añade una cabeza de clasificación de secuencias con cinco salidas y se ajusta mediante entrenamiento supervisado estándar. No se aplicaron técnicas de RLHF ni DPO; es un fine-tuning puramente supervisado con pérdida de entropía cruzada.

El entrenamiento se realizó en Google Colab con aceleración GPU, durante 3 épocas, con learning rate 5e-05, batch size 64, optimizador AdamW con betas (0,9; 0,999) y scheduler lineal. El dataset se dividió aleatoriamente en 25.920 ejemplos de entrenamiento y 8.641 de evaluación. La distribución de clases en entrenamiento está fuertemente desbalanceada: 978 ejemplos de 1 estrella, 664 de 2, 1.249 de 3, 2.924 de 4 y 20.105 de 5 estrellas (77,57 % del total). No se aplicaron técnicas de balanceo, ponderación de clases ni oversampling. Se identificaron 935 ocurrencias de textos de reseña idénticos en el conjunto de entrenamiento, que se conservaron. La precisión en evaluación alcanzó su máximo en la segunda época (84,05 %) y descendió ligeramente en la tercera (83,95 %), con una pérdida de validación que aumentó de 0,4301 a 0,4427, indicio de sobreajuste leve.

## Capacidades

- Clasificación de sentimiento multiclase en castellano sobre reseñas hoteleras, con cinco etiquetas (1 a 5 estrellas).
- Predicción de la puntuación asociada a una experiencia a partir del texto libre de la reseña.
- Análisis de opiniones subjetivas con matices (aunque con dificultad declarada para distinguir categorías adyacentes).
- No soporta tool calling ni function calling: es un modelo encoder de clasificación, no generativo.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada al castellano (entrenado y evaluado únicamente en español).
- Salida directa de logits por clase, apta para umbralización o extracción de probabilidades.

## Casos de uso

- Clasificación de feedback de clientes en cadenas hoteleras: el modelo puede etiquetar automáticamente reseñas en castellano con una puntuación estimada de 1 a 5, permitiendo segmentar la opinión por sentimiento sin intervención manual. Es adecuado por su tamaño compacto y su especialización en el dominio hotelero.
- Análisis de sentimiento en plataformas de reservas: integrado como paso de preprocesado en un pipeline que enrute reseñas negativas (1-2 estrellas) a equipos de atención al cliente, aprovechando la clasificación directa en cinco niveles.
- Monitorización de reputación online: procesamiento por lotes de reseñas recopiladas de portales de viajes para generar métricas agregadas de satisfacción por hotel o por ubicación.
- Investigación académica sobre transfer learning en castellano: sirve como referencia reproducible de fine-tuning de ELECTRA para tareas de clasificación, con hiperparámetros y resultados documentados.
- Prototipado rápido de clasificadores de opinión: al ser un modelo de 110 M de parámetros, puede desplegarse en entornos de desarrollo con recursos limitados para validar pipelines de NLP antes de escalar a modelos mayores.
- Etiquetado asistido de datos: uso del modelo para preetiquetar grandes volúmenes de reseñas y reducir el esfuerzo de anotación manual, con revisión humana posterior dada la tasa de error conocida.
- Filtrado de reseñas en moderación de contenido: detección de reseñas muy negativas que requieran revisión prioritaria, aunque con cautela por la tendencia del modelo a asignar puntuaciones extremas en ejemplos negativos.

## Benchmarks y rendimiento

Los resultados declarados por el autor en la model card son los siguientes (conjunto de evaluación de 8.641 ejemplos, no independiente):

| Metrica | Epoca 1 | Epoca 2 | Epoca 3 (final) |
|---|---:|---:|---:|
| Perdida de validacion | 0,4331 | 0,4301 | 0,4427 |
| Precision (accuracy) | 83,68 % | 84,05 % | 83,95 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica reportada es accuracy sobre el conjunto de evaluación interno, sin desglose por clase ni matriz de confusión. La evaluación cualitativa con cinco reseñas manuales arrojó 4 aciertos sobre 5.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en fp32 (110 M de parámetros), y menos de 0,5 GB en fp16 o int8.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4090 o incluso una GTX 1650 pueden ejecutar el modelo con holgura.
- Cabe en GPU consumer sin problema, e incluso en CPU para inferencia por lotes de tamaño moderado.
- Opciones de despliegue: transformers (nativo), ONNX Runtime, TorchScript; también puede servirse mediante Text Embeddings Inference o un endpoint de Hugging Face. No es compatible con vLLM ni llama.cpp en su forma actual (no es un modelo generativo).
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera un throughput alto en GPU (miles de secuencias por segundo en batch), pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clasificador-punta-cana (este) | 109,85 M | no disponible | Clasificacion 5 clases (resenas hoteleras) | no disponible | Hugging Face |
| mrm8488/electricidad-base-discriminator | ~110 M | 512 tokens (tipico ELECTRA) | Modelo base ELECTRA en castellano | no disponible en la informacion | Hugging Face |
| BETO (dccuchile/bert-base-spanish-wwm-cased) | ~110 M | 512 tokens | Modelo base BERT en castellano | no disponible en la informacion | Hugging Face |
| RoBERTuito (pysentimiento/robertuito-base-uncased) | ~110 M | 128 tokens | Modelo base RoBERTa para redes sociales en castellano | no disponible en la informacion | Hugging Face |

La comparación directa con alternativas de la misma categoría (clasificadores de sentimiento en castellano) no está disponible en la información proporcionada. Los modelos base citados son los preentrenados sobre los que se suelen construir fine-tunings similares; no se dispone de métricas comparables de rendimiento para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Desbalanceo severo de clases: el 77,57 % de los ejemplos de entrenamiento son de 5 estrellas, lo que sesga el modelo hacia predicciones positivas y degrada el rendimiento en clases minoritarias (1 y 2 estrellas).
- Solapamiento potencial entre entrenamiento y evaluación: se identificaron 935 textos idénticos en entrenamiento y el conjunto de evaluación no es independiente, por lo que la accuracy reportada (83,95 %) puede estar sobreestimada.
- Sobreajuste leve observado en la tercera época (aumento de la pérdida de validación).
- Dificultad para distinguir categorías adyacentes (por ejemplo, 1 vs. 2 estrellas), documentada en la evaluación cualitativa.
- Generalización no establecida: entrenado solo con reseñas de hoteles de Punta Cana; su comportamiento en otros dominios, ubicaciones o tipos de feedback no ha sido validado.
- Licencia no declarada: no se puede confirmar el uso comercial ni las condiciones de redistribución.
- No apto para producción según el propio autor: se recomienda evaluación adicional con ejemplos no vistos y métricas por clase antes de cualquier despliegue real.
- Riesgo de alucinación no aplica en sentido generativo (es un clasificador), pero sí existe riesgo de clasificaciones erróneas con alta confianza en casos ambiguos.
- Idioma limitado al castellano; no se ha evaluado en otras lenguas ni en variantes dialectales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/frgonzba/clasificador-punta-cana
- Modelo base: https://huggingface.co/mrm8488/electricidad-base-discriminator
- Dataset de entrenamiento: https://huggingface.co/datasets/beltrewilton/punta-cana-spanish-reviews
- Repositorio de Transformers: https://github.com/huggingface/transformers
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
