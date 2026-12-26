# asoba/nehanda-v4.2-27B

## Resumen

Nehanda v4.2 27B es un ajuste fino (fine-tune) del modelo abliterado Huihui-Qwen3.8-27B-abliterated, desarrollado por el usuario asoba y publicado en Hugging Face el 17 de diciembre de 2026. El modelo se presenta como un transformer multimodal de tipo image-text-to-text orientado a generacion de texto conversacional y a tareas de recuperacion aumentada (RAG), con enfasis declarado en disciplina epistemica y un pipeline de entrenamiento que combina LoRA fusionado (lora-merged) con optimizacion por preferencias DPO sobre el modelo base.

Con 27.781.427.952 parametros, el modelo es un ajuste de rango medio-grande que hereda la arquitectura Qwen3.5 del linaje Qwen (identificada en los metadatos como `qwen3_5`). Su interes practico radica en que el autor afirma haber reforzado el comportamiento de "disciplina epistemica" (es decir, que el modelo reconozca incertidumbre y evite afirmar lo que no sabe) mediante DPO, lo que lo hace candidato para flujos RAG y de investigacion donde las alucinaciones son costosas. El repositorio esta sujeto a acceso restringido (gated) y su licencia declarada es Apache 2.0.

El lanzamiento es reciente (actualizado el 25 de diciembre de 2026) y cuenta con 69 descargas y 0 likes, por lo que se trata de un modelo de nicho, comunitario y sin validacion externa publicada hasta la fecha. La ausencia de resultados de benchmarks en la informacion disponible obliga a tratar sus capacidades como declarativas y no verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun tag `qwen3_5`); modalidad image-text-to-text |
| Parametros totales | 27.781.427.952 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo de 105,2 GB, pesos safetensors en precision alta) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-generation |
| Modelo base | huihui-ai/Huihui-Qwen3.8-27B-abliterated |
| Metodo de ajuste | LoRA fusionado (lora-merged) + DPO |
| Acceso | Restringido (gated), requiere aceptar condiciones |

## Arquitectura y entrenamiento

El modelo parte de Huihui-Qwen3.8-27B-abliterated, un derivado del linaje Qwen3 de 27B al que se ha aplicado la tecnica conocida como "abliteracion" (abliteration), un procedimiento de edicion de pesos que elimina o atenua direcciones asociadas a rechazos o censura, permitiendo respuestas mas abiertas. Sobre esa base, asoba aplica un ajuste con LoRA que posteriormente se fusiona en los pesos (lora-merged), seguido de una fase de optimizacion por preferencias mediante DPO (Direct Preference Optimization). El resultado es un unico conjunto de pesos safetensors que hereda la arquitectura multimodal de la familia Qwen3.5.

Los metadatos indican soporte de image-text-to-text, coherente con una arquitectura multimodal que acepta imagenes y texto como entrada. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de preferencias, ni sobre hiperparametros de DPO o del LoRA. Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o modos de razonamiento extendido; el autor etiqueta el modelo con terminos como `epistemic-discipline` y `research`, que sugieren un enfasis en comportamiento responsable mas que en innovaciones arquitectonicas.

## Capacidades

- Generacion de texto conversacional multi-turno en el pipeline `text-generation`.
- Capacidad multimodal heredada image-text-to-text: entrada de imagenes y texto (segun tags del repositorio).
- Disciplina epistemica reforzada mediante DPO: el autor declara un comportamiento orientado a reconocer incertidumbre y evitar afirmaciones no respaldadas.
- Orientado a pipelines RAG (recuperacion aumentada) y a aplicaciones de investigacion.
- Soporte de endpoints compatibles (tag `endpoints_compatible`), apto para inferencia via Text Generation Inference / vLLM.
- Soporte de tool calling, function calling o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponibles.

## Casos de uso

- **Asistente RAG para documentacion tecnica**: el enfasis declarado en disciplina epistemica permite integrar el modelo sobre una base documental y pedirle que responda solo con base en el contexto recuperado, reduciendo afirmaciones no respaldadas. Apto para portales internos de documentacion.
- **Investigacion academica y analisis de fuentes**: el tag `research` y la orientacion a "epistemic-discipline" lo hacen adecuado para tareas de resumen y comparacion de fuentes donde interesa que el modelo distinga entre lo que sabe y lo que deberia citar.
- **Analisis de imagenes documentales**: la capacidad image-text-to-text permite procesar capturas de pantalla, diagramas o imagenes de documentos acompanadas de instrucciones textuales para producir descripciones o extraer informacion.
- **Generacion de conversaciones sin filtros restrictivos**: al partir de una version abliterated del modelo base, es util en proyectos de investigacion sobre seguridad de modelos o en escenarios creativos que requieren menor tasa de rechazo.
- **Despliegue en infraestructura compatible con TGI/vLLM**: el tag `endpoints_compatible` facilita integrarlo en un endpoints de Hugging Face o en un cluster propio con vLLM para servir API compatibles con OpenAI.
- **Evaluacion comparativa de ajustes DPO**: sirve como caso de estudio de un pipeline LoRA+DLO sobre un abliterated model, replicable para otros finos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 105,2 GB en safetensors, lo que sugiere pesos en precision bf16 (27,78 mil millones de parametros x ~2 bytes = ~55,6 GB; el tamano de repo dobla esta cifra probablemente por incluir varios archivos o copias). Inferencia en bf16 requiere en torno a 60-70 GB de VRAM contando KV cache, lo que exige al menos 2 GPU de 48 GB (A6000/A100 40GB no bastan en una sola unidad).
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para bf16 en una unica tarjeta; configuraciones de 2xA6000 48 GB o 4xRTX 4090 24 GB con tensor parallelism para bf16.
- En consumer GPU: no cabe en una RTX 4090 (24 GB) sin cuantizacion a 4 bits; con cuantizacion GGUF de 4 bits el peso ronda 15-17 GB y podria caber en 24 GB, aunque no se ofrecen archivos GGUF en este repositorio.
- Opciones de despliegue: vLLM (tag `vllm`), Text Generation Inference (el tag `endpoints_compatible` lo respalda), transformers para inferencia local, y llama.cpp/Ollama si el usuario convierte los safetensors a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| asoba/nehanda-v4.2-27B | 27,78 B | No disponible | Apache 2.0 | Gated | Fine-tune LoRA+DPO sobre Huihui-Qwen3.8 abliterated |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | ~27 B | No disponible | No especificada en esta ficha | Publico | Modelo base sin ajuste DPO ni fusion LoRA adicional |
| Qwen/Qwen3-32B | 32 B | Hasta 128K (segun familia Qwen3) | Apache 2.0 | Publico | Alternativa de referencia del linaje Qwen, sin abliteracion |
| Qwen/Qwen3-14B | 14 B | Hasta 128K (segun familia Qwen3) | Apache 2.0 | Publico | Version menor, menos VRAM, sin capacidades abliteradas |

Comparativa limitada: no hay datos de rendimiento verificables para Nehanda v4.2 27B ni informacion detallada sobre el modelo base Huihui-Qwen3.8-27B-abliterated en la informacion proporcionada. Los contextos y resultados de los modelos Qwen de referencia son los publicados por Alibaba, no directamente verificados aqui.

## Limitaciones y advertencias

- No se ha publicado ningun resultado de benchmark; las capacidades son declarativas y no verificadas de forma independiente.
- El origen "abliterated" implica que el modelo presenta una reduccion de rechazos, lo que aumenta el riesgo de generar contenido inapropiado o de responder a peticiones que el modelo base rechazaria. Requiere filtros de seguridad en produccion.
- La "disciplina epistemica" reforzada por DPO es una afirmacion del autor sin validacion publica; no se ha medido su efecto real sobre la tasa de alucinaciones.
- Idiomas soportados no disponibles: no se garantiza cobertura multilingue.
- Longitud de contexto no disponible: no apto para casos que requieran ventanas largas hasta confirmacion.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede bloquear automatizaciones.
- Licencia Apache 2.0 declarada, pero la cadena de derivacion (Qwen -> Huihui abliterated -> Nehanda) puede arrastrar terminos adicionales del modelo base que conviene revisar antes de uso comercial.
- El repo ocupa 105,2 GB, lo que exige almacenamiento significativo y tiempo de descarga relevante.
- Comunidad limitada (69 descargas, 0 likes al 25 de diciembre de 2026): sin soporte, issues ni mantenimiento conocido.

## Enlaces

- Hugging Face: https://huggingface.co/asoba/nehanda-v4.2-27B
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
