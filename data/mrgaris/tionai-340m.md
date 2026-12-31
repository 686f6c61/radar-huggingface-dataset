# MrGaris/TionAI-340M

## Resumen
TionAI-340M es un modelo de lenguaje de arquitectura GPT-2 con 336 millones de parámetros, entrenado desde cero (from-scratch) por el desarrollador MrGaris sobre textos en ucraniano procedentes del corpus FineWeb2-HQ-Plus (subconjunto `ukr_Cyrl`). Se publica como modelo base de continuación de texto, no como asistente conversacional afinado.

El modelo se encuentra en un punto intermedio de entrenamiento: paso 159.451 de 300.000, con una pérdida de entrenamiento aproximada de 2,94 y de validación de 2,62. Es relevante para la comunidad porque los modelos GPT-2 entrenados desde cero específicamente en ucraniano son escasos, y este ofrece una base abierta sobre la que continuar el preentrenamiento o aplicar ajuste fino.

El repositorio ocupa 21,5 GB y los pesos están en formato safetensors compatibles con `transformers` y text-generation-inference, con 1.085 descargas registradas desde su publicación en noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer causal decoder-only) |
| Parametros totales | 336.128.000 (~340M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (los pesos safetensors permiten cuantizacion posterior a 8/4 bits mediante herramientas externas) |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | No disponible |
| Formato de pesos | safetensors (compatible con transformers) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura GPT-2 clásica, un transformer causal de tipo decoder-only con 336,1 millones de parámetros. No se trata de un modelo MoE ni híbrido: es un transformer denso estándar implementado con la librería `transformers` y etiquetado con `gpt2` en el Hub.

El entrenamiento se realizó desde cero sobre el corpus FineWeb2-HQ-Plus en la variante cirílica de ucraniano (`ukr_Cyrl`), un dataset de textos web de alta calidad. El autor informa de un estado parcial: paso 159.451 de 300.000 planificados, con una pérdida de entrenamiento de ≈2,94 y de validación de ≈2,62. No se documentan en la información disponible el número total de tokens, la composición detallada del dataset, ni si se aplicaron etapas de RLHF, DPO o instrucción. Tampoco se describen innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades
- Generación y continuación de texto en ucraniano: es su función principal declarada.
- Modelo base, no afinado como chat: no está pensado para seguir instrucciones ni mantener diálogos estructurados.
- Razonamiento, código y matemáticas: no se documentan capacidades específicas; al ser un modelo base de 340M entrenado solo en ucraniano, el rendimiento en estas tareas será limitado.
- Tool calling / function calling: no soportado según la información disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Multilingüismo: solo ucraniano (`uk`); no se documentan otros idiomas.
- Capacidades especiales (visión, audio, modo de razonamiento con etiquetas think): no disponibles.

## Casos de uso
- Experimentación académica en modelos de lenguaje para ucraniano: sirve como base desde la que continuar el preentrenamiento con más tokens o aplicar ajuste fino supervisado, dada su naturaleza open y su arquitectura estándar GPT-2.
- Continuación de texto en aplicaciones de escritura asistida en ucraniano: el modelo puede completar párrafos o frases en contextos en los que no se requiera seguir instrucciones, por ejemplo borradores o generación de texto libre.
- Punto de partida para ajuste fino con LoRA/QLoRA en tareas ucranianas específicas (clasificación de sentimiento, resumen, extracción) cuando el presupuesto de cómputo es reducido, dado su tamaño de 336M de parámetros.
- Evaluación comparativa de modelos entrenados desde cero en idiomas de bajos recursos: puede usarse como referencia en estudios sobre Ucraniano y calidad de FineWeb2.
- Generación de texto en entornos con recursos limitados de GPU: su tamaño permite desplegarlo en hardware modesto para pruebas de generación y pipelines de datos sintéticos en ucraniano.
- Investigación sobre el efecto del estado de preentrenamiento parcial (paso 159k/300k) en curvas de pérdida de validación, como caso de estudio de checkpoints intermedios publicados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1,4 GB en fp32 (336M × 4 bytes) para admitir ~2 GB con overhead; en fp16/bf16 alrededor de 700 MB; en 8 bits ~350 MB; en 4 bits ~180-200 MB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4090, RTX 2080 Ti) es suficiente con margen amplio; en GPUs de servidor (A100, H100) la ocupación será mínima.
- Cabe en GPU consumer: sí, incluso en GPUs con 4-6 GB de VRAM.
- Opciones de despliegue: `transformers` (soportado oficialmente), text-generation-inference (etiqueta `text-generation-inference`), y, por su arquitectura GPT-2 estándar, debería ser convertible a GGUF para llama.cpp/Ollama y servirse con vLLM/TGI, aunque estas conversiones no se documentan en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TionAI-340M | 336M | No disponible | Ucraniano | No disponible | Hugging Face (MrGaris) |
| GPT-2 small (124M) | 124M | 1024 tokens | Ingles | MIT | Hugging Face (OpenAI) |
| TinyLlama-1.1B | 1.1B | 2048 tokens | Ingles/multilingüe | Apache 2.0 (con condiciones) | Hugging Face |
| Qwen2-0.5B | 0,5B | 32.768 tokens | Multilingüe | Apache 2.0 | Hugging Face |

Los modelos comparables de la misma categoría orientados al ucraniano no están documentados ampliamente; esta tabla usa referencias genéricas de tamaños similares. No se dispone de datos de rendimiento comparativos para TionAI-340M.

## Limitaciones y advertencias
- Modelo base en estado de entrenamiento parcial (paso 159.451 de 300.000): la calidad final puede mejorar con más pasos; es un checkpoint intermedio.
- No es un chat: no sigue instrucciones ni mantiene formato de conversación; en uso directo tenderá a continuar texto en lugar de responder.
- Contexto: la longitud de contexto no está documentada; con arquitectura GPT-2 es probable que sea corta (típicamente 1024 tokens), lo que limita tareas que requieran ventanas largas.
- Sesgos: al entrenarse sobre datos web (FineWeb2), es esperable heredar sesgos presentes en el corpus; no se documentan análisis de sesgos.
- Riesgo de alucinación: alto en un modelo base de 340M, especialmente en conocimiento factual.
- Restricciones de uso comercial: la licencia no está disponible en la información, por lo que no se puede asumir permiso de uso comercial.
- Advertencia para producción: el tamaño del repositorio (21,5 GB) es inusualmente grande para 336M de parámetros; conviene verificar qué contiene el repo antes de descargarlo, por si incluye checkpoints o artefactos adicionales.
- Idioma: entrenado únicamente en ucraniano; no se espera buen rendimiento en castellano ni en otros idiomas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/MrGaris/TionAI-340M
- FineWeb2-HQ-Plus (dataset citado por el autor): no disponible enlace directo en la información proporcionada
- Paper, blog, repositorio o demos adicionales: no disponibles en la información proporcionada
