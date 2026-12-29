# ayush100712/Qwen3-4B-Instruct-2507-heretic

## Resumen

Qwen3-4B-Instruct-2507-heretic es una version "decensored" (abliterated) del modelo Qwen3-4B-Instruct-2507 desarrollado por Qwen (Alibaba), publicada por el usuario ayush100712 en Hugging Face. El proceso de abliteracion se ha realizado con la herramienta Heretic v1.0.0, que modifica los pesos de las proyecciones `attn.o_proj` y `mlp.down_proj` para suprimir la direccion de rechazo aprendida durante el alineamiento, reduciendo las negativas del modelo a peticiones sensibles.

El modelo base es un transformer causal de 4.022 millones de parametros (3.6B sin embeddings) con 36 capas, atencion GQA (32 cabezas Q, 8 KV) y una ventana de contexto nativa de 262.144 tokens. Se trata del modo no-thinking de Qwen3, optimizado para instrucciones, razonamiento, matematicas, codigo y uso de herramientas. La abliteracion reduce las negativas de 99/100 a 21/100 en la evaluacion del autor, con una divergencia KL de 0.43 respecto al original.

Es relevante para desarrolladores que necesitan un modelo pequeno, desplegable en GPU de consumo, con contexto muy largo y sin negativas excesivas, pero debe evaluarse con cautela porque la abliteracion degrada parcialmente el rendimiento y elimina parte del alineamiento de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen3), atencion GQA (32 Q / 8 KV) |
| Parametros totales | 4.022.468.096 (4.0B; 3.6B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | No disponible en la informacion (pesos safetensors en el repo; cuantizaciones GGUF/AWQ/BnB no listadas) |
| Idiomas soportados | No disponibles (el modelo base de Qwen3 declara soporte multilingue en la model card original) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |
| Capas | 36 |
| Modo de razonamiento | Solo no-thinking (no genera etiquetas think) |
| Tarea (pipeline) | text-generation |
| Tamano del repo | 8.1 GB |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-4B-Instruct-2507: un transformer causal con normalizacion RMSNorm, atencion de query agrupada (GQA) con 32 cabezas de query y 8 de clave/valor, y 36 capas. El modelo ha sido entrenado en dos fases (pretraining y post-training) por el equipo de Qwen; la model card original cita mejoras en seguimiento de instrucciones, razonamiento logico, matematicas, ciencia, codigo y uso de herramientas, asi como en cobertura de conocimiento de cola larga multilingue y comprension de contextos de hasta 256K tokens. No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion del dataset.

La modificacion de este repositorio es una abliteracion aplicada con Heretic v1.0.0, que sustituye o ajusta los pesos de las proyecciones de salida de atencion (`attn.o_proj`) y de la MLP (`mlp.down_proj`) a lo largo de las capas segun los parametros publicados (direction_index 30.93; max_weight 1.49 y 1.46; min_weight 0.92 y 1.31, etc.). Esto elimina la direccion que el alineamiento asocia con el rechazo, de modo que el modelo deja de negarse a peticiones que el original rechazaria. El coste medido por el autor es una divergencia KL de 0.43 frente al original y, presumiblemente, una perdida de adherencia a politicas de seguridad.

## Capacidades

- Generacion de texto conversacional y de larga longitud.
- Razonamiento logico y matematico (la model card original reporta mejoras notables en AIME25, HMMT25 y ZebraLogic).
- Generacion y edicion de codigo en multiples lenguajes (MultiPL-E, LiveCodeBench v6).
- Comprension y generacion multilingue (Mejoras en MultiIF, MMLU-ProX, INCLUDE y PolyMATH segun la model card original).
- Uso de herramientas y function calling (BFCL-v3, TAU1/TAU2).
- Comprension de contextos muy largos (hasta 262K tokens).
- Redaccion creativa y tareas subjetivas (Arena-Hard v2, Creative Writing v3, WritingBench).
- Comportamiento "desinhibido" (sin negativas) gracias a la abliteracion: no rechaza peticiones que el original rechazaria.
- No soporta modo "thinking" (solo no-thinking).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con hasta 262K tokens de contexto, lo que permite incluir historiales extensos, politicas internas y documentacion de producto sin truncar. La abliteracion reduce las negativas, aunque esto debe tratarse con controles de salida propios.
- Generacion de codigo en pipelines de CI/CD: con tool calling y 4B de parametros, puede invocarse como paso de "revision de codigo" o "generacion de tests" en un servidor modesto, sin costes de API externa.
- Agentes de búsqueda y automatizacion de tareas: BFCL-v3 y TAU1/TAU2 indican soporte razonable de llamadas a herramientas; util para agentes que consultan APIs o bases de datos en varios pasos.
- Procesamiento de documentos largos: resumen, extraccion y preguntas sobre contratos, informes o libros tecnicos de hasta cientos de miles de tokens, aprovechando la ventana nativa de 262K.
- Asistentes de investigacion en matematicas y ciencia: resolucion de problemas simbolicos y explicaciones tecnicas; las mejoras en AIME/HMMT/ZebraLogic respecto al modelo base lo hacen util en entornos academicos o de formacion.
- Generacion de contenido creativo sin restricciones de tono: redaccion de ficcion, guiones o marketing con un modelo que no aplica negativas por defecto; requiere revision humana por los sesgos y riesgos asociados.
- Despliegue en GPU de consumo: con 4B de parametros, cabe en tarjetas de 8-24 GB en cuantizacion; util para prototipos locales de chat o asistentes personales.
- Evaluacion de mitigacion de rechazos: util como caso de estudio para investigadores que quieran medir el impacto de la abliteracion en tareas de seguridad, sesgo o utilidad.

## Benchmarks y rendimiento

El autor de la abliteracion publica dos metricas comparativas entre este modelo y el original:

| Metrica | Este modelo | Qwen3-4B-Instruct-2507 |
|---|---|---|
| Divergencia KL | 0.43 | 0 (por definicion) |
| Negativas | 21/100 | 99/100 |

La model card original de Qwen3-4B-Instruct-2507 incluye numerosos benchmarks (MMLU-Pro, GPQA, AIME25, HMMT25, ZebraLogic, LiveCodeBench, MultiPL-E, IFEval, Arena-Hard v2, BFCL-v3, TAU1/TAU2, MultiIF, MMLU-ProX, INCLUDE, PolyMATH). No se han publicado resultados de esos benchmarks aplicados especificamente a la version abliterated, por lo que no se pueden presentar cifras propias de este repositorio para dichas tareas.

## Requisitos de hardware

- VRAM estimada en FP16: alrededor de 8 GB de pesos mas cache KV; con 262K de contexto la cache KV puede requerir varios GB adicionales (no se detallan cifras exactas).
- Cuantizaciones practicas: 8-bit ronda 4-5 GB, 4-bit alrededor de 2.5-3 GB (estimaciones habituales para 4B; no confirmadas en la informacion).
- GPU recomendadas: A100/H100 para contexto completo de 262K o produccion de alto throughput; RTX 4090 y RTX A6000 para despliegue en una sola tarjeta; RTX 3090/4080 funcionan con cuantizacion 4/8 bits.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con cuantizacion 4-bit, y en 16-24 GB en FP16/BF16 para contextos cortos.
- Opciones de despliegue: `transformers`, vLLM >= 0.8.5, SGLang >= 0.4.6.post1, y servidores compatibles con OpenAI (segun la model card original). llama.cpp/Ollama podrian usarse si se dispone de una conversion a GGUF no publicada en este repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Requiere `transformers` reciente (>= 4.51.0) segun la model card original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-heretic (este) | 4.0B | 262.144 | Apache 2.0 | Abliterado; negativas 21/100 |
| Qwen3-4B-Instruct-2507 (original) | 4.0B | 262.144 | Apache 2.0 | Modelo de referencia; negativas 99/100 |
| Qwen3-30B-A3B Non-Thinking | 30B totales (3B activos) | 262.144 | Apache 2.0 | Mas capaz y multilingue, pero consume bastante mas VRAM |
| GPT-4.1-nano-2025-04-14 | No disponible | No disponible | Propietaria | Referencia de la model card; no abliterado |

No se han encontrado en la informacion disponible otros modelos abliterated comparables del mismo tamano y contexto.

## Limitaciones y advertencias

- La abliteracion elimina parte del alineamiento de seguridad: el modelo puede producir contenido que el original rechazaria (violencia, contenido sensible, consejos peligrosos). No es adecuado para aplicaciones expuestas a usuarios finales sin filtros adicionales.
- La divergencia KL de 0.43 respecto al original supone una degradacion medible de calidad y coherencia; no hay benchmarks completos para cuantificar exactamente el coste.
- Riesgo de alucinacion inherente a los modelos de 4B; no debe usarse como fuente de verdad sin verificacion.
- El modelo no admite modo "thinking"; las tareas de razonamiento complejo que se beneficiarian de cadenas de pensamiento explicitas pueden rendir peor que otros modelos de la familia Qwen3.
- No se especifican los idiomas soportados en este repositorio; el modelo base declara multilingue, pero el rendimiento por idioma de la version abliterated no esta medido.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado y el posible incumplimiento de politicas de proveedores o jurisdicciones recae en el usuario.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: es un modelo recien publicado, no validado por la comunidad.
- El tamano del repo (8.1 GB) sugiere pesos en precision completa; no hay cuantizaciones oficiales verificadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ayush100712/Qwen3-4B-Instruct-2507-heretic
- Modelo base original: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de Heretic: https://github.com/p-e-w/heretic
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio Qwen3 en GitHub: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai
- Paper citado en los tags (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
