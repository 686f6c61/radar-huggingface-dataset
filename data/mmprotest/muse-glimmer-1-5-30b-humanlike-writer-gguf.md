# mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Writer-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Humanlike-Writer es un fine-tune de 30.000 millones de parametros orientado a escritura en ingles con estilo humano, derivado del modelo base OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored y distribuido en formato GGUF por el usuario mmprotest. Resuelve el problema de generar borradores que suenen naturales y listos para enviar en contextos cotidianos de comunicacion: correos electronicos, publicaciones de LinkedIn, mensajes de Slack, ficcion breve y reescritura de textos con jerga corporativa.

El modelo se publica en cuantizaciones GGUF para ejecucion local con llama.cpp (IQ3_XXS a BF16), e incluye un proyector de vision opcional que las etiquetas del repositorio mencionan pero no detallan. Su relevancia actual radica en que ofrece un asistente de escritura afinado especificamente y con licencia Apache 2.0, ejecutable en GPU de consumo, algo poco habitual frente a modelos generalistas de mayor tamano.

La informacion disponible se limita a la model card del repo GGUF, la metadata de Hugging Face y el enlace al repo BF16 en safetensors. No hay articulos tecnicos ni resultados de benchmarks estandar publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Muse Glimmer 1.5, base OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored); detalles internos no disponibles |
| Parametros totales | 30B (indicado en el nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplicable / no disponible |
| Longitud de contexto | No disponible; el ejemplo quick start usa `-c 4096` |
| Tipos de cuantizacion | IQ3_XXS, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0, BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors BF16 en repo separado |

## Arquitectura y entrenamiento

La arquitectura interna no se documenta en la model card mas alla de nombrar la familia Muse Glimmer 1.5 y el base model OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored. Las etiquetas del repositorio mencionan distilacion, fine-tuning con LoRA y un proceso de cuantizacion con importance matrix (imatrix) para los GGUF. No se indican el numero de tokens de entrenamiento, la composicion del dataset, ni si se empleo RLHF, DPO u otra tecnica de alineacion.

La innovacion practica del release es la especializacion en "humanlike writing": el modelo esta afinado para devolver borradores finales en ingles sencillo, sin preambulos ni florituras, en lugar de explicar como hacerlo. La model card enfatiza que acepta instrucciones maal conformadas (system prompt en blanco, contexto breve con quien lee, que paso y que evitar). El proyector de vision opcional sugiere capacidad multimodal en el modelo base, aunque no se detalla su arquitectura ni su entrenamiento.

## Capacidades

- Generacion de texto en ingles orientada a borradores listos para enviar.
- Escritura de correos electronicos, mensajes de Slack, publicaciones de LinkedIn y contenido para redes sociales.
- Reescritura y parafraseado, incluida la conversion de jerga corporativa a lenguaje natural.
- Ficcion, narrativa y prosa creativa.
- Edicion y refinamiento de borradores existentes.
- Conversacion multi-turno con plantilla de chat incluida (soporte de `--jinja` en llama.cpp).
- Modo sin censura ("uncensored") heredado del modelo base.
- Vision opcional mediante un proyector BF16 separado (mencionado pero no documentado).

## Casos de uso

- Reescritura de comunicaciones corporativas: pasar un borrador con frases de marketing y obtener una version natural para LinkedIn o correo interno; el fine-tune esta entrenado explicitamente para este flujo.
- Redaccion de correos dificiles (decir que no, negociar plazos, pedir cambios): el modelo produce mensajes completos y directos como muestra el ejemplo de la fotografia de boda.
- Comunicacion interna por Slack o Teams: generar mensajes breves con condiciones y fechas claras, como en el ejemplo de la reunion de los lunes.
- Asistencia a copywriters: generar variantes de un borrador y parafrasear secciones manteniendo el tono; util como primer borrador revisable por humanos.
- Creacion de contenido para redes sociales: publicaciones para Reddit, LinkedIn o newsletters en ingles con arranque directo, apoyado por el tag `sillytavern` para integrarse en interfaces de chat creativo.
- Escritura de ficcion y storytelling en local: narrativa generada sin coste de API y sin filtros, adecuada para experimentacion creativa personal con llama.cpp.
- Redaccion asistida multiuso off-line: despliegue en un equipo con GPU de consumo para herramientas internas de edicion de textos sin salida a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares). La model card aporta unicamente una evaluacion propietaria:

| Evaluacion | Humanlike Writer | Hemmingway-1 |
|---|---|---|
| Borradores con puntuacion maxima sobre 40 briefs de email y LinkedIn (revisor automatico ciego) | 10 | 6 |
| Total de valoraciones registradas | 200 (scorecard compartido) | 200 (scorecard compartido) |

Los briefs se evaluaron con el system message "You are a helpful assistant." No se detallan la metodologia del revisor automatico ni la composicion de los briefs mas alla de ese dato.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos 30B segun cuantizacion): IQ3_XXS 11,14 GB, IQ4_XS 15,22 GB, Q4_K_M 16,94 GB, Q5_K_M 19,81 GB, Q6_K 22,87 GB, Q8_0 29,61 GB, BF16 55,73 GB. La model card advierte que hay que sumar memoria para la ventana de contexto y el runtime.
- GPU recomendadas: la model card no recomienda modelos concretos. Por tamano, un Q4_K_M cabe en GPUs de 24 GB (RTX 4090, RTX 3090), un IQ4_XS holgadamente, y BF16 exige GPUs de 80 GB (A100, H100).
- GPU de consumo: IQ3_XXS e IQ4_XS son las opciones practicas para 12-16 GB; Q4_K_M y Q5_K_M para 24 GB.
- Despliegue: llama.cpp (build b13468 o posterior con soporte Muse Glimmer 1.5), llama-server con `--jinja`, `-ngl 99` y `-c 4096` segun el ejemplo. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Notas |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Humanlike-Writer | 30B | GGUF (7 cuantizaciones) + safetensors BF16 | Apache 2.0 | Fine-tune de escritura; evaluacion propietaria frente a Hemmingway-1 |
| Hemmingway-1 | No disponible | No disponible | No disponible | Comparado en la model card: 6/40 borradores perfectos frente a 10/40 |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B | No detallado en esta ficha | No disponible | Modelo base del fine-tune |

La model card no aporta mas datos sobre modelos comparables.

## Limitaciones y advertencias

- Solo soporta ingles (`language: en`); no se garantiza calidad en castellano ni en otros idiomas.
- La longitud de contexto real no esta documentada; el ejemplo usa 4096 tokens, por lo que ventanas largas no estan verificadas.
- La variante "uncensored" heredada del base model puede generar contenido sensible sin filtros; requiere politicas de uso y revision humana en produccion.
- Riesgo de alucinacion en hechos y datos concretos: el modelo esta optimizado para estilo, no para exactitud factual, y no se han publicado benchmarks que midan esto.
- La evaluacion presentada es propietaria, con revisor automatico ciego sobre 40 briefs y solo 200 valoraciones compartidas; no es comparable con benchmarks academicos.
- El recuento de parametros de 30B procede del nombre del modelo y no esta verificado.
- El proyector de vision es opcional y no hay documentacion sobre su calidad o requisitos.
- El repo ocupa 176,1 GB en total; descargar solo el GGUF necesario ahorra espacio.
- No hay soporte documentado de tool calling, function calling ni uso agente; la model card no lo menciona.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Writer-GGUF
- Hugging Face (BF16 safetensors): https://huggingface.co/mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Writer
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Comparativas lado a lado: https://huggingface.co/mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Writer-GGUF/blob/main/evaluation/comparisons.md
- Scorecard de evaluacion (CSV): https://huggingface.co/mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Writer-GGUF/resolve/main/evaluation/scorecard.csv?download=true
- Importance matrix: https://huggingface.co/mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Writer-GGUF/resolve/main/imatrix/imatrix.gguf?download=true
