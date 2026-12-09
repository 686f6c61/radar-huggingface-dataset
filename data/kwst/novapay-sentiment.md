# KWST/novapay-sentiment

## Resumen

novapay-sentiment es un modelo de clasificación de texto obtenido mediante fine-tuning supervisado de distilbert-base-uncased, publicado por el usuario KWST en Hugging Face. Se presenta como una prueba de concepto orientada a la clasificación de sentimiento de mensajes de atención al cliente de la empresa ficticia NovaPay, aunque el entrenamiento se realizó sobre un subconjunto de 5.000 ejemplos del dataset IMDB de reseñas de películas, no sobre mensajes financieros reales. El autor lo declara explícitamente como no apto para producción.

Arquitectura DistilBERT (transformer encoder destilado de BERT-base), con 66.955.010 parámetros totales y un tamaño de repositorio de 0,3 GB. El modelo tiene licencia Apache 2.0 y se distribuye en formato safetensors, listo para su uso con la librería transformers y compatible con text-embeddings-inference y endpoints de Hugging Face.

Su relevancia es limitada: se trata de un artefacto de bajo uso (29 descargas, 0 likes) que ilustra el flujo típico de fine-tuning con Trainer, pero cuyos resultados (accuracy 0,888 y F1 0,8869 en validación) se obtienen sobre un dominio distinto al declarado en su caso de uso previsto. Cualquier evaluación seria debe tratar sus métricas como referencia de juguete, no como indicador de rendimiento en el dominio financiero.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, destilado de BERT-base) |
| Parámetros totales | 66.955.010 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de la familia BERT; no confirmado en la model card) |
| Tipos de cuantización | no disponible (pesos safetensors en fp32; cuantización dinámica posible vía PyTorch/ONNX, no documentada por el autor) |
| Idiomas soportados | no disponible (modelo base entrenado principalmente en inglés; el autor no declara idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de distilbert-base-uncased, un transformer encoder de 6 capas con 66 millones de parámetros, destilado de BERT-base mediante knowledge distillation. La cabeza de clasificación se ha reentrenado para clasificación binaria de sentimiento (text-classification). No se emplean mecanismos de atención lineal, decodificación especulativa ni arquitecturas híbridas; es un encoder clásico con pooling y capa densa de salida.

El entrenamiento se realizó sobre un subconjunto de 5.000 ejemplos del dataset IMDB, con 2 épocas, learning rate 2e-5, batch size 16, semilla 42, optimizador AdamW (fused) con betas (0,9; 0,999), scheduler lineal y precisión no especificada. No se documenta RLHF, DPO ni ningún proceso de alineación; el ajuste es puramente supervisado sobre etiquetas de sentimiento. El autor no detalla la composición exacta del split de validación ni el balance de clases.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) sobre texto en inglés, heredada del dominio IMDB.
- Generación de etiquetas de sentimiento a partir de texto corto o medio, con contexto máximo típico de 512 tokens.
- Integración directa con el pipeline `text-classification` de transformers.
- Compatibilidad con text-embeddings-inference y endpoints de Hugging Face.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agente.
- No dispone de modo thinking ni de etiquetas think.
- No tiene capacidades de visión, audio ni multimodalidad.
- Capacidades multilingües no declaradas; el modelo base es principalmente inglés.

## Casos de uso

- Clasificación de sentimiento en reseñas de cine o productos en inglés: el modelo puede etiquetar polaridad positiva o negativa en textos de opinión, aprovechando su entrenamiento sobre IMDB y su ventana de 512 tokens.
- Prototipado rápido de pipelines de análisis de opiniones: sirve como baseline para validar una arquitectura de clasificación antes de invertir en un modelo específico de dominio.
- Filtrado previo de comentarios en foros o plataformas de contenido: puede descartar automáticamente reseñas negativas para su revisión manual, con la cautela de que su rendimiento fuera de IMDB no está validado.
- Docencia y demostración de fine-tuning con Trainer: su model card documenta hiperparámetros y curva de entrenamiento, lo que lo hace útil como ejemplo reproducible en cursos de NLP.
- Evaluación comparativa de modelos pequeños de clasificación: puede emplearse como referencia de 66M de parámetros frente a alternativas como RoBERTa o DeBERTa en tareas de sentimiento.
- Análisis de sentimiento en encuestas abiertas en inglés: con textos cortos y lenguaje coloquial similar a reseñas, el modelo puede ofrecer una señal aproximada, siempre con validación previa en el dominio concreto.
- No es adecuado para atención al cliente financiera real pese a su nombre: el autor advierte que no se entrenó con mensajes de NovaPay ni con lenguaje financiero.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de evaluación (subconjunto de IMDB):

| Métrica | Época 1 (step 313) | Época 2 (step 626) |
|---|---|---|
| Training loss | 0,1445 | 0,1269 |
| Validation loss | 0,4299 | 0,4476 |
| Accuracy | 0,869 | 0,888 |
| F1 | 0,8761 | 0,8869 |

El model-index del autor no contiene resultados formales (`results: []`). No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 270 MB de pesos más overhead de activaciones; en la práctica cabe en cualquier GPU con 1 GB o más.
- Cuantización a int8 reduciría el peso a unos 67 MB, aunque el autor no documenta esta opción.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con latencia de milisegundos por secuencia corta. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es sobrada.
- Cabe holgadamente en GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: transformers (pipeline), text-embeddings-inference, endpoints de Hugging Face, ONNX Runtime y TorchScript tras conversión manual.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput alto en CPU y muy alto en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento declarado |
|---|---|---|---|---|---|
| KWST/novapay-sentiment | 66,9M | 512 (estimado) | Apache 2.0 | Hugging Face | Accuracy 0,888 / F1 0,8869 en validación IMDB |
| distilbert-base-uncased-finetuned-sst-2-english | 66,9M | 512 | Apache 2.0 | Hugging Face | No disponible en esta ficha |
| roberta-base (fine-tuned en SST-2/IMDB) | 125M | 512 | MIT | Hugging Face | No disponible en esta ficha |
| DeBERTa-v3-base (fine-tuned en sentimiento) | 184M | 512 | MIT | Hugging Face | No disponible en esta ficha |

La comparación se limita a parámetros, contexto y licencia porque no se dispone de resultados homogéneos de benchmarks para las alternativas en la información proporcionada. En igualdad de tamaño, distilbert-base-uncased-finetuned-sst-2-english es la referencia natural, pero este modelo no aporta una ventaja demostrada frente a ella.

## Limitaciones y advertencias

- El modelo se entrenó con reseñas de IMDB, no con mensajes reales de atención al cliente de NovaPay; el nombre induce a error sobre su dominio.
- El autor lo declara explícitamente como prueba de concepto y no listo para producción.
- Riesgo alto de alucinación de etiquetas y de generalización deficiente ante lenguaje financiero, jerga bancaria o mensajes multilingües.
- No se documenta el balance de clases ni la composición del split de evaluación, por lo que las métricas pueden estar sesgadas.
- El validation loss empeora en la segunda época (0,4299 a 0,4476) pese a mejorar accuracy y F1, lo que sugiere posible sobreajuste o un conjunto de validación pequeño.
- Idiomas soportados no declarados; el modelo base es principalmente inglés, por lo que su uso en castellano no está validado.
- Licencia Apache 2.0 permite uso comercial, pero la falta de validación en dominio desaconseja su despliegue en producción sin un reentrenamiento y una evaluación propios.
- Sin soporte de tool calling, agentes ni multimodalidad; su alcance es exclusivamente clasificación de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KWST/novapay-sentiment
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset IMDB: no se proporciona enlace directo en la información disponible
- Paper de DistilBERT: no se proporciona enlace en la información disponible
- Repositorio o demo: no disponibles en la información proporcionada
