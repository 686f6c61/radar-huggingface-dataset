# chenyumo/moziAI-35B-Qwen3.6-A3B-Ornith

## Resumen

MoziAier-35B-V3.9 es un modelo de lenguaje multimodal de tipo Mixture of Experts (MoE) desarrollado por el equipo MoziAier, publicado en Hugging Face bajo el identificador `chenyumo/moziAI-35B-Qwen3.6-A3B-Ornith`. Con 34.660.610.688 parámetros totales y una arquitectura basada en Qwen3.6-35B-A3B (heredada de Occamy-1.0-35B-A3B), el modelo está orientado a tareas de dominio financiero, razonamiento multi-paso y flujos agénticos de larga duración. Su propuesta principal es ofrecer capacidades de contexto largo (256K tokens) en hardware de consumo, gracias a una cuantización híbrida propia denominada MoziSmartBit.

La versión V3.9, publicada el 23 de noviembre de 2026, introduce tres cambios relevantes respecto a la V3.8: un cambio de modelo base (de Ornith-1.5 a Occamy-1.0), una mejora sustancial en tareas de horizonte largo con contexto de clase 250K, y una reducción del tamaño del archivo cuantizado hasta 13,95 GB (frente a los 21-22 GB de un Q4_K_M típico para el mismo tamaño de modelo). El modelo se distribuye principalmente en formato GGUF para llama.cpp y es compatible con clientes como LM Studio, Ollama y Jan.

El modelo declara soporte de visión mediante un archivo mmproj separado, tool calling, modo de razonamiento estructurado en siete dimensiones y un mecanismo de auto-verificación denominado LOOP. Su licencia se etiqueta como "other" pero la model card indica que es libre para uso comercial. Los idiomas declarados oficialmente son chino e inglés, aunque hereda el soporte multilingüe de la base Qwen3.6.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3.6-35B-A3B / Occamy-1.0-35B-A3B) |
| Parametros totales | 34.660.610.688 (35B) |
| Parametros activos | no disponible (MoE, número exacto de expertos activos no especificado) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | MoziSmartBit híbrida (IQ3_XXS en capas de expertos + imatrix occamy); PPL 8,3044 (+0,47% vs BF16) |
| Idiomas soportados | zh, en (declarados); hereda 201 idiomas y dialectos de la base Qwen3.6 según la model card |
| Licencia | other (la model card indica "free for commercial use") |
| Formato de pesos | GGUF (llama.cpp); mmproj Q8_0 para visión |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts basada en Qwen3.6-35B-A3B, con un total de 34.660 millones de parámetros. La model card no detalla el número de expertos, el número de parámetros activos por token ni la composición exacta del dataset de entrenamiento. Se indica que el modelo parte de Occamy-1.0-35B-A3B y se combina con la metodología de entrenamiento propia del equipo MoziAier, que incluye un marco de razonamiento en siete dimensiones y un mecanismo agéntico denominado LOOP para auto-verificación de tareas complejas.

La innovación técnica más destacable es la cuantización híbrida MoziSmartBit, que aplica IQ3_XXS a las capas de expertos junto con una imatrix específica (occamy), logrando un archivo de 13,95 GB con una degradación de perplejidad de solo +0,47% respecto a BF16. El modelo no incluye cabeza MTP, por lo que la decodificación especulativa no está soportada y debe permanecer desactivada. No se especifican en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del corpus ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso con contexto de hasta 256K tokens.
- Razonamiento financiero: Q&A financiero, codificación de estrategias cuantitativas y análisis de documentos del dominio.
- Tool calling / function calling, con formato de llamada a herramientas integrado en la plantilla de chat.
- Capacidades agénticas y de horizonte largo: ejecución estable de decenas de llamadas a herramientas y trabajo de ingeniería multi-archivo.
- Visión: lectura de capturas de pantalla locales y gráficos mediante el archivo mmproj Q8_0.
- Razonamiento estructurado en siete dimensiones con mecanismo LOOP de auto-verificación.
- Multilingüe: chino e inglés con comprensión excelente según la model card; herencia de 201 idiomas de la base Qwen3.6.
- Modo "uncensored" declarado en las etiquetas del repositorio.
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Análisis financiero documental: el modelo puede procesar informes anuales, estados financieros y transcripciones de resultados con contexto de 256K tokens, manteniendo coherencia entre documentos largos y permitiendo Q&A sobre ellos en una sola pasada.
- Codificación de estrategias cuantitativas: generación y revisión de código de backtesting y señales financieras, aprovechando el soporte de tool calling para integrarse con APIs de datos de mercado.
- Agentes de larga duración: ejecución de flujos con decenas de llamadas a herramientas (consulta de APIs, escritura de archivos, verificación de resultados) gracias a la estabilidad en contexto de clase 250K y al mecanismo LOOP de auto-verificación.
- Atención al cliente especializada en finanzas: conversaciones multi-turno con contexto extenso que permiten recordar el historial completo de la interacción y consultar documentación interna mediante tool calling.
- Análisis de gráficos y capturas: extracción de información de charts financieros o capturas de pantalla de terminales de trading mediante el módulo de visión, útil en pipelines de informes automatizados.
- Asistente de ingeniería multi-archivo: revisión y modificación de bases de código repartidas en varios ficheros, donde el contexto largo evita perder referencias cruzadas entre módulos.
- Despliegue local en hardware de consumo: investigación y prototipado en estaciones de trabajo con GPU de 12-16 GB, ejecutando el modelo cuantizado con offload parcial a RAM del sistema.

## Benchmarks y rendimiento

La model card menciona una sección de evaluación basada en el baseline de Occamy-1.0 e indica que se cubren MMLU, GSM8K y HumanEval, pero los resultados numéricos no están incluidos en la información proporcionada (la tabla aparece truncada). El único dato cuantitativo disponible es la perplejidad de la cuantización: PPL 8,3044, un +0,47% respecto a BF16.

| Metrica | Resultado |
|---|---|
| Perplejidad (IQ3_XXS híbrida) | 8,3044 (+0,47% vs BF16) |
| MMLU | no disponible |
| GSM8K | no disponible |
| HumanEval | no disponible |

No se han publicado resultados de benchmarks completos en la información disponible.

## Requisitos de hardware

- VRAM mínima: 8 GB, con offload de capas a RAM del sistema (funciona, pero más lento).
- VRAM recomendada: 12 GB para contexto de 64K-128K con KV cache q4_0; 16 GB para contexto completo de 250K (~15,5 GB medidos, al límite); 24 GB o más para 256K con visión de forma holgada.
- Presets de contexto según VRAM: 8 GB → 16K-32K; 12 GB → 64K-128K; 16 GB → 192K (recomendado, ~0,4 GB de margen) o 250K (al límite); 24 GB+ → 256K + visión.
- El KV cache debe ser q4_0; con q8_0 no cabe en una GPU de 16 GB.
- Flash attention debe estar activado; decodificación especulativa debe estar desactivada (no hay cabeza MTP).
- Opciones de despliegue: llama.cpp (llama-server), Ollama (mediante Modelfile), LM Studio, Jan. No se mencionan vLLM ni TGI para este formato GGUF.
- Tamaño en disco: 13,95 GB el archivo principal + 0,61 GB el mmproj de visión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion tipica | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoziAier-35B-V3.9 (este) | 35B MoE (34,66B) | 256K | MoziSmartBit IQ3_XXS híbrida, 13,95 GB | other (uso comercial según model card) | GGUF en HF |
| Q4_K_M equivalente del mismo 35B MoE | 35B MoE | 256K | Q4_K_M, ~21-22 GB | depende de la base | GGUF |
| Ornith-1.5-35B-A3B (base anterior de V3.8) | 35B MoE | no disponible | no disponible | no disponible | HF |
| Occamy-1.0-35B-A3B (base actual) | 35B MoE | no disponible | no disponible | no disponible | HF |

La comparación más directa que aporta la propia model card es frente a una cuantización Q4_K_M estándar del mismo modelo de 35B MoE: MoziSmartBit reduce el espacio en disco de 21-22 GB a 13,95 GB (ahorro de 8-9 GB) con una pérdida de perplejidad del +0,47%. No se dispone de comparativas de rendimiento frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La licencia se etiqueta como "other"; aunque la model card afirma que es libre para uso comercial, conviene revisar los términos exactos antes de un despliegue en producción.
- El modelo está marcado como "uncensored", lo que implica menores salvaguardas de contenido y mayor riesgo en aplicaciones orientadas al público general.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de factualidad en la información disponible.
- Idiomas oficialmente declarados: chino e inglés. Aunque se heredan 201 idiomas de la base, el rendimiento en castellano no está verificado.
- La plantilla de chat debe configurarse explícitamente en clientes como LM Studio, Ollama o Jan; ignorarla puede producir marcadores de rol incorrectos o formato de tool calling erróneo.
- El KV cache debe ser q4_0; usar q8_0 rompe el ajuste en GPUs de 16 GB.
- La decodificación especulativa no está soportada y debe desactivarse.
- El contexto de 250K en 16 GB VRAM está al límite (~15,5 GB); requiere pruebas propias antes de confiar en él en producción.
- El modelo base cambió respecto a V3.8, por lo que los resultados de evaluaciones anteriores no son directamente comparables.
- No se detallan sesgos conocidos ni composición del dataset de entrenamiento, lo que dificulta evaluar riesgos específicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chenyumo/moziAI-35B-Qwen3.6-A3B-Ornith
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- README en chino simplificado: README.zh.md (referenciado en la model card)
- README en chino tradicional: V3.9/README.zh-hant.md
- README en japonés: V3.9/README.ja.md
- README en coreano: V3.9/README.ko.md
- README en hindi: V3.9/README.hi.md
- README en alemán: V3.9/README.de.md
- README en francés: V3.9/README.fr.md
- README en neerlandés: V3.9/README.nl.md
- README en italiano: V3.9/README.it.md
- README en ruso: V3.9/README.ru.md
- Plantilla de chat: MoziAier-35B-V3.9-chat-template.jinja (incluida en el repositorio)
- Paper, blog o demo oficial: no disponible en la información proporcionada
