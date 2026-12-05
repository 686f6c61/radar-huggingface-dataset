# Morphary/lumora-gguf

## Resumen

Lumora es un modelo de lenguaje publicado por Morphary en formato GGUF, con un total de 7.615.616.512 parámetros (aproximadamente 7,6 mil millones). Se distribuye bajo licencia Apache 2.0 y el repositorio ocupa 4,7 GB, lo que sugiere pesos cuantizados en lugar de precisión completa. El modelo se etiqueta como conversacional y compatible con endpoints, lo que apunta a un uso orientado a diálogo e integración en servicios de inferencia.

La información pública disponible es muy limitada: la model card no incluye descripción técnica, datos de entrenamiento, arquitectura detallada ni benchmarks. El tamaño de parámetros es coherente con una arquitectura transformer densa de escala 7B, pero no se confirma en la documentación. Tampoco se declaran idiomas soportados.

Por su licencia permisiva y su formato GGUF, el modelo es relevante para quien busque un modelo conversacional de ~7B desplegable en hardware de consumo mediante llama.cpp u Ollama. No obstante, la ausencia de documentación técnica y de evaluaciones publicadas limita seriamente su adopción en entornos de producción sin una validación previa por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (probable transformer denso, no confirmado) |
| Parametros totales | 7.615.616.512 (~7,6B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo GGUF de 4,7 GB sugiere cuantizaciones de 4-8 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo. El recuento de parámetros (7.615.616.512) es compatible con un transformer denso de la familia 7B, pero la model card no lo confirma ni detalla el número de capas, dimensiones ocultas, cabezas de atención ni el tipo de atención empleado. Tampoco se indica si utiliza GQA, atención lineal o alguna variante híbrida.

Respecto al entrenamiento, no hay datos sobre el número de tokens, la composición del dataset, el uso de RLHF, DPO u otras técnicas de alineación. La etiqueta "conversational" sugiere un ajuste para diálogo, pero se desconoce el proceso exacto. No se documentan innovaciones técnicas como decodificación especulativa o modos de razonamiento extendido.

## Capacidades

- Generación de texto y conversación multi-turno: la etiqueta "conversational" indica ajuste para diálogo.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere integración con infraestructuras de inferencia estándar.
- Capacidades de código, matemáticas, visión o audio: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Asistente conversacional local: al ser un GGUF de ~7,6B, puede ejecutarse en un portátil con GPU de consumo mediante llama.cpp u Ollama, ofreciendo un chatbot privado sin dependencia de la nube.
- Prototipado rápido de aplicaciones de diálogo: la licencia Apache 2.0 permite integrarlo en productos comerciales sin restricciones de atribución complejas, útil para validar ideas antes de invertir en modelos mayores.
- Generación de texto en entornos con recursos limitados: su tamaño permite desplegarlo en una única GPU de 8-12 GB con cuantización de 4 bits, adecuado para servicios de bajo volumen.
- Integración en pipelines de inferencia compatibles con endpoints: la etiqueta correspondiente sugiere que puede servirse a través de APIs estándar (por ejemplo, servidores compatibles con la API de OpenAI).
- Filtrado y resumen de conversaciones: para tareas de procesamiento de texto en lote donde no se requiere el estado del arte, un modelo de 7B cuantizado ofrece un coste por token bajo.
- Base para fine-tuning: al estar bajo Apache 2.0 y con pesos de ~7,6B, puede servir como punto de partida para ajuste fino en dominios específicos, siempre que se valide previamente su calidad base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantización de 4 bits, aproximadamente 4-5 GB; con 8 bits, en torno a 8-9 GB; en FP16, unos 15-16 GB. Estas cifras son estimaciones basadas en el recuento de parámetros, no en datos oficiales.
- GPU recomendadas: para FP16, una RTX 4090 (24 GB) o A100/H100; para cuantización de 4 bits, una RTX 3060 de 12 GB o superior es suficiente.
- Cabe en GPU de consumo: sí, en modelos con al menos 8 GB de VRAM usando cuantización de 4 bits (RTX 3060 Ti, RTX 4060, etc.).
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF como llama-cpp-python o text-generation-webui. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que requerirían convertir los pesos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Benchmarks |
|---|---|---|---|---|---|
| Lumora (Morphary) | ~7,6B | no disponible | Apache 2.0 | GGUF | no disponibles |
| Mistral 7B | 7,3B | 8k-32k (según versión) | Apache 2.0 | safetensors, GGUF | publicados |
| Llama 3.1 8B | 8B | 128k | Llama 3.1 Community | safetensors, GGUF | publicados |
| Qwen2.5 7B | 7,6B | 128k | Apache 2.0 (mayoría de variantes) | safetensors, GGUF | publicados |

La comparación se limita a parámetros, contexto y licencia, ya que no hay datos de rendimiento de Lumora. Los tres modelos alternativos cuentan con documentación técnica extensa y evaluaciones públicas, a diferencia de Lumora.

## Limitaciones y advertencias

- Ausencia total de documentación técnica: no se conocen arquitectura, datos de entrenamiento ni proceso de alineación, lo que impide evaluar sesgos o calidad de forma rigurosa.
- Riesgo de alucinación: sin benchmarks ni evaluaciones publicadas, no hay evidencia sobre la fiabilidad factual del modelo.
- Idiomas no declarados: se desconoce si soporta castellano u otros idiomas distintos del inglés, y con qué calidad.
- Contexto desconocido: no se puede planificar su uso en tareas que requieran ventanas largas sin antes probarlo.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero el usuario asume toda la responsabilidad sobre el comportamiento del modelo.
- Popularidad muy baja (76 descargas, 0 likes en el momento de la consulta): no hay comunidad ni soporte, lo que dificulta resolver problemas.
- Fecha de creación futura (2026-11-20): el repositorio podría ser reciente o contener metadatos inconsistentes; conviene verificar su estado actual antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Morphary/lumora-gguf
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
