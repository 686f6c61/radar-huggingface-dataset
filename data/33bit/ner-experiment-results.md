# 33bit/ner-experiment-results

## Resumen

`33bit/ner-experiment-results` es un repositorio de artefactos de entrenamiento que agrupa 31 experimentos de reconocimiento de entidades nombradas (NER) sobre el corpus CoNLL-2003. Lo publica el usuario 33bit y no es un modelo único, sino una colección de checkpoints finales de distintos backbones: BERT, RoBERTa, ELECTRA y DeBERTa, entrenados con diferentes funciones de pérdida (entropía cruzada y variantes de focal loss) y con decodificación CRF en algunos casos.

Cada subdirectorio de `results/` contiene los pesos finales en PyTorch, la configuración del experimento, el mapeo de etiquetas y los ficheros del tokenizador; además, cada ejecución incluye dos directorios `checkpoint-*` con pesos en formato Safetensors y el estado de entrenamiento para reanudar. El repositorio ocupa 10,8 GB, por lo que el autor recomienda descargar solo una ejecución concreta mediante `allow_patterns` en `snapshot_download`.

Su relevancia es metodológica más que de producto: permite comparar sistemáticamente arquitecturas y funciones de pérdida en una tarea estándar de etiquetado de secuencias en inglés, siempre que se disponga del código de entrenamiento y de la cabeza de clasificación correspondiente (incluido el código CRF personalizado para las ejecuciones con CRF).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT, RoBERTa, ELECTRA y DeBERTa) con cabeza de clasificación de tokens; CRF opcional en algunas ejecuciones |
| Parámetros totales | No disponible (varía por backbone y ejecución; no se detalla en la información proporcionada) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (configuración de CoNLL-2003, no se especifica la ventana máxima) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (checkpoints) y pesos PyTorch (directorio final de cada ejecución) |
| Tarea | Token classification / Named Entity Recognition |
| Dataset de referencia | CoNLL-2003 |
| Número de experimentos | 31 |
| Tamaño del repositorio | 10,8 GB |

## Arquitectura y entrenamiento

Los experimentos se basan en encoders transformer preentrenados de cuatro familias: BERT, RoBERTa, ELECTRA y DeBERTa. Sobre cada encoder se añade una cabeza de clasificación de tokens para etiquetado de entidades, y en las ejecuciones CRF se incorpora una capa de campos aleatorios condicionales para modelar las transiciones entre etiquetas. Las funciones de pérdida exploradas son entropía cruzada estándar y variantes de focal loss, orientadas a mitigar el desbalance de clases típico del etiquetado BIO.

Las configuraciones de entrenamiento hacen referencia a CoNLL-2003, el benchmark clásico de NER en inglés con cuatro tipos de entidad (persona, organización, localización y miscelánea). No se proporcionan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo ajuste fino adicional con RLHF o DPO (poco habitual en tareas de etiquetado). Tampoco se detallan innovaciones técnicas más allá de la combinación de focal loss y decodificación CRF.

## Capacidades

- Reconocimiento de entidades nombradas en inglés sobre texto tokenizado (etiquetado BIO de secuencias).
- Clasificación a nivel de token con cabezas específicas por ejecución y mapeo de etiquetas incluido en cada directorio.
- Decodificación estructurada mediante CRF en las ejecuciones que lo incorporan, lo que modela dependencias entre etiquetas consecutivas.
- Reanudación de entrenamiento gracias a los directorios `checkpoint-*` con estado completo.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Extracción de entidades en pipelines de procesamiento de lenguaje natural en inglés: cargar una ejecución concreta (por ejemplo `results/bert_ce/*`) y aplicar el tokenizador y el mapeo de etiquetas incluidos para etiquetar personas, organizaciones y localizaciones en documentos.
- Comparación reproducible de funciones de pérdida: usar las 31 ejecuciones para evaluar el impacto de entropía cruzada frente a focal loss en CoNLL-2003 bajo condiciones controladas.
- Estudio de decodificación CRF frente a clasificación independiente por token: comparar las ejecuciones con CRF y sin CRF para medir el efecto en la coherencia de las secuencias de etiquetas.
- Investigación académica sobre arquitecturas encoder: analizar el rendimiento relativo de BERT, RoBERTa, ELECTRA y DeBERTa en una tarea estándar de etiquetado de secuencias.
- Punto de partida para ajuste fino posterior: reanudar desde un `checkpoint-*` y adaptar el modelo a un dominio específico (por ejemplo, textos legales o biomédicos en inglés) partiendo de pesos ya entrenados en CoNLL-2003.
- Anonimización o enriquecimiento de documentos: detectar entidades nombradas en textos en inglés para enmascarar datos personales o indexar entidades en un motor de búsqueda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio excluye explícitamente los informes de evaluación y las predicciones por ejemplo, por lo que no hay métricas (F1, precisión, recall) verificables en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del backbone elegido (BERT-base, RoBERTa-base/large, ELECTRA, DeBERTa) y de la precisión usada. Los encoders de tipo base suelen requerir entre 1 y 2 GB en fp16, y los de tipo large entre 2 y 4 GB, pero estos valores no están confirmados en la información proporcionada.
- GPU recomendadas: no disponible. Al tratarse de encoders de tamaño base o large, caben en GPU de consumo como RTX 3090 o RTX 4090, aunque el autor no lo especifica.
- Cabe en GPU de consumo: previsiblemente sí para ejecuciones individuales, pero no confirmado.
- Opciones de despliegue: los pesos están en Safetensors y PyTorch; el autor indica que cargarlos requiere la arquitectura y la cabeza de clasificación correspondientes, además de código CRF personalizado para las ejecuciones con CRF. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Almacenamiento: el repositorio completo ocupa 10,8 GB; se recomienda descargar una sola ejecución con `allow_patterns`.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni métricas que permitan establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Son artefactos de experimento, no un modelo listo para producción: requieren el código de entrenamiento y la cabeza de clasificación correspondientes, ausentes del repositorio.
- Las ejecuciones con CRF necesitan código personalizado para cargar y decodificar; no funcionan con una tubería estándar de `token-classification` sin ese código.
- El repositorio excluye el código de entrenamiento, los datasets, las predicciones por ejemplo y los informes de evaluación, lo que impide reproducir o verificar los resultados directamente.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Solo inglés; no hay soporte multilingüe.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, aunque son inherentes a modelos entrenados sobre CoNLL-2003.
- Advertencia de seguridad del autor: cargar únicamente ficheros pickle de PyTorch de fuentes de confianza.
- Sin descargas ni likes registrados en el momento de la consulta, lo que sugiere que el repositorio no ha sido validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/33bit/ner-experiment-results
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
