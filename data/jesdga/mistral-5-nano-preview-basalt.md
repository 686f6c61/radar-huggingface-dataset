# jesdga/Mistral-5-Nano-Preview-Basalt

## Resumen

Mistral-5-Nano-Preview-Basalt es un fichero de pesos cuantizado y empaquetado del modelo Mistral 5 Nano Preview de Mistral AI (checkpoint base `mistralai/NemoChonk-Nano-95B-A7B-Preview`), distribuido por el usuario jesdga para su uso con Basalt, un motor de inferencia local para GPUs NVIDIA Blackwell (sm_120) con API compatible con OpenAI y Anthropic. El modelo es una arquitectura híbrida MoE de 95.000 millones de parámetros totales con aproximadamente 7.000 millones activos por token, y este repositorio contiene un único fichero autocontenido de 59,2 GB (55,15 GiB) en formato `.basalt` que integra pesos, tokenizador, formato de chat, codificador de visión y el bloque MTP (multi-token prediction) del drafter.

La relevancia de esta ficha radica en que no es un modelo nuevo entrenado desde cero, sino una redistribución optimizada para hardware de consumo Blackwell: el fichero mantiene los bits MXFP4 originales de los expertos enrutados y redondea el resto a MXFP8 o BF16/F32 según el componente, permitiendo ejecutar un modelo de 95B en una sola tarjeta de 32 GB (clase RTX 5090) con parte de los expertos en RAM paginada. Incluye decodificación especulativa mediante el bloque MTP, modo de razonamiento con tres niveles de esfuerzo (`low`, `high`, `max`), soporte de tool calling, visión y contextos de hasta 1.048.576 tokens. Requiere Basalt 0.9.0 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 72 bloques (32 DeltaProduct mixers, 8 sparse attention, 28 MoE, 4 dense MLP) + bloque MTP |
| Parametros totales | 95B (aprox.) |
| Parametros activos | ~7B por token (MoE, 512 expertos por capa, top 10, hidden 3.072, expert width 4.096, latent 768) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`, por defecto 32.768) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados y MTP), MXFP8 (proyecciones de atención dispersa, expertos compartidos, MLP densos, mixer DeltaProduct, output head), BF16 (embeddings, routers, proyecciones latentes, vision tower), F32 (norms, convoluciones cortas, sesgos) |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (MIT modificada); requiere licencia comercial de Mistral para MaaS y organizaciones con ingresos superiores a 1.000 millones de USD |
| Formato de pesos | `.basalt` (fichero único autocontenido, 59,2 GB / 55,15 GiB), SHA-256 `a4112e8130f4ac34979a4e3b41ef93327786e5cb85a8ccc64d8a25a653fcc200` |
| Libreria / runtime | Basalt 0.9.0+ |
| Hardware objetivo | NVIDIA Blackwell (sm_120) |

## Arquitectura y entrenamiento

El modelo base es Mistral 5 Nano Preview, una arquitectura híbrida que combina 32 capas DeltaProduct (mixers de estado recurrente), 8 capas de atención dispersa, 28 capas MoE y 4 capas MLP densas, más un bloque MTP adicional. Las capas MoE contienen 512 expertos por capa con enrutamiento top-10 y una dimensión oculta de 3.072 con expertos de anchura 4.096 y latente 768, lo que da lugar a los ~7B parámetros activos por token sobre un total de 95B. El bloque MTP permite decodificación especulativa: el drafter propone tokens y el modelo principal los verifica, de modo que la salida es la del modelo principal.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si hubo fases de RLHF o DPO. La model card indica que el modelo fue entrenado en formato MXFP8 y que este fichero conserva los bits MXFP4 originales de los expertos enrutados sin cambios, redondeando el resto como máximo una vez desde BF16. El bloque MTP puntúa a partir de una copia de 2 bits del output head generada en carga, mientras el modelo principal verifica. El modelo siempre razona primero y expone tres niveles de esfuerzo (`low`, `high`, `max`).

## Capacidades

- Generación de texto y razonamiento con modo thinking obligatorio y tres niveles de esfuerzo (`low`, `high`, `max`).
- Soporte de imágenes mediante el vision tower incluido (`--vision dynamic`).
- Tool calling / function calling: las llamadas se devuelven como `tool_calls`, completas o en streaming.
- API compatible con OpenAI y Anthropic a través del servidor Basalt.
- Decodificación especulativa integrada mediante el bloque MTP (`--spec 4` por defecto, `--spec 0` la desactiva).
- Hasta 64 peticiones concurrentes.
- Contexto extensible hasta 1.048.576 tokens.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en estación de trabajo con una RTX 5090: el fichero de 59,2 GB cabe parcialmente en 32 GB de VRAM con expertos paginados en RAM, permitiendo ejecutar un modelo de 95B en hardware de consumo sin clúster.
- Atención al cliente automatizada: el contexto de hasta 1M tokens y el soporte multi-turno con tool calling permiten gestionar conversaciones largas con acceso a herramientas internas.
- Generación de código en producción: el soporte de `tool_calls` en streaming y la API compatible con OpenAI facilitan la integración en pipelines existentes que ya usan ese formato.
- Análisis de documentos extensos con imágenes: la combinación de contexto de 1M tokens y vision tower permite procesar informes, capturas o PDFs renderizados sin fragmentar el contexto.
- Agentes multi-paso: el modo thinking con esfuerzo `max` y el tool calling habilitan bucles de razonamiento y acción con verificación de resultados intermedios.
- Inferencia de alto rendimiento en una sola GPU: con decodificación especulativa MTP se alcanzan 283-447 tok/s en decodificación sobre RTX 5090 según el tipo de salida, útil para aplicaciones interactivas con baja latencia.
- Servicio multi-cliente con hasta 64 peticiones concurrentes mediante la API compatible con OpenAI/Anthropic de Basalt.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K) frente a otros modelos. Sí reporta métricas de calidad frente a la ejecución del release con el fork de vLLM de Mistral (activaciones BF16), sobre la suite de calidad v2 de Basalt con el modelo pensando:

| Metrica | Valor |
|---|---|
| KLD | 0,00601 |
| Top-1 agreement | 97,32 % |
| PPL ratio | 1,00529 |

Rendimiento de decodificación medido con `basalt-bench`, KV en int8, una petición a la vez, RTX 5090 a 400 W:

| Tarjetas | Drafter | Conversacion (tok/s) | Structured (tok/s) | Prose (tok/s) |
|---|---|---:|---:|---:|
| 5090 | off | 204 | 203 | 203 |
| 5090 | MTP | 283 | 447 | 268 |
| 5090 + 5060 Ti | MTP | 302 | 435 | 302 |

Lectura de prompt en la 5090: 11.620 tok/s a 16K tokens y 11.956 tok/s a 64K tokens.

## Requisitos de hardware

- GPU NVIDIA Blackwell (sm_120) obligatoria para el runtime Basalt.
- Una tarjeta de 32 GB (clase RTX 5090) puede contener las proyecciones, las cachés y aproximadamente 270 de los 512 expertos por capa; el resto reside en RAM paginada.
- RAM del sistema recomendada: aproximadamente el tamaño del fichero (~59 GB).
- Una segunda tarjeta con `--gpu-mode peer` (por ejemplo, RTX 5060 Ti) reparte expertos y aumenta el decode; no hay soporte de layer split.
- Despliegue mediante el servidor Basalt (`basalt serve`) con API compatible con OpenAI y Anthropic. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.basalt`.
- Throughput de decodificación: 204-447 tok/s según configuración; prompt processing de ~11,6-12,0K tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral-5-Nano-Preview-Basalt (este) | 95B totales / ~7B activos | Hasta 1.048.576 | Mistral 5 Ecosystem Open-Weight License | Fichero `.basalt` para Basalt en Blackwell |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / ~7B activos | no disponible | Mistral 5 Ecosystem Open-Weight License | Checkpoint original de Mistral AI |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos frente a alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Dependencia exclusiva de NVIDIA Blackwell (sm_120) y del runtime Basalt 0.9.0+; no es portable a otras GPUs ni a otros motores de inferencia sin reconversión.
- Requiere RAM del sistema del orden del tamaño del fichero (~59 GB) cuando los expertos no caben en VRAM.
- No hay soporte de layer split; el reparto entre GPUs se limita a `--gpu-mode peer`.
- Licencia restrictiva: se exige licencia comercial de Mistral para negocios de Model-as-a-Service y para organizaciones con ingresos superiores a 1.000 millones de USD; debe conservarse el aviso de `LICENSE.md`.
- El modelo siempre piensa antes de responder, lo que añade latencia y hace que las métricas de calidad no sean directamente comparables con las de otras model cards.
- Los datos de benchmarks estándar (MMLU, HumanEval, GSM8K) no están publicados; las métricas de calidad reportadas son frente al propio release, no frente a terceros.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; no se garantiza cobertura multilingüe.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jesdga/Mistral-5-Nano-Preview-Basalt
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Motor Basalt: https://github.com/jesdga95/basalt
- Documentación de precisión: https://github.com/jesdga95/basalt/blob/main/docs/precision/mistral5.md
- Web de Basalt: https://basaltllm.com
