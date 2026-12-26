# ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-4B-GGUF es una conversión a formato GGUF del modelo Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B, publicada por el usuario ggufvault el 20 de diciembre de 2026. El nombre combina referencias a DeepSeek y a una generación Qwen3.5, pero la model card original no aporta documentación técnica: no se describe el proceso de entrenamiento, la composición del dataset ni las capacidades declaradas por el autor. Se trata, por tanto, de una ficha basada únicamente en los metadatos del Hub de Hugging Face.

Los metadatos indican un modelo de 4.326.350.848 parámetros (aproximadamente 4,33 mil millones), pipeline image-text-to-text, licencia Apache 2.0 e idiomas inglés y chino. El repositorio ocupa 10,4 GB y registra 1.491 descargas y 0 likes en el momento de la consulta. Su relevancia práctica reside en que empaqueta un modelo multimodal de tamaño medio en GGUF, lo que facilita la inferencia local en hardware de consumo mediante llama.cpp o herramientas compatibles.

La información disponible es muy escasa. Todos los apartados relativos a arquitectura interna, longitud de contexto, cuantizaciones concretas disponibles, benchmarks y rendimiento no están documentados en la fuente y se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline declarado: image-text-to-text) |
| Parámetros totales | 4.326.350.848 (aprox. 4,33 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF; niveles concretos no disponibles |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería transformers declarada en el Hub) |

## Arquitectura y entrenamiento

No hay información disponible sobre la arquitectura interna del modelo: la model card no especifica si se trata de un transformer denso, un MoE o una arquitectura híbrida, ni detalla la función de atención, el tamaño del vocabulario o la dimensión de las capas. El pipeline declarado en el Hub (image-text-to-text) sugiere que el modelo base incluye un componente de visión que acepta imágenes junto con texto, pero no se documenta el codificador visual ni cómo se fusionan las modalidades.

Tampoco se documentan los datos de entrenamiento: número de tokens, composición del corpus, uso de RLHF, DPO u otras técnicas de alineación, ni innovaciones técnicas como decodificación especulativa. El modelo base es Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B, y esta publicación es una conversión a GGUF; el autor no describe el método de cuantización aplicado ni los niveles concretos empaquetados.

## Capacidades

- Generación de texto conversacional, según los tags `conversational` y `endpoints_compatible` del Hub.
- Procesamiento multimodal de entrada imagen-texto, según el pipeline declarado `image-text-to-text`.
- Soporte multilingüe limitado a inglés y chino (tags `en`, `zh`).
- Soporte de tool calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades adicionales (modo de razonamiento, visión detallada, audio): no disponible (no documentado).

## Casos de uso

- Asistente conversacional local en inglés o chino: el modelo puede ejecutarse con llama.cpp u Ollama en un equipo con GPU de consumo, sin depender de servicios en la nube, gracias a su formato GGUF y a un tamaño de 4,33 B de parámetros.
- Prototipado rápido de aplicaciones de chat con soporte de imágenes: al declarar el pipeline `image-text-to-text`, sirve para experimentar con clasificación o descripción de imágenes en entornos con recursos limitados.
- Evaluación comparativa de cuantizaciones GGUF: el repositorio ocupa 10,4 GB, lo que permite a investigadores medir el impacto de la cuantización en calidad y latencia sobre un mismo modelo base.
- Despliegue en entornos con requisitos de privacidad: al ser código abierto con licencia Apache 2.0 y pesos descargables, se puede operar completamente on-premise.
- Base para fine-tuning o adaptación ligera de un modelo de 4,33 B bilingüe en inglés y chino, aprovechando la licencia permisiva para uso comercial.
- Integración en pipelines de generación de texto asistida por imagen en documentación técnica o análisis de capturas, siempre que se valide el comportamiento real, dado que la model card no lo documenta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa por tamaño de parámetros, un modelo de 4,33 B en GGUF a 4 bits requiere del orden de 3–4 GB de VRAM para los pesos, más la caché KV y el overhead del runtime; estos valores son estimaciones generales y no provienen de la fuente.
- GPU recomendadas: no disponibles en la documentación. Ejecutarlo en llama.cpp u Ollama es viable en GPUs de consumo con 6–8 GB o más de VRAM.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas de 6–8 GB o superiores, aunque no hay mediciones publicadas.
- Opciones de despliegue: llama.cpp, Ollama y runtimes compatibles con GGUF; el Hub declara `endpoints_compatible` y la librería `transformers`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de documentación técnica suficiente para comparar este modelo con alternativas de la misma categoría. Se indica "no disponible".

## Limitaciones y advertencias

- La model card no documenta la arquitectura, el contexto, el dataset ni las capacidades reales; cualquier decisión en producción debería basarse en pruebas propias.
- El nombre combina referencias a DeepSeek y Qwen3.5 sin que la fuente aclare la procedencia real de los pesos ni su relación con los modelos originales.
- Riesgo de alucinación: no evaluado ni documentado.
- Idiomas: el Hub declara únicamente inglés y chino; el comportamiento en castellano no está garantizado.
- Soporte multimodal declarado por metadatos pero sin documentación técnica; la precisión del componente de visión es desconocida.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar que los pesos derivados del modelo base mantengan las condiciones de su licencia original.
- Repositorio con 0 likes y autor sin documentación asociada; conviene comprobar la integridad de los archivos GGUF antes de su despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-GGUF
- Modelo base: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B
