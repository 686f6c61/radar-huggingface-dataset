# MoziAier/MoziAier-35B-A3B-MOE

## Resumen

MoziAier-35B V4.0 es una compilación de despliegue local del modelo Qwen4-35B-A3B, un MoE de Alibaba Qwen con 35.000 millones de parámetros totales, 3.000 millones activos por token y 256 expertos. El autor, MoziAier, no entrena pesos nuevos: aplica una cuantización híbrida por niveles guiada por imatrix y embebe en la plantilla de chat un protocolo propio de razonamiento en tres niveles, recuperación activa y autocorrección iterativa (Loop). El resultado es un GGUF de 24,68 GiB que carga en 16,49-16,64 GiB de VRAM con el resto en memoria del sistema, lo que permite ejecutar un MoE de clase 35B en una GPU de 20 GB.

La propuesta de valor es doble: por un lado, la compresión agresiva con pérdida controlada (PPL 7,0111 frente al modelo de referencia en la misma máquina y motor); por otro, un formato de protocolo listo para usar que puntúa un 92% en un conjunto propio de 120 preguntas de tipificación de tareas. El modelo base soporta 1M de tokens de contexto nativo, con 256K por defecto de fábrica y 512K medidos sin OOM; incluye proyector de visión y cobertura multilingüe heredada del base.

Es relevante ahora porque demuestra que un MoE de 35B con contexto largo y visión puede caber en hardware de consumo, y porque introduce una capa de comportamiento (tipificación, recuperación, Loop) sin reentrenar pesos, solo mediante plantilla. La licencia declarada es Apache-2.0 en el base y uso comercial libre en esta compilación, aunque la etiqueta de Hugging Face figura como "other".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B), 256 expertos, con proyector de vision y MTP para decodificacion especulativa |
| Parametros totales | 35B declarados por el autor; 56.376.690.560 en safetensors del repo |
| Parametros activos | 3B por token |
| Longitud de contexto | 1M nativo; 256K por defecto de fabrica; 512K medido (n_ctx_slot = 524288); 1M sin probar |
| Tipos de cuantizacion | Hibrida por niveles (MoziSmartBit), guiada por imatrix; KV cache en q4_0 |
| Idiomas soportados | Ingles y chino (cobertura multilingue adicional heredada del base, no evaluada por el autor) |
| Licencia | "other" en Hugging Face; el autor declara Apache-2.0 en el base y uso comercial libre en esta compilacion |
| Formato de pesos | GGUF (llama-cpp); repo de 104,7 GB con multiples archivos |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos: 35B parámetros totales, 3B activos por token y 256 expertos, lo que reduce el coste computacional por token manteniendo capacidad de representación. Incluye un proyector de visión (pipeline image-text-to-text) y soporte de MTP (multi-token prediction) para decodificación especulativa. La longitud de contexto nativa es de 1M tokens, con 256K configurados por defecto.

MoziAier no entrena: los pesos son PTQ puro (post-training quantization). La cuantización es híbrida por niveles, con distinta precisión según la sensibilidad de cada tensor, calibrada con imatrix y equilibrada contra el tamaño final. El protocolo de comportamiento (razonamiento en siete dimensiones, descomposición de tareas, recuperación activa, Loop de autocorrección) vive exclusivamente en la plantilla de chat embebida en el GGUF; no hay entrenamiento de protocolo en los pesos. El KV cache de contexto largo se comprime con q4_0.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (hasta 512K medidos).
- Razonamiento estructurado en tres niveles: una dimensión para preguntas simples, 3-5 para analíticas y las siete dimensiones completas (entender intención, recuperar información, optimizar tarea, gestionar proceso, programar recursos, evaluar impacto y riesgo, verificación cruzada) para tareas complejas.
- Descomposición de tareas complejas en pasos ejecutables antes de empezar.
- Recuperación activa: ante preguntas sensibles al tiempo, declara intención de recuperación y genera una consulta en lugar de responder desde el entrenamiento.
- Autocorrección iterativa (Loop): ciclo ejecutar, evaluar, ajustar, verificar con conclusión escrita por ronda y marcador de finalización.
- Procesamiento de imagen y texto (image-text-to-text) mediante proyector de visión.
- Decodificación especulativa vía MTP.
- Capacidades multilingües heredadas del base, con inglés y chino documentados.

## Casos de uso

- Asistencia sobre documentación extensa: con 256K-512K de contexto, el modelo puede ingerir repositorios completos, manuales técnicos o expedientes y responder preguntas cruzadas sin trocear el material, aprovechando la ventana larga y el KV cache comprimido en q4_0.
- Despliegue en estación de trabajo con una sola GPU de 20 GB: equipos que no pueden permitirse A100/H100 pueden servir un MoE de clase 35B con 16,5 GiB de VRAM y el resto en RAM del sistema, sin ajuste manual de asignación.
- Análisis de documentos con imagen: gracias al proyector de visión, admite capturas, diagramas o páginas escaneadas junto con texto, útil para extracción de datos de informes o revisión de interfaces.
- Flujos agénticos con recuperación: la capa de recuperación activa permite que el modelo emita consultas cuando detecta preguntas dependientes de datos recientes, integrándose en pipelines con una API de búsqueda externa.
- Tareas de análisis multi-paso: la descomposición y el Loop de autocorrección encajan en revisión de código, auditoría de configuraciones o planificación de proyectos donde se requiere trazabilidad por rondas.
- Atención al cliente técnica multi-turno: contexto largo para conservar historial de incidencias y protocolo de tipificación para decidir cuándo responder directo y cuándo escalar o recuperar información.
- Prototipado local sin coste de API: al ser de uso comercial libre según el autor, sirve para validar productos antes de migrar a infraestructura dedicada.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Perplejidad (PPL) | 7,0111 | Misma maquina, mismo motor, mismo dataset, frente al modelo de referencia |
| Protocolo de tipificacion de tareas | 92% | Conjunto propio de 120 preguntas; el score proviene de la plantilla embebida, no de los pesos |
| Contexto medido | 512K (n_ctx_slot = 524288) | Asignacion completa sin OOM |
| VRAM a 256K | 16,49-16,64 GiB | Motor con asignacion adaptativa |
| VRAM instantanea a 512K | 17,99 GiB | 24,68 GiB de modelo mas ~5,8 GiB de KV cache estimados, ~30 GiB de demanda total |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 16,49-16,64 GiB a 256K; 17,99 GiB instantaneos a 512K; el resto de pesos (~11,5 GiB) reside en memoria del sistema.
- Archivo unico de 24,68 GiB, con 24,02 GiB de pesos efectivos.
- GPU de 20 GB: ejecuta 500K a plena velocidad según el autor. 32 GB o más da holgura pero no es requisito.
- Combinacion de 32 GB entre VRAM y RAM del sistema alcanza 500K-1M (512K medido, 1M sin probar).
- Cabe en GPU de consumo de 20 GB o superior; no se especifican modelos concretos (RTX 4090, A100, H100) en la informacion disponible.
- Despliegue mediante llama.cpp (librería declarada) y formato GGUF; no se documentan otras opciones como vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles; el autor afirma "plena velocidad" a 500K en 20 GB sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoziAier-35B-A3B V4.0 | 35B (56,4B en safetensors) | 3B | 1M nativo, 256K por defecto | Apache-2.0 en base; "other" en HF | GGUF en Hugging Face |
| Qwen4-35B-A3B (base) | 35B | 3B | 1M nativo | Apache-2.0 | Pesos originales de Alibaba Qwen |
| Alternativas de clase 35B MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El protocolo de razonamiento no está entrenado en los pesos: depende por completo de la plantilla de chat embebida. Si se altera o se sustituye la plantilla, el comportamiento de tipificación, recuperación y Loop desaparece.
- El 92% del conjunto de 120 preguntas es una evaluación propia del autor, no un benchmark independiente ni estandarizado.
- La perplejidad de 7,0111 indica pérdida por cuantización; no se detalla la magnitud de la degradación frente al base en tareas concretas.
- El contexto de 1M es el techo nativo y no ha sido probado; solo 512K están medidos.
- La cobertura multilingüe más allá de inglés y chino no fue evaluada por el autor.
- La etiqueta de licencia en Hugging Face es "other", aunque el autor declara uso comercial libre y Apache-2.0 en el base; conviene verificar los términos exactos antes de producción.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplicables a cualquier modelo generativo; la recuperación activa mitiga parcialmente preguntas sensibles al tiempo, no la veracidad general.
- El rendimiento depende del motor llama.cpp y de la asignación adaptativa de VRAM; otros motores pueden no reproducir las cifras declaradas.
- El tamaño del repo (104,7 GB) implica espacio de almacenamiento considerable para descargar todas las variantes.

## Enlaces

- Hugging Face: https://huggingface.co/MoziAier/MoziAier-35B-A3B-MOE
- Model card en español: https://huggingface.co/MoziAier/MoziAier-35B-A3B-MOE/blob/main/V4.0/README.es.md
- Model card en chino simplificado: https://huggingface.co/MoziAier/MoziAier-35B-A3B-MOE/blob/main/README.zh.md
- Model card en inglés: https://huggingface.co/MoziAier/MoziAier-35B-A3B-MOE/blob/main/README.md
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
