# kodaduo/Ollma-3B-Instruct-F16-GGUF

## Resumen

Ollma-3B-Instruct-F16-GGUF es una conversión a formato GGUF en precisión F16 del modelo kodaduo/Ollma-3B-Instruct, un modelo de lenguaje conversacional de aproximadamente 3.212 millones de parámetros desarrollado por kodaduo a partir de uzlm/alloma-3B-Instruct. Está orientado a generación de texto en uzbeko e inglés y se distribuye empaquetado para su uso directo con llama.cpp y Ollama, lo que facilita el despliegue local sin necesidad de infraestructura de GPU dedicada.

El modelo hereda la arquitectura de tipo Llama del modelo base alloma-3B-Instruct y se publica como un único archivo GGUF de unos 5,99 GB en cuantización F16, con el repositorio ocupando 6,4 GB en total. Su relevancia radica en ser una de las pocas opciones conversacionales de tamaño 3B con soporte declarado de uzbeko, un idioma de bajos recursos, lo que lo convierte en una referencia útil para aplicaciones en ese idioma y para experimentación con modelos compactos ejecutables en hardware de consumo.

La información pública disponible es escasa: no se detallan datos de entrenamiento, benchmarks ni licencia, y el repositorio registra cero descargas y cero likes en el momento de la consulta. Esta ficha recoge únicamente los datos verificables de los metadatos del Hub y de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (heredada de uzlm/alloma-3B-Instruct; detalles no disponibles) |
| Parametros totales | 3.212.752.960 (~3,21 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (esta build); otras cuantizaciones del modelo base no disponibles |
| Idiomas soportados | uzbeko (uz), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (archivo F16 de ~5,99 GB; repositorio de 6,4 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de uzlm/alloma-3B-Instruct, un transformer de tipo Llama con unos 3,21 mil millones de parámetros. La model card no proporciona detalles sobre el número de capas, dimensiones de atención, mecanismo de atención (por ejemplo, GQA) ni longitud de contexto nativa. Tampoco se especifica si incorpora alguna innovación técnica como decodificación especulativa o atención lineal.

No hay información sobre el corpus de entrenamiento: ni número de tokens, ni composición del dataset, ni si se aplicaron técnicas de alineación como RLHF, DPO o SFT. La model card se limita a indicar que esta build es una cuantización F16 del modelo Instruct de kodaduo, construido sobre alloma-3B-Instruct, y que está pensada para ejecutarse mediante Ollama o llama.cpp. Cualquier detalle adicional sobre el proceso de entrenamiento debe consultarse en la model card del modelo base, que no forma parte de la información disponible.

## Capacidades

- Generación de texto conversacional en uzbeko e inglés, con etiqueta de pipeline text-generation y categoría conversational.
- Formato instruct, orientado a seguir instrucciones del usuario en diálogo multi-turno.
- Compatible con endpoints estándar de Hugging Face (etiqueta endpoints_compatible).
- Ejecución local mediante Ollama (`ollama run hf.co/kodaduo/Ollma-3B-Instruct-F16-GGUF`) y llama.cpp.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito (etiquetas think).
- Capacidad multilingüe limitada a los dos idiomas declarados (uz, en).

## Casos de uso

- Asistente conversacional en uzbeko: el modelo puede gestionar diálogos multi-turno en un idioma de bajos recursos, un nicho donde escasean modelos instruct de tamaño compacto. Su formato GGUF permite desplegarlo en servidores modestos o en local.
- Prototipado rápido con Ollama: la disponibilidad de un comando de ejecución directo (`ollama run hf.co/kodaduo/Ollma-3B-Instruct-F16-GGUF`) lo hace adecuado para pruebas de concepto y demos sin configurar un stack de inferencia completo.
- Traducción y asistencia bilingüe uzbeko-inglés: al declarar ambos idiomas, puede emplearse en tareas de reescritura, resumen o generación de texto entre ambos idiomas, aunque la calidad no está documentada.
- Educación e investigación sobre modelos de bajos recursos: sirve como punto de partida para estudiar el comportamiento de modelos 3B en uzbeko y como base para fine-tuning posterior.
- Generación de contenido en entornos sin GPU: al ser un GGUF F16, puede ejecutarse en CPU con llama.cpp, útil para entornos de desarrollo sin aceleración hardware.
- Integración en pipelines de texto con endpoints compatibles: la etiqueta endpoints_compatible facilita su exposición como servicio de generación de texto en arquitecturas estándar de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en F16: aproximadamente 6,5-7 GB (pesos de ~5,99 GB más overhead de contexto y activaciones).
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para F16 (por ejemplo, RTX 3070, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A10, L4). En GPUs de 6 GB sería necesario recurrir a cuantizaciones menores, no incluidas en este repositorio.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más en F16; en GPUs de 6 GB o menos requiere cuantización adicional (no disponible en este repo).
- Opciones de despliegue: Ollama (comando documentado en la model card), llama.cpp (formato GGUF nativo) y servidores compatibles con GGUF. No se documenta compatibilidad con vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kodaduo/Ollma-3B-Instruct-F16-GGUF | ~3,21B | no disponible | uz, en | no disponible | GGUF F16 |
| uzlm/alloma-3B-Instruct (modelo base) | ~3B (no confirmado) | no disponible | no disponible | no disponible | no disponible |
| kodaduo/Ollma-3B-Instruct (original) | ~3,21B | no disponible | uz, en | no disponible | safetensors (no confirmado) |

La comparativa se limita a las variantes del mismo linaje, ya que no se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada. No es posible establecer comparaciones cuantitativas de rendimiento con otros modelos de 3B.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia del modelo base uzlm/alloma-3B-Instruct antes de cualquier despliegue en producción.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en tareas estándar (MMLU, HumanEval, GSM8K, etc.), por lo que el rendimiento real es desconocido.
- Longitud de contexto no documentada: no se puede planificar el uso en tareas que requieran ventanas largas sin verificar experimentalmente el límite efectivo.
- Soporte de idiomas restringido a uzbeko e inglés: el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación inherente a modelos de 3B parámetros sin datos de alineación documentados; se recomienda validación humana en aplicaciones sensibles.
- Repositorio sin tracción (0 descargas, 0 likes): no hay evidencia de comunidad ni de mantenimiento continuado.
- La cuantización F16 no es la más eficiente en memoria; para hardware limitado sería necesario generar cuantizaciones adicionales (Q4, Q5, Q8) no incluidas en este repositorio.
- No se documenta soporte de tool calling ni de razonamiento multi-paso, lo que limita su uso en flujos agénticos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kodaduo/Ollma-3B-Instruct-F16-GGUF
- Modelo base (kodaduo): https://huggingface.co/kodaduo/Ollma-3B-Instruct
- Modelo original (uzlm): https://huggingface.co/uzlm/alloma-3B-Instruct
