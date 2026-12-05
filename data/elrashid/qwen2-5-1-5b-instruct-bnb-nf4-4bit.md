# elrashid/Qwen2.5-1.5B-Instruct-BNB-NF4-4bit

## Resumen

Qwen2.5-1.5B-Instruct-BNB-NF4-4bit es una versión cuantizada a 4 bits del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario elrashid en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de una copia serializada de los pesos del modelo original de Alibaba Cloud tras aplicarles cuantización NF4 (NormalFloat4) mediante la librería bitsandbytes. El objetivo es reducir el espacio en disco y la memoria necesaria para cargar el modelo, manteniendo el comportamiento del original con la menor degradación posible.

El modelo base, Qwen2.5-1.5B-Instruct, pertenece a la familia Qwen2.5 de Alibaba, con arquitectura transformer decoder-only de 1.543 millones de parámetros, entrenado para seguir instrucciones y conversar. Esta versión cuantizada conserva la licencia Apache 2.0 del original y está pensada para escenarios con recursos limitados, como GPUs de consumo o entornos de desarrollo donde no se dispone de VRAM abundante.

La relevancia de esta ficha radica en que documenta una variante de cuantización concreta y poco convencional: en lugar de distribuir pesos GGUF o AWQ, el autor guarda los pesos ya cuantizados en formato safetensors tras pasar por bitsandbytes, con aritmética en bfloat16 durante la carga. Es un artefacto útil para quien quiera reproducir exactamente esa configuración, pero conviene entender sus limitaciones frente a otras alternativas de cuantización más extendidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | NF4 de 4 bits (bitsandbytes), aritmetica en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizados con bitsandbytes NF4) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1.543 millones de parámetros. Esta variante no incluye entrenamiento adicional: el autor aplicó cuantización NF4 con bitsandbytes 0.50.2, torch 2.13.0 y transformers 5.20.2, y guardó el resultado como safetensors. Según la model card, la cuantización se realiza en memoria en cada carga y los ficheros son una copia serializada de los pesos cuantizados, reproducibles con la misma herramienta y ajustes.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni sobre procesos de RLHF o DPO en esta ficha, ya que esos detalles pertenecen al modelo base y no se reproducen en la model card de la variante cuantizada. La innovación técnica aquí es exclusivamente la cuantización NF4 con aritmética bfloat16, que reduce el tamaño del repositorio a 1,2 GB frente a los aproximadamente 3 GB del modelo original en bfloat16.

## Capacidades

- Generación de texto conversacional y seguimiento de instrucciones, heredadas del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento básico y resolución de problemas de complejidad moderada, limitado por el tamaño de 1.5B parámetros.
- Generación de código y asistencia en tareas de programación sencillas.
- Capacidades matemáticas elementales, sin garantías en problemas de varios pasos.
- Soporte de tool calling y function calling según el modelo base (no verificado en esta variante cuantizada).
- Capacidades multilingües del modelo base (no detalladas en la información disponible).
- No se documentan capacidades especiales adicionales (visión, audio, modo thinking) en esta variante.

## Casos de uso

- Prototipado rápido en local: cargar el modelo en una GPU de consumo para validar flujos conversacionales antes de pasar a un modelo mayor o a una versión sin cuantizar.
- Asistentes de texto en entornos con VRAM limitada: el tamaño de 1,2 GB permite mantener el modelo residente junto con otros componentes en GPUs de 8 GB o menos.
- Generación de código en herramientas de desarrollo: usar el modelo como autocompletado o asistente en editores, con la ventaja de que la cuantización reduce el coste de despliegue.
- Clasificación y extracción de información: tareas de etiquetado, resumen o extracción de entidades sobre textos cortos y medianos.
- Educación y experimentación: reproducir la configuración exacta de bitsandbytes 0.50.2 y transformers 5.20.2 para estudiar el efecto de NF4 frente a bfloat16.
- Chatbots de bajo coste en producción: desplegar un asistente sencillo con requisitos de hardware mínimos, aceptando la pérdida de calidad asociada a 4 bits.
- Evaluación comparativa de cuantizaciones: servir como referencia para medir la degradación de NF4 frente a GGUF Q4_K_M o AWQ en el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2,5 GB con los pesos NF4 y overhead de activaciones y contexto; el repositorio ocupa 1,2 GB en disco.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para contextos cortos; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son válidas, aunque el modelo es pequeño para las dos últimas.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más, incluidas GTX 1650, RTX 3050 y superiores.
- Opciones de despliegue: al estar en formato bitsandbytes NF4, requiere transformers con bitsandbytes; no es directamente compatible con llama.cpp, Ollama o vLLM sin conversión previa a GGUF o AWQ.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y de la implementación de bitsandbytes, que no está optimizada para serving de alta concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elrashid/Qwen2.5-1.5B-Instruct-BNB-NF4-4bit | 1.543 M | no disponible | NF4 4 bits (bitsandbytes) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-1.5B-Instruct | 1.543 M | 32.768 tokens (modelo base) | bfloat16 original | Apache 2.0 | Hugging Face, ampliamente usado |
| Variantes GGUF de Qwen2.5-1.5B-Instruct | 1.543 M | 32.768 tokens (modelo base) | Q4_K_M, Q5_K_M, etc. | Apache 2.0 | Hugging Face, compatibles con llama.cpp y Ollama |
| Variantes AWQ de Qwen2.5-1.5B-Instruct | 1.543 M | 32.768 tokens (modelo base) | AWQ 4 bits | Apache 2.0 | Hugging Face, compatibles con vLLM |

## Limitaciones y advertencias

- La cuantización NF4 de 4 bits introduce degradación en tareas de razonamiento y matemáticas frente al modelo en bfloat16; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria de su calidad ni de su reproducibilidad.
- El formato bitsandbytes NF4 no es portable a llama.cpp, Ollama o vLLM sin conversión; esto limita las opciones de despliegue en producción.
- La model card no detalla idiomas soportados, contexto efectivo ni limitaciones específicas de esta variante.
- Riesgo de alucinación inherente a un modelo de 1.5B parámetros, especialmente en tareas de conocimiento factual y razonamiento multi-paso.
- Sesgos del modelo base no documentados en esta ficha; se recomienda revisar la model card de Qwen2.5-1.5B-Instruct.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de bitsandbytes en el contexto de producción.
- El autor indica que los pesos se regeneran con la misma herramienta y ajustes, pero no se aportan hashes ni pruebas de reproducibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/elrashid/Qwen2.5-1.5B-Instruct-BNB-NF4-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio de bitsandbytes: https://github.com/bitsandbytes-foundation/bitsandbytes
- Documentación de transformers: https://huggingface.co/docs/transformers
