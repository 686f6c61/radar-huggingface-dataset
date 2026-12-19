# IFM/K2-Horizon-MoVA-36B-A4B-GGUF

## Resumen

K2-Horizon-MoVA-36B-A4B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por IFM, con 36.2B parámetros totales (37.4B incluyendo embeddings de entrada y LM head) y aproximadamente 4B parámetros activos por token. Emplea una innovación de atención denominada Mixture-of-Values attention (MoVA) y una ventana de contexto nativa de 524.288 tokens (512K), extendida durante la fase de midtraining.

El modelo se distribuye en este repositorio en formato GGUF para su uso con llama.cpp, con múltiples variantes de cuantización (BF16, Q8_0, Q6_K, Q5_K_M, Q5_0 y Q4_K_M). Su relevancia radica en combinar un coste de inferencia propio de un modelo de 4B activos con resultados que, según la model card, superan a modelos densos de unos 30B y a MoE de hasta 15 veces su tamaño total en benchmarks de razonamiento y agentes. La licencia es Apache 2.0 y el entrenamiento, los datos y el código se publican de forma abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con Mixture-of-Values attention (MoVA) |
| Parametros totales | 36,2B (sin embeddings ni LM head); 37,4B con ellos |
| Parametros activos | ~4B por token |
| Longitud de contexto | 524.288 tokens (512K) nativos |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q5_0, Q4_K_M |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base está en IFM/K2-Horizon-MoVA-36B-A4B |

## Arquitectura y entrenamiento

El modelo es un transformer disperso de tipo MoE: almacena 36,2B parámetros pero solo activa aproximadamente 4B por token, lo que reduce el coste computacional por paso de decodificación. La innovación principal es MoVA (Mixture-of-Values attention), un mecanismo de atención que mezcla valores en lugar de (o además de) las claves y consultas habituales; la model card no detalla más el mecanismo. Los datos de entrenamiento provienen de los conjuntos IFM/TxT360-v2, IFM/Code-Reasoning, IFM/Math-Reasoning y IFM/Pretrain-Behaviors, con un énfasis declarado en razonamiento, código y comportamientos de pretraining.

El contexto nativo es de 524.288 tokens y se extendió a 512K durante el midtraining; todos los checkpoints posteriores al final del midtraining lo soportan. IFM indica que publicará checkpoints intermedios, los datos de entrenamiento y el código de entrenamiento (colección de datos en Hugging Face y repositorio DATA_NAVIGATOR en GitHub). No se especifica en la información disponible el número total de tokens de entrenamiento ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat compatible con llama.cpp.
- Razonamiento y resolución de problemas, con resultados destacados en benchmarks de razonamiento según la model card.
- Generación y razonamiento sobre código (dataset Code-Reasoning).
- Razonamiento matemático (dataset Math-Reasoning).
- Capacidades agénticas y de razonamiento multi-paso, evaluadas en benchmarks de agentes.
- Contexto largo de hasta 512K tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Compatible con endpoints de inferencia (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles; el pipeline es text-generation.
- Etiquetas think / modo de razonamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Análisis de repositorios y documentos extensos: con 512K tokens de contexto, el modelo puede ingerir codebases completos o informes largos en una sola pasada y responder preguntas sobre ellos sin fragmentación.
- Asistentes de programación en producción: su entrenamiento en Code-Reasoning y su bajo coste por token (4B activos) lo hacen adecuado para autocompletado, revisión de código y generación de tests integrados en pipelines de CI/CD.
- Atención al cliente automatizada: la ventana de 512K permite mantener historiales multi-turno muy largos y consultar bases de conocimiento extensas en el mismo contexto.
- Agentes autónomos multi-paso: el modelo está evaluado en benchmarks agénticos y puede encadenar razonamiento y acciones en tareas de planificación; conviene verificar el soporte de tool calling en la implementación concreta.
- Razonamiento matemático y tutoría: el entrenamiento específico en Math-Reasoning permite resolver problemas paso a paso y explicar el procedimiento.
- Despliegue en hardware limitado: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en GPUs de consumo o servidores modestos, manteniendo un rendimiento cercano al modelo denso de 30B según la model card.
- Investigación sobre entrenamiento: al publicarse checkpoints intermedios, datos y código, es útil para estudiar la evolución de capacidades a lo largo del entrenamiento.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa con modelos open-weight (Nemotron 3 Ultra, Nemotron 3 Super, G9v3-39A5B, Qwen3.6-35B-A3B, Muse Glimmer-30B, Gemma 4 31B-it) y modelos cerrados, pero en la información proporcionada la tabla aparece truncada y no se incluyen los valores numéricos de los benchmarks. Por tanto:

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card afirma que el modelo obtiene resultados de clase frontier en benchmarks de agentes y razonamiento, superando a modelos densos de ~30B y a MoE de hasta 15 veces su tamaño total, y compitiendo con modelos cerrados frontier, pero sin cifras verificables en el material disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantización. Con 37,4B parámetros, BF16 requiere aproximadamente 75 GB; Q8_0 unos 40 GB; Q6_K unos 31 GB; Q5_K_M unos 26 GB; Q4_K_M unos 22-23 GB (estimaciones basadas en el tamaño de parámetros; no confirmadas en la información disponible).
- GPU recomendadas: H100 o A100 de 80 GB para BF16/Q8_0; A100 40 GB o L40S para Q6_K/Q5_K_M; dos RTX 4090 (24 GB cada una) o una RTX 5090 para Q4_K_M.
- Cabe en GPU de consumo: sí, en cuantizaciones Q4_K_M/Q5_K_M con GPUs de 24 GB o más (RTX 4090, RTX 3090), aunque el contexto de 512K exige memoria adicional para la caché KV.
- Opciones de despliegue: llama.cpp (requiere la versión con soporte de arquitectura K2 Horizon, integrado en el release b11454 o posterior); el modelo base puede servirse con otros motores compatibles con safetensors, no detallados en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El coste por token es el de un modelo de ~4B activos, lo que sugiere throughput alto, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| K2-Horizon-MoVA-36B-A4B | 36,2B (37,4B con embeddings) | ~4B | 512K | Apache 2.0 | GGUF y safetensors en Hugging Face |
| Qwen3.6-35B-A3B | 35B (según nombre) | ~3B (según nombre) | no disponible | no disponible | citado en la model card |
| G9v3-39A5B | 39B (según nombre) | ~5B (según nombre) | no disponible | no disponible | citado en la model card |
| Nemotron 3 Super | 120B | no disponible | no disponible | no disponible | citado en la model card |
| Muse Glimmer-30B | 30B | denso (según nombre) | no disponible | no disponible | citado en la model card |
| Gemma 4 31B-it | 31B | denso (según nombre) | no disponible | no disponible | citado en la model card |

Los datos de contexto, licencia y disponibilidad de los modelos comparables no aparecen en la información proporcionada; solo se conocen sus nombres y tamaños tal como figuran en la tabla de la model card.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de inglés (en); el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; como todo modelo entrenado con datos web, es probable que herede sesgos de sus datasets (TxT360-v2 y otros), pero no hay análisis publicado.
- Riesgo de alucinación: no se han publicado tasas de alucinación; en tareas de razonamiento y agentes conviene validar las salidas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales.
- Requisito de versión de llama.cpp: los GGUF requieren una versión con soporte de la arquitectura K2 Horizon (release b11454 o posterior); versiones anteriores fallarán al cargar el modelo.
- Contexto largo: aunque el contexto nativo es de 512K, el uso efectivo de ventanas tan grandes depende de la memoria disponible para la caché KV y de la calidad de atención a larga distancia, no evaluada en la información disponible.
- Tool calling y modo de razonamiento: no se confirma su soporte en la información proporcionada; verificar antes de usarlo en pipelines agénticos.
- Checkpoints intermedios y datos de entrenamiento: anunciados pero no necesariamente publicados en el momento de la consulta; la reproducibilidad completa depende de su disponibilidad.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B-GGUF
- Modelo base: https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B
- Colección de datos de entrenamiento: https://huggingface.co/collections/IFM/k2-horizon-training-data
- Repositorio DATA_NAVIGATOR: https://github.com/ifm-ai/DATA_NAVIGATOR
- Release de llama.cpp con soporte K2 Horizon (b11454): https://github.com/ggml-org/llama.cpp/releases?page=5#release-b11454
- Paper (arXiv:2611.21003): https://arxiv.org/abs/2611.21003
