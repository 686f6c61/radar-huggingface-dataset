# chibifire/gemma-4-12B-it-qat-q4_0-gguf

## Resumen

Gemma 4 12B it QAT Q4_0 GGUF es un espejo (mirror) del checkpoint oficial de Google DeepMind Gemma 4 12B instruction-tuned, entrenado con cuantización consciente del entrenamiento (QAT) en formato Q4_0 y distribuido como un único fichero GGUF. El repositorio, publicado por el usuario chibifire, no introduce pesos nuevos: replica los pesos upstream para ofrecer una copia fijada (pinned) que puede descargarse de forma reproducible y utilizarse directamente en runtimes GGUF como llama.cpp.

El modelo subyacente es un transformer de aproximadamente 11.900 millones de parámetros (11.907.350.576 según los safetensors reportados), ajustado para instrucciones y con soporte de entrada multimodal según la model card upstream. La innovación principal de esta variante es el QAT: el modelo se entrena de forma que mantiene su calidad cuando los pesos se almacenan a precisión Q4_0, lo que reduce el espacio en disco y la memoria necesaria en inferencia sin la degradación típica de una cuantización post-entrenamiento agresiva.

Es relevante ahora porque permite ejecutar un modelo de ~12B con calidad cercana al original en hardware de consumo y en entornos con VRAM limitada, con una licencia Apache 2.0 sujeta a los términos de la licencia Gemma 4. El repo ocupa 7,0 GB y acumula 243 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 11.907.350.576 (~11,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (QAT); el repo contiene un unico fichero GGUF Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0, sujeta a los terminos de la licencia Gemma 4 |
| Formato de pesos | GGUF (Q4_0) |
| Tamano del repo | 7,0 GB |
| Version | instruction-tuned (it) |
| Multimodalidad | mencionada en la model card upstream (entrada multimodal); detalles no disponibles |
| Fecha de creacion | 2026-09-06 |
| Ultima actualizacion | 2026-10-11 |

## Arquitectura y entrenamiento

La informacion disponible confirma que se trata de un transformer decoder-only de ~11,9B parámetros, ajustado para instrucciones (instruction-tuned) y sometido a un proceso de QAT específico para Q4_0. No se detallan en la documentación proporcionada el número de capas, la dimensión oculta, el mecanismo de atención, el volumen de tokens de entrenamiento ni la composición del dataset. Tampoco se especifica si hubo RLHF, DPO u otra fase de alineación posterior al preentrenamiento.

La innovación técnica destacable es el entrenamiento con cuantización consciente: en lugar de cuantizar a posteriori, el modelo aprende con la restricción de que sus pesos se almacenarán a 4 bits en formato Q4_0, de modo que la pérdida de calidad respecto al checkpoint en precisión completa es menor que la de una cuantización post-entrenamiento equivalente. El informe técnico de Gemma 4 (arXiv:2607.02770) es la referencia para los detalles de arquitectura y entrenamiento, pero su contenido no se incluye en la información proporcionada.

## Capacidades

- Generación de texto conversacional en modo instruction-tuned.
- Razonamiento multi-turno y seguimiento de instrucciones (chat template definido en el modelo upstream).
- Modos de razonamiento (thinking modes) según la model card upstream; no se detallan las etiquetas concretas.
- Entrada multimodal mencionada en la documentación upstream; el alcance exacto (visión, audio u otros) no está disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Ejecución local en runtimes GGUF (llama.cpp y compatibles).

## Casos de uso

- Inferencia local en portátiles y estaciones de trabajo: el fichero Q4_0 de 7,0 GB cabe en GPUs de consumo con 8 GB o más de VRAM (o en CPU con RAM suficiente), lo que permite desplegar un modelo de ~12B sin infraestructura de servidor.
- Prototipado de asistentes conversacionales: al ser instruction-tuned y con chat template upstream, sirve para construir demos de chat multi-turno en local antes de escalar a un endpoint gestionado.
- Evaluación comparativa de cuantizaciones: al ser un checkpoint QAT Q4_0, permite medir la pérdida real frente al modelo en precisión completa y decidir si Q4_0 es suficiente para una tarea concreta.
- Pipelines de CI/CD para pruebas de modelos: una copia fijada y versionada del GGUF permite reproducir resultados en tests automatizados sin depender de descargas cambiantes.
- Conversión a otros formatos: el repo se ofrece explícitamente como base para conversiones posteriores (por ejemplo, a otros niveles de cuantización GGUF o a otros runtimes), partiendo de pesos QAT en lugar de pesos post-cuantizados.
- Despliegue en entornos con conectividad limitada o requisitos de soberanía de datos: al ejecutarse íntegramente en local con llama.cpp, no requiere enviar prompts a servicios externos.
- Educación e investigación: permite estudiar el efecto del QAT en un modelo de ~12B con licencia permisiva y pesos abiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones numéricas con otros modelos; el informe técnico de Gemma 4 (arXiv:2607.02770) podría contenerlas, pero no se ha proporcionado su contenido.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF Q4_0 ocupa 7,0 GB; se recomienda al menos 8 GB de VRAM para cargar los pesos y dejar margen para el contexto y el estado de la KV cache.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080/4070 Ti (16 GB), RTX 4060 Ti 16 GB; en el entorno profesional, A100 o H100 permiten mayor contexto y throughput, aunque están sobredimensionadas para un modelo de este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM en Q4_0; con 6 GB sería necesario reducir el contexto o descargar capas a CPU.
- Opciones de despliegue: llama.cpp y runtimes compatibles con GGUF (Ollama, LM Studio, llama-cpp-python); vLLM y TGI no se confirman para este fichero GGUF en la información disponible.
- Latencia y throughput: no disponibles; dependerán del hardware, del tamaño de contexto y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 12B it QAT Q4_0 (este repo) | ~11,9B | no disponible | GGUF Q4_0 | Apache 2.0 (terminos Gemma 4) | Hugging Face, 243 descargas |
| Gemma 4 12B it (upstream, google/gemma-4-12B-it) | ~11,9B | no disponible | safetensors (precision completa) | Terminos Gemma 4 | Hugging Face, oficial |
| Coleccion Gemma 4 QAT Q4_0 (Google DeepMind) | ~11,9B | no disponible | GGUF Q4_0 | Terminos Gemma 4 | Hugging Face, oficial |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada. La diferencia principal entre este repo y el upstream es el formato (GGUF Q4_0 frente a safetensors) y el carácter de espejo no oficial del primero.

## Limitaciones y advertencias

- Es un espejo no oficial: la autoría de los pesos corresponde a Google DeepMind; el repo de chibifire solo replica el checkpoint. Conviene verificar la integridad frente al release oficial antes de usarlo en producción.
- Licencia: aunque la etiqueta del repo indica Apache 2.0, la model card remite a los términos de la licencia Gemma 4 (https://ai.google.dev/gemma/docs/gemma_4_license), que pueden imponer restricciones adicionales al uso comercial y obligan a conservar el enlace de licencia al redistribuir los pesos.
- La cuantización Q4_0, aun con QAT, puede degradar tareas sensibles a la precisión (matemáticas, código, razonamiento largo) frente al modelo en precisión completa; no se han publicado métricas que cuantifiquen esa pérdida.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan tasas de error ni evaluaciones de fidelidad.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento adecuado en castellano sin evaluación previa.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo sin consultar la documentación upstream.
- Sesgos conocidos: no documentados en la información proporcionada; deben evaluarse antes de un despliegue en producción.
- Soporte de tool calling y de agentes no confirmado; no asumir su disponibilidad sin pruebas.
- El repo solo contiene un fichero GGUF Q4_0; no hay otras cuantizaciones ni pesos en precisión completa en este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/chibifire/gemma-4-12B-it-qat-q4_0-gguf
- Modelo upstream: https://huggingface.co/google/gemma-4-12B-it
- Colección oficial Gemma 4 QAT Q4_0: https://huggingface.co/collections/google/gemma-4-qat-q4-0
- Informe técnico de Gemma 4: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
