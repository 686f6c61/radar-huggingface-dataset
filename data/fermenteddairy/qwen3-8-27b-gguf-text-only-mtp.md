# fermentedDairy/Qwen3.8-27B-GGUF-Text-Only-MTP

## Resumen

Qwen3.8-27B es un modelo de lenguaje causal denso de 27.000 millones de parametros desarrollado por el equipo Qwen (Alibaba), presentado como la generacion mas capaz de la familia open-model Qwen hasta la fecha. Se construye sobre la base arquitectonica de Qwen3.5 y anade mejoras en programacion, trabajo profesional, investigacion y tareas agenticas de largo horizonte. Es un modelo nativo de vision-lenguaje (comprende imagenes y videos) con control flexible del modo de razonamiento.

La ficha que nos ocupa, `fermentedDairy/Qwen3.8-27B-GGUF-Text-Only-MTP`, es una cuantizacion GGUF derivada del modelo base `Qwen/Qwen3.8-27B`, publicada por un tercero (fermentedDairy) usando la metodologia de cuantizacion dinamica de Unsloth (Dynamic 3.1) con ficheros imatrix. La variante es "Text-Only" (se descarta la parte de vision) y conserva el cabezal MTP (Multi-Token Prediction) entrenado en el modelo original, lo que permite decodificacion especulativa.

Su relevancia actual radica en que ofrece un modelo de 27B con ventana de contexto nativa de 262.144 tokens (extensible hasta 1.000.000), arquitectura hibrida con atencion lineal (Gated DeltaNet) y atencion completa (Gated Attention), y un formato GGUF optimizado para ejecucion local en GPU de consumo y servidores con llama.cpp/Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: 16 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)), con MTP |
| Parametros totales | 27.320.697.856 (27B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.000.000 |
| Tipos de cuantizacion | GGUF (Dynamic 3.1 de Unsloth, con imatrix); niveles concretos no disponibles en la informacion |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 480,4 GB con multiples ficheros) |

Otros datos tecnicos del modelo base: dimension oculta 5120, 64 capas, embedding de tokens 248.320 (padded), FFN con dimension intermedia 17.408, Gated DeltaNet con 48 cabezas lineales para V y 16 para QK (dimension 128), Gated Attention con 24 cabezas Q y 4 KV (dimension 256, RoPE 64).

## Arquitectura y entrenamiento

Qwen3.8-27B emplea una arquitectura hibrida que combina capas de atencion lineal (Gated DeltaNet) con capas de atencion completa (Gated Attention) en un patron de 3:1 repetido 16 veces. Esta disposicion reduce el coste computacional en contextos largos manteniendo la capacidad de recuperacion de informacion de la atencion estandar. Incluye un cabezal MTP (Multi-Token Prediction) entrenado con multiples pasos, que habilita decodificacion especulativa y mejora el throughput de generacion.

El modelo pasa por fases de pre-entrenamiento y post-entrenamiento (la model card no detalla numero de tokens, composicion del dataset ni si se uso RLHF o DPO). Dispone de un codificador de vision nativo para imagenes y videos, aunque esta cuantizacion concreta es text-only y omite esa parte. El control de razonamiento es flexible: el modo thinking esta activado por defecto, puede desactivarse por peticion, la profundidad se ajusta con `reasoning_effort` y el contexto de razonamiento historico se conserva con `preserve_thinking`.

## Capacidades

- Generacion de texto, razonamiento y matematicas con modo thinking configurable (etiquetas think).
- Programacion y tareas de ingenieria de software (la model card cita mejoras en coding y benchmarks como Terminal Bench, DeepSWE y LiveCodeBench para la cuantizacion Dynamic 3.1).
- Planificacion autonoma y ejecucion de tareas agenticas de largo horizonte, con manejo de feedback del entorno.
- Soporte de tool calling / function calling y compatibilidad con harnesses y herramientas de desarrollo populares.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision-lenguaje nativa en el modelo base (imagenes y videos, incluidos diagramas STEM, documentos y videos de hasta una hora), NO incluida en esta variante text-only.
- Decodificacion especulativa mediante el cabezal MTP entrenado.
- Contexto ultra-largo de 262.144 tokens (hasta 1.000.000 extensible), adecuado para tareas de horizonte largo.

## Casos de uso

- Agentes autonomos de largo horizonte: el modelo puede planificar y ejecutar tareas multi-paso con feedback del entorno, con hasta 262.144 tokens de razonamiento y 131.072 de respuesta final, lo que permite completar flujos complejos sin truncar el contexto.
- Asistentes de programacion en produccion: integrable en pipelines de CI/CD y editores mediante tool calling; la cuantizacion GGUF permite desplegarlo en servidores propios con llama.cpp u Ollama.
- Analisis de documentacion tecnica extensa: la ventana de 262K tokens permite procesar manuales, bases de codigo o expedientes completos en una sola pasada sin troceado agresivo.
- Atencion al cliente automatizada multi-turno: conversaciones largas con historial completo gracias al contexto extendido y al control de `presence_penalty` para evitar repeticiones.
- Generacion de codigo y revision en local: la variante text-only y GGUF permite ejecutar el modelo en estaciones de trabajo con GPU de consumo, sin depender de la nube.
- Investigacion y sintesis profesional: redaccion de informes, resumenes de literatura y analisis de datos textuales con profundidad de razonamiento ajustable por peticion.
- Evaluacion de modelos y benchmarking interno: al ser un GGUF con imatrix y MTP, es util para comparar tecnicas de cuantizacion (Dynamic 3.1 frente a otras) en entornos reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks especificos de esta cuantizacion en la informacion disponible. La model card menciona cualitativamente que la cuantizacion Dynamic 3.1 de Unsloth logra "5-10% mas de precision media que otros quants frontier" y cita los benchmarks Terminal Bench, DeepSWE y LiveCodeBench, pero sin cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repo GGUF ocupa 480,4 GB en total (suma de todas las cuantizaciones). Para un modelo denso de 27B, las cuantizaciones Q4 rondarian ~16-18 GB y Q8 ~29 GB, pero no se confirman niveles concretos en la informacion.
- GPU recomendadas: no disponible en la informacion; por tamano, cabe en RTX 4090 (24 GB) en cuantizacion 4-bit y en A100/H100 para cuantizaciones mayores o contextos largos.
- Cabe en GPU de consumo: previsiblemente si en cuantizaciones 4-bit (RTX 3090/4090), aunque no se confirma en la informacion.
- Opciones de despliegue: llama.cpp, Ollama, y frameworks compatibles con GGUF; la model card enlaza a Unsloth Desktop y a la guia de ejecucion de Qwen3.8.
- Latencia y throughput: no disponibles; el cabezal MTP habilita decodificacion especulativa que reduce la latencia de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B (esta cuantizacion, text-only) | 27B | 262K (ext. 1M) | Apache 2.0 | GGUF en HF | Sin vision, con MTP |
| Qwen/Qwen3.8-27B (base) | 27B | 262K (ext. 1M) | Apache 2.0 | Pesos completos en HF | Incluye vision-lenguaje |
| Qwen3.5 (familia anterior) | no disponible | no disponible | Apache 2.0 | HF | Generacion previa, base arquitectonica de Qwen3.8 |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Es una cuantizacion de terceros (fermentedDairy), no oficial de Qwen; la fidelidad respecto al modelo base depende de la metodologia de cuantizacion y no esta verificada en la informacion.
- Variante text-only: no soporta imagenes ni videos, a diferencia del modelo base.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se documentan tasas en la informacion.
- Sesgos conocidos: no disponibles en la informacion.
- Idiomas soportados: no disponibles; la model card advierte que un `presence_penalty` alto puede provocar mezcla de idiomas y ligera perdida de rendimiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de la cuantizacion.
- En produccion, el modo thinking por defecto consume muchos tokens de razonamiento; se recomienda configurar limites separados (262.144 para razonamiento y 131.072 para respuesta final) y desactivar thinking por peticion cuando no sea necesario.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del artefacto.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/fermentedDairy/Qwen3.8-27B-GGUF-Text-Only-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Guia de ejecucion de Qwen3.8 (Unsloth): https://unsloth.ai/docs/models/qwen3.8
- Cuantizaciones dinamicas Unsloth: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Repositorio Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Unsloth Desktop: https://unsloth.ai/docs/new/desktop
- Discord de Unsloth: https://discord.gg/unsloth
