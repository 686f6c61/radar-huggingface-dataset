# jeffespejo/bart-base-paradetox-udea

## Resumen

bart-base-paradetox-udea es un modelo de detoxificacion de texto en ingles obtenido mediante fine-tuning de facebook/bart-base sobre el dataset ParaDetox. Su tarea es la transferencia de estilo: recibe un comentario toxico y devuelve una reescritura educada que conserva el significado original. Lo desarrolla Jefferson Espejo en el marco de un proyecto de la asignatura Fundamentos de Procesamiento de Lenguaje Natural de la Universidad de Antioquia, y se publica con licencia openrail++.

El modelo resuelve un problema acotado pero frecuente en moderacion de comunidades y preprocesado de datos: eliminar lenguaje ofensivo sin reescribir manualmente cada mensaje. Al partir de BART-base, con 139,47 millones de parametros y arquitectura encoder-decoder, el coste de inferencia es bajo y puede ejecutarse en hardware modesto, lo que lo hace util para filtros previos o para anonimizar corpus antes de entrenar otros sistemas.

Es relevante ahora por su tamano contenido y su licencia permisiva para uso comercial, aunque conviene tener presente que es un artefacto academico: el propio autor advierte que solo suaviza o elimina palabras ofensivas y no maneja bien la toxicidad implicita ni el sarcasmo. No dispone de contexto largo ni de capacidades multilingues mas alla del ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (BART-base) |
| Parametros totales | 139.470.681 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (BART-base usa posiciones absolutas hasta 1024 tokens; la model card no lo explicita) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | ingles (en) |
| Licencia | openrail++ |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,6 GB |
| Pipeline declarado | text2text-generation (la model card indica text2text-generation; la ficha de HF muestra text-generation) |
| Dataset de entrenamiento | s-nlp/paradetox (19,7k pares toxico a neutro) |
| Modelo base | facebook/bart-base |

## Arquitectura y entrenamiento

El modelo es un BART-base completo, es decir, un transformer encoder-decoder con atencion bidireccional en el codificador y causal en el decodificador, preentrenado por Facebook con objetivos de denoising. Sobre esa base se realizo un fine-tuning supervisado de secuencia a secuencia para la tarea de detoxificacion, sin que la model card mencione fases de RLHF o DPO.

El entrenamiento uso el dataset ParaDetox, que contiene 19.700 pares de comentario toxico y reescritura neutral. El autor construyo una particion 80/10/10 agrupada por comentario toxico, de modo que ningun comentario aparece simultaneamente en entrenamiento y test. Los hiperparametros fueron learning rate 1e-4, tamano de lote 16, 4 epocas y precision fp16, conservando el mejor checkpoint de validacion (epoca 1). En inferencia se emplea busqueda por haces con 4 haces y longitud maxima de 128 tokens. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Reescritura de texto toxico en ingles hacia una version educada que preserva el contenido semantico principal.
- Transferencia de estilo a nivel de frase, orientada a eliminar o suavizar insultos y palabras malsonantes.
- Generacion de texto condicionada (seq2seq) con busqueda por haces configurable.
- Capacidad limitada de parafrasis: puede reformular frases para evitar terminos ofensivos.
- No soporta tool calling ni function calling.
- No esta disenado para razonamiento multi-paso ni para uso como agente.
- No dispone de modo de razonamiento explicito ni etiquetas think.
- Multilingue: no, unicamente ingles.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Moderacion previa en foros y comunidades: el modelo puede reescribir comentarios marcados por un clasificador de toxicidad antes de publicarlos, suavizando el lenguaje sin borrar el mensaje; su bajo coste permite ejecutarlo en cada envio.
- Preprocesado de corpus para entrenamiento: util para limpiar grandes volumenes de comentarios en ingles antes de usarlos en el entrenamiento de otros modelos, reduciendo la presencia de insultos en los datos.
- Atencion al cliente en ingles: reescritura automatica de mensajes de usuarios que llegan con lenguaje agresivo, de forma que el agente humano reciba una version neutral del texto.
- Investigacion en transferencia de estilo: sirve como linea base reproducible para experimentos de detoxificacion, con particion agrupada y metricas BLEU, chrF y STA documentadas.
- Filtrado en pipelines de anotacion: normalizacion de textos recogidos de redes sociales antes de pasarlos a anotadores humanos, para reducir exposicion a contenido ofensivo.
- Educacion y demos docentes: ejemplo ligero de fine-tuning seq2seq que cabe en GPU de consumo y permite ilustrar el ciclo completo de entrenamiento y evaluacion.
- Generacion de variantes neutrales para pruebas A/B: produccion de reformulaciones de un mismo comentario para evaluar como cambia la percepcion del usuario.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre su propia particion de test (1.193 comentarios toxicos unicos, todas las referencias). BLEU y chrF son multirreferencia (sacreBLEU); STA es el porcentaje de salidas que s-nlp/roberta_toxicity_classifier etiqueta como no toxicas.

| Sistema | BLEU | chrF | STA |
|---|---|---|---|
| Copiar la entrada (baseline) | 54,2 | 76,6 | 0,0% |
| Borrar palabras de un lexico toxico (baseline) | 63,4 | 79,3 | 85,8% |
| Reescritura humana (referencia) | no disponible | no disponible | 94,3% |
| Este modelo | 66,4 | 80,4 | 86,9% |

El autor advierte que estas cifras proceden de su propia particion de test y no son directamente comparables con las del paper de ParaDetox.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 0,3-0,5 GB de pesos, mas overhead de activaciones y cache; cabe holgadamente en GPUs de 4 GB o menos.
- En fp32, los pesos ocupan aproximadamente 0,56 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobredimensionada para este modelo; tambien funciona en CPU con latencias aceptables para volumenes moderados.
- Cabe en GPU de consumo y en entornos sin GPU; es adecuado para despliegue en contenedores pequenos.
- Opciones de despliegue: transformers (AutoModelForSeq2SeqLM), TGI y vLLM (soporte de modelos encoder-decoder segun version); llama.cpp y Ollama requeririan conversion a GGUF, no documentada por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bart-base-paradetox-udea | 139,5 M | no disponible | Fine-tuning BART sobre ParaDetox | openrail++ | Hugging Face (77 descargas) |
| s-nlp/bart-base-detox (ParaDetox) | ~139 M | no disponible | Fine-tuning BART sobre ParaDetox (referencia del dataset) | no disponible en la informacion | Hugging Face |
| s-nlp/roberta_toxicity_classifier | ~125 M | 512 tokens | Clasificador de toxicidad (no reescribe) | no disponible en la informacion | Hugging Face |
| facebook/bart-base | 139,5 M | 1024 tokens | Modelo base sin fine-tuning de detoxificacion | MIT | Hugging Face |

La comparacion con s-nlp/bart-base-detox es la mas directa por compartir dataset y arquitectura, pero no se dispone de sus metricas en la informacion proporcionada para contrastar rendimiento. El clasificador de RoBERTa no es un sustituto: detecta toxicidad en lugar de reescribirla, por lo que en produccion suele combinarse con este tipo de modelos.

## Limitaciones y advertencias

- Solo elimina o suaviza palabras ofensivas; la toxicidad implicita, la ironia y el sarcasmo no se manejan bien, segun el propio autor.
- Puede producir desplazamientos semanticos: la reescritura no siempre conserva exactamente el significado original.
- Entrenado exclusivamente en ingles; no debe usarse con otros idiomas.
- Riesgo de alucinacion y de reescrituras que eliminen informacion relevante del mensaje original.
- Sesgos: al derivar de BART-base y de ParaDetox, puede heredar sesgos de esos datos; la model card no documenta una evaluacion de sesgos.
- Es un proyecto academico con 77 descargas y sin validacion externa; no hay evidencia de robustez en dominios distintos al de ParaDetox.
- Licencia openrail++: permite uso comercial con condiciones de uso aceptable; conviene revisar sus restricciones antes de integrarlo en produccion.
- No dispone de contexto largo documentado ni de soporte para conversaciones multi-turno; esta pensado para frases o parrafos cortos.
- No hay garantia de que la salida sea clasificada como no toxica en todos los casos (86,9% de STA en su test).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jeffespejo/bart-base-paradetox-udea
- Dataset ParaDetox: https://huggingface.co/datasets/s-nlp/paradetox
- Clasificador de toxicidad usado para STA: https://huggingface.co/s-nlp/roberta_toxicity_classifier
- Modelo base: https://huggingface.co/facebook/bart-base
- Codigo del proyecto: https://github.com/AndiEspejo/emotions-skills-detox-nlp
