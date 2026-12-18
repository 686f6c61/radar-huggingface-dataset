# mollangspy/Qwen3.5-27B-Uncensored-HauhauCS-Aggressive

## Resumen

Qwen3.5-27B-Uncensored-HauhauCS-Aggressive es un ajuste fino sin censura del modelo Qwen3.5-27B de Qwen, publicado por el usuario mollangspy en Hugging Face y atribuido en la model card al desarrollador HauhauCS. Se distribuye exclusivamente en formato GGUF con cuantizaciones desde BF16 hasta IQ2_M, e incluye un codificador de visión separado (`mmproj`) para entrada multimodal de imagen y vídeo.

El modelo es un transformer denso de 27.000 millones de parámetros y 64 capas con arquitectura híbrida: atención lineal Gated DeltaNet combinada con atención softmax completa en proporción 3:1. Cuenta con 262K tokens de contexto nativo (ampliable a 1M con YaRN), vocabulario de 248K tokens y soporte de 201 idiomas, junto con predicción multi-token (MTP).

Su relevancia radica en ofrecer una versión sin rechazos (la model card afirma 0/465 rechazos) manteniendo supuestamente las capacidades del modelo base, lo que lo hace útil para aplicaciones donde los filtros de seguridad del modelo original resultan restrictivos. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido: Gated DeltaNet (atención lineal) + atención softmax completa, ratio 3:1 |
| Parametros totales | 26.895.998.464 (27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262K tokens nativo; ampliable a 1M con YaRN |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_M, IQ2_M |
| Idiomas soportados | 201 idiomas según la model card (en, zh, multilingual en metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (más `mmproj` f16 para el codificador de visión) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-27B, lanzado el 2 de marzo de 2026, y emplea una arquitectura híbrida que alterna capas de Gated DeltaNet (atención lineal) con capas de atención softmax completa en proporción 3:1 a lo largo de 64 capas. Esta combinación reduce el coste computacional en contextos largos manteniendo la capacidad expresiva de la atención completa. El vocabulario es de 248K tokens y el modelo incluye soporte de predicción multi-token (MTP), técnica que permite generar varios tokens por paso de decodificación y aumentar el throughput.

El ajuste de HauhauCS se presenta como un "uncensoring" sin pérdida de capacidades: según la model card, no se modificaron datasets ni capacidades del modelo original, únicamente se eliminaron los rechazos. La variante "Aggressive" aplica una eliminación de rechazos más agresiva que una hipotética variante "Balanced". No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset) ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en 201 idiomas, con especial cobertura de inglés y chino.
- Modo de razonamiento ("thinking mode") activado por defecto, con parámetros de muestreo recomendados distintos al modo sin razonamiento. La model card menciona etiquetas think para delimitar el razonamiento.
- Capacidades multimodales nativas: entrada de texto, imagen y vídeo mediante el archivo `mmproj` (codificador de visión f16 de 885 MB).
- Contexto largo de 262K tokens, ampliable a 1M con YaRN; la model card recomienda mantener al menos 128K de contexto para preservar las capacidades de razonamiento.
- Predicción multi-token (MTP) para acelerar la generación.
- Comportamiento sin rechazos: la model card afirma 0/465 rechazos en su evaluación, aunque el modelo puede añadir ocasionalmente un descargo breve al final de la respuesta (por ejemplo, avisos de que la información no constituye asesoramiento legal), heredado del entrenamiento del modelo base.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni uso como agente multi-paso.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo permite estudiar el comportamiento de un LLM sin filtros de rechazo, comparando sus respuestas con las del Qwen3.5-27B original para analizar qué elimina el ajuste de censura y qué efectos secundarios introduce.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa con temáticas que los modelos alineados suelen rechazar, aprovechando el contexto de 262K tokens para mantener coherencia en textos largos.
- Análisis de documentos extensos: procesamiento de contratos, informes técnicos o expedientes de cientos de miles de tokens gracias a la ventana nativa de 262K y a la arquitectura híbrida que reduce el coste de atención en contextos largos.
- Procesamiento multimodal local: descripción y análisis de imágenes y vídeo en entornos sin conexión usando llama.cpp o LM Studio con el archivo `mmproj`, útil para clasificación de contenido visual o extracción de información de capturas y fotogramas.
- Despliegue en hardware de consumo: las cuantizaciones IQ3_M (12 GB) e IQ2_M (8,8 GB) permiten ejecutar el modelo en GPUs de consumo con 12-16 GB de VRAM, habilitando asistentes conversacionales locales para uso personal o prototipado.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece nueve niveles de cuantización, lo que permite medir la degradación de calidad entre BF16 y los formatos de baja precisión con matriz de importancia (IQ) en tareas concretas.
- Traducción y atención multilingüe: con 201 idiomas y un vocabulario de 248K tokens, puede emplearse en pipelines de traducción o atención al cliente multilingüe, siempre que el caso de uso tolere la ausencia de filtros de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica mencionada es la afirmación de la model card de "0/465 rechazos" en su evaluación de censura, sin datos de MMLU, HumanEval, GSM8K ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia según el tamaño de los archivos GGUF publicados: BF16 51 GB, Q8_0 27 GB, Q6_K 21 GB, Q5_K_M 19 GB, Q4_K_M 16 GB, IQ4_XS 14 GB, Q3_K_M 13 GB, IQ3_M 12 GB, IQ2_M 8,8 GB. A esto hay que sumar el `mmproj` de 885 MB si se usa entrada visual y el espacio de caché KV, que crece con la longitud de contexto (la model card recomienda mantener al menos 128K).
- GPU recomendadas: no se especifican en la información disponible. Por tamaño de pesos, las cuantizaciones Q4_K_M e inferiores caben en GPUs de consumo de 16-24 GB (por ejemplo, RTX 4090 o RTX 3090); las cuantizaciones Q6_K y superiores requieren GPUs de 24 GB o más, y BF16 requiere hardware de clase A100/H100 de 80 GB o repartir el modelo entre varias GPUs.
- Cabe en GPU de consumo: sí, con cuantizaciones IQ2_M, IQ3_M, Q3_K_M, IQ4_XS y Q4_K_M en tarjetas de 12-24 GB.
- Opciones de despliegue: llama.cpp, LM Studio, Jan y koboldcpp según la model card. Para producción y alto throughput, la model card recomienda vLLM, SGLang o KTransformers. La model card advierte de que la arquitectura es nueva (marzo de 2026) y que el soporte en llama.cpp llegó muy recientemente, por lo que es necesario usar una build reciente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen3.5-27B-Uncensored-HauhauCS-Aggressive | 27B denso | 262K (1M con YaRN) | Sí (texto, imagen, vídeo) | Apache 2.0 | GGUF | Sin rechazos según la model card |
| Qwen3.5-27B (base) | 27B denso | 262K (1M con YaRN) | Sí | Apache 2.0 | No disponible en la información | Modelo original con alineación de seguridad de Qwen |
| Qwen3.5-9B-Uncensored-HauhauCS-Aggressive | 9B | No disponible | No disponible | No disponible | GGUF | Variante menor del mismo autor de uncensoring |
| Qwen3.5-4B-Uncensored-HauhauCS-Aggressive | 4B | No disponible | No disponible | No disponible | GGUF | Variante menor del mismo autor de uncensoring |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada; la comparación se limita a tamaño, contexto y licencia.

## Limitaciones y advertencias

- El ajuste elimina los rechazos de forma deliberada: el modelo generará contenido que los modelos alineados bloquean, incluido potencialmente contenido dañino, ilegal o peligroso. Su uso en producción exige filtros externos si el caso de uso lo requiere.
- La model card indica que el modelo puede añadir ocasionalmente descargos breves al final de las respuestas (por ejemplo, avisos de que la información no es asesoramiento legal), heredados del modelo base; no son rechazos, pero afectan al formato de salida.
- La afirmación de "0/465 rechazos" y de "cero pérdida de capacidad" proviene del autor y no está respaldada por benchmarks independientes en la información disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue publicado el 18 de diciembre de 2026, por lo que carece de validación comunitaria.
- La arquitectura es muy reciente (marzo de 2026) y el soporte en llama.cpp llegó tarde; versiones antiguas de los runtimes pueden no cargar el modelo correctamente.
- La model card recomienda mantener al menos 128K de contexto para preservar las capacidades de razonamiento; ventanas más cortas pueden degradar el modo thinking.
- El contexto de 262K exige una caché KV considerable; en GPUs de consumo con cuantizaciones bajas, la longitud efectiva de contexto estará limitada por la VRAM disponible.
- Riesgo de alucinación: no se documenta ninguna evaluación de fiabilidad o tasas de alucinación en la información disponible.
- Aunque la licencia declarada es Apache 2.0, el modelo deriva de Qwen3.5-27B; conviene verificar las condiciones de uso del modelo base antes de un despliegue comercial.
- Sesgos conocidos: no se documentan en la información disponible; al eliminar los rechazos es esperable que afloren sesgos y contenido que el modelo base mitigaba.
- Los idiomas con mejor cobertura son inglés y chino; el resto de los 201 idiomas declarados no tiene evaluación publicada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/mollangspy/Qwen3.5-27B-Uncensored-HauhauCS-Aggressive
- Modelo base Qwen3.5-27B: https://huggingface.co/Qwen/Qwen3.5-27B
- Variante 9B: https://huggingface.co/HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive
- Variante 4B: https://huggingface.co/HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive
- Repositorio del autor HauhauCS: https://huggingface.co/HauhauCS
- Discord del autor: https://discord.gg/SZ5vacTXYf
