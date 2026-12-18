# Navneeth017/mt5-small-malayalam-summarisation-fixed

## Resumen

`mt5-small-malayalam-summarisation-fixed` es un modelo de resumen abstractivo en malayalam obtenido mediante ajuste fino de `google/mt5-small` (familia mT5, arquitectura transformer encoder-decoder con atencion completa y vocabulario multilingue de tipo SentencePiece). Lo publica el autor Navneeth017 como artefacto asociado al articulo *Malayalam Summarisation and Paraphrasing through Domain-Adaptive Pretraining* (SPELLL 2026), y su proposito es generar resumenes en malayalam a partir de documentos en ese mismo idioma.

El modelo tiene 300.176.768 parametros y una ventana de entrada de 512 tokens en el ejemplo de uso publicado, con generacion limitada a 192 tokens. Su relevancia es acotada pero clara: el malayalam es un idioma de bajos recursos y este checkpoint sirve como linea base reproducible (entrenada sobre 39.743 documentos y evaluada sobre 837 documentos reservados) para investigacion en resumen extractivo y abstractivo en lenguas dravidicas.

Un detalle metodologico importante: el propio autor documenta que ninguna de las variantes de preentrenamiento adaptado al dominio (DAPT) evaluadas en el articulo supera de forma estadisticamente distinguible al control sin DAPT (bootstrap emparejado, IC del 95 %). Es decir, el valor del checkpoint es principalmente como referencia experimental, no como salto cualitativo de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5, atencion completa) |
| Parametros totales | 300.176.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; el ejemplo de uso trunca la entrada a 512 tokens y genera hasta 192 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posterior via herramientas externas) |
| Idiomas soportados | malayalam (`ml`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/mt5-small`, un transformer encoder-decoder preentrenado de forma multilingue con objetivo span-corruption sobre un corpus multilingue masivo (mC4). Sobre esa base se realiza un ajuste fino supervisado de resumen abstractivo en malayalam, con el particionado descrito por el autor: 39.743 documentos de entrenamiento y 837 documentos de test reservados. El dataset asociado es `Navneeth017/malayalam-abstractive-summarisation`, del que solo una parte esta publicada.

El articulo investiga preentrenamiento adaptado al dominio (DAPT) como tecnica para mejorar el resumen y la parafrasis en malayalam, comparando varias condiciones de DAPT frente a un control sin DAPT dentro de la misma familia de modelos. La conclusion reportada es que ninguna de las condiciones de DAPT produce una ganancia distinguible estadisticamente frente al control (bootstrap emparejado, IC del 95 %). No se documentan en la informacion disponible detalles sobre datos de RLHF, DPO, decodificacion especulativa ni otras innovaciones de inferencia.

## Capacidades

- Generacion de resumen abstractivo en malayalam a partir de documentos en malayalam.
- Generacion de texto condicionada (seq2seq) con decodificacion por haz (`num_beams=4` en el ejemplo publicado).
- Parafrasis: el articulo que origina el modelo cubre resumen y parafrasis, aunque la pipeline declarada en el Hub es `summarization`.
- Multilingue: limitado al identificador de idioma `ml`; no se documenta soporte fiable para otros idiomas.
- No se documenta soporte de tool calling, function calling, modo agente, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Resumen de noticias locales en malayalam: el modelo recibe un articulo (hasta 512 tokens de entrada) y devuelve un resumen de hasta 192 tokens, adecuado para generar sumarios breves en portales de noticias regionales de Kerala.
- Linea base de investigacion en NLP de bajos recursos: sirve como referencia reproducible con metricas ROUGE y chrF publicadas para comparar nuevas tecnicas de DAPT, aumento de datos o ajuste fino en malayalam.
- Resumen de actas y documentos administrativos en malayalam: con entradas truncadas a 512 tokens, se puede aplicar a comunicados, circulares o actas breves para producir resumenes de una o dos frases.
- Generacion de meta-descripciones para catalogos y archivos digitales en malayalam: resumir descripciones largas de registros bibliograficos o documentos escaneados con OCR en malayalam.
- Preprocesado para sistemas de recuperacion y busqueda: producir resumenes indexables que reduzcan la longitud de documentos en malayalam antes de almacenarlos en un indice de busqueda.
- Prototipado de asistentes de lectura en malayalam: integrado en una aplicacion que resuma correos, mensajes o articulos largos para usuarios que leen malayalam, dado el bajo coste de inferencia de un modelo de 300 M de parametros.
- Evaluacion comparativa de tecnicas de adaptacion de dominio: usar el checkpoint como control sin DAPT frente a variantes con DAPT en experimentos academicos sobre malayalam.

## Benchmarks y rendimiento

Resultados reportados por el autor (procedentes del articulo, sobre 837 documentos de test reservados):

| Metrica | Valor |
|---|---|
| ROUGE-1 | 33.70 |
| ROUGE-2 | 12.41 |
| ROUGE-L | 31.70 |
| chrF | 32.35 |

No se han publicado en la informacion disponible resultados de benchmarks comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros), ni tablas de comparacion frente a alternativas en el articulo segun los datos disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,2 GB solo para pesos (300 M de parametros), mas overhead de activaciones y KV cache; en la practica, entre 2 y 3 GB.
- VRAM estimada en fp16/bf16: aproximadamente 600 MB de pesos, con un total tipico de 1,5 a 2 GB incluyendo activaciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona sin problemas en RTX 3060, RTX 4060, RTX 4090, A100 y H100 (en estas ultimas el cuello de botella sera el throughput, no la memoria).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM; tambien es viable en CPU para cargas por lotes pequenas.
- Opciones de despliegue: `transformers` con `AutoModelForSeq2SeqLM` (uso documentado por el autor), exportacion a ONNX, y conversion a GGUF para llama.cpp/Ollama mediante herramientas de la comunidad (no documentado por el autor). vLLM y TGI no estan documentados para este checkpoint en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en malayalam | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt5-small-malayalam-summarisation-fixed | 300 M | 512 tokens en el ejemplo de uso | ROUGE-1 33.70, ROUGE-L 31.70, chrF 32.35 | Apache-2.0 | Hugging Face |
| google/mt5-small (base sin ajuste) | 300 M | 512 tokens | No disponible (no es un modelo de resumen supervisado) | Apache-2.0 | Hugging Face |
| google/mt5-base (base sin ajuste) | 580 M | 512 tokens | No disponible | Apache-2.0 | Hugging Face |

No se dispone en la informacion proporcionada de otros modelos de resumen especificos para malayalam con los que comparar metricas. La comparativa con `google/mt5-small` es directa en terminos de arquitectura y licencia, ya que este checkpoint deriva de el; la diferencia es el ajuste fino supervisado sobre el corpus de resumen en malayalam.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de mT5 y entrenarse sobre un corpus de resumen en malayalam, hereda los sesgos de esas fuentes.
- Riesgo de alucinacion: presente, como en cualquier modelo seq2seq de resumen abstractivo; el modelo puede generar contenido no presente en el documento original.
- Limitaciones de contexto: el ejemplo publicado trunca la entrada a 512 tokens y limita la salida a 192 tokens; documentos mas largos requieren troceado previo.
- Limitaciones de idioma: solo se documenta malayalam (`ml`); no hay evidencia de calidad en otros idiomas.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial, con obligacion de mantener avisos de licencia y atribucion; el autor pide citar el articulo de SPELLL 2026 si se usa el modelo.
- Caveat de produccion: el propio articulo concluye que las tecnicas DAPT no aportan una mejora estadisticamente distinguible frente al control, por lo que no debe asumirse que este checkpoint supere a una linea base equivalente sin DAPT.
- El modelo tiene 0 descargas y 0 likes en el Hub en la informacion disponible, y el repositorio ocupa 1,2 GB (pesos mas artefactos), lo que indica un uso comunitario muy limitado y ausencia de validacion externa.
- El dataset de entrenamiento solo esta parcialmente publicado, lo que dificulta la reproduccion exacta de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Navneeth017/mt5-small-malayalam-summarisation-fixed
- Modelo base: https://huggingface.co/google/mt5-small
- Dataset: https://huggingface.co/datasets/Navneeth017/malayalam-abstractive-summarisation
- Articulo (SPELLL 2026, Springer CCIS vol. 3283): https://doi.org/10.1007/978-3-032-47180-2_15
