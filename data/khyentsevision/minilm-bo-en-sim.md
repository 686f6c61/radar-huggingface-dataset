# khyentsevision/minilm-bo-en-sim

## Resumen

`khyentsevision/minilm-bo-en-sim` es un modelo de sentence-transformers derivado de `sentence-transformers/all-MiniLM-L6-v2`, ajustado para puntuar la similitud semantica entre una frase en tibetano (`bo`) y una frase en ingles (`en`). Devuelve un valor de similitud por coseno en el rango -1 a 1, donde valores cercanos a 1 indican equivalencia semantica y valores cercanos a 0 indican falta de relacion. El modelo esta pensado para alinear pasajes de literatura budista tibetana con sus traducciones al ingles, un caso de uso practico para investigadores, traductores y desarrolladores de herramientas de alineacion textual.

La arquitectura es un encoder BERT con pooling por media, con una longitud maxima de secuencia de 512 tokens y embeddings de 384 dimensiones. El modelo base tiene 22,7 millones de parametros y el repositorio ocupa aproximadamente 0,1 GB, lo que lo hace muy ligero y desplegable en hardware modesto. Se distribuye bajo licencia Apache 2.0 y esta integrado en el ecosistema de sentence-transformers y text-embeddings-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT con mean pooling |
| Parametros totales | 22.713.216 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos safetensors en fp32/fp16; cuantizacion no documentada) |
| Idiomas soportados | Tibetano (`bo`) e ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension de embedding | 384 |
| Funcion de similitud | Similitud por coseno |
| Libreria | sentence-transformers |
| Pipeline | sentence-similarity |

## Arquitectura y entrenamiento

El modelo parte de `sentence-transformers/all-MiniLM-L6-v2`, un encoder BERT de 22,7 millones de parametros con pooling por media que produce embeddings de 384 dimensiones. Sobre esa base se realizo un ajuste fino para la tarea de similitud cross-lingue tibetano-ingles, con una longitud maxima de secuencia de 512 tokens.

El entrenamiento utilizo 3.400.000 muestras con columnas de tibetano (`bo`), ingles (`en`) y una puntuacion de similitud derivada de comparaciones monolingues. La funcion de perdida fue `CosineSimilarityLoss` con `MSELoss`. Los hiperparametros no por defecto incluyen `learning_rate` de 2e-05, `warmup_ratio` de 0.1, `fp16` activado y `auto_find_batch_size` activado. El entrenamiento se configuro a 3 epocas con `per_device_train_batch_size` de 8, `weight_decay` de 0.0, `adam_beta1` de 0.9, `adam_beta2` de 0.999, `adam_epsilon` de 1e-08, `max_grad_norm` de 1.0, `lr_scheduler_type` linear y semilla 42.

## Capacidades

- Puntuacion de similitud semantica entre una frase en tibetano y una frase en ingles, con salida en el rango -1 a 1.
- Generacion de embeddings de 384 dimensiones para textos en tibetano e ingles.
- Ranking de multiples candidatos en ingles frente a una fuente en tibetano, util para comparar opciones de traduccion.
- Alineacion de segmentos entre textos paralelos tibetano-ingles.
- Soporte de similitud cross-lingue (no solo monolingue).
- Integracion con la libreria sentence-transformers y con text-embeddings-inference.
- No es un modelo generativo: no produce texto, solo representaciones vectoriales y puntuaciones de similitud.

## Casos de uso

- Alineacion de textos paralelos budistas: dado un corpus de textos tibetanos digitalizados y sus traducciones al ingles, el modelo permite emparejar segmentos equivalentes calculando la similitud por coseno entre embeddings, lo que facilita la construccion de corpus alineados para investigacion filologica.
- Evaluacion de calidad de traduccion: para una fuente en tibetano y varias traducciones candidatas al ingles, el modelo puntua cual de ellas es semanticamente mas cercana al original, sirviendo como filtro automatico en flujos de traduccion asistida.
- Herramientas de navegacion cross-lingue: integrado en interfaces de lectura de literatura budista, permite buscar pasajes en ingles que correspondan a un fragmento tibetano concreto, gracias a la similitud cross-lingue entrenada.
- Recuperacion de informacion en corpus tibetanos: indexando embeddings de pasajes tibetanos, un usuario puede formular consultas en ingles y recuperar los fragmentos tibetanos mas similares sin necesidad de traduccion intermedia.
- Validacion de datasets de traduccion: en la construccion de benchmarks de traduccion tibetano-ingles, el modelo sirve para detectar pares mal alineados o traducciones que se desvian semanticamente del original.
- Sistemas de recomendacion de contenido budista: para un lector que consulta un pasaje en ingles, el modelo puede sugerir pasajes tibetanos relacionados semanticamente, aprovechando la representacion compartida entre ambos idiomas.
- Clustering y analisis tematico de literatura tibetana: los embeddings de 384 dimensiones permiten agrupar pasajes por similitud semantica incluso cuando parte del corpus esta en tibetano y parte en ingles.

## Benchmarks y rendimiento

Evaluado sobre pares tibetano-ingles reservados que cubren rangos de similitud alta, baja y cercana a cero.

| Metrica | Resultado |
|---|---|
| Correlacion de Pearson | 0.9391 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, dado que el modelo no es generativo sino de similitud de frases.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (22,7 millones de parametros, aproximadamente 90 MB de pesos); en fp16 aproximadamente 45 MB. El repositorio completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; cabe holgadamente en RTX 3060, RTX 4090, A100, H100 y similares. Tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer, e incluso en CPU con latencias aceptables para lotes pequenos.
- Opciones de despliegue: sentence-transformers (Python), text-embeddings-inference (compatible con endpoints), y exportacion a ONNX si se requiere. No se documenta soporte nativo de llama.cpp ni Ollama por ser un encoder y no un modelo generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera baja latencia en GPU y throughput alto en lotes, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Idiomas | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|---|
| khyentsevision/minilm-bo-en-sim | 22,7 M | 512 tokens | 384 | bo, en | Apache 2.0 | Pearson 0.9391 en pares bo-en |
| sentence-transformers/all-MiniLM-L6-v2 (base) | 22,7 M | 512 tokens | 384 | principalemente en | Apache 2.0 | No entrenado para tibetano |
| khyentsevision/labse-bo-en-qe | No disponible | No disponible | No disponible | bo, en | No disponible | Orientado a calidad de traduccion, no a similitud |

El modelo base `all-MiniLM-L6-v2` no esta ajustado para tibetano, por lo que su rendimiento cross-lingue con `bo` seria muy inferior. La alternativa `labse-bo-en-qe` del mismo autor esta disenada para evaluar calidad de traduccion en lugar de similitud semantica, por lo que cubre una tarea distinta.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible, pero al derivar de un modelo entrenado principalmente en ingles, puede heredar sesgos del corpus original.
- Riesgo de alucinacion: no aplica en el sentido generativo, ya que el modelo no produce texto; sin embargo, la puntuacion de similitud puede ser imprecisa en dominios muy alejados del corpus de entrenamiento (literatura budista).
- Limitaciones de contexto o idioma: la longitud maxima es de 512 tokens, por lo que pasajes mas largos deben dividirse en segmentos. El modelo solo cubre tibetano e ingles; no se garantiza comportamiento en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion con atribucion; no hay restricciones adicionales documentadas.
- Caveats para produccion: el modelo devuelve similitud por coseno, no probabilidades calibradas; los umbrales de decision deben ajustarse al dominio concreto. El numero de descargas (92) y likes (3) es bajo, por lo que la validacion comunitaria es limitada. No se documenta cuantizacion ni soporte en motores de inferencia distintos de sentence-transformers y text-embeddings-inference.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/khyentsevision/minilm-bo-en-sim
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Demo Tibetan-English Aligner: https://huggingface.co/spaces/khyentsevision/tibetan-english-aligner
- Modelo labse-bo-en-qe: https://huggingface.co/khyentsevision/labse-bo-en-qe
- Coleccion KVP Tibetan Translation Benchmark: https://huggingface.co/collections/khyentsevision/kvp-tibetan-translation-benchmark-6b182c60a5272823dafacf65
- Documentacion de Sentence Transformers: https://sbert.net
- Repositorio Sentence Transformers en GitHub: https://github.com/huggingface/sentence-transformers
- Modelos Sentence Transformers en Hugging Face: https://huggingface.co/models?library=sentence-transformers
- Paper de referencia (Sentence-BERT): https://arxiv.org/abs/1908.10084
