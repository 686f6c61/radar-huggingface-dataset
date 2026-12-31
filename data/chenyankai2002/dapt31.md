# ChenYanKai2002/DAPT31

## Resumen

DAPT31 es un checkpoint de investigación derivado de Qwen/Qwen3.8-27B, publicado por ChenYanKai2002 el 30 de diciembre de 2026. El autor ha actualizado los pesos del modelo de lenguaje mediante preentrenamiento continuado de parámetros completos (DAPT, *domain-adaptive pretraining*) sobre el corpus de materiales semiconductores «versión 3». El checkpoint corresponde a una única pasada completada en el paso 735 y se distribuye antes de cualquier fase de ajuste supervisado (SFT).

El modelo conserva la naturaleza multimodal de su base (pipeline `image-text-to-text`, arquitectura Qwen3.5/Qwen3.8) y pesa 27.781.427.952 parámetros en pesos completos según los metadatos del Hub, con un repositorio de 55,6 GB repartido en 18 shards de safetensors, índice de pesos, configuración, tokenizador y plantilla de chat.

Su relevancia actual es acotada pero clara: es un experimento reproducible de adaptación de dominio en ciencia de materiales y semiconductores, con licencia Apache 2.0, que sirve como punto de partida para quien quiera evaluar si el preentrenamiento continuado sobre corpus técnico desplaza capacidades generales del modelo base o mejora la terminología especializada. No hay datos públicos de evaluación que respalden esta última afirmación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) de la familia Qwen3.5/Qwen3.8, según los tags del Hub; no se detalla en la model card |
| Parámetros totales | 27.781.427.952 |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (solo se publican pesos safetensors en precisión completa) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (18 shards + índice de pesos) |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna. Los metadatos del Hub etiquetan el modelo como `transformers`, `safetensors`, `qwen3_5` e `image-text-to-text`, y lo vinculan al model card base Qwen/Qwen3.8-27B. El pipeline indicado es `image-text-to-text`, lo que confirma que el checkpoint mantiene la torre de visión y el procesamiento conjunto de imagen y texto de su base. No se documenta el número de capas, cabezas, dimensión oculta ni la estrategia de atención.

El entrenamiento consistió en un preentrenamiento continuado de parámetros completos (continual pretraining) sobre el «version 3 semiconductor materials corpus», un conjunto de datos propiedad del autor que no se describe ni se publica. Se completó una única pasada que terminó en el paso 735. No se menciona RLHF, DPO u otra fase de alineamiento, y explícitamente el checkpoint se libera antes de la fase de ajuste supervisado. Tampoco se indican el número de tokens de entrenamiento, la composición del corpus, la mezcla con datos generales ni si se emplearon metodologías de replay para mitigar el olvido catastrófico. La innovación técnica declarada es, por tanto, únicamente la adaptación de dominio mediante DAPT sobre corpus de semiconductores.

## Capacidades

- Generación de texto conversacional, heredada de Qwen3.8-27B, con la plantilla de chat incluida en el repositorio.
- Procesamiento de entrada imagen-texto (`image-text-to-text`), según el pipeline declarado.
- Terminología especializada en materiales semiconductores y ciencia de materiales, adquirida mediante preentrenamiento continuado sobre el corpus del autor.
- Razonamiento científico y cálculo de unidades: la model card advierte explícitamente de que el modelo puede equivocarse en razonamiento científico, unidades, cálculos y recomendaciones experimentales.
- Capacidades de tool calling, function calling, agentes y razonamiento multi-paso: no documentadas en la información disponible.
- Idiomas soportados: no disponibles.
- Modo de razonamiento explícito (etiquetas think): no documentado en la model card proporcionada.

## Casos de uso

- Evaluación de olvido catastrófico en DAPT: comparar DAPT31 frente a Qwen3.8-27B en tareas generales de conocimiento, matemáticas y código para medir cuánto ha degradado el preentrenamiento continuado las capacidades previas. Es el uso más directo y honesto de un checkpoint de investigación sin SFT.
- Búsqueda terminológica en literatura de semiconductores: usar el modelo como asistente de consulta sobre nomenclatura de procesos de fabricación, materiales y equipos, dado el dominio del corpus de entrenamiento, siempre contrastando cada afirmación con fuentes primarias.
- Generación de borradores de resúmenes técnicos de documentos de ciencia de materiales: el modelo puede redactar resúmenes estructurados de artículos y fichas de proceso, con revisión humana obligatoria por el riesgo de alucinación en cifras y unidades.
- Extracción asistida de información de imágenes de microscopía o diagramas de proceso: aprovechando el pipeline image-text-to-text del modelo base, para generar descripciones preliminares que luego se validan manualmente.
- Línea base para SFT posterior en dominio: DAPT31 se libera precisamente antes del ajuste supervisado, por lo que sirve de punto de partida documentado para experimentos de fine-tuning con instrucciones en materiales semiconductores.
- Estudio de eficiencia de adaptación al dominio: con 18 shards safetensors y pesos completos, es un caso de referencia para medir coste de almacenamiento y de carga en comparación con alternativas con adaptadores (LoRA, DAPT con PEFT).
- Pruebas de conversación multimodal en investigación: usar la plantilla de chat incluida para evaluar el comportamiento del modelo en diálogos que combinan imagen y texto dentro de un contexto de dominio técnico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye ningún dato de MMLU, HumanEval, GSM8K, evaluaciones multimodales ni comparaciones cuantitativas con el modelo base. La única referencia al rendimiento es la advertencia cualitativa del autor sobre errores en razonamiento científico, unidades y cálculos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como orden de magnitud, un modelo denso de 27,78 mil millones de parámetros requiere aproximadamente 55,6 GB en BF16/FP16 (coherente con el tamaño del repositorio de 55,6 GB), unos 27,8 GB en cuantización de 8 bits y unos 14 GB en cuantización de 4 bits; estos valores son cálculos derivados del número de parámetros, no datos publicados por el autor.
- GPU recomendadas: no especificadas por el autor. Por el volumen de pesos, el modelo en precisión completa no cabe en una GPU de consumo de 24 GB y requiere configuraciones multi-GPU o hardware de clase A100 80 GB / H100 80 GB.
- GPU de consumo: solo sería viable con cuantizaciones de 4 bits no publicadas en el repositorio, y siempre que el modelo sea compatible con los motores de inferencia cuantizada, extremo este no verificado.
- Opciones de despliegue: el repositorio es compatible con `transformers` (librería declarada) y está marcado como `endpoints_compatible` por el Hub. La compatibilidad con vLLM, llama.cpp, Ollama o TGI no está documentada ni validada por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pipeline | Licencia | Disponibilidad | Benchmark |
|---|---|---|---|---|---|---|
| DAPT31 (este) | 27.781.427.952 | No disponible | image-text-to-text | Apache 2.0 | Hugging Face, 0 descargas, 0 likes | No publicado |
| Qwen/Qwen3.8-27B (base) | No disponible en la información proporcionada | No disponible | No disponible | No disponible | Hugging Face (referenciado por el autor) | No disponible |
| Otros modelos de la familia Qwen3.5/Qwen3.8 | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay en la información proporcionada datos suficientes para comparar con alternativas más allá de la relación con su modelo base, Qwen/Qwen3.8-27B, del que DAPT31 es una modificación independiente (continual pretraining sobre corpus de semiconductores). No se dispone de resultados de benchmarks de ninguno de los dos que permitan establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Ausencia total de evaluación publicada: no hay benchmarks ni métricas que indiquen si el preentrenamiento continuado ha mejorado el dominio o si ha degradado las capacidades generales heredadas del modelo base.
- Riesgo de olvido catastrófico: el DAPT de parámetros completos sin fase SFT posterior ni mecanismos de replay documentados puede haber deteriorado capacidades generales de conversación, código o matemáticas.
- Alucinación científica: el autor advierte explícitamente de errores en razonamiento científico, unidades, cálculos y recomendaciones experimentales. Toda salida en dominio técnico debe validarse con evidencia primaria y cálculos independientes.
- Corpus de entrenamiento no auditable: no se publica la composición, el tamaño en tokens ni la procedencia del «version 3 semiconductor materials corpus», lo que impide evaluar sesgos y contaminación de datos.
- Idiomas no declarados: no se especifica qué idiomas soporta ni la calidad por idioma.
- Contexto no especificado: se desconoce la longitud máxima de contexto, por lo que no puede asegurarse el uso en tareas de documentos largos.
- Licencia Apache 2.0: permite uso comercial, pero el checkpoint es una modificación independiente y no está respaldado por el equipo de Qwen; el autor lo hace constar explícitamente.
- Estado de investigación: 0 descargas y 0 likes en el Hub en la fecha de consulta; sin mantenimiento ni soporte comunitario documentado.
- Compatibilidad de motores y cuantizaciones no verificada: no se ha confirmado el funcionamiento con vLLM, llama.cpp, Ollama o TGI, ni la existencia de pesas GGUF/AWQ/GPTQ.
- Plantilla de chat obligatoria: el autor indica que debe usarse la plantilla incluida en el repositorio para la inferencia de texto; usar otras puede degradar la calidad de las respuestas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChenYanKai2002/DAPT31
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- No se han encontrado en la búsqueda web papers, blogs, repositorios de código ni demos adicionales asociados a este checkpoint.
