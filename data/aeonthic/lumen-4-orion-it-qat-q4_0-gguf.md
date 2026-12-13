# Aeonthic/Lumen-4-Orion-it-qat-q4_0-gguf

## Resumen

Lumen 4 Orion es una cuantización GGUF Q4_0 del modelo google/gemma-4-31B-it-qat-q4_0-unquantized, publicada por Aeonthic bajo licencia Apache 2.0. Se trata de un modelo multimodal image-text-to-text orientado a conversación, con 30.697.345.596 parámetros totales y un tamaño de repositorio de 17,3 GB. La model card destaca una similitud coseno de pesos del 99,99989897% respecto a los pesos BF16 de referencia, manteniendo el formato estándar Q4_0.

El modelo hereda la arquitectura, los datos de entrenamiento y las capacidades del modelo base de Google, del cual no se aportan detalles técnicos en la información disponible. La relevancia de esta ficha radica en que ofrece una versión cuantizada lista para ejecutarse en llama.cpp sin kernels personalizados ni dependencias adicionales, lo que facilita su despliegue en entornos con recursos limitados.

La información publicada por el autor se limita a la tabla de especificaciones y a una nota metodológica sobre la métrica de similitud coseno; no se documentan idiomas soportados, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: google/gemma-4-31B-it-qat-q4_0-unquantized) |
| Parámetros totales | 30.697.345.596 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_0 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (17.287.669.984 bytes; 16,10 GiB) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base en la documentación proporcionada. El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada de imagen y texto, y la etiqueta conversational confirma su orientación a diálogo. El modelo base es una variante QAT (quantization-aware training) de google/gemma-4-31B-it, según el identificador google/gemma-4-31B-it-qat-q4_0-unquantized.

El proceso de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) no está documentado en la información disponible. La única innovación técnica declarada por el autor es la fidelidad de reconstrucción de pesos: una similitud coseno de 99,99989897% frente a los pesos BF16 de referencia, empleando el formato estándar Q4_0 y siendo compatible directamente con llama.cpp sin kernels personalizados. El propio autor advierte que esta métrica mide la fidelidad de reconstrucción de pesos, no la precisión en benchmarks downstream.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta conversational.
- Procesamiento de entradas image-text-to-text (visión y lenguaje combinados), según el pipeline declarado.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-step: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (no se listan idiomas).
- Capacidades especiales (thinking mode, audio): no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional multimodal: el modelo acepta entradas de imagen y texto, por lo que puede gestionar diálogos en los que el usuario adjunte capturas, diagramas o fotografías y solicite explicaciones o resúmenes.
- Despliegue en local con llama.cpp: al ser un GGUF Q4_0 compatible con llama.cpp sin dependencias adicionales, permite ejecutar un modelo de ~30,7 mil millones de parámetros en estaciones de trabajo con GPU de gama alta o en configuraciones con memoria unificada.
- Procesamiento de documentación técnica con imágenes: extracción de información de manuales, esquemas o figuras combinada con preguntas en lenguaje natural sobre el contenido.
- Prototipado rápido de aplicaciones image-text-to-text: el formato GGUF y la licencia Apache 2.0 facilitan integrar el modelo en pruebas de concepto sin infraestructura de servido compleja.
- Análisis de capturas de pantalla en herramientas de soporte: el modelo puede describir o interpretar imágenes enviadas por usuarios dentro de un flujo conversacional.
- Evaluación de cuantizaciones: sirve como referencia práctica para comparar la calidad de un Q4_0 estándar frente a los pesos BF16, dado que el autor publica la métrica de similitud coseno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la similitud coseno de pesos (99,99989897%), que el autor indica explícitamente que no equivale a precisión downstream.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF ocupa 16,10 GiB, por lo que se necesita al menos esa cantidad de memoria más el espacio para el contexto KV; una estimación práctica parte de ~17-18 GiB en Q4_0.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, encajan GPU de 24 GB o más (por ejemplo, RTX 4090, A100 40 GB, H100).
- ¿Cabe en GPU de consumo? Sí, en tarjetas con 24 GB de VRAM o más; en tarjetas de 16 GB no cabe el archivo completo en Q4_0.
- Opciones de despliegue: llama.cpp es el runtime declarado por el autor; no se documentan otras opciones (vLLM, TGI, Ollama).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La similitud coseno de pesos mide fidelidad de reconstrucción, no calidad de respuestas ni precisión en tareas; el autor lo advierte explícitamente.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones idiomáticas del modelo base.
- No se especifica la longitud de contexto soportada, lo que impide planificar despliegues con ventanas largas.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validación por parte de la comunidad.
- Aunque la licencia declarada es Apache 2.0, conviene verificar las condiciones del modelo base de Google antes de un uso comercial, ya que la información disponible no detalla posibles restricciones heredadas.
- El modelo está pensado para llama.cpp; otros runtimes pueden requerir conversión o no ser compatibles.
- No hay datos publicados sobre latencia, throughput ni comportamiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Aeonthic/Lumen-4-Orion-it-qat-q4_0-gguf
- Modelo base: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-unquantized
