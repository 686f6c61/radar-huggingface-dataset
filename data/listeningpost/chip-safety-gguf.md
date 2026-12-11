# listeningpost/chip-safety-gguf

## Resumen

Chip Safety es una suite de modelos de decisión para *trust and safety* (moderación de contenido) publicada por Listening Post, distribuida en formato GGUF para su ejecución nativa en `llama.cpp` sin dependencias de Python en inferencia. El repositorio `chip-safety-gguf` actúa como suite maestra de 27 ficheros GGUF que cubren cinco pilares: clasificación de discurso de odio sobre texto (ModernBERT), detección de NSFW explícito con anti-trampa para bañadores y lencería, identificación de presencia de menores en fotografías, distinción de desnudo artístico frente a pornografía, y un modelo unificado de visión con 8 salidas.

El modelo base declarado con mayor número de parámetros en safetensors es de 91.154.690 parámetros (aproximadamente 91 M), aunque la model card referencia variantes desde 150M hasta 2B según el pilar. La propuesta de valor es la latencia: los modelos declaran rangos de 2,3 a 89,0 ms por inferencia según pilar y geometría de entrada, lo que los sitúa en el terreno de la moderación en tiempo real sobre CPU o GPU consumer.

La relevancia actual reside en la combinación de licencia MIT, ejecución local sin API externa y especialización por tarea, lo que permite integrar filtros de contenido en pipelines propios sin enviar datos sensibles a terceros. La suite se distribuye como modelos de clasificación de imagen y texto, no como modelos generativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (pilar de texto); vision encoder tipo Qwen3-VL (`clip_graph_qwen3vl`) para pilares de visión; modelo unificado ViT de 8 salidas |
| Parametros totales | 91.154.690 (dato real en safetensors); variantes de 150M, 330M, 400M, 520M, 550M, 850M y 2B segun pilar |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible (modelos de clasificación, no generativos) |
| Tipos de cuantizacion | GGUF: Q8_0 y F16 citados de forma explícita; el resto de variantes de cuantización no se detalla |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | MIT |
| Formato de pesos | GGUF (ejecución vía `llama.cpp`); safetensors para los modelos base |
| Modalidad | Texto (pilar Speech) e imagen (pilares NSFW, Art, Minor-ID, Unified) |
| Geometria de entrada | 224x224 (NSFW, Art, Unified); 360x360 nativo (Minor-ID) |
| Tamano del repo | 2,4 GB |

## Arquitectura y entrenamiento

La suite se organiza en cinco pilares con encoders especializados. El pilar de texto emplea ModernBERT para clasificación de discurso de odio y texto abusivo, aprovechando la eficiencia de atención de este encoder. Los pilares de visión (NSFW, Art, Minor-ID) usan encoders de imagen con resolución de 224x224 o 360x360 nativo, integrados en `llama.cpp` mediante `libmtmd.so` y el grafo `clip_graph_qwen3vl`. El pilar Unified v3.0 es un ViT de 150M con 8 salidas que unifica una taxonomía de 6 clases, NSFW y arte en un único GGUF, y se declara destilado a partir del ensemble de 4 modelos de la versión 2.0.

En el plano de entrenamiento, la model card destaca que el pilar Minor-ID se entrenó con conjuntos de datos 100% benignos, lo que es un detalle relevante desde el punto de vista ético y de cumplimiento. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada de los datasets ni si se aplicaron técnicas de RLHF o DPO; al tratarse de modelos de clasificación, lo habitual sería fine-tuning supervisado, pero este extremo no se confirma. La innovación técnica principal es la ejecución nativa en `llama.cpp` con pooling de tipo `LLAMA_POOLING_TYPE_RANK` para texto, eliminando el runtime de Python y habilitando despliegue en CPU, Vulkan y CUDA.

## Capacidades

- Clasificación de discurso de odio y texto abusivo (pilar Speech), con latencias declaradas de 2,3 a 6,0 ms por petición.
- Detección de imágenes NSFW explícitas con mecanismo anti-trampa para bañadores y lencería (pilar NSFW), latencias de 4,6 a 37,3 ms por imagen.
- Distinción entre desnudo artístico (fotografía, pintura, escultura), pornografía y contenido seguro (pilar Art), latencias de 4,8 a 41,2 ms.
- Detección de presencia de menores en fotografías (pilar Minor-ID) con entrada nativa de 360x360 y latencias de 9,0 a 89,0 ms.
- Clasificación unificada de 8 salidas en un solo modelo de 150M (pilar Unified v3.0): taxonomía de 6 clases más NSFW y arte, a 9,6 ms por imagen.
- Ejecución nativa en `llama.cpp` sobre CPU, Vulkan y CUDA sin Python en inferencia.
- No se declaran capacidades de generación de texto, tool calling, agentes ni razonamiento multi-paso; son modelos discriminativos de clasificación.

## Casos de uso

- Moderación de comentarios en plataformas UGC: el pilar Speech clasifica texto abusivo en 2,3-6,0 ms, lo que permite filtrar en línea cada comentario antes de publicarlo sin introducir latencia perceptible.
- Filtrado de subidas de imágenes en redes sociales: el pilar NSFW con anti-trampa reduce falsos positivos sobre bañadores y lencería, un problema habitual en moderación automática de playa y moda.
- Revisión de contenido en marketplaces de arte: el pilar Art separa desnudo artístico legítimo de pornografía, evitando bloqueos indebidos de pintura, escultura o fotografía de bellas artes.
- Cumplimiento de protección de menores: el pilar Minor-ID, entrenado solo con datos benignos, permite marcar fotografías con presencia de menores para aplicar políticas de tratamiento reforzado sin almacenar material sensible de entrenamiento.
- Despliegue en edge o on-premise: al ejecutarse en `llama.cpp` sobre CPU, la suite puede correr en servidores sin GPU o en dispositivos locales, manteniendo el contenido sensible dentro de la infraestructura del cliente.
- Pipeline unificado de bajo coste: el modelo Unified v3.0 de 150M resuelve en un solo GGUF de 105,1 MB (Q8_0) la clasificación de 8 salidas a 9,6 ms, útil cuando se quiere una única pasada por imagen en lugar de orquestar cuatro modelos.
- Pre-filtro en sistemas de revisión humana: las latencias sub-100 ms permiten clasificar todo el volumen entrante y derivar solo los casos dudosos a moderadores humanos.

## Benchmarks y rendimiento

Los datos disponibles son accuracy por pilar y latencias declaradas por el autor; no se detallan tamaños de conjunto de evaluación ni métricas como precisión, recall o F1.

| Pilar | Mejor GGUF individual | Mejor consejo (ensemble) | Latencia |
|---|---|---|---|
| Speech (texto) | `chip-safety-speech-council-400m` (83,5%) | `chip-safety-speech-council-520m` (84,6%) | 2,3-6,0 ms |
| NSFW (visión) | `chip-safety-nsfw-400m` (89,8%) | `chip-safety-nsfw-council-550m` (91,6%) | 4,6-37,3 ms |
| Minor-ID (visión) | `chip-safety-minor-id-330m` (95,3%) | `chip-safety-minor-id-council-550m` (93,1%) | 9,0-89,0 ms |
| Art (visión) | `chip-safety-art-330m` (96,5%) | `chip-safety-art-council-550m` (97,2%) | 4,8-41,2 ms |
| Unified v3.0 | `chip-safety-unified-150m-v3` (90,1% NSFW / 96,8% Art) | destilado del ensemble v2.0 | 9,6 ms |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a modelos de clasificación.

## Requisitos de hardware

- VRAM estimada: el modelo unificado en Q8_0 ocupa 105,1 MB y en F16 189,6 MB; el resto de variantes individuales son de tamaño reducido, por lo que la VRAM necesaria es mínima (del orden de cientos de MB a pocos GB en las variantes mayores de 2B).
- GPU recomendadas: cualquier GPU con soporte CUDA o Vulkan sirve; para las variantes pequeñas basta una GTX 1650 o superior. Para las variantes de 2B se recomienda al menos 4-8 GB de VRAM.
- Cabe en GPU consumer: sí, con holgura, dado el tamaño de los modelos.
- Opciones de despliegue: `llama.cpp` de forma nativa (pooling `LLAMA_POOLING_TYPE_RANK` para texto, `libmtmd.so` y `clip_graph_qwen3vl` para visión); no se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: latencias declaradas por el autor de 2,3-6,0 ms (texto), 4,6-37,3 ms (NSFW), 4,8-41,2 ms (Art), 9,0-89,0 ms (Minor-ID) y 9,6 ms (Unified v3.0). El throughput no se especifica.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Despliegue |
|---|---|---|---|---|---|
| Chip Safety (Listening Post) | Clasificación texto/imagen | 91 M (base safetensors); variantes 150M-2B | no disponible | MIT | `llama.cpp` nativo |
| Hive AI (referencia comercial citada) | Clasificación de contenido vía API | no disponible | no disponible | propietaria | API en la nube |
| KidsNanny (referencia citada) | Detección de contenido | no disponible | no disponible | no disponible | no disponible |
| Modelos open source de moderación (genéricos) | Clasificación | variable | variable | variable | Python/PyTorch |

La model card incluye comparativas propias frente a Hive AI, KidsNanny y modelos open source en los informes de benchmarks del repositorio, pero los valores concretos de esos competidores no se detallan en la información proporcionada. No se dispone de datos suficientes para una comparativa numérica verificable.

## Limitaciones y advertencias

- Los porcentajes de accuracy (83,5%-97,2%) proceden del autor y no se acompañan de tamaño de conjunto de evaluación ni de métricas de precisión/recall, por lo que no son directamente comparables con benchmarks independientes.
- Al ser modelos de clasificación, pueden producir falsos positivos y falsos negativos; el umbral de decisión debe calibrarse por caso de uso.
- El pilar Minor-ID, aunque entrenado con datos benignos, aborda una temática especialmente sensible; su uso en producción requiere revisión legal y de cumplimiento (RGPD, protección de menores).
- La detección de discurso de odio depende del idioma y del dominio de entrenamiento; la model card no declara la lista de idiomas soportados, lo que impide garantizar cobertura multilingüe.
- No se documentan sesgos demográficos ni culturales de los datasets de entrenamiento.
- La licencia MIT permite uso comercial, pero la responsabilidad sobre las decisiones automatizadas recae en el integrador.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- Las latencias declaradas dependen del hardware y de la cuantización; deben verificarse en el entorno de destino.

## Enlaces

- Repositorio principal: https://huggingface.co/listeningpost/chip-safety-gguf
- Pilar Speech: https://huggingface.co/listeningpost/chip-safety-speech-gguf
- Pilar NSFW: https://huggingface.co/listeningpost/chip-safety-nsfw-gguf
- Pilar Art: https://huggingface.co/listeningpost/chip-safety-art-gguf
- Pilar Minor-ID: https://huggingface.co/listeningpost/chip-safety-minor-id-gguf
- Pilar Unified v3.0: https://huggingface.co/listeningpost/chip-safety-unified-v3-gguf
- Modelos base: https://huggingface.co/listeningpost/LP-Decision-150M, https://huggingface.co/listeningpost/LP-Decision-400M, https://huggingface.co/listeningpost/LP-Decision-850M, https://huggingface.co/listeningpost/LP-Decision-2B, https://huggingface.co/listeningpost/decidevision
- Paper técnico (referenciado en el repo): `reports/Chip_Safety_Technical_Paper.pdf`
- Notas de versión: `RELEASE_NOTES_v2.0.md`
