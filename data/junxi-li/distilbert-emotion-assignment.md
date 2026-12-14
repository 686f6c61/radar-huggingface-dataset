# junxi-li/distilbert-emotion-assignment

## Resumen

`junxi-li/distilbert-emotion-assignment` es un clasificador de emociones basado en DistilBERT, publicado por el usuario junxi-li como parte de un trabajo academico (segunda asignacion de un curso). El modelo clasifica texto en seis emociones: `sadness`, `joy`, `love`, `anger`, `fear` y `surprise`, siguiendo el esquema habitual del dataset de emociones de Twitter (SEmEval/Emotion).

Tecnicamente, no es un fine-tuning completo: el cuerpo DistilBERT se mantiene congelado y solo se entrena una cabeza de clasificacion logistica sobre representaciones extraidas. El entrenamiento se realizo con 600 muestras balanceadas y se valido con 300 muestras balanceadas, con longitud maxima de texto de 48 tokens y semilla 42. El mejor hiperparametro reportado es C=1, con una exactitud de validacion del 41,67 % y un F1 macro de 0,4173.

Su relevancia es limitada como modelo de produccion: se trata de un experimento de pocos datos con rendimiento moderado, cuyo propio autor advierte que no debe compararse con fine-tunings end-to-end sobre el conjunto completo. Resulta util como referencia educativa o como linea base rapida de clasificacion emocional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado) con cabeza de clasificacion logistica |
| Parametros totales | 66.958.086 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 48 tokens (longitud maxima de texto usada en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de DistilBERT, un transformer encoder destilado de BERT con aproximadamente 66 millones de parametros. En este caso, el cuerpo DistilBERT se congela y se extraen representaciones que alimentan una cabeza de clasificacion logistica. El entrenamiento se realizo con 600 muestras de entrenamiento balanceadas y 300 muestras de validacion balanceadas, con una longitud maxima de texto de 48 tokens, semilla 42 y regularizacion C=1 como mejor valor.

No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no procede en un clasificador de este tipo). Tampoco se detalla si se uso pooling del token `[CLS]` o media de representaciones. El autor indica explicitamente que los resultados provienen de un experimento de pocos datos y no deben compararse con fine-tunings end-to-end sobre el conjunto completo.

## Capacidades

- Clasificacion de texto en seis emociones: `sadness`, `joy`, `love`, `anger`, `fear` y `surprise`.
- Inferencia sobre textos cortos (hasta 48 tokens).
- No soporta generacion de texto.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles (idiomas no especificados; el dataset de emociones de Twitter suele ser en ingles, pero no se confirma en la informacion).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Clasificacion de comentarios de redes sociales: el modelo puede etiquetar publicaciones cortas en una de las seis emociones, aprovechando su ventana de 48 tokens, adecuada para tuits y mensajes breves.
- Linea base academica en experimentos de NLP: sirve como referencia rapida para comparar tecnicas de clasificacion emocional en asignaturas o proyectos de investigacion, dado que el autor documenta hiperparametros y metricas.
- Filtrado preliminar de resenas de producto: permite separar resenas con carga emocional negativa (`anger`, `sadness`, `fear`) para priorizar su revision manual en un flujo de atencion al cliente.
- Analisis de encuestas abiertas: clasificacion de respuestas cortas en categorias emocionales para agregar resultados en estudios de experiencia de usuario.
- Deteccion de contenido potencialmente sensible: como primer filtro para marcar mensajes con emociones negativas antes de un analisis mas profundo.
- Prototipado de pipelines de clasificacion: por su tamano reducido (66,9 M de parametros) y formato safetensors, es facil de integrar en pruebas de concepto con la libreria `transformers` antes de escalar a un modelo fine-tuneado end-to-end.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Exactitud en validacion | 41,67 % |
| F1 macro en validacion | 0,4173 |
| Tamano de validacion | 300 muestras balanceadas |
| Hiperparametro C | 1 |
| Semilla | 42 |

No se han publicado resultados de benchmarks adicionales (MMLU, GLUE, etc.) en la informacion disponible. El propio autor advierte que estos resultados provienen de un experimento de pocos datos y no son comparables con fine-tunings end-to-end sobre el conjunto completo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (66,9 M de parametros en fp32 ocupan aproximadamente 268 MB de pesos, mas activaciones para secuencias de 48 tokens).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU (GTX 1050, RTX 2060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: `transformers` (carga directa desde el Hub), exportacion a ONNX, y conversiones a GGUF mediante herramientas comunitarias si se desea.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera baja latencia en CPU y muy alta en GPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| junxi-li/distilbert-emotion-assignment | 66,9 M | 48 tokens | Clasificacion de emociones (6 clases) | no disponible | Hugging Face |
| distilbert-base-uncased | 66,9 M | 512 tokens | Modelo base (sin cabeza) | Apache 2.0 | Hugging Face |
| bhadresh-savani/distilbert-base-uncased-emotion | 66,9 M | 512 tokens | Clasificacion de emociones (6 clases) | Apache 2.0 | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | 82,1 M | 512 tokens | Clasificacion de emociones (7 clases) | MIT | Hugging Face |

Los modelos comparables se citan por su categoria (clasificadores de emociones basados en DistilBERT/RoBERTa), pero sus datos concretos no provienen de la informacion proporcionada en esta busqueda; se indican como referencia general de categoria.

## Limitaciones y advertencias

- Rendimiento moderado: 41,67 % de exactitud y F1 macro de 0,4173 sobre 300 muestras de validacion; insuficiente para uso en produccion sin un fine-tuning adicional.
- Entrenado con solo 600 muestras, lo que limita la generalizacion a dominios y estilos distintos.
- Ventana de contexto muy corta (48 tokens): textos mas largos se truncan, perdiendo informacion relevante.
- Licencia no disponible: no se puede confirmar si permite uso comercial; conviene contactar con el autor antes de cualquier despliegue.
- Idiomas no especificados: no hay garantia de comportamiento en castellano ni en otros idiomas.
- Riesgo de sesgos y alucinacion de etiquetas: al ser un clasificador con pocos datos, puede asignar emociones incorrectas en textos ambiguos o ironicos.
- El propio autor advierte que los resultados no son comparables con fine-tunings end-to-end sobre el conjunto completo.
- Sin pipeline declarado en el Hub, por lo que la integracion requiere cargar manualmente el modelo y la cabeza de clasificacion.

## Enlaces

- Hugging Face: https://huggingface.co/junxi-li/distilbert-emotion-assignment
