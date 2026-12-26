# deeno13/Swift-Qwen4-35B-A3B-Hermes-LoRA-Merged

## Resumen

Swift-Qwen4-35B-A3B-Hermes-LoRA-Merged es un derivado de Qwen4-35B-A3B publicado por el usuario deeno13 en Hugging Face, con licencia Apache 2.0. Se distribuye como un merge de un LoRA de ajuste fino sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo de arquitectura MoE con atención híbrida y pipeline declarado image-text-to-text, lo que indica capacidades multimodales de entrada (imagen y texto) además de generación de texto. Los tags del repositorio lo etiquetan como modelo de razonamiento con "efficient-thinking" y "token-efficient", orientado a post-entrenamiento y a tareas agénticas como Terminal-Bench.

El linaje declarado en la model card es relevante: el material de referencia describe Swift Qwen4-35B-A3B de UkisAI como derivado de Qwen4-35B-A3B que reduce el consumo de tokens de razonamiento (un 54,2 % menos de tokens de pensamiento en mediana en Terminal-Bench 2.1 y un 48,2 % menos en media) manteniendo o mejorando el rendimiento en código, matemáticas, seguimiento de instrucciones y benchmarks agénticos. La ficha corresponde al repositorio de deeno13, que aparece como un merge de LoRA sobre ese linaje; no hay información publicada específica sobre el proceso de ajuste de este repositorio concreto.

El modelo es relevante para desarrolladores que necesitan un MoE de razonamiento con ventana de contexto amplia y comportamiento agéntico eficiente en tokens, con la salvedad de que el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atención híbrida (familia Qwen4); pipeline image-text-to-text |
| Parametros totales | 35B (según el identificador del modelo; recuento no verificado) |
| Parametros activos | 3B (según el identificador A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en este repositorio; la model card enlaza variantes GGUF y GSQ-RCO GGUF del linaje UkisAI |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 113,7 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con arquitectura Mixture-of-Experts y atención híbrida. El repositorio de deeno13 corresponde a un merge de LoRA sobre ese base, orientado a comportamiento estilo Hermes. No se han publicado detalles sobre el dataset, el número de tokens de entrenamiento, el número de pasos de ajuste ni las técnicas de post-entrenamiento aplicadas específicamente en este merge.

La documentación del linaje UkisAI describe un enfoque de post-entrenamiento basado en destilación on-policy contextual (arXiv:2608.07935) y "adaptive entropy-sparing" (arXiv:2611.11901), con penalización de tokens de alta entropía asociados a sobre-razonamiento patológico, sin recompensar directamente la brevedad. Además, introduce destilación on-policy con módulos desacoplados para la arquitectura MoE con atención híbrida de Qwen4: en los bloques MoE/MLP enrutados se fuerza una reducción agresiva de tokens, mientras que las capas de atención se anclan con KL al modelo base para preservar la precisión en tareas agénticas de horizonte largo. No hay confirmación de que este merge de deeno13 haya aplicado exactamente esas técnicas.

## Capacidades

- Generación de texto y razonamiento, con etiquetas think para modos de pensamiento explícito en el linaje de referencia.
- Razonamiento eficiente en tokens: reducción documentada de tokens de pensamiento respecto al modelo base en el linaje UkisAI.
- Entrada multimodal imagen-texto (pipeline declarado image-text-to-text).
- Capacidades de código y matemáticas (LiveCodeBench, AIME, DeepSWE en la evaluación del linaje).
- Comportamiento agéntico y de resolución de tareas en terminal (Terminal-Bench).
- Seguimiento de instrucciones.
- Soporte de tool calling y function calling: no disponible para este repositorio.
- Multi-turno y razonamiento multi-paso: no disponible para este repositorio.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistencia de programación en editor o CLI: el modelo está orientado a razonamiento con tokens eficientes, por lo que sirve para autocompletado y corrección de código en sesiones interactivas donde el coste por token importa; la mejora documentada en LiveCodeBench del linaje respalda este uso.
- Automatización de tareas de terminal y CI/CD: con el foco agéntico y Terminal-Bench del linaje, puede ejecutar secuencias de comandos y diagnosticar fallos en pipelines de integración.
- Análisis de capturas de pantalla o diagramas con salida textual: el pipeline image-text-to-text permite describir o interpretar imágenes proporcionadas junto con una pregunta de texto.
- Resolución asistida de problemas matemáticos en entornos educativos: la evaluación del linaje incluye AIME 2026, lo que lo hace adecuado para pasos de razonamiento con reducción de tokens superfluos.
- Despliegue en entornos con presupuesto de contexto ajustado: la reducción de tokens de pensamiento permite encajar más iteraciones en la misma ventana, útil para pipelines de agente con múltiples llamadas.
- Prototipado de asistentes de ingeniería con razonamiento verificable: las etiquetas think permiten separar el razonamiento del resultado final en la salida.
- Evaluación comparativa interna de modelos: al ser un merge Apache 2.0 puede servir como baseline interno frente al Qwen4-35B-A3B original en pruebas de regresión.

## Benchmarks y rendimiento

Resultados publicados para el linaje Swift Qwen4-35B-A3B (base Qwen4-35B-A3B), promedios sobre cinco semillas (0–4):

| Benchmark | Base | Swift | Diferencia |
|---|---|---|---|
| Terminal-Bench 2.1 | no disponible en el extracto | no disponible en el extracto | ~+7,0 pp |
| LiveCodeBench | no disponible en el extracto | no disponible en el extracto | +7,1 pp |
| AIME 2026 | no disponible en el extracto | no disponible en el extracto | +1,3 pp |
| DeepSWE v1.1 | no disponible en el extracto | no disponible en el extracto | +1,2 pp |
| Tokens de pensamiento, Terminal-Bench 2.1 (mediana) | referencia | −54,2 % | — |
| Tokens de pensamiento, Terminal-Bench 2.1 (media) | referencia | −48,2 % | — |

No se han publicado resultados de benchmarks específicos para el merge de deeno13 en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el tamaño del repositorio es de 113,7 GB en safetensors, lo que sugiere pesos en precisión alta que no caben íntegramente en GPU de consumo sin cuantización.
- Para cuantizaciones de 4 bits de un MoE de 35B se puede asumir un rango aproximado de 20–25 GB de VRAM, pero es una estimación no confirmada por el autor.
- GPU recomendadas: no especificadas. Para el tamaño bruto de 113,7 GB harían falta múltiples GPU de datacenter (A100/H100 de 80 GB) o cuantización.
- Opciones de despliegue: transformers (biblioteca declarada); el linaje UkisAI publica variantes GGUF y GSQ-RCO GGUF compatibles con llama.cpp y Ollama. No se indican opciones para este repositorio concreto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | disponibilidad de benchmarks |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Hermes-LoRA-Merged (deeno13) | 35B totales / 3B activos (no verificado) | no disponible | Apache 2.0 | no disponible para el merge |
| Swift Qwen4-35B-A3B (ukisai) | 35B / 3B (no verificado) | no disponible | Apache 2.0 | sí (tabla anterior) |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B (no verificado) | no disponible | Apache 2.0 (según repo) | sí (comparativa del linaje) |

No se dispone de datos que permitan comparar el merge de deeno13 con otros modelos de la misma categoría fuera del linaje Qwen4.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes; no hay validación comunitaria ni informes independientes de calidad.
- Riesgo de alucinación: como en modelos de razonamiento de esta familia, no hay evidencia publicada específica para este merge.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se debe asumir cobertura multilingüe.
- La model card del linaje enlaza una licencia en ukisai/Swift-Qwen4-35B-A3B; la licencia declarada en este repositorio es apache-2.0, pero conviene verificar los términos aplicables antes de uso comercial.
- El proceso de merge de LoRA no está documentado: no se conoce la magnitud del cambio respecto al modelo base ni su impacto en la evaluación.
- El repositorio está marcado como `gated: true` en la model card, lo que puede impedir el acceso sin aceptar condiciones.
- La ventana de contexto no está publicada, por lo que no debe asumirse soporte para despliegues de contexto largo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/deeno13/Swift-Qwen4-35B-A3B-Hermes-LoRA-Merged
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio del linaje UkisAI: https://ukisai.com
- Producto Swift: https://ukisai.com/products/swift
- Variante GGUF del linaje: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- Variante GSQ-RCO GGUF del linaje: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Paper de destilación on-policy contextual: https://arxiv.org/pdf/2608.07935
- Paper de adaptive entropy-sparing: https://arxiv.org/pdf/2611.11901v1
- Protocolos de evaluación: https://github.com/UkisAI/Benchmark_configs
