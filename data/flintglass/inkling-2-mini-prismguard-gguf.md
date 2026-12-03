# flintglass/Inkling-2-Mini-PrismGuard-GGUF

## Resumen

Inkling-2-Mini-PrismGuard es un modelo de seguridad especializado en la detección de prompt injection y en la vigilancia de fronteras agénticas (agentic boundary), desarrollado por flintglass. No es un modelo conversacional de propósito general, sino un "cortafuegos" de clasificación que se coloca delante de un LLM principal para filtrar entradas maliciosas con una tasa de falsos positivos extremadamente baja. La versión aquí descrita es la cuantización GGUF, publicada para su uso con llama.cpp y Ollama.

El modelo se presenta con métricas destacadas por el autor: un compuesto de seis benchmarks de 0,8323 (mejora de +67,10 puntos respecto a la base), una especificidad NotInject de 0,9912 (equivalente a un 0,9 % de FPR), una puntuación de frontera agéntica de 0,9639 y un 99,98 % de salidas JSON válidas, con una reducción del 62 % en tokens. Estas cifras proceden de la model card del autor y no han sido verificadas de forma independiente.

El repositorio GGUF contiene 26.070.385.152 parámetros en pesos safetensors según los metadatos de Hugging Face, e incluye un proyector multimodal de visión preservado en F16. Está publicado bajo licencia Apache 2.0 y admite inglés y contenido multilingüe, lo que lo hace relevante para despliegues de seguridad en producción con requisitos estrictos de latencia y coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Inkling-2-Mini; los metadatos no detallan la arquitectura interna) |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | 8K (según la model card: "8K Agent & Prompt-Injection Security Firewall") |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K (texto) y F16 (proyector multimodal mmproj) |
| Idiomas soportados | inglés y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Inkling-2-Mini en la documentación proporcionada. El repositorio es una conversión a GGUF del modelo original flintglass/Inkling-2-Mini-PrismGuard, e incluye un proyector multimodal de visión (mmproj) en F16, lo que indica que el modelo base es multimodal. La ventana de contexto declarada es de 8K tokens.

El modelo está entrenado específicamente como clasificador de seguridad para prompt injection y fronteras agénticas, no como modelo generativo de propósito general. La model card reporta un compuesto de seis benchmarks de 0,8323, una especificidad NotInject de 0,9912 y una puntuación de frontera agéntica de 0,9639, además de un 99,98 % de salidas JSON válidas y una reducción del 62 % en tokens. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Detección de prompt injection: clasificación de entradas maliciosas con baja tasa de falsos positivos (0,9 % de FPR reportado).
- Vigilancia de frontera agéntica: evaluación de si una acción o petición permanece dentro de los límites permitidos de un agente.
- Salida estructurada en JSON: 99,98 % de validez reportada, adecuada para integración en pipelines automatizados.
- Eficiencia en tokens: reducción del 62 % en tokens según el autor, relevante para despliegues de alto volumen.
- Capacidad multimodal: el repositorio incluye un proyector de visión (mmproj) en F16, lo que sugiere soporte de entradas visuales.
- Soporte multilingüe además del inglés.
- Compatibilidad con llama.cpp y Ollama, y con endpoints compatibles según los tags del repositorio.

## Casos de uso

- Cortafuegos de prompt injection delante de un LLM principal: el modelo se intercala entre el usuario y el modelo generativo para clasificar y bloquear entradas maliciosas antes de que lleguen al sistema, aprovechando su baja tasa de falsos positivos (0,9 %) para no degradar la experiencia de usuarios legítimos.
- Protección de agentes autónomos: evaluación de cada paso o acción propuesta por un agente para verificar que no cruza fronteras de seguridad, usando la puntuación de frontera agéntica (0,9639) como señal de decisión.
- Moderación en pipelines de atención al cliente: filtrado de mensajes entrantes en sistemas de soporte automatizado, con salida JSON válida en el 99,98 % de los casos para integrarse directamente en lógica de enrutamiento.
- Despliegue local en hardware de consumo: la cuantización Q4_K_M está pensada para GPUs de 24 GB o Apple Silicon de 32 GB, lo que permite ejecutar el filtro de seguridad en estaciones de trabajo sin infraestructura dedicada.
- Auditoría de seguridad de aplicaciones LLM: uso del modelo para etiquetar y clasificar conjuntos de prompts de prueba en procesos de red teaming y evaluación de robustez.
- Filtrado previo en sistemas RAG: clasificación de consultas de usuario antes de la recuperación de documentos, evitando inyecciones que manipulen el contexto recuperado.
- Reducción de costes en producción: la reducción del 62 % en tokens reportada permite procesar volúmenes altos de clasificaciones con menor coste computacional que alternativas más pesadas.

## Benchmarks y rendimiento

Los datos disponibles proceden de la model card del autor y no han sido verificados de forma independiente.

| Metrica | Valor reportado |
|---|---|
| Compuesto de 6 benchmarks | 0,8323 (+67,10 pts respecto a la base) |
| Especificidad NotInject | 0,9912 (0,9 % FPR) |
| Frontera agéntica | 0,9639 |
| Validez de JSON | 99,98 % |
| Reduccion de tokens | 62 % |

No se han publicado resultados desglosados por benchmark individual (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: la cuantización Q4_K_M está recomendada para GPUs de 24 GB; Q5_K_M y Q6_K requieren más memoria, aunque no se especifican cifras exactas en la información disponible.
- Apple Silicon: Q4_K_M recomendada para equipos con 32 GB de memoria unificada.
- GPU recomendadas: no se detallan modelos concretos (A100, H100, RTX 4090) en la información disponible; la recomendación del autor se basa en el tamaño de VRAM (24 GB) más que en modelos específicos.
- Cabe en GPU de consumo: sí, según la recomendación del autor para GPUs de 24 GB (por ejemplo, gama RTX xx90) y Apple Silicon de 32 GB.
- Opciones de despliegue: llama.cpp, Ollama y endpoints compatibles (según los tags del repositorio).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (cortafuegos de prompt injection) en la documentación proporcionada. El autor referencia únicamente el modelo base flintglass/Inkling-2-Mini-PrismGuard como punto de comparación interna, con una mejora de +67,10 puntos en el compuesto de seis benchmarks. No se han identificado alternativas concretas con datos verificables en la información disponible.

## Limitaciones y advertencias

- Las métricas reportadas (0,8323 de compuesto, 0,9 % de FPR, 99,98 % de JSON válido) proceden exclusivamente de la model card del autor y no han sido verificadas de forma independiente.
- El modelo está especializado en seguridad (prompt injection y fronteras agénticas); no debe emplearse como modelo conversacional de propósito general.
- La ventana de contexto es de 8K tokens, limitada en comparación con modelos de propósito general actuales; entradas más largas requerirán truncamiento o segmentación.
- Los idiomas soportados son inglés y multilingüe, pero no se detalla el nivel de rendimiento por idioma; el rendimiento en castellano no está cuantificado.
- Riesgo de alucinación y de clasificación errónea en dominios no cubiertos por el entrenamiento; la tasa de falsos negativos no se reporta en la información disponible.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el autor no ofrece garantías sobre el rendimiento en producción; se recomienda validación propia antes de desplegar como único mecanismo de seguridad.
- El repositorio incluye un proyector de visión, pero no se detallan las capacidades multimodales ni su rendimiento en la información disponible.
- No se especifican sesgos conocidos ni la composición del dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Inkling-2-Mini-PrismGuard-GGUF
- Modelo base: https://huggingface.co/flintglass/Inkling-2-Mini-PrismGuard
