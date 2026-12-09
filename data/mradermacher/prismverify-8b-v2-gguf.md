# mradermacher/PrismVerify-8B-v2-GGUF

## Resumen

PrismVerify-8B-v2 es un modelo de lenguaje especializado en deteccion de alucinaciones y verificacion de groundedness (anclaje factual) en pipelines de generacion aumentada por recuperacion (RAG). Lo desarrolla flintglass y esta construido sobre una base Qwen3 de 8.190.735.360 parametros, afinado mediante tecnicas de aprendizaje por refuerzo con retroalimentacion verificable (RLVR) y optimizacion GRPO. Su proposito es evaluar si una respuesta generada esta respaldada por el contexto recuperado, una tarea critica para desplegar sistemas RAG en produccion con garantias de fiabilidad.

La version aqui descrita es una cuantizacion estatica en formato GGUF realizada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El repositorio incluye 11 variantes de cuantizacion desde Q2_K (3,4 GB) hasta f16 (16,5 GB), lo que facilita el despliegue en escenarios con restricciones de VRAM.

El modelo se distribuye bajo licencia Apache 2.0, esta orientado al idioma ingles y se publica con acceso abierto. Es relevante ahora porque la verificacion automatica de respuestas en sistemas RAG es uno de los cuellos de botella principales para llevar asistentes basados en recuperacion a entornos productivos con requisitos de trazabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3, afinado con RLVR/GRPO) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura transformer Qwen3 de aproximadamente 8.200 millones de parametros. Sobre esa base, el autor aplico un proceso de aprendizaje por refuerzo con retroalimentacion verificable (RLVR) optimizado mediante GRPO, una variante de optimizacion de politica que prescinde del modelo critico y emplea senales de recompensa verificables. Este enfoque esta disenado especificamente para tareas de verificacion factual, donde la recompensa puede computarse de forma objetiva a partir de la correspondencia entre la respuesta y el contexto de referencia.

Los datos de entrenamiento provienen de dos corpus propietarios del autor: flintglass/PrismVerify-Corpus y flintglass/PrismVerify-Hard-Corpus. El segundo sugiere la inclusion de ejemplos de dificultad elevada, probablemente casos con contextos ambiguos o contradicciones. No se dispone de informacion publica sobre el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni la existencia de fases adicionales de RLHF o DPO. La cuantizacion ha sido realizada por mradermacher con la version 2 del proceso de cuantizacion y tensiones de salida cuantizadas.

## Capacidades

- Verificacion de groundedness: evalua si una respuesta generada esta respaldada por el contexto recuperado en un pipeline RAG.
- Deteccion de alucinaciones: identifica afirmaciones no sustentadas por las fuentes proporcionadas.
- Fact-checking automatizado: comprobacion de afirmaciones contra documentos de referencia.
- Razonamiento multi-paso orientado a verificacion, entrenado mediante RLVR.
- Generacion de texto conversacional (formato chat).
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible).
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito con etiquetas think en la informacion disponible.

## Casos de uso

- Verificacion en pipelines RAG de atencion al cliente: el modelo recibe la respuesta generada y el contexto recuperado, y emite un juicio de groundedness que permite bloquear o marcar respuestas no sustentadas antes de mostrarlas al usuario.
- Filtrado de alucinaciones en asistentes documentales: integrado como etapa de post-procesado, descarta afirmaciones que no aparecen en los documentos fuente, reduciendo el riesgo de informacion erronea en entornos legales o medicos.
- Evaluacion automatica de calidad en despliegues de LLM: actua como juez de fidelidad en sistemas de evaluacion continua, sustituyendo revision manual en lotes de gran volumen.
- Moderacion de contenido factual en plataformas editoriales: comprueba articulos o resumenes generados automaticamente contra las fuentes citadas antes de su publicacion.
- Auditoria de respuestas en asistentes de codigo o documentacion tecnica: verifica que las explicaciones generadas coinciden con la documentacion de referencia recuperada.
- Investigacion en NLP sobre alucinaciones: sirve como modelo de referencia para experimentos de deteccion de groundedness y como baseline en estudios comparativos, gracias a su licencia Apache 2.0 y a su disponibilidad en GGUF para ejecucion local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): Q2_K ~3,4 GB; Q4_K_M ~5,1 GB; Q6_K ~6,8 GB; Q8_0 ~8,8 GB; f16 ~16,5 GB. Anadir margen para el contexto KV cache.
- GPU recomendadas: RTX 3060 12 GB o superior para cuantizaciones Q4/Q5; RTX 4090 para Q8_0 o f16 con contexto amplio; A100/H100 para despliegues de alta concurrencia con f16.
- Cabe en GPU de consumo: si, desde 6-8 GB de VRAM con cuantizaciones Q4_K_S o Q4_K_M; Q8_0 requiere ~10-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| PrismVerify-8B-v2 (este) | 8,19 B | no disponible | Verificacion de groundedness / deteccion de alucinaciones | Apache 2.0 | GGUF, safetensors |
| Qwen3-8B (base) | ~8 B | no disponible | LLM generalista | Apache 2.0 | safetensors, GGUF |
| Modelos jueces de groundedness genericos | no disponible | no disponible | Verificacion factual | variable | variable |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La comparativa se limita a parametros, licencia y formato de distribucion.

## Limitaciones y advertencias

- Idioma: el modelo esta entrenado y orientado exclusivamente al ingles; su rendimiento en castellano u otros idiomas no esta garantizado.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; al derivar de Qwen3, puede heredar sesgos del modelo base y de los corpus de entrenamiento.
- Alucinacion: aunque el modelo esta disenado para detectarla, sigue siendo un LLM generativo y puede producir juicios erroneos, especialmente con contextos ambiguos o contradictorios.
- Contexto: la longitud de contexto no esta especificada; no se recomienda asumir ventanas largas sin verificacion empirica.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios especificos.
- Produccion: conviene calibrar el umbral de decision del modelo con datos propios y combinarlo con heuristicas adicionales; no debe usarse como unica barrera de seguridad factual.
- Cuantizaciones bajas (Q2_K, Q3_K_S): pueden degradar la calidad de los juicios de verificacion; se recomienda Q4_K_M o superior para uso en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/PrismVerify-8B-v2-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismVerify-8B-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismVerify-Corpus
- Dataset de entrenamiento (dificil): https://huggingface.co/datasets/flintglass/PrismVerify-Hard-Corpus
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#PrismVerify-8B-v2-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
