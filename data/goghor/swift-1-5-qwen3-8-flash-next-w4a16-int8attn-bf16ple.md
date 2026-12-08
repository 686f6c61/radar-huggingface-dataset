# Goghor/Swift-1.5-Qwen3.8-Flash-Next-W4A16-INT8Attn-BF16PLE

## Resumen

Swift-1.5-Qwen3.8-Flash-Next-W4A16-INT8Attn-BF16PLE es una cuantizacion de 4 bits del modelo multimodal Qwen/Qwen3.8-Flash-Next, publicada por el usuario Goghor. La cuantizacion se ha generado con la herramienta intel/auto-round en modo Tuning (200 iteraciones) bajo el esquema W4A16, es decir, pesos en INT4 y activaciones en 16 bits, con atencion cuantizada a INT8 y ciertas capas (PLE, MTP, indexer, expertos compartidos, capas de atencion lineal y visual) mantenidas en BF16. El resultado es un checkpoint de aproximadamente 71.100 millones de parametros que conserva la pipeline image-text-to-text del modelo original.

El modelo base Qwen3.8-Flash-Next es un modelo de lenguaje y vision de la familia Qwen, orientado a conversacion, razonamiento y comprension de imagenes. Esta ficha describe exclusivamente la version cuantizada, ya que el autor no aporta documentacion adicional sobre la arquitectura interna, el entrenamiento o los idiomas soportados del modelo original.

La relevancia de esta publicacion es practica: reduce el peso en disco y los requisitos de memoria del modelo original para facilitar su despliegue en infraestructura con menos VRAM, con una perdida de precision reportada por el autor de aproximadamente el 0,36 % de media en los cuatro benchmarks incluidos en la model card. El repositorio ocupa 174,8 GB y cuenta con 44 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 71.133.788.691 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 (pesos INT4, activaciones BF16), atencion INT8, capas seleccionadas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (license: other) |
| Formato de pesos | safetensors, libreria transformers |
| Tamano del repositorio | 174,8 GB |
| Metodo de cuantizacion | intel/auto-round, modo Tuning, 200 iteraciones |
| Capas excluidas de la cuantizacion | lm_head, embed_tokens, visual, linear_attn, self_attn, hyper_connection, mlp.gate, shared_expert, in_proj_a, in_proj_b, ple, mtp, indexer |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base Qwen3.8-Flash-Next en la documentacion proporcionada. Los tags y la lista de capas excluidas de la cuantizacion sugieren una arquitectura hibrida con componentes de atencion lineal (linear_attn, in_proj_a, in_proj_b), atencion estandar (self_attn), mecanismos de conexion hiperbólica (hyper_connection), capas de embedding posicional o de prompt (ple), prediccion multi-token (mtp), un componente indexer y un modulo visual, ademas de posibles expertos compartidos (shared_expert) que apuntarian a una topologia tipo mezcla de expertos. No obstante, estos extremos no estan confirmados por el autor.

Respecto al entrenamiento, no se han publicado datos sobre el numero de tokens, la composicion del dataset ni las etapas de alineacion (RLHF, DPO u otras) del modelo base. La unica informacion tecnica concreta es el proceso de cuantizacion: auto-round aplica un ajuste de redondeo mediante descenso de gradiente con signo (paper arXiv:2309.05516), con 200 iteraciones y un mapa de dispositivos automatico, excluyendo de la cuantizacion las capas mas sensibles a la precision (cabeza de salida, embeddings, torre visual, atenciones y expertos compartidos).

## Capacidades

- Generacion de texto conversacional en formato multi-turno.
- Procesamiento de imagenes y texto combinados (pipeline image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y dialogos con soporte visual.
- Razonamiento y respuesta a preguntas de conocimiento general, segun los benchmarks reportados (MMLU, PIQA, HellaSwag).
- Razonamiento matematico basico y de nivel escolar, segun el resultado en GSM8K.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su despliegue en infraestructuras de inferencia gestionadas.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional con soporte de imagenes: el modelo puede mantener dialogos multi-turno en los que el usuario adjunta capturas, diagramas o fotografias, y el modelo responde combinando el contenido visual con el contexto textual previo.
- Descripcion y etiquetado automatico de imagenes en catalogos: integrado en un pipeline de ingestion, el modelo genera descripciones y metadatos a partir de imagenes de producto, aprovechando su naturaleza multimodal.
- Atencion al cliente con evidencia visual: en sectores como seguros o soporte tecnico, el usuario puede enviar una foto del problema y el modelo responder con diagnostico o pasos de resolucion dentro de una conversacion.
- Analisis de documentos escaneados: extraccion de informacion de facturas, formularios o capturas mediante preguntas en lenguaje natural sobre la imagen.
- Prototipado e investigacion en entornos con VRAM limitada: al ser una version INT4, permite experimentar con un modelo de 71.000 millones de parametros en hardware mas asequible que el checkpoint BF16 original.
- Evaluacion de tecnicas de cuantizacion: sirve como referencia para comparar la degradacion de un esquema W4A16 con atencion INT8 frente al modelo en BF16 en tareas de razonamiento y conocimiento.
- Despliegue en endpoints compatibles: gracias al tag endpoints_compatible, puede servirse detras de APIs compatibles con OpenAI o similares para aplicaciones internas.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (comparacion BF16 frente a INT4):

| Benchmark | BF16 | INT4 (este modelo) |
|---|---|---|
| GSM8K | 0,9673 | 0,9682 |
| MMLU | 0,8651 | 0,8560 |
| PIQA | 0,8193 | 0,8215 |
| HellaSwag | 0,6927 | 0,6873 |
| Media | 0,8362 | 0,8332 |
| Rendimiento relativo a BF16 | - | 99,64 % |

No se han publicado resultados de benchmarks adicionales (HumanEval, MATH, tareas multimodales) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 174,8 GB en disco, por lo que la inferencia en precision completa de la cuantizacion requiere al menos unos 175-180 GB de memoria, mas el espacio para el contexto y las activaciones.
- GPU recomendadas: configuraciones multi-GPU de clase profesional, como 2x H100 80 GB, 3x A100 80 GB o 4x A100 40 GB, para alojar los pesos distribuidos. Una unica GPU de 80 GB no es suficiente para cargar el modelo completo sin tecnicas de offloading.
- GPU de consumo: no cabe en GPUs de consumo individuales (RTX 4090 24 GB, RTX 3090 24 GB). Requiere offloading a CPU o a disco, con la consiguiente penalizacion de latencia.
- Opciones de despliegue: transformers (libreria declarada), con soporte de endpoints compatibles; vLLM, llama.cpp, Ollama o TGI no estan confirmados para este checkpoint y habria que verificar la compatibilidad del esquema auto_round.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-1.5-Qwen3.8-Flash-Next-W4A16-INT8Attn-BF16PLE (este modelo) | 71,1 B | no disponible | W4A16 + INT8 attn | qwen-community-1.0 | Hugging Face, 44 descargas |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | BF16 | qwen-community-1.0 | Hugging Face |
| Otras cuantizaciones auto-round del mismo modelo | no disponible | no disponible | W4A16 | qwen-community-1.0 | no disponible |

No se dispone de informacion suficiente para comparar con modelos de la competencia en la misma categoria (mismo tamano o misma tarea); los datos de parametros, contexto y rendimiento de alternativas no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte de que el modelo puede generar contenido factualmente incorrecto y no debe usarse como fuente de informacion veraz.
- Riesgo de sesgos y de generar contenido ofensivo o inapropiado por las limitaciones del modelo preentrenado y de los datasets de ajuste.
- La cuantizacion introduce una degradacion medible: la media de los cuatro benchmarks baja de 0,8362 a 0,8332, con una caida notable en MMLU (de 0,8651 a 0,8560).
- No hay informacion sobre idiomas soportados, longitud de contexto ni capacidades de tool calling o agentes.
- La licencia qwen-community-1.0 no es una licencia de codigo abierto estandar: es necesario revisar sus terminos antes de un uso comercial.
- El autor declara que la licencia no constituye asesoria legal y recomienda consultar a un abogado antes de usar el modelo con fines comerciales.
- El modelo es una cuantizacion de terceros, no oficial de Qwen, por lo que no cuenta con el respaldo del desarrollador original.
- El repositorio tiene un numero muy bajo de descargas (44) y cero likes, lo que limita la evidencia de uso en produccion.
- Se recomienda realizar pruebas de seguridad antes de cualquier despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Goghor/Swift-1.5-Qwen3.8-Flash-Next-W4A16-INT8Attn-BF16PLE
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio de auto-round: https://github.com/intel/auto-round
- Paper de auto-round (arXiv:2309.05516): https://arxiv.org/abs/2309.05516
- Intel Neural Compressor: https://github.com/intel/neural-compressor
