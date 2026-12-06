# mradermacher/llama-3.2-3B-wildguard-ko-2410-GGUF

## Resumen

llama-3.2-3B-wildguard-ko-2410-GGUF es la version cuantizada en formato GGUF del modelo iknow-lab/llama-3.2-3B-wildguard-ko-2410, un ajuste fino de Llama 3.2 de 3B parametros especializado en la moderacion de contenido (guardrail) y orientado al coreano, con soporte secundario de ingles. La cuantizacion la ha realizado mradermacher, un autor habitual en la publicacion de versiones GGUF de modelos open source, y esta pensada para su uso con llama.cpp y herramientas compatibles.

El modelo base parte de la arquitectura transformer densa de Llama 3.2 3B (3.212.749.888 parametros) y ha sido entrenado sobre el dataset iknow-lab/wildguardmix-train-ko, una adaptacion al coreano del conjunto WildGuardMix empleado en clasificadores de seguridad. Su proposito es evaluar peticiones y respuestas para detectar contenido danino, por lo que no es un modelo conversacional generalista sino una herramienta de filtrado y clasificacion.

La relevancia de esta ficha radica en que ofrece una version ejecutable en hardware modesto (desde 1,5 GB en Q2_K hasta 6,5 GB en f16) de un guardrail bilingue coreano-ingles, lo que facilita su despliegue en pipelines de moderacion sin depender de infraestructura de GPU de gran escala. La licencia es la de Llama 3.2, con las restricciones que esta implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama 3.2 3B) |
| Parametros totales | 3.212.749.888 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | llama3.2 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de Llama 3.2 de 3B parametros, una arquitectura transformer densa con atencion por grupos (GQA) y tokenizador BPE multilingue. El ajuste se ha realizado sobre el dataset iknow-lab/wildguardmix-train-ko, una traduccion o adaptacion al coreano del conjunto WildGuardMix, orientado a tareas de clasificacion de seguridad: deteccion de peticiones daninas, deteccion de respuestas daninas y evaluacion de rechazos. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal de esta publicacion es la cuantizacion: mradermacher ofrece cuantizaciones estaticas (sin imatrix ni ponderadas) generadas con llama.cpp, con un rango que va desde Q2_K (1,5 GB) hasta f16 (6,5 GB). El autor indica que las cuantizaciones ponderadas o con imatrix no estan disponibles en el momento de la publicacion, aunque podrian solicitarse mediante una discusion en la comunidad. No se documentan innovaciones arquitectonicas adicionales respecto al modelo base.

## Capacidades

- Clasificacion de seguridad de contenido: evaluacion de peticiones y respuestas para detectar contenido danino, abusivo o no seguro.
- Moderacion bilingue coreano-ingles: entrenado especificamente para el par de idiomas ko/en.
- Generacion de texto y razonamiento basico heredados del modelo base Llama 3.2 3B.
- Formato conversacional (tag conversational en Hugging Face), compatible con plantillas de chat de Llama 3.2.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponibles; el modelo es solo texto.

## Casos de uso

- Moderacion de contenido en foros y comunidades coreanas: el modelo puede clasificar mensajes de usuario como seguros o inseguros antes de su publicacion, aprovechando su entrenamiento especifico sobre WildGuardMix en coreano.
- Filtrado de salidas de chatbots: integrado como capa de guardrail sobre las respuestas de un LLM generativo, evalua si la respuesta contiene contenido danino antes de mostrarla al usuario.
- Deteccion de prompts maliciosos (jailbreak): analiza las peticiones entrantes para identificar intentos de manipulacion o solicitudes de contenido prohibido.
- Cumplimiento normativo en plataformas de contenido: sirve como componente de un pipeline de moderacion automatizada que documenta decisiones de clasificacion para auditoria.
- Investigacion en seguridad de LLM: permite estudiar el comportamiento de guardrails bilingues en coreano e ingles con un modelo pequeno y ejecutable en local.
- Evaluacion de datasets de seguridad: se puede usar para etiquetar o validar conjuntos de datos de moderacion en coreano, comparando sus clasificaciones con las de anotadores humanos.
- Despliegue en entornos con recursos limitados: gracias a las cuantizaciones de 1,5-2,4 GB, puede ejecutarse en CPU o en GPUs de consumo para moderacion en tiempo real de bajo volumen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~1,5 GB; Q4_K_M ~2,1 GB; Q6_K ~2,7 GB; Q8_0 ~3,5 GB; f16 ~6,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090 para cuantizaciones altas; A100/H100 no necesarias para este tamano.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 4 GB o mas de VRAM; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (LM Studio, text-generation-webui, koboldcpp). Para el modelo base en safetensors: transformers, vLLM, TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| llama-3.2-3B-wildguard-ko-2410-GGUF (este) | 3,21B | no disponible | ko, en | llama3.2 | GGUF |
| Llama Guard 3 1B | ~1,2B | no disponible | multilingue | llama3.2 | safetensors, GGUF |
| Llama Guard 3 8B | ~8B | no disponible | multilingue | llama3.2 | safetensors, GGUF |
| WildGuard 7B (original) | ~7B | no disponible | en | no disponible | safetensors |

La comparativa se basa en la categoria funcional (guardrails de moderacion). Este modelo destaca por su tamano reducido (3,2B) y su especializacion en coreano, frente a Llama Guard 3, que cubre mas idiomas pero no esta especificamente ajustado al coreano. No se dispone de datos de rendimiento comparativo para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Modelo especializado en moderacion: no debe usarse como LLM conversacional generalista; su rendimiento en generacion abierta sera inferior al de modelos no ajustados para guardrail.
- Cobertura linguistica limitada a coreano e ingles; el rendimiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion y falsos positivos/negativos en la clasificacion de seguridad, especialmente en dominios no representados en WildGuardMix.
- Sesgos potenciales heredados del dataset de entrenamiento (WildGuardMix traducido al coreano) y del modelo base Llama 3.2.
- Licencia llama3.2: impone restricciones de uso comercial y requiere el cumplimiento de la politica de uso aceptable de Meta; es necesario revisar los terminos antes de un despliegue en produccion.
- Las cuantizaciones estaticas de baja precision (Q2_K, Q3_K_S) pueden degradar la calidad de clasificacion; se recomienda Q4_K_M o superior para tareas de moderacion.
- No se dispone de informacion sobre la longitud de contexto soportada ni sobre el rendimiento en contextos largos.
- El autor de la cuantizacion no proporciona garantias sobre la fidelidad de las cuantizaciones respecto al modelo original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/llama-3.2-3B-wildguard-ko-2410-GGUF
- Modelo base: https://huggingface.co/iknow-lab/llama-3.2-3B-wildguard-ko-2410
- Dataset de entrenamiento: https://huggingface.co/datasets/iknow-lab/wildguardmix-train-ko
- Pagina de descargas del autor: https://hf.tst.eu/model#llama-3.2-3B-wildguard-ko-2410-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
