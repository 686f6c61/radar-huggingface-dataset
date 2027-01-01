# IteraCompute/Ajax-9B-MXFP4

## Resumen

Ajax-9B-MXFP4 es una cuantización de pesos (weight-only) en formato OCP MXFP4 (esquema W4A16) de `pewdsiepie/Ajax-9B`, publicada por IteraCompute. El modelo base es un ajuste fino de `Qwen/Qwen3.5-9B` orientado a búsqueda web y uso de herramientas en modo agente, dentro del ecosistema Odysseus, con torre de visión y cabeza de decodificación especulativa MTP.

El propósito de esta versión es reducir la huella de memoria para inferencia en una única GPU de consumo de 8-12 GB: el artefacto pasa de 17,98 GiB en BF16 a 8,53 GiB (un 52,6 % menos), cuantizando 200 matrices lineales a FP4 mientras se preservan en BF16/FP32 los módulos sensibles (torre de visión, cabeza MTP, compuertas DeltaNet, embeddings, `lm_head` y normalizaciones).

Su relevancia ahora es de tipo práctico: permite desplegar un modelo multimodal de 9B con soporte de herramientas y decodificación especulativa en hardware asequible, con licencia Apache-2.0 y compatibilidad con vLLM mediante `compressed-tensors`. No se han publicado resultados de benchmarks de tarea en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5 con capas DeltaNet (según etiquetas y módulos citados: `in_proj_a/b`, `conv1d`, `A_log`, `dt_bias`), torre de visión y cabeza MTP de decodificación especulativa |
| Parámetros totales | No disponible (el recuento no está verificado y el autor indica no inferir el tamaño a partir de él; el nombre comercial es "9B") |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | OCP MXFP4 (W4A16) mediante `compressed-tensors`; 200 matrices lineales cuantizadas, módulos sensibles en BF16/FP32; etiquetado como 8-bit a efectos de almacenamiento |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 (heredada del modelo upstream) |
| Formato de pesos | safetensors en 2 shards (8,53 GiB / 9,15 GB), librería `transformers` |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de `Qwen/Qwen3.5-9B` con arquitectura híbrida: el material disponible cita compuertas DeltaNet (proyecciones `in_proj_a`/`in_proj_b`, `conv1d`, `A_log`, `dt_bias`), lo que indica capas de atención lineal con estado recurrente combinadas con atención estándar. Incluye una torre de visión (`model.visual.*`) para entrada imagen-texto y una cabeza MTP (`mtp.*`) para decodificación especulativa. El ajuste fino se orienta a búsqueda web y llamadas a herramientas en flujos agénticos (ecosistema Odysseus).

Esta versión no reentrena el modelo: es una cuantización weight-only verificada por SQNR de reconstrucción por tensor. La reconstrucción de pesos mide 18,935 dB de media (mínimo 18,23 dB), equivalente a un RMSE del 11,30 %. Se cuantizaron 200 matrices lineales (3,42 GiB empaquetados) y se conservaron 5,11 GiB de módulos sensibles en precisión nativa (BF16/FP32): torre de visión, cabeza MTP, compuertas DeltaNet, embeddings, `lm_head` y normalizaciones. La verificación incluye comprobación de formas de tensores de escala, ausencia de NaN/Inf y sumas SHA256. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`, torre de visión preservada en BF16).
- Uso de herramientas y llamadas a funciones (`tool-use`), con etiquetado específico para agentes.
- Búsqueda web integrada en flujos agénticos (modelo ajustado para el ecosistema Odysseus).
- Razonamiento multi-paso y ejecución de tareas agénticas encadenadas.
- Decodificación especulativa mediante cabeza MTP, lo que acelera la generación cuando el runtime la soporta.
- Compatibilidad con endpoints OpenAI/Anthropic mediante la plataforma de IteraCompute (según la model card).

## Casos de uso

- Agentes de búsqueda web: el ajuste fino del modelo base está orientado a consultas y síntesis de resultados web, por lo que puede integrarse como planificador que decide cuándo buscar, formula la consulta y resume las fuentes en inglés o chino.
- Automatización con llamadas a herramientas: al soportar `tool-use`, puede orquestar APIs internas (CRM, ticketing, bases de datos) encadenando varias llamadas en una misma conversación.
- Asistente de escritorio local: con 8,53 GiB de pesos cabe en una GPU de consumo de 8-12 GB, lo que permite ejecutar un asistente multimodal con memoria local y aprobación humana en el bucle (por ejemplo, el harness IteraBot citado por el autor).
- Análisis de capturas y documentos con imagen: la torre de visión en BF16 permite extraer texto de capturas de pantalla, diagramas o formularios y continuar la conversación en texto.
- Atención al cliente bilingüe (inglés/chino): conversaciones multi-turno con contexto gestionado por el runtime; la ventana exacta no está publicada, por lo que conviene validarla en el despliegue.
- Prototipado en estación de trabajo con una sola GPU: útil para evaluar pipelines agénticos antes de escalar a un modelo mayor o a un despliegue en clúster.
- Generación de código asistida por herramientas: puede invocar ejecutores o linters mediante function calling dentro de un bucle agéntico, aunque no se han publicado métricas de código que respalden su rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El `model-index` del autor declara una entrada para Ajax-9B-MXFP4 con la lista de resultados vacía. La única métrica publicada es de fidelidad de cuantización: SQNR medio de reconstrucción de pesos de 18,935 dB (mínimo 18,23 dB, RMSE equivalente del 11,30 %) y compresión del 52,6 % (de 17,98 GiB a 8,53 GiB). El autor indica explícitamente que no se afirma ninguna mejora o pérdida de precisión a nivel de tarea respecto al modelo upstream y recomienda evaluar en el hardware objetivo antes de producción.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 8,53 GiB; con caché KV, activaciones y overhead del runtime, el objetivo declarado por el autor es una única GPU de consumo de 8-12 GB. Para contextos largos o imágenes de alta resolución hará falta más memoria.
- GPU recomendadas: el autor apunta a GPU de consumo de 8-12 GB; no se publican recomendaciones para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, según el objetivo declarado (8-12 GB), siempre que el soporte de MXFP4 en el runtime esté disponible.
- Opciones de despliegue: vLLM con `compressed-tensors` (soporte de MXFP4); también es posible usar `transformers`. No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. La cabeza MTP permite decodificación especulativa, pero no se publican cifras de aceleración.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/Ajax-9B-MXFP4 | No disponible (nombre comercial 9B) | No disponible | Apache-2.0 | safetensors, MXFP4 (compressed-tensors) | Hugging Face, uso local y API de IteraCompute |
| pewdsiepie/Ajax-9B (upstream) | No disponible (nombre comercial 9B) | No disponible | Apache-2.0 | BF16 nativo, 17,98 GiB | Hugging Face |
| IteraCompute/Ajax-9B-NVFP4 | No disponible (nombre comercial 9B) | No disponible | Apache-2.0 | NVFP4 | Hugging Face |
| Qwen/Qwen3.5-9B | No disponible | No disponible | No disponible en la información proporcionada | No disponible | Hugging Face (modelo base del ajuste) |

No hay resultados de benchmarks publicados para ninguno de estos modelos en la información disponible, por lo que no es posible comparar rendimiento de tarea.

## Limitaciones y advertencias

- No se han publicado evaluaciones de precisión a nivel de tarea tras la cuantización; la SQNR de 18,935 dB mide fidelidad de pesos, no calidad de respuestas. Hay que evaluar en el dominio propio antes de producción.
- La precisión de los módulos cuantizados es FP4; pueden aparecer degradaciones en tareas sensibles a la precisión numérica (matemáticas, código, razonamiento largo) no capturadas por la métrica de reconstrucción.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está evaluado ni anunciado.
- La longitud de contexto no está publicada, lo que dificulta dimensionar memoria y evaluar casos de contexto largo.
- Riesgo de alucinación inherente a los modelos de 9B, especialmente en tareas de búsqueda web si las herramientas no devuelven fuentes verificables; conviene exigir citas y validar resultados.
- El modelo está ajustado para el ecosistema Odysseus; el formato exacto de llamadas a herramientas debe tomarse de la documentación del modelo upstream, no de esta ficha.
- Requiere un runtime con soporte de MXFP4 y `compressed-tensors`; las herramientas que solo cargan GGUF o BF16 no podrán ejecutar este artefacto.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo upstream y los términos de la plataforma de terceros citada (IteraCompute API aplica una comisión de pago del 8 % según su propio texto).
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Ajax-9B-MXFP4
- Modelo base: https://huggingface.co/pewdsiepie/Ajax-9B (revisión fijada `9a1334a670f868d8015d774ce9f326c943dd561a`)
- Edición NVFP4: https://huggingface.co/IteraCompute/Ajax-9B-NVFP4
- Hub de IteraCompute: https://huggingface.co/IteraCompute
- Plataforma de IteraCompute: https://iteracompute.com/
- Catálogo de modelos: https://iteracompute.com/models/
- Documentación de API: https://iteracompute.com/docs.html
- Harness IteraBot: https://iteracompute.com/harness/
- IteraBot en Microsoft Store: https://apps.microsoft.com/detail/9MT45W3LQC6N
- Releases de IteraBot: https://github.com/IteraCompute/IteraBot-Releases
- `compressed-tensors` (vLLM): https://github.com/vllm-project/compressed-tensors
