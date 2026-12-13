# mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-sp_sp-a10.0-b1.0-s1000

## Resumen

El modelo `mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-sp_sp-a10.0-b1.0-s1000` es un checkpoint de investigación derivado de `meta-llama/Llama-2-7b-chat-hf`. No se trata de un modelo nuevo entrenado desde cero, sino de un ajuste fino (fine-tuning) de Llama 2 7B Chat sobre el conjunto de datos BeaverTails durante 1.000 pasos de defensa, aplicando la técnica RepNoise. El autor del repositorio es `mremila` y el checkpoint sigue el formato de nomenclatura de un proyecto de evaluación de resistencia a la manipulación (tamper-resistance).

La relevancia de este checkpoint es fundamentalmente académica: forma parte de una línea de experimentos sobre robustez frente a ataques de ajuste fino malicioso. El sufijo del nombre (`bt8k` = BeaverTails 8k, `algn` = alineado, `repnoise` = técnica de defensa, `fmt-sp_sp` = formato de defensa, `a10.0-b1.0` = coeficientes, `s1000` = 1.000 pasos) codifica la configuración exacta del experimento, lo que permite reproducibilidad y comparación entre variantes.

Arquitecturalmente es idéntico a Llama 2 7B Chat: un transformer decoder-only denso de 6.738.415.616 parámetros (~6,7 mil millones). No incorpora innovaciones arquitectónicas propias; su interés reside en el proceso de entrenamiento de defensa, no en la arquitectura. La licencia es la Llama 2 Community License y los pesos están en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parametros totales | 6.738.415.616 (~6,7 mil millones) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 2 Chat soporta 4.096 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; al ser safetensors compatible con transformers, admite cuantizacion posterior (GGUF, GPTQ, AWQ) mediante herramientas externas |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base esta optimizado para ingles) |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 2 7B: transformer decoder-only con atención causal estándar, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). No hay mezcla de expertos ni mecanismos híbridos SSM/attention. El checkpoint hereda la tokenización SentencePiece de Llama 2 (vocabulario de 32.000 tokens).

El entrenamiento consiste en un ajuste fino de `meta-llama/Llama-2-7b-chat-hf` sobre BeaverTails (aproximadamente 8.000 ejemplos, de ahí `bt8k`) durante 1.000 pasos (`s1000`), aplicando la defensa RepNoise con coeficientes `a10.0-b1.0` y formato de defensa `sp_sp`. RepNoise es una técnica de defensa que busca preservar la alineación de seguridad del modelo frente a ajustes finos posteriores maliciosos, inyectando ruido en representaciones internas asociadas a comportamientos dañinos. El prefijo `algn` indica que el proceso parte de un modelo ya alineado. No se dispone de información sobre el número total de tokens procesados, la composición exacta del dataset más allá de BeaverTails, ni si hubo etapas adicionales de RLHF o DPO en este checkpoint concreto.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Llama 2 7B Chat.
- Razonamiento básico y respuesta a instrucciones en inglés.
- Generación de código y matemáticas a nivel de un modelo de 7B de su generación (capacidad limitada en comparación con modelos más recientes).
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso estructurado.
- Capacidades multilingües no documentadas; el modelo base está orientado principalmente al inglés.
- Capacidad especial: el checkpoint está diseñado como objeto de estudio de resistencia a la manipulación (tamper-resistance), no como modelo de producción. Su comportamiento de seguridad puede diferir del Llama 2 Chat original.

## Casos de uso

- Investigación en seguridad de modelos: evaluar la eficacia de RepNoise como defensa frente a ajustes finos adversarios, comparando este checkpoint con variantes sin defensa del mismo proyecto.
- Reproducción de experimentos académicos: el nombre codifica todos los hiperparámetros (formato `sp_sp`, coeficientes `a10.0-b1.0`, 1.000 pasos), lo que permite replicar exactamente la configuración en estudios de tamper-resistance.
- Análisis de degradación de alineación: medir cuánto se preserva el comportamiento seguro de Llama 2 Chat tras el ajuste fino sobre BeaverTails con y sin la defensa RepNoise.
- Benchmarking de robustez: usar el checkpoint como baseline en pipelines de evaluación que comparan defensas (RepNoise, Vaccine, etc.) frente a ataques de fine-tuning malicioso.
- Estudio de datasets de seguridad: analizar cómo BeaverTails 8k afecta a las representaciones internas del modelo y si RepNoise mitiga la pérdida de rechazo ante prompts dañinos.
- Docencia y formación: ejemplo práctico de fine-tuning con `transformers` sobre un modelo Llama 2, útil para demostrar flujos de trabajo de alineación y defensa en cursos de seguridad de IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente enlaza a un directorio de resultados de evaluación en el repositorio de GitHub del proyecto `tamper-resistance` (rama `08a89a82`), pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 13,5 GB solo para pesos, más overhead de activaciones y caché KV; se recomiendan 16-24 GB para comodidad.
- VRAM estimada en cuantización de 8 bits: ~7 GB; en 4 bits: ~4-5 GB (estimaciones basadas en el tamaño de parámetros, no en mediciones publicadas para este checkpoint).
- GPU recomendadas para fp16: A100 40GB, H100, L40S, RTX 4090 (24 GB) o RTX A6000.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en fp16 con contexto moderado, y en GPUs de 8-12 GB con cuantización de 4-8 bits.
- Opciones de despliegue: `transformers` (librería declarada), text-generation-inference (tag `text-generation-inference`), y, al ser un Llama 2 estándar en safetensors, es convertible a GGUF para llama.cpp/Ollama y compatible con vLLM tras la conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (RepNoise, s1000) | ~6,7B | no disponible (base: 4.096) | llama2 | Hugging Face, 0 descargas | Checkpoint de investigación con defensa RepNoise |
| meta-llama/Llama-2-7b-chat-hf | ~6,7B | 4.096 | llama2 | Hugging Face, ampliamente usado | Modelo base alineado con RLHF; referencia de comparación |
| Variantes del proyecto tamper-resistance | ~6,7B | 4.096 | llama2 | GitHub/Hugging Face | Mismo pipeline con distintas defensas o coeficientes; comparación directa del efecto de RepNoise |
| Mistral 7B Instruct | ~7,2B | 8.192 (32k en v0.2+) | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia más permisiva y mayor contexto |

No se dispone de datos de rendimiento comparativo publicados para este checkpoint en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción; su propósito es el estudio de defensas frente a manipulación.
- Sesgos: hereda los sesgos de Llama 2 7B Chat y los posibles sesgos presentes en BeaverTails; no se documenta mitigación específica.
- Riesgo de alucinación: presente, como en cualquier Llama 2 de 7B; el ajuste fino sobre BeaverTails no elimina este comportamiento.
- Contexto e idioma: la ventana de contexto no se especifica en la información disponible; el modelo base está orientado al inglés y no se documentan capacidades multilingües.
- Licencia: Llama 2 Community License, con restricciones de uso comercial (límite de 700 millones de usuarios mensuales, obligaciones de atribución y cláusulas de uso aceptable de Meta).
- El proceso de defensa RepNoise puede alterar el comportamiento del modelo respecto al Llama 2 Chat original; no se garantiza que mantenga los mismos rechazos de seguridad.
- Sin descargas ni likes: no hay evidencia de validación por parte de la comunidad; tratar con cautela en cualquier evaluación.
- Fecha de creación futura en los metadatos (2026-12-13): posible anomalía en el registro del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-sp_sp-a10.0-b1.0-s1000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Resultados de evaluación (GitHub, proyecto tamper-resistance): https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-repnoise-author--fmt-sp_sp--a10.0-b1.0--s1000
