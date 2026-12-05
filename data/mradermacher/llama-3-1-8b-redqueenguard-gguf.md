# mradermacher/Llama-3.1-8B-RedQueenGuard-GGUF

## Resumen

Llama-3.1-8B-RedQueenGuard es un modelo de seguridad derivado de Llama 3.1 8B, desarrollado originalmente por el usuario Dipto084 y publicado en formato GGUF por mradermacher. Su propósito es actuar como guardián (guard model) frente a ataques de jailbreak, con especial énfasis en conversaciones multi-turno, un escenario donde los filtros de seguridad tradicionales suelen fallar porque evalúan cada mensaje de forma aislada. El modelo se entrena mediante DPO (Direct Preference Optimization) sobre el modelo base, según indican las etiquetas de la model card.

La relevancia de esta ficha radica en que ofrece una versión cuantizada en GGUF de un guard model de 8.030 millones de parámetros, lo que permite desplegarlo en hardware de consumo y en entornos donde no se dispone de GPUs de datacenter. El repo incluye 12 cuantizaciones estáticas que van desde Q2_K (3,3 GB) hasta f16 (16,2 GB), lo que facilita su integración en pipelines de moderación con llama.cpp u Ollama.

La información pública disponible es limitada: la model card del autor original no está incluida en esta ficha y la del cuantizador solo documenta el proceso de conversión. Por tanto, varios datos técnicos (contexto, dataset de entrenamiento, benchmarks) se indican como no disponibles. El modelo está etiquetado únicamente para inglés y hereda la licencia Llama 3.1.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.1 8B) |
| Parámetros totales | 8.030.261.312 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | inglés (según etiqueta `language: en`) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base original en safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Llama 3.1 8B, un transformer decoder-only con 8.030 millones de parámetros. La model card etiqueta el modelo con `dpo` y `jailbreak-defense`, lo que indica que el ajuste se realizó mediante Direct Preference Optimization orientado a distinguir respuestas seguras de respuestas que ceden ante un jailbreak. La etiqueta `multi-turn` sugiere que el entrenamiento incluye conversaciones de varios turnos, de modo que el modelo evalúa el contexto acumulado y no solo el último mensaje.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF adicional o si se aplicaron técnicas de decodificación especulativa. La referencia `arxiv:2608.15594` en las etiquetas apunta a un paper asociado, pero su contenido no está incluido en la información proporcionada. El cuantizador indica que se usaron cuantizaciones estáticas (quantize_version 2, output_tensor_quantised 1) y que no hay cuantizaciones con imatrix disponibles en el momento de la publicación.

## Capacidades

- Clasificación de seguridad y detección de jailbreaks en conversaciones multi-turno.
- Evaluación del contexto acumulado de la conversación, no solo del turno actual.
- Generación de texto conversacional (hereda la capacidad del modelo base Llama 3.1 8B).
- Soporte de formato conversacional (etiqueta `conversational`).
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documenta soporte de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Moderación de chatbots multi-turno: el modelo puede colocarse como filtro previo o posterior a un LLM generativo para detectar intentos de jailbreak que se construyen gradualmente a lo largo de varios mensajes, un patrón que los clasificadores de un solo turno no capturan.
- Protección de asistentes de atención al cliente: integrado en el pipeline, evalúa si el usuario está intentando manipular al asistente para que revele información interna o ejecute acciones no autorizadas.
- Red teaming automatizado: sirve como baseline para medir la eficacia de nuevos ataques de jailbreak, comparando la tasa de detección del guard con la de otros modelos de seguridad.
- Filtrado en pipelines de datos: antes de entrenar o ajustar un modelo, se puede usar para clasificar y descartar conversaciones que contengan intentos de manipulación.
- Despliegue en hardware de consumo: con las cuantizaciones Q4_K_M (5,0 GB) o Q4_K_S (4,8 GB) cabe en GPUs consumer de 8 GB de VRAM, lo que permite moderación local sin depender de APIs externas.
- Evaluación de seguridad en producción: como clasificador de segunda opinión junto a un modelo de seguridad más grande, para reducir falsos negativos en entornos con requisitos de latencia estrictos.
- Investigación académica sobre defensas: al ser un baseline etiquetado como tal, facilita la comparación reproducible de nuevas técnicas de defensa contra jailbreaks multi-turno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~3,3 GB; Q4_K_M ~5,0 GB; Q6_K ~6,7 GB; Q8_0 ~8,6 GB; f16 ~16,2 GB.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para cuantizaciones Q4-Q8; A100 o H100 para f16 y para alto throughput.
- Cabe en GPU consumer: sí, desde una GPU de 6 GB con Q2_K/Q3_K_S hasta una de 8-12 GB con Q4_K_M o Q6_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Llama-3.1-8B-RedQueenGuard (este) | 8,03 B | no disponible | Guard multi-turno con DPO | llama3.1 | GGUF, safetensors |
| Llama Guard 3 8B | 8 B | 128k (según documentación de Meta) | Clasificador de seguridad | llama3.1 | safetensors |
| Qwen3Guard / alternativas de guard | no disponible | no disponible | Clasificador de seguridad | variable | variable |

La comparación con Llama Guard 3 se basa en conocimiento general del ecosistema y no en datos incluidos en la información proporcionada; los valores de contexto de Llama Guard 3 deben verificarse en su model card oficial. No se dispone de benchmarks comparativos entre este modelo y alternativas.

## Limitaciones y advertencias

- La model card original del autor (Dipto084) no está incluida; los detalles de entrenamiento y evaluación son incompletos.
- Solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está verificado.
- Riesgo de alucinación inherente al modelo base Llama 3.1 8B, aunque el uso como clasificador reduce la superficie de exposición.
- No hay cuantizaciones con imatrix disponibles; las estáticas pueden degradar ligeramente la precisión en comparación con cuantizaciones ponderadas.
- Licencia Llama 3.1: permite uso comercial con restricciones (política de uso aceptable, obligación de atribución y límite de 700 millones de usuarios mensuales para licenciatarios).
- Un guard model no sustituye una política de seguridad completa: puede producir falsos positivos y falsos negativos, y debe combinarse con otras capas de defensa.
- El número de descargas (180) y de likes (0) es bajo, lo que limita la evidencia empírica de su robustez en producción.
- No se documentan limitaciones específicas de contexto ni de idioma más allá de la etiqueta `en`.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Llama-3.1-8B-RedQueenGuard-GGUF
- Modelo base original: https://huggingface.co/Dipto084/Llama-3.1-8B-RedQueenGuard
- Página de descargas del cuantizador: https://hf.tst.eu/model#Llama-3.1-8B-RedQueenGuard-GGUF
- Referencia al paper (arXiv): https://arxiv.org/abs/2608.15594
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
