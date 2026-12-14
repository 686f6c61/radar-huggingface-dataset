# idrisdrias/darija-sentiment

## Resumen

Darija sentiment es un modelo de clasificación de sentimiento en dialecto árabe argelino (darija) desarrollado por el usuario idrisdrias. Se trata de un ajuste fino (fine-tuning) del modelo base DziriBERT (alger-ia/dziribert), un BERT preentrenado específicamente para el dialecto argelino, sobre el que se ha entrenado una cabeza de clasificación para etiquetar comentarios como negativos, neutros o positivos. El modelo resuelve un problema concreto: el análisis de opinión en textos de redes sociales escritos en darija, un dialecto con escasa cobertura en los modelos multilingües convencionales.

Con 124 millones de parámetros y una arquitectura transformer de tipo BERT (encoder), el modelo se distribuye en formato safetensors con un tamaño de repositorio de 0,5 GB. Está etiquetado para los idiomas árabe (ar) y árabe argelino (arq), y su pipeline es text-classification. Es relevante para investigadores y desarrolladores que necesiten procesar opiniones en dialecto magrebí, un ámbito donde los modelos árabes estándar como AraBERT rinden peor, según los propios resultados reportados por el autor.

El modelo se publicó en diciembre de 2026 y no cuenta con descargas ni likes en el momento de la consulta. La licencia no está especificada en la información disponible, lo que supone una limitación importante para su adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (fine-tune de DziriBERT) |
| Parametros totales | 124.443.651 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos safetensors en precisión original) |
| Idiomas soportados | ar (árabe), arq (árabe argelino / darija) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Tarea | Clasificación de texto (3 clases: negativo, neutro, positivo) |
| Modelo base | alger-ia/dziribert |
| Tamaño del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El modelo parte de DziriBERT, un encoder transformer basado en la arquitectura BERT preentrenado sobre texto en dialecto argelino. Sobre esa base se ha añadido una cabeza de clasificación de secuencias con tres etiquetas de salida (negativo, neutro, positivo). No se dispone de información sobre el número de tokens de entrenamiento del preentrenamiento original ni sobre detalles de la cabeza de clasificación (dimensión, dropout, etc.).

El ajuste fino se realizó sobre el conjunto de datos *Algerian Dialect* de Z. Benmounah y A. Boulesnane (Mendeley Data, doi:10.17632/zzwg3nnhsz.2, licencia CC BY 4.0), que originalmente contiene cinco clases mapeadas a tres (muy negativo y negativo a negativo; positivo y muy positivo a positivo). El conjunto de evaluación externa es el test de árabe argelino de AfriSenti (SemEval-2023 Task 12), con 958 tuits argelinos, también bajo CC BY 4.0. El autor indica que el test interno proviene del 10 % de los comentarios, extraídos de vídeos nunca vistos en entrenamiento. No se menciona el uso de RLHF, DPO ni técnicas de decodificación especulativa, algo esperable en un modelo de clasificación.

## Capacidades

- Clasificación de sentimiento en tres clases (negativo, neutro, positivo) para texto en darija argelino.
- Procesamiento de texto en escritura árabe, principalmente comentarios de YouTube bajo vídeos de noticias.
- Soporte de los códigos de idioma ar y arq según los metadatos del Hub.
- No dispone de generación de texto, razonamiento multi-paso, tool calling ni capacidades de agente.
- No dispone de capacidades de visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada: entrenado para árabe argelino, con posible transferencia parcial a árabe estándar pero sin garantías.

## Casos de uso

- Análisis de opinión en redes sociales magrebíes: el modelo permite clasificar comentarios de YouTube y otras plataformas escritos en darija, un nicho donde los modelos árabes estándar tienen cobertura limitada. Adecuado para monitorización de reputación de marca en Argelia.
- Moderación de comunidades online: clasificación automática de comentarios negativos en foros y canales de noticias en árabe argelino, para priorizar la revisión humana de contenido tóxico.
- Investigación sociolingüística: análisis a escala de actitudes y opiniones en corpus de dialecto argelino, aprovechando que el modelo fue entrenado sobre un dataset académico con licencia CC BY 4.0.
- Monitorización de percepción de medios: procesamiento de comentarios bajo vídeos de noticias para medir el tono de la audiencia hacia temas de actualidad en Argelia.
- Enriquecimiento de datasets: etiquetado automático de sentimiento como paso previo a anotación humana en proyectos de creación de corpus en darija.
- Análisis de campañas de marketing regional: evaluación del sentimiento de respuestas de usuarios argelinos en escritura árabe, con la cautela de que el modelo no cubre arabizi (escritura latina).

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card:

| Modelo | Validación macro-F1 | Test macro-F1 | Test accuracy | AfriSenti macro-F1 |
|---|---|---|---|---|
| TF-IDF + regresión logística | 0,7614 | 0,7598 | 0,7795 | 0,4584 |
| DziriBERT (este modelo) | 0,8045 | 0,7967 | 0,8163 | 0,5854 |
| AraBERT | 0,7917 | 0,7777 | 0,8015 | 0,5796 |

El modelo supera a la línea base TF-IDF y a AraBERT en todas las métricas reportadas, con una ventaja de aproximadamente 2 puntos de macro-F1 en test interno y de 0,6 puntos en el test externo AfriSenti. La caída de rendimiento en AfriSenti (0,5854 frente a 0,7967 en test interno) indica una brecha de generalización entre dominios.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (124 M de parámetros), aproximadamente 0,5 GB en fp16 y menos de 0,3 GB en cuantización int8.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior permite inferencia con lotes grandes. Para entrenamiento o fine-tuning, se recomienda una RTX 4090, A100 o H100.
- Cabe holgadamente en GPU consumer, e incluso en CPU para inferencia por lotes con latencia aceptable.
- Opciones de despliegue: transformers con PyTorch, ONNX Runtime, TGI (Text Generation Inference no aplica a clasificación, pero sí un servidor de inferencia genérico), y exportación a GGUF para llama.cpp en caso de conversión manual.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput alto en GPU (miles de secuencias por segundo en lote) y latencia de milisegundos por secuencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro-F1 test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Darija sentiment (este) | 124 M | No disponible | 0,7967 | No disponible | Hugging Face |
| DziriBERT base | 124 M | No disponible | No aplica (preentrenado) | No disponible | Hugging Face |
| AraBERT | ~136 M (base) | 512 tokens (típico) | 0,7777 | No disponible en esta ficha | Hugging Face |
| TF-IDF + regresión logística | No aplica | No aplica | 0,7598 | No aplica | Implementación propia |

La comparativa se limita a los modelos evaluados por el autor. No se dispone de datos de otros clasificadores de sentimiento en darija para una comparación más amplia.

## Limitaciones y advertencias

- Entrenado mayoritariamente sobre comentarios de YouTube en escritura árabe bajo vídeos de noticias; se espera un rendimiento inferior en darija escrita en caracteres latinos (arabizi), en sarcasmo y en temáticas muy distintas.
- La licencia no está especificada, lo que impide confirmar si el uso comercial está permitido; es un riesgo legal relevante para producción.
- Brecha de generalización notable: el macro-F1 cae de 0,7967 en test interno a 0,5854 en el test externo AfriSenti.
- No está destinado a la toma de decisiones sobre personas individuales, según advierte el propio autor.
- Riesgo de sesgo derivado del dominio de entrenamiento (noticias y comentarios políticos), que puede infrarrepresentar otros registros del dialecto.
- El modelo base DziriBERT tiene una ventana de contexto no documentada en esta ficha; para textos largos conviene truncar o dividir en segmentos.
- No se han publicado datos sobre calibración de probabilidades ni sobre el equilibrio de clases del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/idrisdrias/darija-sentiment
- Modelo base DziriBERT: https://huggingface.co/alger-ia/dziribert
- Dataset Algerian Dialect (Mendeley Data): doi:10.17632/zzwg3nnhsz.2
- AfriSenti / SemEval-2023 Task 12: no disponible enlace directo en la información proporcionada
