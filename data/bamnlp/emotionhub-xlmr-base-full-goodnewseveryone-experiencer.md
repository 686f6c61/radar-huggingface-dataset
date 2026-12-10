# bamnlp/emotionhub-xlmr-base-full-goodnewseveryone-experiencer

## Resumen

EmotionHub XLM-R Base Full GoodNewsEveryone (experiencer) es un clasificador de emociones multi-etiqueta desarrollado por BamNLP (Universidad de Bamberg) dentro del proyecto emotionanalysis.de. Se trata de un ajuste fino del modelo base FacebookAI/xlm-roberta-base sobre el corpus GoodNewsEveryone (Bostan, Kim y Klinger, 2020), un conjunto de titulares de noticias anotados con emociones, roles semanticos y percepcion del lector.

El modelo resuelve una tarea de clasificacion de texto: dado un fragmento de texto en ingles, devuelve una probabilidad independiente por cada una de las doce emociones del corpus (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none, love including like, positive anticipation including optimism, pride). No es un modelo generativo ni un LLM conversacional, sino un encoder de ~278 millones de parametros orientado a inferencia de etiquetas.

Su relevancia radica en que forma parte de un ecosistema unificado de clasificadores emocionales (EmotionHub) que comparte formato de datos, etiquetas y umbrales ajustados por clase, lo que facilita la comparacion entre corpus y dominios. La licencia CC BY 4.0 permite uso comercial con atribucion. El modelo es de nicho (16 descargas, 0 likes en el momento de la consulta) y esta pensado para tareas de analisis emocional en textos periodisticos en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificacion multi-etiqueta |
| Parametros totales | 278.052.876 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (maximo de XLM-RoBERTa base; el ejemplo de uso trunca a 256) |
| Tipos de cuantizacion | no disponible (pesos publicados en float16; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 0.6 GB |
| Pipeline | text-classification |
| Etiquetas | 12 (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none, love including like, positive anticipation including optimism, pride) |
| Umbrales por clase | anger 0.40, disgust 0.40, fear 0.45, joy 0.65, sadness 0.75, surprise 0.20, shame_guilt 0.25, trust 0.45, none 0.50, love including like 0.35, positive anticipation including optimism 0.35, pride 0.60 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado de XLM-RoBERTa base, un transformer encoder multilingue preentrenado con enmascarado de tokens sobre datos de 100 idiomas. Sobre el encoder se anade una cabeza de clasificacion lineal que produce 12 logits, uno por emocion, y se aplica una sigmoide para obtener una probabilidad independiente por etiqueta (esquema multi-etiqueta, no softmax). El entrenamiento se realizo sobre la particion "experiencer" del corpus GoodNewsEveryone, con semilla 13, y los pesos se publican en float16.

El corpus GoodNewsEveryone contiene titulares de noticias en ingles anotados con emociones, roles semanticos y percepcion del lector; la variante "experiencer" se refiere a la anotacion desde la perspectiva del experimentador de la emocion. El autor indica que las etiquetas incluyen tanto las compartidas del ecosistema emotionanalysis.de como las propias del corpus sin contrapartida en el conjunto comun. No se documentan en la informacion disponible detalles sobre numero de tokens de entrenamiento, composicion exacta del dataset, ni uso de RLHF/DPO (no aplicable a un clasificador de este tipo). Los umbrales por clase estan ajustados y se distribuyen en el fichero card.json del repositorio.

## Capacidades

- Clasificacion de emociones multi-etiqueta en texto en ingles: devuelve una probabilidad por cada una de las 12 emociones.
- Prediccion con umbrales ajustados por clase, con fallback a la etiqueta mas probable si ninguna supera su umbral.
- Deteccion de ausencia de emocion mediante la etiqueta "none".
- Diferenciacion de matices: "love including like", "positive anticipation including optimism", "shame_guilt".
- Inferencia por lotes (batch) con tokenizer y padding/truncation estandar de transformers.
- Compatible con text-embeddings-inference y endpoints compatibles (segun tags del repositorio).
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un clasificador.
- Capacidad multilingue limitada al ingles segun la model card, aunque el backbone XLM-R sea multilingue.

## Casos de uso

- Monitorizacion de medios y redes: clasificar titulares o posts en ingles para medir la carga emocional (anger, fear, joy) de la cobertura informativa y detectar picos de negatividad o sorpresa ante eventos concretos.
- Analisis de opinion a nivel de emocion: complementar el analisis de sentimiento binario con etiquetas finas (trust, pride, shame_guilt) en resenas o comentarios, usando el umbral ajustado por clase para controlar la precision.
- Investigacion en psicologia y NLP: reproducir o comparar resultados sobre el corpus GoodNewsEveryone con una particion y semilla documentadas (seed 13), facilitando la replicabilidad.
- Moderacion de contenido asistida: priorizar revision humana de textos con alta probabilidad de anger o disgust, usando el clasificador como filtro previo de bajo coste computacional.
- Enriquecimiento de datasets: etiquetar grandes volumenes de texto en ingles con 12 dimensiones emocionales para entrenar modelos posteriores o construir dashboards analiticos.
- Sistemas de alerta temprana en atencion al cliente: detectar frustracion o queja (anger, disgust, sadness) en tickets en ingles y enrutarlos a agentes especializados.
- Analisis de campanas de marketing: medir la respuesta emocional (joy, surprise, positive anticipation) de titulares y creatividades antes de su publicacion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validation macro-F1 | 0.351 |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; estos benchmarks no son aplicables a un clasificador de emociones. El unico dato de rendimiento reportado es el macro-F1 de validacion de 0.351, que debe interpretarse en el contexto de una tarea multi-etiqueta con 12 clases y umbrales ajustados por clase.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0.6 GB en float16; ~1.1 GB en float32. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3060, RTX 4090, A100, H100). El modelo no requiere GPU de datacenter.
- Cabe en CPU: si, con latencias de decenas de milisegundos por lote pequeno; tambien en GPUs integradas.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference, endpoints compatibles; tambien es convertible a ONNX o cuantizable a int8 para CPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano (278 M parametros, encoder) se espera un throughput alto en GPU consumer, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-full-goodnewseveryone-experiencer | 278 M | 512 | Clasificacion multi-etiqueta de 12 emociones (en) | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 | Encoder multilingue base (sin cabeza de emociones) | MIT | Hugging Face |
| bamnlp/emotionhub-xlmr-base-* (otras variantes del ecosistema) | 278 M | 512 | Clasificacion emocional sobre otros corpus | CC BY 4.0 | Hugging Face |
| roberta-base (fine-tuned en GoEmotions) | 125 M | 512 | Clasificacion multi-etiqueta de emociones (en) | MIT / variable | Hugging Face |

La comparativa con alternativas concretas de la misma tarea no esta documentada en la informacion disponible; los modelos listados son referencias estructurales, no comparaciones de rendimiento verificadas.

## Limitaciones y advertencias

- Macro-F1 de validacion bajo (0.351): el rendimiento es limitado y puede no ser adecuado para produccion sin validacion adicional en el dominio objetivo.
- Entrenado exclusivamente sobre titulares de noticias en ingles (GoodNewsEveryone): puede generalizar mal a otros generos (conversacion, resenas, redes sociales) y a otros idiomas.
- Riesgo de falsos positivos y negativos por la naturaleza multi-etiqueta y los umbrales ajustados por clase; los umbrales pueden no ser optimos para un dominio distinto al de entrenamiento.
- Sesgos del corpus de origen: la anotacion de emociones en noticias puede reflejar sesgos culturales y editoriales del corpus y de los anotadores.
- No es un modelo generativo: no debe usarse para generar texto ni para tareas de razonamiento; su unica funcion es clasificar.
- Licencia CC BY 4.0: permite uso comercial con atribucion; es necesario citar los papers de los corpus de entrenamiento (Bostan, Kim y Klinger, 2020) segun indica el autor.
- El backbone XLM-R es multilingue, pero la model card declara solo ingles; el uso en otros idiomas no esta validado.
- El repositorio tiene muy poca traccion (16 descargas, 0 likes): no hay evidencia comunitaria de robustez en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-full-goodnewseveryone-experiencer
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Proyecto emotionanalysis.de: https://www.emotionanalysis.de/
- Dataset GoodNewsEveryone (formato unificado): https://www.emotionanalysis.de/datasets/#goodnewseveryone@experiencer
- Paper GoodNewsEveryone (LREC 2020): https://aclanthology.org/2020.lrec-1.194/
