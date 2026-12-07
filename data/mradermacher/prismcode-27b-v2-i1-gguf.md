# mradermacher/PrismCode-27B-v2-i1-GGUF

## Resumen
PrismCode-27B-v2-i1-GGUF es una cuantizacion en formato GGUF del modelo PrismCode-27B-v2, publicado por el usuario mradermacher. Se trata de una conversion de los pesos originales de flintglass/PrismCode-27B-v2 a multiples niveles de cuantizacion (Q2 a Q6, incluyendo variantes IQ), generadas con el metodo de imatrix (importance matrix), lo que permite ejecutar el modelo en hardware con recursos limitados mediante llama.cpp y derivados.

El modelo base cuenta con 27.320.697.856 parametros (aproximadamente 27,3 mil millones), lo que lo situa en la categoria de modelos de gran tamano orientados a tareas de codigo, a juzgar por la nomenclatura "PrismCode". El repositorio ocupa 11,3 GB e incluye un conjunto amplio de cuantizaciones, desde IQ1_S hasta Q6_K, pensadas para distintos equilibrios entre calidad y consumo de memoria.

La relevancia de esta ficha radica en que facilita el despliegue local del modelo base sin necesidad de GPU de datacenter, al ofrecer variantes cuantizadas optimizadas con imatrix. No obstante, la informacion publica disponible es muy limitada: no se especifican licencia, idiomas, arquitectura detallada ni resultados de benchmarks, por lo que muchos apartados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de 27,3B parametros, inferido del recuento; arquitectura exacta no publicada) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL (small-IQ4_NL) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones derivadas de pesos safetensors del modelo base) |

## Arquitectura y entrenamiento
No se dispone de informacion publicada sobre la arquitectura interna del modelo base PrismCode-27B-v2 (tipo de transformer, atencion, posibles componentes MoE, etc.). El recuento de parametros (27.320.697.856) confirma un modelo denso de aproximadamente 27,3B, pero no se detalla si emplea tecnicas como atencion lineal, decodificacion especulativa o modos de razonamiento extendido.

Respecto al entrenamiento, la model card del repositorio de cuantizacion no incluye datos sobre numero de tokens, composicion del dataset, fases de RLHF/DPO ni innovaciones de alineamiento. La unica informacion tecnica relevante es el proceso de cuantizacion: las variantes se generaron con imatrix (importance matrix) y el autor indica que son "weighted/imatrix quants" del modelo flintglass/PrismCode-27B-v2, con convert_type hf y quantize_version 2. El tag "nicoboss" aparece en los metadatos, pero no se explica su significado.

## Capacidades
- Generacion de texto conversacional: el tag "conversational" sugiere uso en dialogos multi-turno, aunque no se detallan capacidades especificas.
- Generacion de codigo: la nomenclatura "PrismCode" apunta a un modelo orientado a programacion, pero no hay confirmacion explicita en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso
- Despliegue local de asistente de codigo: gracias a las cuantizaciones Q4_K_M e IQ4_XS, el modelo puede ejecutarse en estaciones de trabajo con 16-24 GB de VRAM o incluso en CPU con llama.cpp, sirviendo como autocompletado y generacion de fragmentos de codigo en entornos sin conexion.
- Prototipado de chatbots conversacionales: el tag "conversational" y el formato GGUF permiten integrar el modelo en aplicaciones de chat locales mediante Ollama o llama.cpp, utiles para pruebas de concepto antes de escalar a infraestructura cloud.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece mas de 20 variantes (de IQ1_S a Q6_K), lo que permite a investigadores medir la degradacion de calidad segun el nivel de cuantizacion en tareas de codigo y dialogo.
- Generacion de codigo en pipelines de CI/CD: con una cuantizacion Q4_K_M desplegada en un servidor con GPU consumer, puede emplearse para revisiones automatizadas de parches o generacion de tests, siempre que se valide la licencia (no disponible) antes de uso comercial.
- Educacion y experimentacion: al caber en GPUs de consumo como la RTX 4090 (24 GB) en cuantizaciones Q4/Q5, es adecuado para cursos y laboratorios que ensenan inferencia de LLM sin acceso a clusters.
- Investigacion sobre cuantizacion con imatrix: las variantes IQ1/IQ2 permiten estudiar el comportamiento de modelos de 27B en regimenes de muy baja precision (1-2 bits) y su impacto en tareas de generacion de codigo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (aproximada, segun cuantizacion y 27,3B parametros):
  - IQ1_S / IQ2_XXS: en torno a 6-8 GB.
  - Q3_K_M / IQ3_M: en torno a 12-14 GB.
  - Q4_K_M / IQ4_XS: en torno a 16-18 GB.
  - Q5_K_M: en torno a 19-21 GB.
  - Q6_K: en torno a 22-24 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4/Q5/Q6; RTX 3090 (24 GB) equivalente; A100/H100 para despliegues concurrentes o contexto largo; GPUs de 12-16 GB (RTX 4080, RTX 4070 Ti) para Q3/IQ3.
- Cabe en GPU consumer: si, en cuantizaciones Q4_K_M o inferiores en tarjetas de 16-24 GB; las variantes IQ1/IQ2 pueden ejecutarse incluso en GPUs de 8 GB o en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF; el tag "endpoints_compatible" sugiere compatibilidad con endpoints tipo OpenAI en herramientas que lo soporten. vLLM y TGI no soportan GGUF de forma nativa para este formato.
- Latencia y throughput estimados: no disponibles (dependen del hardware y la cuantizacion; no se publican mediciones).

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa con alternativas de tamano similar (por ejemplo, otros modelos de codigo de 27B-34B). Se recomienda consultar el repositorio del modelo base (flintglass/PrismCode-27B-v2) para obtener referencias, pero dichos datos no se incluyen en esta ficha.

## Limitaciones y advertencias
- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base antes de cualquier despliegue en produccion.
- Idiomas no declarados: se desconoce el soporte multilingue real; no asumir calidad en castellano sin evaluacion previa.
- Riesgo de alucinacion: inherente a los modelos generativos; en tareas de codigo puede producir APIs inexistentes o fragmentos no compilables.
- Degradacion por cuantizacion: las variantes IQ1/IQ2 y Q2 pueden perder calidad notable en tareas de razonamiento y codigo; se recomienda Q4_K_M o superior para uso serio.
- Informacion de arquitectura y contexto ausente: no se puede planificar el uso con contextos largos sin conocer la ventana real del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria que respalde la calidad de las cuantizaciones.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mradermacher/PrismCode-27B-v2-i1-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismCode-27B-v2
