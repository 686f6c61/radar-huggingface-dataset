# billybuilds-tech/afroxlmr-swahili-sentiment

## Resumen

AfroXLMR for Swahili sentiment es un modelo de clasificacion de texto derivado de `Davlan/afro-xlmr-base` y ajustado por el usuario `billybuilds-tech` para etiquetar tuits y comentarios en suajili como negativos, neutros o positivos. Se trata de un fine-tuning de un encoder transformer multilingue (XLM-RoBERTa adaptado a lenguas africanas) con 278 millones de parametros, entrenado sobre 1.793 tuits en suajili del corpus AfriSenti.

El modelo resuelve una tarea acotada de analisis de sentimiento en un idioma con recursos limitados, donde los baselines clasicos tipo TF-IDF obtienen resultados pobres (0,462 de macro F1). El ajuste fino eleva esa cifra a 0,578 de macro F1 en el conjunto de test de AfriSenti (748 tuits), lo que supone una mejora sustancial pero todavia modesta en terminos absolutos.

Su relevancia radica en que cubre un nicho poco atendido (procesamiento de lengua suajili) con licencia MIT, pesos en safetensors y compatibilidad con el pipeline `text-classification` de Transformers, lo que facilita su despliegue en herramientas de seguimiento de opinion. No obstante, el propio autor advierte de que aproximadamente cuatro de cada diez respuestas individuales son incorrectas, por lo que el modelo es mas fiable para tendencias agregadas que para decisiones sobre un comentario aislado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa adaptado a lenguas africanas, AfroXLMR-base) |
| Parametros totales | 278.045.955 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de XLM-RoBERTa base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Suajili (`sw`) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | Davlan/afro-xlmr-base |
| Tamano del repositorio | 1,1 GB |
| Etiquetas de salida | negative, neutral, positive |

## Arquitectura y entrenamiento

El modelo parte de AfroXLMR-base, un XLM-RoBERTa-base adaptado mediante ajuste fino adaptativo multilingue a lenguas africanas (Alabi et al., 2022). Sobre esa base se realiza un ajuste fino supervisado de clasificacion de secuencias con tres clases (negativo, neutro, positivo). El entrenamiento se llevo a cabo durante diez epocas con una tasa de aprendizaje de 2e-5, tamanos de lote de 32 y pesos de clase balanceados, seleccionando la epoca con mejor macro F1 en el conjunto de desarrollo.

Los datos de entrenamiento son 1.793 tuits en suajili procedentes del benchmark AfriSenti (Muhammad et al., 2023), con etiquetas de sentimiento. Segun la model card, los tuits de entrenamiento no contienen enlaces, nombres, puntuacion ni emojis, por lo que el autor recomienda aplicar una funcion de limpieza (`plain_text`) antes de la inferencia. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; se trata de un ajuste fino clasico de un encoder.

## Capacidades

- Clasificacion de texto en suajili en tres clases: negativo, neutro y positivo.
- Analisis de sentimiento sobre tuits y comentarios breves.
- Integracion directa con el pipeline `text-classification` de la libreria Transformers.
- Compatibilidad con Text Embeddings Inference (TEI) y endpoints de Hugging Face, segun las etiquetas del repositorio.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No dispone de soporte documentado de tool calling, function calling ni comportamiento de agente.
- Capacidad multilingue limitada al suajili; no se han medido otros idiomas.

## Casos de uso

- Seguimiento de opinion en redes sociales: el modelo puede procesar lotes de tuits en suajili y agregar las etiquetas para estimar la tendencia de sentimiento a lo largo del tiempo, que es el uso para el que fue disenado segun el repositorio `swahili-sentiment-tracker`.
- Monitorizacion de quejas en atencion al cliente: permite clasificar comentarios de usuarios en suajili para detectar volumen de quejas negativas, aunque el propio autor advierte de que algunas quejas formuladas como hechos pueden etiquetarse como neutras.
- Analisis de campanas de marketing en Africa Oriental: util para medir la reaccion publica a lanzamientos o anuncios en Kenia y Tanzania, donde el suajili es lengua vehicular.
- Investigacion academica en PLN de bajos recursos: sirve como punto de partida o baseline afinado para experimentos sobre analisis de sentimiento en lenguas africanas, con pesos abiertos y licencia MIT.
- Filtrado previo en pipelines de moderacion: puede usarse como primera capa para priorizar comentarios potencialmente negativos antes de una revision humana, dado su recall del 0,65 en la clase negativa.
- Demos interactivas y prototipos: al estar disponible en un Space de Hugging Face y ser compatible con TEI, permite construir rapidamente interfaces de prueba en navegador para validar hipotesis de producto.
- Enriquecimiento de datasets: puede etiquetar automaticamente grandes volumenes de texto en suajili para construir conjuntos de datos de entrenamiento o analisis exploratorio, siempre con revision humana por la tasa de error.

## Benchmarks y rendimiento

Resultados en el conjunto de test de AfriSenti en suajili (748 tuits), segun la model card:

| Metrica | Valor |
|---|---|
| Macro F1 | 0,578 |
| Weighted F1 | 0,608 |
| Accuracy | 0,607 |
| Macro F1 medio en tres ejecuciones | 0,568 |
| Baseline TF-IDF (macro F1) | 0,462 |

Desglose por clase:

| Etiqueta | Precision | Recall | F1 | Tuits |
|---|---:|---:|---:|---:|
| negative | 0,50 | 0,65 | 0,57 | 80 |
| neutral | 0,69 | 0,66 | 0,67 | 444 |
| positive | 0,50 | 0,49 | 0,50 | 224 |

El resultado reportado corresponde a la mejor ejecucion de tres segun la puntuacion de desarrollo. No se han publicado comparaciones con otros modelos afinados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1,1 GB de pesos mas overhead, en torno a 1,5-2 GB en GPU.
- En fp16/bf16: alrededor de 0,6 GB de pesos, con picos de 1-1,5 GB segun el tamano de lote.
- Cabe sin problemas en GPU de consumo como RTX 3060, RTX 4070 o RTX 4090, y tambien en CPU para lotes pequenos.
- Opciones de despliegue: pipeline de Transformers, Text Embeddings Inference (TEI), endpoints de Hugging Face y servidores de inferencia compatibles con modelos de clasificacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al ser un encoder de 278 millones de parametros, se espera inferencia de decenas de milisegundos por secuencia en GPU moderna, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| afroxlmr-swahili-sentiment | 278 M | No disponible | Sentimiento en suajili (3 clases) | MIT | Hugging Face |
| Davlan/afro-xlmr-base | ~278 M | No disponible | Modelo base multilingue africano | No disponible en esta ficha | Hugging Face |
| Baseline TF-IDF del autor | No aplica | No aplica | Sentimiento en suajili | No disponible | Referenciado en la model card |

No se dispone de datos comparativos de otros modelos afinados para sentimiento en suajili en la informacion proporcionada.

## Limitaciones y advertencias

- Alrededor de cuatro de cada diez respuestas individuales son incorrectas; el modelo es mas adecuado para tendencias agregadas que para decisiones sobre una persona o un comentario concreto.
- Detecta aproximadamente dos tercios de los tuits negativos del conjunto de test; quejas formuladas como hechos (por ejemplo, "Nimesubiri siku nne bila majibu") suelen etiquetarse como neutras, igual que algunas quejas directas como "Huduma mbovu kabisa".
- Los datos de entrenamiento son tuits de Kenia y Tanzania; no se ha medido el rendimiento en otros tipos de texto ni en otras variantes del suajili.
- Algunas etiquetas de entrenamiento se contradicen entre si, principalmente entre neutro y positivo.
- Los tuits de entrenamiento estan limpios de enlaces, nombres, puntuacion y emojis; es necesario aplicar la funcion `plain_text` del repositorio antes de la inferencia para evitar degradacion.
- Riesgo de sesgo derivado de la distribucion del corpus AfriSenti (predominio de la clase neutra, con 444 de 748 ejemplos en test).
- Licencia MIT: permite uso comercial, pero el modelo base AfroXLMR y el corpus AfriSenti tienen sus propias condiciones (AfriSenti se publica bajo CC BY 4.0), que conviene revisar antes de un despliegue en produccion.
- No apto para tareas generativas, de razonamiento ni multilingues fuera del suajili.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billybuilds-tech/afroxlmr-swahili-sentiment
- Modelo base AfroXLMR: https://huggingface.co/Davlan/afro-xlmr-base
- Repositorio del proyecto: https://github.com/billybuilds-tech/swahili-sentiment-tracker
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/billybuilds-tech/swahili-sentiment-tracker
- Repositorio AfriSenti: https://github.com/afrisenti-semeval/afrisent-semeval-2023
- Paper AfriSenti: https://arxiv.org/abs/2302.08956
- Paper AfroXLMR (Alabi et al., 2022): https://aclanthology.org/2022.coling-1.382/
- Licencia CC BY 4.0 de AfriSenti: https://creativecommons.org/licenses/by/4.0/
