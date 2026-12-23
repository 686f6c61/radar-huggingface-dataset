# Maani/ARNS.QWN3.5-9B

## Resumen

ARNS.QWN3.5-9B es una redistribución en formato GGUF del modelo Qwen3.5-9B en su variante "uncensored" creada por HauhauCS (etiquetada como Aggressive), publicada por el usuario Maani en Hugging Face. Se trata de un modelo denso de 9.000 millones de parámetros derivado de Qwen/Qwen3.5-9B que elimina los mecanismos de rechazo de la versión original sin modificar los datos de entrenamiento ni las capacidades del modelo base.

La relevancia de este modelo radica en su arquitectura híbrida: combina Gated DeltaNet (atención lineal) con atención softmax completa en una proporción 3:1, lo que permite manejar una ventana de contexto nativa de 262.000 tokens, extensible hasta 1 millón mediante YaRN. Además, es nativamente multimodal (texto, imagen y vídeo) gracias a un codificador de visión separado en formato `mmproj`, y soporta predicción multi-token (MTP).

El repositorio incluye múltiples cuantizaciones GGUF (desde BF16 hasta Q4_K_M) y está pensado para su uso con llama.cpp, LM Studio, Jan y koboldcpp, aunque el autor recomienda vLLM, SGLang o KTransformers para despliegues de producción de alto rendimiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido: Gated DeltaNet (atención lineal) + atención softmax completa (ratio 3:1), 32 capas |
| Parámetros totales | 8.953.803.264 (aproximadamente 9B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.000 tokens nativos; extensible a 1M con YaRN |
| Tipos de cuantización | BF16, Q8_0, Q6_K, Q4_K_M (y codificador de visión mmproj en BF16) |
| Idiomas soportados | Inglés, chino y multilingüe (el modelo base declara 201 idiomas y vocabulario de 248K) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con archivo `mmproj` separado para visión |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-9B, publicada el 2 de marzo de 2026. Se trata de un transformer denso de 32 capas que combina dos mecanismos de atención: Gated DeltaNet (atención lineal) y atención softmax completa en proporción 3:1. Esta hibridación reduce el coste computacional en contextos largos y permite una ventana nativa de 262.000 tokens, ampliable a 1 millón con YaRN. El modelo incorpora además predicción multi-token (MTP) y un vocabulario de 248.000 tokens que cubre 201 idiomas.

La variante "Uncensored-HauhauCS-Aggressive" es un ajuste que elimina los rechazos del modelo base sin cambios en los datasets ni en las capacidades originales, según declara el autor del ajuste. La model card afirma "0/465 refusals" y un funcionamiento "lossless". No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en modo "thinking" (etiquetas think) y modo no-thinking, con parámetros de muestreo recomendados distintos para cada uno.
- Capacidades multimodales nativas: entrada de texto, imagen y vídeo mediante el codificador de visión `mmproj`.
- Razonamiento matemático y generación de código (capacidades heredadas de Qwen3.5-9B).
- Soporte multilingüe amplio (201 idiomas declarados en el modelo base; la model card etiqueta en, zh y multilingual).
- Ventana de contexto larga de 262K tokens, con extensión a 1M mediante YaRN.
- Predicción multi-token (MTP).
- Conversación multi-turno (pipeline declarado como conversational en los metadatos).
- Sin rechazos ante prompts: el modelo no se niega a responder, aunque puede añadir avisos breves al final de algunas respuestas (por ejemplo, avisos legales), según el autor.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).

## Casos de uso

- Procesamiento de documentos extensos: con 262K tokens de contexto nativo, el modelo puede analizar libros completos, expedientes legales o bases de código extensas en una sola pasada, sin necesidad de fragmentación.
- Análisis multimodal de contenido: gracias al codificador de visión `mmproj`, puede describir imágenes, extraer información de capturas o analizar fotogramas de vídeo en pipelines de inspección o accesibilidad.
- Generación de código en entornos de desarrollo: integrable en asistentes de código locales mediante llama.cpp o LM Studio, aprovechando el modo thinking para tareas de depuración y razonamiento paso a paso.
- Investigación sobre seguridad y alineamiento: al ser una variante sin rechazos, resulta útil para estudiar comportamientos de modelos sin filtros, evaluar riesgos de jailbreak o comparar respuestas con la versión censurada.
- Despliegue local en estaciones de trabajo: con cuantizaciones Q4_K_M (5,3 GB) o Q6_K (6,9 GB), cabe en GPUs de consumo y permite inferencia privada sin conexión.
- Atención al cliente o generación de contenido creativo sin restricciones temáticas: para casos donde los rechazos del modelo base resultan problemáticos (ficción, guiones, contenido sensible legítimo).
- Traducción y procesamiento multilingüe: el vocabulario de 248K tokens y los 201 idiomas del modelo base facilitan tareas de traducción y análisis cross-lingüe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo declara "0/465 refusals" como métrica de comportamiento, sin datos de MMLU, HumanEval, GSM8K ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: BF16 aproximadamente 17-18 GB; Q8_0 aproximadamente 9-10 GB; Q6_K aproximadamente 7-8 GB; Q4_K_M aproximadamente 5,5-6 GB. Añadir unos 880 MB si se usa el codificador de visión `mmproj`.
- GPU recomendadas: A100 o H100 para BF16 y despliegues de producción; RTX 4090 (24 GB) para Q8_0 o BF16 con margen; RTX 3090/4080 para Q6_K; GPUs de 8 GB o superiores para Q4_K_M.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más con Q4_K_M, y en 12-16 GB con Q6_K o Q8_0.
- Opciones de despliegue: llama.cpp, LM Studio, Jan, koboldcpp (requieren builds recientes por la novedad de la arquitectura); vLLM, SGLang y KTransformers recomendados por el autor para producción y alto throughput.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Nota del autor: mantener al menos 128K de contexto para preservar las capacidades de razonamiento en modo thinking.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ARNS.QWN3.5-9B (este) | 9B denso | 262K (1M con YaRN) | Sí (texto, imagen, vídeo) | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-9B (base) | 9B denso | 262K (1M con YaRN) | Sí | Apache 2.0 | Pesos originales en Hugging Face |
| Qwen3.5-4B-Uncensored-HauhauCS-Aggressive | 4B denso | No disponible | No disponible | Apache 2.0 (heredada) | GGUF en Hugging Face (HauhauCS) |

La diferencia principal frente al modelo base es la eliminación de rechazos; frente a la variante de 4B, el mayor tamaño y la ventana de contexto documentada. No se dispone de datos de benchmarks que permitan comparar rendimiento numérico entre ellos.

## Limitaciones y advertencias

- Al ser una variante "uncensored", el modelo puede generar contenido sensible, ofensivo o potencialmente dañino sin filtros; no es adecuado para aplicaciones orientadas al público sin capas de moderación adicionales.
- Riesgo de alucinación inherente a los modelos de 9B; el modo thinking puede mitigarlo parcialmente pero no lo elimina.
- Aunque el autor afirma "zero capability loss", no hay benchmarks publicados que lo verifiquen; el ajuste podría degradar sutilmente el rendimiento en algunas tareas.
- El modelo puede añadir avisos o disclaimers breves al final de las respuestas (por ejemplo, avisos legales), según el autor; no son rechazos pero pueden resultar molestos en producción.
- La arquitectura es muy reciente (marzo de 2026) y el soporte en llama.cpp es reciente; se requiere una build actualizada y pueden aparecer incompatibilidades en herramientas de terceros.
- La model card etiqueta los idiomas como en, zh y multilingual, pero no detalla el rendimiento por idioma; el soporte real en castellano no está verificado.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el ajuste tienen condiciones que conviene revisar; la redistribución debe mantener la atribución.
- El repositorio tiene pocas descargas (324) y 0 likes, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Maani/ARNS.QWN3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Ajuste uncensored original: https://huggingface.co/HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive
- Variante 4B: https://huggingface.co/HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive
- Perfil del autor del ajuste: https://huggingface.co/HauhauCS
- Qwen Chat: https://chat.qwen.ai
- Discord del autor del ajuste: https://discord.gg/SZ5vacTXYf
