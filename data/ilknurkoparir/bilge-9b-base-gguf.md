# ilknurkoparir/bilge-9b-base-gguf

## Resumen

Bilge-9B-Base GGUF es la conversión a formato GGUF del modelo base BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM (Turquía). Se trata de un modelo de lenguaje de 9.031.693.312 parámetros orientado específicamente al turco, con una arquitectura basada en Qwen3 (según los tags del repositorio) y un tokenizador entrenado de forma específica para reducir el número de tokens necesarios para representar texto en turco.

La relevancia de esta ficha radica en dos factores. Primero, es una de las pocas alternativas abiertas de tamaño medio (9B) con entrenamiento y tokenización optimizados para turco, un idioma con morfología aglutinante que penaliza especialmente a los tokenizadores genéricos. Segundo, esta conversión GGUF permite ejecutar el modelo en hardware de consumo: la cuantización Q4_K_M ocupa 5,53 GB y cabe en una GPU de 6 GB VRAM.

La conversión es un trabajo independiente del autor ilknurkoparir y no está respaldada ni aprobada oficialmente por TÜBİTAK BİLGEM, según indica la propia model card. El repositorio acumula 2.169 descargas y 3 likes en el momento de la consulta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según tags del repositorio) |
| Parametros totales | 9.031.693.312 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4 bits, 5,53 GB) y F16 (16 bits, 18,1 GB) |
| Idiomas soportados | Turco (tr) |
| Licencia | tubitak-bilge-topluluk-lisansi (licencia comunitaria TÜBİTAK BİLGEM, license: other) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Qwen3, según los tags del repositorio, con 9.031.693.312 parámetros. No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Al tratarse de un modelo "Base" (no instruct), no cabe esperar un ajuste específico de instrucciones.

La innovación técnica más destacable documentada es el tokenizador, entrenado específicamente para turco. En una comparación sobre 14 frases turcas (88 palabras), Qwen3-8B-Base requirió 281 tokens (3,19 tokens por palabra) mientras que Bilge-9B-Base requirió 148 tokens (1,68 tokens por palabra), aproximadamente un 47% menos. Esta compresión reduce el coste de inferencia, el uso de memoria y permite encajar más texto en la ventana de contexto. El tokenizador no se ve afectado por la cuantización, por lo que los resultados de tokenización son válidos también para la versión Q4_K_M.

## Capacidades

- Generación de texto en turco como idioma principal.
- Modelo base (no instruct): no está ajustado para seguir instrucciones conversacionales; su uso natural es la continuación de texto y el fine-tuning posterior.
- Conocimiento de expresiones idiomáticas y proverbios turcos: en un test de completado de 22 proverbios y deyim, obtuvo 12/22 en exacto zero-shot y 19/22 en exacto few-shot, frente a 1/22 y 2/22 de Qwen3-8B-Base.
- Razonamiento matemático básico en turco: 52,69% en GSM8K-TR con la versión Q4_K_M (5-shot).
- Comprensión lectora y sentido común en turco: evaluado en ARC-Challenge-TR, Hellaswag-TR y PIQA-TR.
- Compatible con llama.cpp y con endpoints compatibles (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible (no documentado; al ser modelo base, no se espera).
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: limitadas al turco según los metadatos (language: tr).
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Fine-tuning para atención al cliente en turco: al ser un modelo base con tokenizador eficiente en turco, sirve como punto de partida para ajustar un asistente conversacional con un coste de tokens por palabra un 47% menor que alternativas genéricas, lo que abarata el entrenamiento y la inferencia.
- Generación y autocompletado de texto en turco en local: la versión Q4_K_M cabe en 6 GB VRAM y produce ~20 tokens/s en una RTX 3060, adecuada para prototipos de escritura asistida, resúmenes o generación de contenido en portátiles o equipos de consumo.
- Clasificación y análisis de textos turcos: el modelo base puede ajustarse (fine-tuning) para tareas de clasificación, análisis de sentimiento o extracción de información sobre corpus en turco, aprovechando su tokenización compacta.
- Evaluación de modelos y benchmarking lingüístico: útil como referencia para comparar el impacto de la tokenización específica de idioma frente a modelos multilingües de tamaño similar (Qwen3-8B-Base).
- Investigación sobre cuantización: el repositorio documenta métricas de pérdida de precisión (menos de 1 punto en todos los benchmarks entre F16 y Q4_K_M), por lo que sirve como caso de estudio reproducible de cuantización 4-bit en modelos de 9B.
- Despliegue en entornos con recursos limitados mediante llama.cpp: integrable en pipelines locales con `llama-cli` o servidores compatibles con endpoints, útil para demos internas o entornos sin acceso a la nube.
- Procesamiento de documentos largos en turco: aunque la longitud de contexto no está documentada, la reducción de tokens por palabra permite procesar más contenido por ventana de contexto que modelos con tokenizadores genéricos.

## Benchmarks y rendimiento

Resultados publicados en la model card (origen: autor de la conversión; el modelo base es de BILGEM-AI). Comparación entre el modelo original en F16 y la versión Q4_K_M:

| Benchmark | Shot | Original (F16) | Q4_K_M | Diferencia | Rendimiento conservado |
|---|---|---|---|---|---|
| ARC-Challenge-TR | 25 | 51,36% | 50,76% | −0,60 | 98,8% |
| Hellaswag-TR | 10 | 67,31% | 66,98% | −0,33 | 99,5% |
| PIQA-TR | 0 | 70,29% | 70,02% | −0,27 | 99,6% |
| GSM8K-TR | 5 | 53,30% | 52,69% | −0,61 | 98,9% |

La pérdida por cuantización 4-bit no supera 1 punto en ningún test.

Comparación de completado de proverbios y deyim turcos (22 casos):

| Modelo | Zero-shot (exacto) | Zero-shot (parcial) | Few-shot (exacto) | Few-shot (parcial) |
|---|---|---|---|---|
| Qwen3-8B-Base | 1/22 | 2/22 | 2/22 | 5/22 |
| Bilge-9B-Base | 12/22 | 16/22 | 19/22 | 21/22 |

Métricas de inferencia en RTX 3060 (6 GB VRAM) con llama.cpp y Q4_K_M:

| Metrica | Valor |
|---|---|
| Tamano del modelo | 5,53 GB |
| Tiempo hasta primer token (TTFT) | 48 ms |
| Tokens por segundo | 19,96 token/s |
| Energia por token | 2,03 J/token |
| Energia total GPU | 717,5 J (0,199 Wh) |
| Duracion de la inferencia | 17,83 s |
| VRAM maxima | 5089 MB |
| RAM maxima | 1773 MB |
| Temperatura CPU | 67,8 → 78,5 °C |
| Temperatura GPU | 42 → 50 °C |

## Requisitos de hardware

- VRAM estimada: 5,53 GB para Q4_K_M (5089 MB de pico medidos en RTX 3060); 18,1 GB para F16 (se recomienda al menos ~24 GB de VRAM para la versión F16).
- GPU recomendadas: RTX 3060 de 6 GB (Q4_K_M, ~20 tokens/s medidos); cualquier GPU con ≥6 GB VRAM para Q4_K_M; para F16 se necesita una GPU de ~24 GB (p. ej. RTX 3090, RTX 4090, A5000) o superior.
- Cabe en GPU de consumo: sí, la versión Q4_K_M cabe en tarjetas de 6 GB como la RTX 3060. La versión F16 no cabe en la mayoría de portátiles y se ejecuta lentamente en ellos.
- Opciones de despliegue: llama.cpp (comando documentado `llama-cli -m bilge-9b-base-Q4_K_M.gguf -ngl 99 -p "..."`), servidores compatibles con endpoints (tag endpoints_compatible); otras herramientas GGUF como Ollama o TGI no están documentadas en la información disponible.
- Latencia y throughput estimados: TTFT de 48 ms y ~20 tokens/s en RTX 3060 con Q4_K_M; consumo de 2,03 J/token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en turco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bilge-9B-Base GGUF (Q4_K_M) | ~9B | no disponible | ARC-Challenge-TR 50,76%; Hellaswag-TR 66,98%; PIQA-TR 70,02%; GSM8K-TR 52,69%; 19/22 proverbios few-shot | tubitak-bilge-topluluk-lisansi | GGUF en Hugging Face |
| Qwen3-8B-Base | ~8B | no disponible en la información | 2/22 proverbios few-shot (único dato comparativo publicado) | no disponible en la información | no disponible en la información |
| Otros modelos de 9B orientados a turco | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa publicada en la model card es frente a Qwen3-8B-Base, limitada a tokenización y completado de proverbios. No hay datos comparativos de benchmarks completos frente a otros modelos en la información disponible.

## Limitaciones y advertencias

- Es un modelo base, no instruct: no está ajustado para seguir instrucciones ni para mantener conversaciones; requiere fine-tuning o prompting de continuación para tareas concretas.
- Idioma: soporta únicamente turco según los metadatos; no se espera buen rendimiento en castellano u otros idiomas.
- Longitud de contexto no documentada: no se puede planificar el uso en tareas de contexto largo sin verificar la configuración del modelo base.
- La conversión GGUF es un trabajo independiente de ilknurkoparir y no está aprobada ni respaldada por TÜBİTAK BİLGEM; para producción conviene validar frente al modelo base oficial.
- Licencia: tubitak-bilge-topluluk-lisansi (licencia comunitaria); las condiciones exactas de uso comercial no están detalladas en la información disponible y deben consultarse en el archivo LICENSE del repositorio.
- Riesgo de alucinación: inherente a un modelo base de 9B; los benchmarks publicados (ARC-Challenge-TR ~51%, GSM8K-TR ~53%) indican un rendimiento moderado en razonamiento y matemáticas.
- Los benchmarks de la model card están en turco y fueron ejecutados por el autor de la conversión; no hay validación independiente publicada.
- La versión F16 (18,1 GB) no cabe en la mayoría de portátiles y se ejecuta lentamente en hardware de consumo.
- El repositorio ocupa 23,6 GB en total; descargar solo el archivo GGUF necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ilknurkoparir/bilge-9b-base-gguf
- Modelo base oficial: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia (archivo LICENSE del repositorio): https://huggingface.co/ilknurkoparir/bilge-9b-base-gguf/blob/main/LICENSE
- Imagen de portada de la model card: https://cdn-uploads.huggingface.co/production/uploads/6a130f89a5de9d5481e2acae/NzT9YdbFyLqdlTZB_8nMI.png
