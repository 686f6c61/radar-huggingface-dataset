# mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Writer-GGUF

## Resumen

Muse Glimmer 1.5 30B Humanlike Writer es un ajuste fino (fine-tune) del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicado por el usuario mmprotest, orientado a la generacion de texto con un estilo de escritura humano y natural. El modelo esta disenado para tareas de redaccion practica: correos electronicos, publicaciones en LinkedIn y Reddit, copywriting, edicion, reescritura y parafraseo, asi como prosa y narrativa. Se distribuye en formato GGUF cuantizado para ejecucion local con llama.cpp.

El modelo parte de una base de 30.000 millones de parametros (segun la nomenclatura del ID y los tags) y se ofrece en dos cuantizaciones principales, IQ4_XS (15,22 GB) y Q4_K_M (16,94 GB), ademas de un adaptador LoRA independiente en F32 y un proyector de vision opcional en BF16. Su propuesta de valor es ofrecer borradores de escritura que suenen naturales y esten listos para enviar, con un enfoque "uncensored" heredado del modelo padre y soporte de plantilla de chat.

La relevancia actual reside en que permite ejecutar un modelo de 30B en hardware de consumo mediante cuantizacion agresiva, con un ajuste especifico para escritura profesional y conversacional, y con una evaluacion comparativa publicada frente a un modelo alternativo (Hemmingway-1) sobre 100 briefs de escritura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, segun el formato GGUF y llama.cpp) |
| Parametros totales | 30B (segun nomenclatura del ID y tags; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de uso emplea -c 4096) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M (GGUF); adaptador LoRA en F32; proyector de vision en BF16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors BF16 disponible en el repositorio hermano) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la informacion proporcionada. El modelo se presenta como un fine-tune del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, con un adaptador LoRA especifico ("Writer adapter") que se puede aplicar de forma independiente a un GGUF del modelo padre original a fuerza 1.0. Los modelos GGUF publicados ya incluyen dicho adaptador, por lo que aplicarlo dos veces altera el resultado.

El entrenamiento combina tecnicas de destilacion y ajuste fino (tags "distillation" y "fine-tuned"), con un enfoque en escritura humana y conversacional. Se menciona el uso de una matriz de importancia (imatrix) para la cuantizacion, lo que indica un proceso de cuantizacion calibrada con llama.cpp. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles con estilo de escritura humano y natural.
- Redaccion de correos electronicos, mensajes de Slack y comunicaciones profesionales.
- Creacion de contenido para redes sociales: LinkedIn, Reddit.
- Copywriting, edicion, reescritura y parafraseo.
- Prosa, ficcion y narrativa (storytelling).
- Conversacion multi-turno y chat con plantilla de chat incluida.
- Soporte de vision opcional mediante un proyector BF16 (mmproj) en formato GGUF.
- Comportamiento "uncensored" heredado del modelo padre.
- Compatible con llama.cpp (build b13468 o superior con soporte Muse Glimmer 1.5) y con endpoints compatibles.
- Etiquetas think: no se mencionan en la informacion disponible.

## Casos de uso

- Redaccion de correos profesionales: el modelo puede transformar un borrador o una serie de hechos en un correo listo para enviar, como se muestra en el ejemplo del modelo sobre rechazar una peticion sin convertirlo en negociacion.
- Publicaciones en LinkedIn: convertir un anuncio corporativo en un texto natural y directo, util para equipos de comunicacion que quieren evitar el tono corporativo.
- Mensajes de Slack para gestion laboral: redactar mensajes breves y claros con fechas y condiciones concretas, como el ejemplo de aceptar una tarea temporal con fecha de fin.
- Edicion y reescritura de textos existentes: parafrasear o corregir tono en documentos, articulos o publicaciones manteniendo el significado.
- Generacion de contenido para Reddit y foros: producir respuestas y publicaciones con un registro conversacional adecuado a la comunidad.
- Escritura creativa y narrativa: generar ficcion, relatos y prosa con un estilo natural, adecuado para autores que buscan borradores iniciales.
- Asistente de escritura local: ejecutado con llama.cpp en equipos de consumo, permite redactar sin enviar datos a servicios en la nube.
- Procesamiento de imagenes con el proyector opcional: tareas de vision basicas combinadas con generacion de texto, aunque el foco principal es la escritura.

## Benchmarks y rendimiento

La model card publica una evaluacion con 100 briefs de escritura y 200 borradores, revisados de forma ciega y automatizada. Cada celda muestra la puntuacion media sobre seis, seguida del numero de borradores valorados como listos para usar sin cambios (sobre 20).

| Brief | Humanlike Writer | Hemmingway-1 |
|---|---:|---:|
| Email | 4,05 · 7/20 | 3,45 · 4/20 |
| LinkedIn | 3,95 · 3/20 | 3,35 · 2/20 |
| Reddit | 3,85 · 2/20 | 3,50 · 2/20 |
| Opinion | 3,70 · 1/20 | 3,05 · 2/20 |
| Creative writing | 3,35 · 0/20 | 2 (dato incompleto en la informacion) |

Ademas, en 40 briefs de email y LinkedIn, un revisor automatizado ciego otorgo puntuacion maxima de disponibilidad a 10 borradores de Humanlike Writer frente a 6 de Hemmingway-1. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15,22 GB para IQ4_XS y 16,94 GB para Q4_K_M, mas memoria adicional para el contexto y el runtime (segun la model card).
- GPU recomendadas: no se especifican en la informacion disponible; por el tamano de los archivos, se requiere una GPU con al menos 16-24 GB de VRAM para IQ4_XS con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB de VRAM (por ejemplo, RTX 3090 o RTX 4090) usando IQ4_XS y contexto limitado; en tarjetas de 16 GB puede requerir descarga parcial de capas a CPU.
- Opciones de despliegue: llama.cpp (build b13468 o superior con soporte Muse Glimmer 1.5), llama-server con --jinja, y endpoints compatibles. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.
- Parametros de muestreo sugeridos en la model card: --temp 1, --top-p 0.95, --top-k 64, --min-p 0, -c 4096, -ngl 99.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (evaluacion de escritura) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B Humanlike Writer | 30B (segun nomenclatura) | no disponible | 4,05 en Email; 3,95 en LinkedIn (media sobre 6) | apache-2.0 | GGUF en Hugging Face |
| Hemmingway-1 | no disponible | no disponible | 3,45 en Email; 3,35 en LinkedIn (media sobre 6) | no disponible | no disponible |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B (modelo padre) | no disponible | no disponible | no disponible | safetensors en Hugging Face |

La comparativa se limita a los datos publicados en la model card; no se dispone de informacion sobre otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al ser un modelo "uncensored", puede producir contenido sin los filtros habituales de seguridad.
- Riesgo de alucinacion: la propia model card advierte de que un borrador puede sonar convincente y aun asi necesitar una correccion factual.
- Limitaciones de idioma: solo soporta ingles (en); no se garantiza calidad en castellano ni en otros idiomas.
- Restricciones de licencia: licencia apache-2.0, que permite uso comercial con las obligaciones de atribucion correspondientes; no obstante, el caracter "uncensored" puede implicar riesgos de cumplimiento en entornos regulados.
- Caveat importante: los modelos GGUF ya incluyen el adaptador LoRA Writer; aplicar el adaptador independiente sobre ellos cambia el resultado.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- La evaluacion publicada es automatizada y ciega, no una evaluacion humana independiente.
- El modelo se publico con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Writer-GGUF
- Hugging Face (BF16 safetensors): https://huggingface.co/mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Writer
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Comparativas detalladas: https://huggingface.co/mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Writer-GGUF/blob/main/evaluation/comparisons.md
- Puntuaciones completas (CSV): https://huggingface.co/mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Writer-GGUF/resolve/main/evaluation/scorecard.csv?download=true
- Matriz de importancia: https://huggingface.co/mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Writer-GGUF/resolve/main/imatrix/imatrix.gguf?download=true
- Proyector de vision BF16: https://huggingface.co/mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Writer-GGUF/resolve/main/mmproj/mmproj-BF16.gguf?download=true
- Adaptador LoRA Writer: https://huggingface.co/mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Writer-GGUF/resolve/main/lora/Muse-Glimmer-1.5-30B-Humanlike-Writer-LoRA-F32.gguf?download=true
- Checksums: https://huggingface.co/mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Writer-GGUF/blob/main/SHA256SUMS
