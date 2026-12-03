# MrEcho3453/Qwen3.5-4B-Uncensored-GGUF

## Resumen

Qwen3.5-4B-Uncensored-GGUF es una versión "abliterated" (sin censura, con la dirección de rechazo eliminada del modelo) del modelo base Qwen/Qwen3.5-4B, cuantizada a GGUF en formato Q4_K_M y publicada por el usuario MrEcho3453 (Soumalya Mandal). Se trata de un lanzamiento experimental orientado a la investigación sobre comportamiento de rechazo y desbloqueo de modelos, no a un uso productivo estable. El modelo conserva la arquitectura del original: un transformer denso de 4B parámetros con 32 capas y atención híbrida que combina Gated DeltaNet (atención lineal) con atención softmax completa en una proporción 3:1.

El modelo base Qwen3.5-4B es desarrollado por Alibaba Qwen y se distribuye bajo licencia Apache 2.0. Esta versión mantiene esa licencia y hereda las capacidades del original: ventana de contexto nativa de 262.144 tokens (extensible hasta 1M mediante YaRN) y un vocabulario de 248K tokens que cubre 201 idiomas. El único artefacto incluido es el archivo GGUF Q4_K_M de aproximadamente 2,71 GB, que contiene únicamente los pesos de texto (sin proyector multimodal `mmproj`).

La relevancia de esta ficha es doble: por un lado, documenta un ejemplo de cuantización GGUF de un modelo Qwen3.5 de 4B con atención híbrida, útil para despliegue local; por otro, advierte de que se trata de un modelo experimental sin benchmarks publicados, con muy pocas descargas (126) y un solo "like", lo que desaconseja su uso en producción sin una evaluación propia y exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida: Gated DeltaNet (atención lineal) + atención softmax completa en proporción 3:1, 32 capas |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1M mediante YaRN |
| Tipos de cuantizacion | Q4_K_M (único artefacto publicado) |
| Idiomas soportados | en, zh, multilingual (vocabulario de 248K tokens sobre 201 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `Qwen3.5-4B-Uncensored-MrEcho3453-Q4_K_M.gguf`, ~2,71 GB) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen3.5-4B: un transformer denso de 32 capas que sustituye parte de las capas de atención softmax por capas de Gated DeltaNet, un mecanismo de atención lineal con compuertas. La proporción indicada por el autor es de 3 capas de atención lineal por cada capa de atención softmax completa. Esta combinación busca reducir el coste computacional y de memoria en contextos largos manteniendo la calidad de la atención completa en un subconjunto de capas. El vocabulario es de 248K tokens y cubre 201 idiomas.

No se dispone de información sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada; esos datos corresponden a la model card de Qwen/Qwen3.5-4B, que no se ha incluido aquí. Respecto a esta versión concreta, el autor solo indica que es un lanzamiento "abliterated" experimental: se ha eliminado la dirección de rechazo mediante técnicas de abliteration sobre los pesos del modelo base, y posteriormente se ha cuantizado a GGUF Q4_K_M. No se detalla la metodología exacta de abliteration, el conjunto de prompts utilizado para calcular la dirección de rechazo ni las métricas de degradación resultantes.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3.5-4B.
- Razonamiento y respuesta a instrucciones en inglés, chino y otros idiomas cubiertos por el vocabulario multilingüe.
- Capacidades de código y matemáticas presumiblemente heredadas del modelo base, aunque no se documentan explícitamente en la información disponible.
- Soporte de contexto largo: hasta 262.144 tokens nativos y hasta 1M con YaRN, lo que permite procesar documentos extensos o conversaciones muy largas.
- Comportamiento "uncensored": el modelo ha sido modificado para reducir los rechazos ante peticiones que el modelo base rechazaría; esta es la característica diferencial del lanzamiento.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información proporcionada; la ausencia del proyector `mmproj` indica que esta versión GGUF es solo de texto.
- No se documenta un modo "thinking" explícito ni decodificación especulativa en la información disponible.

## Casos de uso

- Investigación sobre comportamiento de rechazo: el modelo sirve para estudiar cómo la abliteration afecta a la tasa de rechazos y a la calidad de las respuestas, comparando con el modelo base Qwen3.5-4B en el mismo conjunto de prompts.
- Evaluación de robustez y seguridad: útil para probar clasificadores de seguridad, filtros de contenido o sistemas de moderación frente a un modelo que no aplica rechazos por defecto.
- Despliegue local en hardware modesto: al ocupar ~2,71 GB en Q4_K_M, puede ejecutarse en portátiles con GPU de consumo o incluso en CPU mediante llama.cpp u Ollama, lo que facilita experimentación sin infraestructura dedicada.
- Procesamiento de documentos largos en local: la ventana de 262.144 tokens permite resumir o extraer información de documentos extensos en un equipo personal, aunque la calidad en contextos tan largos no está validada en esta versión.
- Pruebas de conversación multilingüe: el vocabulario de 248K tokens sobre 201 idiomas permite experimentar con diálogos en inglés, chino y otras lenguas, verificando si la abliteration degrada el rendimiento multilingüe.
- Prototipado rápido de asistentes conversacionales: gracias a la integración directa con `llama-server` y Ollama, se puede levantar un endpoint compatible con la API de OpenAI para pruebas de integración antes de decidir si se usa el modelo base sin modificar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones de tasa de rechazo, ni comparaciones con el modelo base. Tampoco se documentan mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB con la cuantización Q4_K_M (~2,71 GB de pesos más overhead de contexto y caché KV).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM, como RTX 3060, RTX 4060, RTX 4070 o superiores; también cabe en A100/H100 si se busca mayor throughput.
- Cabe en GPU de consumo: sí, en la mayoría de GPU consumer con 6 GB o más de VRAM; también puede ejecutarse en CPU, aunque con mayor latencia.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (`ollama run hf.co/MrEcho3453/Qwen3.5-4B-Uncensored-GGUF:Q4_K_M`) y cualquier runtime compatible con GGUF. No se documenta soporte para vLLM ni TGI en formato GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-Uncensored-GGUF (este) | ~4,2B | 262.144 (1M con YaRN) | Apache 2.0 | GGUF Q4_K_M | Experimental, abliterated, sin benchmarks |
| Qwen/Qwen3.5-4B (base) | ~4,2B | 262.144 (1M con YaRN) | Apache 2.0 | safetensors | Modelo oficial, con alineación de seguridad |
| Otras variantes abliterated de Qwen de 4B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos concretos en la información proporcionada |

La comparación más directa es con el modelo base Qwen/Qwen3.5-4B: misma arquitectura, mismo tamaño y misma licencia, pero sin la modificación de abliteration y con pesos en safetensors en lugar de GGUF. No se dispone de información sobre otras alternativas comparables en la misma categoría (modelos abliterated de ~4B) para esta ficha.

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo etiqueta como "experimental" y lo publica como parte de investigación sobre desbloqueo; no hay garantía de estabilidad ni de calidad.
- Sin benchmarks: no se han publicado evaluaciones de rendimiento, por lo que se desconoce cuánto degrada la abliteration las capacidades del modelo base.
- Riesgo de alucinación: inherente a los modelos de 4B y no evaluado en esta versión; la modificación de pesos puede agravar comportamientos incoherentes.
- Contenido sin filtrar: al eliminar la dirección de rechazo, el modelo puede generar contenido dañino, ofensivo o ilegal; el usuario es el único responsable de su uso, según el autor.
- Licencia Apache 2.0: permite uso comercial, pero el autor declina toda responsabilidad sobre los resultados; conviene revisar también los términos del modelo base Qwen3.5-4B.
- Idiomas: aunque el vocabulario cubre 201 idiomas, la model card solo declara en, zh y multilingual; el rendimiento real en otras lenguas no está documentado.
- Contexto largo: la ventana de 262.144 tokens es nativa según el autor, pero no hay validación de calidad en contextos extremos ni datos sobre el coste de memoria de la caché KV con atención híbrida.
- Solo texto: el archivo GGUF no incluye el proyector `mmproj`, por lo que no hay capacidades multimodales en esta versión.
- Tracción mínima: 126 descargas y 1 "like" en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MrEcho3453/Qwen3.5-4B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Perfil del autor: https://huggingface.co/MrEcho3453
- Ejecución con llama.cpp: https://huggingface.co/MrEcho3453/Qwen3.5-4B-Uncensored-GGUF?local-app=llama.cpp
- Ejecución con Ollama: https://huggingface.co/MrEcho3453/Qwen3.5-4B-Uncensored-GGUF?local-app=ollama
