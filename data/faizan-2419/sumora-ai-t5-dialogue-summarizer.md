# Faizan-2419/sumora-ai-t5-dialogue-summarizer

## Resumen

Sumora AI T5 Dialogue Summarizer es un modelo de resumen abstractivo de diálogos obtenido mediante fine-tuning de `google-t5/t5-small`, un transformer encoder-decoder de aproximadamente 60,5 millones de parámetros. Lo publica el usuario Faizan-2419 en Hugging Face y está entrenado sobre el dataset SAMSum, compuesto por conversaciones en inglés emparejadas con resúmenes escritos por humanos. Su propósito es condensar conversaciones de chat en resúmenes breves en lenguaje natural que conserven la información clave.

El modelo se distribuye en formato safetensors con pesos en FP32 (unos 242 MB) y una ventana de entrada máxima de 512 tokens, con una longitud de generación configurada de hasta 150 tokens mediante búsqueda por haz de 4 haces. Está pensado para resúmenes de conversaciones cotidianas en inglés y para experimentación docente en NLP, no para aplicaciones de alto riesgo.

Su relevancia es limitada pero clara: sirve como ejemplo reproducible de pipeline completo (fine-tuning de T5-small, backend FastAPI, despliegue en Render con inferencia en CPU) y como línea base ligera para tareas de resumen de diálogo donde no se justifica un modelo de mayor tamaño. No incluye licencia declarada ni evaluación ROUGE publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5-small) |
| Parametros totales | 60.506.624 (~60,5 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens de entrada; hasta 150 tokens de generación |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (PyTorch); repo de 0,2 GB |
| Modelo base | google-t5/t5-small |
| Pipeline | summarization / text2text-generation |
| Precisión | FP32 |
| Decodificación | Beam search con 4 haces y early stopping |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura T5 estándar: un encoder que codifica el diálogo de entrada (precedido del prefijo `summarize:`) y un decoder autorregresivo que genera el resumen token a token. Se parte de los pesos preentrenados de `google-t5/t5-small` y se realiza un fine-tuning supervisado sobre SAMSum, un corpus de diálogos en inglés con resúmenes de referencia escritos por anotadores humanos. No se documenta el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO; por el tipo de tarea y el modelo base, se trata de un ajuste supervisado clásico de seq2seq.

No se describen innovaciones técnicas destacables más allá del propio fine-tuning. La inferencia en producción utiliza evaluación en modo `torch.inference_mode`, padding dinámico, caché de generación (`use_cache=True`) y decodificación por haz con 4 haces y parada temprana. Los pesos originales en FP32 se conservan sin cuantizar.

## Capacidades

- Generación de resúmenes abstractivos de diálogos en inglés (no extractivos: reformula el contenido).
- Condensación de conversaciones de chat de hasta 512 tokens de entrada.
- Generación de texto en inglés dentro del dominio conversacional.
- Integración con la librería `transformers` mediante `AutoModelForSeq2SeqLM` y `AutoTokenizer`.
- Compatibilidad con Text Generation Inference y endpoints compatibles según los tags del Hub.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe no disponible: el modelo está orientado únicamente a inglés.

## Casos de uso

- Resumen de conversaciones de chat de atención al cliente: el modelo condensa hilos de hasta 512 tokens en un resumen breve que un agente humano puede revisar antes de escalar el caso, reduciendo el tiempo de lectura de historiales.
- Actas automáticas de reuniones o grupos de mensajería: a partir de una transcripción o log de chat en inglés, genera un resumen de los puntos tratados y las decisiones, útil como borrador previo a revisión.
- Preprocesado en pipelines de análisis de conversaciones: sirve como etapa de compresión para alimentar sistemas posteriores de clasificación de intenciones o extracción de entidades con menos tokens de entrada.
- Prototipado y docencia en NLP: su tamaño (60,5 M de parámetros) y su despliegue en CPU lo hacen adecuado para demostrar fine-tuning de seq2seq, evaluación con ROUGE y despliegue con FastAPI.
- Resumen de logs de soporte técnico en inglés: condensa tickets o hilos de incidencias en una frase o párrafo para paneles de seguimiento internos.
- Generación de titulares o descripciones cortas de conversaciones: con ajustes de longitud y decodificación, puede producir resúmenes de una o dos frases para índices o buscadores internos.
- Línea base en experimentos comparativos: referencia ligera frente a modelos más grandes para medir la ganancia de tamaño en tareas de resumen de diálogo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (ROUGE, MMLU, etc.) en la información disponible. El autor indica explícitamente que la evaluación ROUGE exhaustiva y las pruebas de regresión automatizadas están pendientes. Solo se reportan mediciones manuales de producción en CPU:

| Metrica | Resultado observado |
|---|---|
| Tiempo medio de inferencia del modelo | ~6,05 s |
| Tiempo medio de respuesta de la API | ~6,32 s |
| Dispositivo de inferencia | CPU |
| Entorno de despliegue | Render (plan gratuito) |

Estas cifras provienen de un conjunto pequeño de peticiones de prueba y no constituyen un benchmark exhaustivo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (unos 242 MB de pesos más activaciones); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (RTX 3060, RTX 4090, etc.) acelera la inferencia, pero no es necesaria.
- Cabe en GPU consumer: sí, en todas las GPU actuales, incluso en tarjetas con 4 GB de VRAM o menos.
- Opciones de despliegue: `transformers` en PyTorch (probado por el autor), FastAPI como backend, Text Generation Inference (tag `text-generation-inference` en el Hub) y endpoints compatibles. No se documenta soporte de llama.cpp, Ollama ni TGI con cuantización GGUF.
- Latencia y throughput estimados: ~6,05 s por resumen en CPU en el plan gratuito de Render; la latencia puede variar según la longitud de entrada y la carga del host. No se reporta throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sumora AI T5 Dialogue Summarizer | ~60,5 M | 512 tokens entrada / 150 generación | Resumen de diálogo (SAMSum) | No disponible | Hugging Face Hub |
| google-t5/t5-small | ~60,5 M | 512 tokens | Seq2seq general (sin fine-tuning en SAMSum) | Apache 2.0 | Hugging Face Hub |
| google/flan-t5-base | ~250 M | 512 tokens | Instrucciones generales, resumen incluido | Apache 2.0 | Hugging Face Hub |
| facebook/bart-large-cnn | ~406 M | 1024 tokens | Resumen de noticias (CNN/DailyMail) | MIT | Hugging Face Hub |

La comparativa se limita a modelos de la misma familia o categoría; no se dispone de datos de rendimiento (ROUGE) del modelo evaluado que permitan una comparación cuantitativa. La ventaja de Sumora AI es su especialización en diálogo y su tamaño reducido; su desventaja es la ausencia de licencia declarada y de métricas publicadas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al estar entrenado solo con SAMSum en inglés, hereda los sesgos del corpus y del modelo base T5-small.
- Riesgo de alucinación: el propio autor advierte de que los resúmenes pueden omitir detalles importantes o introducir información inexacta, incluida la atribución incorrecta de hablantes.
- Limitaciones de contexto e idioma: entradas de más de 512 tokens se truncan; el modelo está orientado únicamente a inglés y su rendimiento puede degradarse fuera del dominio conversacional.
- Restricciones de licencia: no hay licencia declarada en el Hub, por lo que el uso comercial queda sin marco legal explícito y debe consultarse con el autor antes de utilizarlo en producción.
- Caveats para producción: no ha sido validado para aplicaciones de alto riesgo; los resúmenes deben revisarse antes de tomar decisiones importantes. El despliegue público en plan gratuito puede sufrir arranques en frío. No se recomienda enviar conversaciones confidenciales, sensibles o con datos personales a la demo pública.
- Calidad de evaluación: no existen métricas ROUGE ni pruebas de regresión automatizadas publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Faizan-2419/sumora-ai-t5-dialogue-summarizer
- Aplicación en vivo: https://sumora-ai-pjj3.onrender.com/
- Documentación de la API: https://sumora-ai-pjj3.onrender.com/docs
- Repositorio GitHub: https://github.com/Faizan-2419/deep-learning-projects/tree/main/sumora_ai
- Modelo base: https://huggingface.co/google-t5/t5-small
