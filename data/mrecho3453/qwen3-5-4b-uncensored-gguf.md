# MrEcho3453/Qwen3.5-4B-Uncensored-GGUF

## Resumen

Qwen3.5-4B-Uncensored-GGUF es una publicación experimental del usuario MrEcho3453 que redistribuye el modelo base Qwen/Qwen3.5-4B en formato GGUF, tras aplicarle una técnica de "abliteration" (ablación de la dirección de rechazo) para eliminar los mecanismos de negativa aprendidos durante el alineamiento. El modelo base es un transformer denso de 4B parámetros desarrollado por Alibaba Qwen, con una arquitectura híbrida que combina atención lineal Gated DeltaNet con atención softmax completa en proporción 3:1, y una ventana de contexto nativa de 262.144 tokens extensible hasta 1M mediante YaRN.

La relevancia de esta ficha reside en que se trata de una compilación comunitaria (no oficial) que añade pesos cuantizados y un codificador visual en BF16 para uso local con llama.cpp y Ollama. El repositorio incluye tres artefactos: pesos en Q4_K_M (~2,71 GB), pesos BF16 completos (~8,42 GB) y el proyector multimodal `mmproj` en BF16 (~676 MB). El modelo declara soporte multilingüe con un vocabulario de 248K tokens repartido entre 201 idiomas, aunque las etiquetas de idioma del repositorio solo listan inglés, chino y multilingüe.

Se trata de un modelo con 4.205.751.296 parámetros reales según safetensors, licencia Apache 2.0 y descargas moderadas (385 en el momento de la consulta). Su carácter "uncensored" lo hace inadecuado para despliegues en producción sin una capa de moderación externa, y su naturaleza experimental implica que no hay benchmarks publicados ni garantías de calidad frente al modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida: Gated DeltaNet (atención lineal) + softmax completa en ratio 3:1, 32 capas |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos; extensible a 1M mediante YaRN |
| Tipos de cuantizacion | Q4_K_M (~2,71 GB) y BF16 (~8,42 GB); el proyector visual `mmproj` en BF16 (~676 MB) |
| Idiomas soportados | Inglés, chino y multilingüe (vocabulario de 248K tokens sobre 201 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto y `mmproj`); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura transformer densa de 32 capas que intercala atención lineal Gated DeltaNet con atención softmax completa en una proporción 3:1. Este diseño híbrido busca reducir el coste computacional y de memoria en contextos largos manteniendo la capacidad de recuperación exacta de la atención completa en una de cada cuatro capas. El vocabulario de 248K tokens cubre 201 idiomas, lo que explica el soporte multilingüe declarado, aunque la model card solo etiqueta explícitamente inglés y chino.

La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base. La modificación introducida por MrEcho3453 consiste en una ablación de la dirección de rechazo (abliteration) sobre los pesos del modelo alineado, un procedimiento que identifica y resta la dirección latente asociada a las respuestas de negativa. No se documentan en la model card ni el método exacto de ablación, ni el conjunto de datos de calibración, ni evaluaciones del impacto de la intervención sobre las capacidades generales. El resultado se distribuye en GGUF, lo que sugiere un pipeline de conversión y cuantización estándar (llama.cpp).

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino y otros idiomas cubiertos por el vocabulario.
- Razonamiento y respuesta a instrucciones sin los mecanismos de rechazo del modelo alineado original (comportamiento "uncensored").
- Procesamiento de imágenes mediante el proyector multimodal `mmproj` en BF16, que habilita entradas visuales junto con texto.
- Contexto largo: ventana nativa de 262.144 tokens, ampliable a 1M con YaRN, adecuada para documentos extensos y conversaciones prolongadas.
- Soporte de tool calling y function calling: no confirmado en la información disponible; la model card no lo menciona explícitamente.
- Razonamiento agéntico multi-paso: no documentado en la información proporcionada.
- Capacidades multilingües derivadas del vocabulario de 248K tokens y 201 idiomas, aunque sin evaluación publicada por idioma.

## Casos de uso

- Investigación sobre alineamiento y direcciones de rechazo: el modelo sirve como sujeto de estudio para comparar el comportamiento del base Qwen3.5-4B frente a la versión abliterada en tareas de negativa, utilidad y coherencia, usando el Q4_K_M en entornos de laboratorio con llama.cpp.
- Experimentación local con contexto largo: con 262.144 tokens nativos, se puede cargar documentación técnica extensa o bases de código completas en una sola pasada para tareas de resumen y extracción, siempre que la VRAM lo permita (el Q4_K_M ocupa ~2,71 GB de pesos).
- Análisis de imágenes en local: emparejando el GGUF Q4_K_M con el `mmproj` BF16, se pueden procesar capturas, diagramas o documentos escaneados en un equipo de sobremesa con GPU de consumo, sin depender de APIs externas.
- Generación creativa sin restricciones de contenido: escritura de ficción, guiones o material editorial donde el modelo base rechazaría ciertos temas; requiere revisión humana por el riesgo de contenido inapropiado.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece Q4_K_M y BF16 del mismo modelo, lo que permite medir la degradación de calidad por cuantización en tareas concretas antes de fijar una variante para un pipeline.
- Prototipado de asistentes conversacionales multilingües: con soporte declarado para inglés, chino y multilingüe, se puede desplegar un chatbot de pruebas vía Ollama (`ollama run hf.co/MrEcho3453/Qwen3.5-4B-Uncensored-GGUF:Q4_K_M`) para validar flujos antes de migrar a un modelo alineado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,71 GB solo para los pesos Q4_K_M; añadir overhead de contexto KV. Con 262.144 tokens de contexto, la caché KV puede crecer de forma significativa, aunque la atención lineal Gated DeltaNet reduce el coste frente a un transformer puramente softmax. El BF16 (~8,42 GB) requiere al menos 10-12 GB de VRAM para contexto corto.
- GPU recomendadas: para Q4_K_M, una RTX 3060 de 12 GB o superior es suficiente en contexto moderado; para BF16, se recomienda RTX 4090 (24 GB), A100 o H100. El `mmproj` BF16 añade ~676 MB.
- Cabe en GPU de consumo: sí, el Q4_K_M cabe en GPUs de 8 GB o más con contexto reducido; el BF16 requiere 12 GB o más.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama, y cualquier runtime compatible con GGUF. No se documenta soporte para vLLM o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-Uncensored (este) | 4,2B densos | 262.144 (1M con YaRN) | Apache 2.0 | GGUF (Q4_K_M, BF16) | Abliterado, experimental, con `mmproj` visual |
| Qwen/Qwen3.5-4B (base) | 4,2B densos | 262.144 (1M con YaRN) | Apache 2.0 | Safetensors | Modelo alineado original, sin ablación |
| Alternativas abliteradas de la familia Qwen | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

La comparación directa con otras variantes abliteradas de la misma familia no está documentada en la información disponible; solo se puede contrastar con el modelo base, del que este repositorio es una derivación cuantizada.

## Limitaciones y advertencias

- La ablación de la dirección de rechazo puede degradar la coherencia, la utilidad general y la calibración del modelo; no se han publicado evaluaciones que cuantifiquen ese impacto.
- Riesgo elevado de generar contenido dañino, ilegal o inexacto: el modelo está diseñado explícitamente para no negarse, por lo que requiere moderación externa en cualquier uso con usuarios finales.
- Riesgo de alucinación inherente a un modelo de 4B parámetros; la ausencia de benchmarks impide estimar su fiabilidad relativa.
- La model card solo etiqueta inglés y chino; el soporte de los 201 idiomas del vocabulario no está evaluado y puede ser desigual.
- El contexto de 1M tokens requiere YaRN y no está verificado en esta compilación; el rendimiento en contextos muy largos puede degradarse.
- Licencia Apache 2.0 permite uso comercial, pero el mantenimiento es comunitario y no oficial: sin garantías de soporte, actualizaciones ni corrección de errores.
- El soporte de tool calling y de razonamiento agéntico no está documentado, por lo que no debe asumirse en pipelines de producción.
- Repositorio con muy baja tracción (1 like, 385 descargas) y creado en 2026: no hay historial de estabilidad ni auditoría de la cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MrEcho3453/Qwen3.5-4B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Perfil del autor: https://huggingface.co/MrEcho3453
- Ejecución con llama.cpp: https://huggingface.co/MrEcho3453/Qwen3.5-4B-Uncensored-GGUF?local-app=llama.cpp
- Ejecución con Ollama: https://huggingface.co/MrEcho3453/Qwen3.5-4B-Uncensored-GGUF?local-app=ollama
