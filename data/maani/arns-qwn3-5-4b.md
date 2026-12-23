# Maani/ARNS.QWN3.5-4B

## Resumen

ARNS.QWN3.5-4B es una redistribución en formato GGUF del modelo Qwen3.5-4B-Uncensored-HauhauCS-Aggressive, publicado por el usuario Maani en Hugging Face. Se trata de una variante sin censura (uncensored) del modelo base Qwen3.5-4B de Alibaba, con los filtros de rechazo eliminados por el autor original HauhauCS. El repositorio incluye cuantizaciones en BF16, Q8_0, Q6_K y Q4_K_M, además de un codificador visual (mmproj) que habilita el procesamiento multimodal de imagen y vídeo.

El modelo emplea una arquitectura híbrida de 4.205 millones de parámetros densos con 32 capas, combinando Gated DeltaNet (atención lineal) con atención softmax completa en proporción 3:1. Dispone de una ventana de contexto nativa de 262.000 tokens, ampliable a 1 millón mediante YaRN, y soporta predicción multi-token (MTP). Su relevancia radica en ofrecer un modelo multimodal de 4B con contexto muy largo y sin restricciones de rechazo, distribuido en GGUF para su uso en entornos locales como llama.cpp, LM Studio o Jan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet (atención lineal) + atención softmax completa (proporción 3:1), 32 capas |
| Parametros totales | 4.205.751.296 (4B densos) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.000 tokens nativos, ampliable a 1M con YaRN |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M |
| Idiomas soportados | Inglés, chino y multilingüe (201 idiomas según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (más archivo mmproj BF16 para el codificador visual) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B utiliza una arquitectura híbrida que alterna capas de Gated DeltaNet (atención lineal) con capas de atención softmax completa en una proporción 3:1, lo que reduce el coste computacional del contexto largo manteniendo capacidad de atención global. Incluye soporte de predicción multi-token (MTP) y un vocabulario de 248.000 tokens. La variante de HauhauCS elimina los mecanismos de rechazo mediante ajuste fino, declarando 0 rechazos en 465 pruebas sin pérdida de capacidades respecto al modelo base.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada. La variante "Aggressive" aplica una eliminación más agresiva de rechazos que la variante "Balanced", aunque puede añadir ocasionalmente avisos breves al final de las respuestas (integrados en el entrenamiento del modelo base, no como rechazo).

## Capacidades

- Generación de texto en modo conversacional y de razonamiento (thinking mode por defecto, con etiquetas think).
- Procesamiento multimodal nativo: texto, imagen y vídeo (requiere el archivo mmproj junto al GGUF principal).
- Razonamiento multi-paso y modo de pensamiento (thinking mode) con parámetros de muestreo específicos.
- Capacidades multilingües: 201 idiomas según la model card, con soporte destacado de inglés y chino.
- Predicción multi-token (MTP) para acelerar la generación.
- Contexto largo de 262.000 tokens nativos, ampliable a 1 millón con YaRN.
- Comportamiento sin rechazos (0/465 refusals declarados).
- Compatible con endpoints de la API de Hugging Face (tag endpoints_compatible).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 262.000 tokens, lo que permite mantener historiales extensos de cliente sin truncamiento.
- Análisis de documentos largos: con 262K de contexto nativo (y hasta 1M con YaRN), es adecuado para resumir o extraer información de contratos, informes o expedientes extensos en una sola pasada.
- Procesamiento de imagen y vídeo en local: gracias al codificador visual mmproj, puede describir imágenes, extraer texto de capturas o analizar fotogramas de vídeo en entornos sin conexión.
- Generación de contenido sin restricciones editoriales: para casos de uso creativo o investigación donde se requiere evitar rechazos automáticos, la variante uncensored genera el contenido completo.
- Asistente de código y razonamiento técnico: el modo thinking y el soporte multilingüe permiten resolver problemas de programación y matemáticas con cadenas de razonamiento explícitas.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_M (2,6 GB) y Q6_K (3,3 GB) permiten ejecutar el modelo en GPUs de consumo y equipos con poca VRAM.
- Investigación sobre seguridad y alineación: al ser una variante sin censura, sirve para estudiar el comportamiento de modelos sin filtros de rechazo en condiciones controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 requiere aproximadamente 7,9 GB de pesos más overhead; Q8_0 unos 4,2 GB; Q6_K unos 3,3 GB; Q4_K_M unos 2,6 GB. El codificador visual mmproj añade 645 MB en BF16.
- GPU recomendadas: para BF16, GPU con 16 GB o más (RTX 4080/4090, A100, H100). Para Q4_K_M, cabe en GPUs de 6-8 GB (RTX 3060, RTX 4060).
- Cabe en GPU de consumo: sí, en cuantizaciones Q4_K_M y Q6_K en GPUs de 8 GB o más; Q8_0 en GPUs de 12 GB o más.
- Opciones de despliegue: llama.cpp, LM Studio, Jan, koboldcpp; para producción y alto rendimiento, la model card recomienda vLLM, SGLang o KTransformers.
- Latencia y throughput: no disponibles en la información proporcionada. La model card advierte que la arquitectura es reciente (publicada el 2026-03-02) y que el soporte en llama.cpp es muy reciente, por lo que se recomienda usar una build actualizada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ARNS.QWN3.5-4B (este) | 4B densos | 262K (1M con YaRN) | Sí (texto, imagen, vídeo) | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-4B (base) | 4B densos | 262K (1M con YaRN) | Sí | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3.5-4B-Uncensored-HauhauCS-Aggressive | 4B densos | 262K (1M con YaRN) | Sí | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-9B-Uncensored-HauhauCS-Aggressive | 9B densos | No disponible | Sí (según model card) | No disponible | GGUF en Hugging Face |

El modelo es esencialmente idéntico en arquitectura y capacidades al Qwen3.5-4B base y a la variante de HauhauCS; la diferencia principal es la redistribución bajo el identificador Maani/ARNS.QWN3.5-4B con el mismo conjunto de cuantizaciones GGUF.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser una variante uncensored, puede generar contenido sensible o inapropiado sin filtros.
- Riesgo de alucinación: no se han publicado evaluaciones específicas; como modelo de 4B, el riesgo de alucinación es inherente y debe mitigarse con verificación externa.
- Limitaciones de contexto o idioma: la model card recomienda mantener al menos 128K de contexto para preservar las capacidades de razonamiento (thinking mode). Aunque declara 201 idiomas, el soporte destacado es inglés y chino.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la variante uncensored puede no ser adecuada para productos orientados al público sin moderación adicional.
- Caveats para producción: la arquitectura es muy reciente (2026-03-02) y el soporte en llama.cpp es reciente; se recomienda usar builds actualizadas. Para alto rendimiento, usar vLLM, SGLang o KTransformers. El modelo puede añadir avisos breves al final de las respuestas (integrados en el entrenamiento base, no como rechazo).
- La variante "Aggressive" es más permisiva que la "Balanced"; si se requiere un equilibrio, puede ser preferible la variante Balanced (no incluida en este repositorio).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Maani/ARNS.QWN3.5-4B
- Modelo original de HauhauCS: https://huggingface.co/HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante 9B de HauhauCS: https://huggingface.co/HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive
- Perfil de HauhauCS: https://huggingface.co/HauhauCS
- Qwen Chat: https://chat.qwen.ai
- Discord de HauhauCS: https://discord.gg/SZ5vacTXYf
