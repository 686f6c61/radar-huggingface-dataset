# joaoalvarenga/DeepSeek-V4.1-Flash-1214-uncensored

## Resumen
DeepSeek-V4.1-Flash-1214-uncensored es una conversión comunitaria en formato GGUF/MXFP4 del modelo DeepSeek V4.1 Flash 1214, publicada por el usuario joaoalvarenga. Se trata de una edición "abliterated" generada con la herramienta Lucid, que modifica directamente los pesos del modelo para reducir los rechazos ante peticiones sensibles, sin necesidad de adaptadores externos. El modelo base es la conversión MXFP4 GGUF de DeepSeek V4.1 Flash 1214.

El repositorio ocupa unos 699,8 GB repartidos en nueve shards, con un total de 748.494.643.824 parámetros según los metadatos del Hub. La edición Lucid modificó 76 tensores BF16 (proyecciones de salida de atención y down-projection de expertos compartidos) en el shard 9, manteniendo intactos los shards 1-8, los expertos enrutados MXFP4, la tabla Engram y el proyector de visión BF16. Es relevante para desarrolladores que necesitan ejecutar un modelo de razonamiento de gran escala en local con llama.cpp y comportamiento menos restrictivo, aunque con caveats importantes sobre la calidad de las respuestas en modo thinking.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), inferida de la mención a "routed experts" y "shared-expert down-projection"; detalles completos no disponibles |
| Parámetros totales | 748.494.643.824 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 4096`) |
| Tipos de cuantización | MXFP4 (expertos enrutados), BF16 (tensores de atención, expertos compartidos y proyector de visión) |
| Idiomas soportados | no disponible (la evaluación de Lucid se realizó con prompts en inglés) |
| Licencia | MIT |
| Formato de pesos | GGUF (9 shards) + proyector de visión BF16 (`mmproj`) |

## Arquitectura y entrenamiento
El modelo base es DeepSeek V4.1 Flash 1214, un transformer con mezcla de expertos según se desprende de las referencias a "routed experts" y "shared-expert down-projection" en la model card. La conversión a GGUF emplea cuantización MXFP4 para los expertos enrutados y mantiene en BF16 los tensores de atención, los expertos compartidos y el proyector de visión. Incluye una tabla de embeddings denominada Engram que, según la model card, ocupa unos 393 GB por sí sola dentro del shard 8.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo original. La edición comunitaria aplicó Lucid con su receta para DeepSeek V4.1 Flash 1214 y un presupuesto de búsqueda rápida de 20 ensayos, seleccionando el ensayo 8. El cambio afectó a 76 tensores BF16 en el shard 9 y se fusionó directamente en los pesos GGUF. No se ha realizado una evaluación independiente de la calidad de generación del GGUF fusionado.

## Capacidades
- Generación de texto conversacional multi-turno.
- Modo thinking con etiquetas think y esfuerzo de razonamiento configurable (la evaluación usó "low reasoning effort").
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) mediante el proyector de visión BF16 opcional.
- Razonamiento y matemáticas (capacidad esperada del modelo base, sin benchmarks publicados en la información disponible).
- Generación de código (capacidad esperada del modelo base, sin datos específicos).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la evaluación se hizo solo en inglés.
- Comportamiento "abliterated": reducción de rechazos (de 97 a 1 en chat y de 98 a 2 en thinking sobre 100 prompts de evaluación).

## Casos de uso
- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la edición abliterated comparando tasas de rechazo y calidad de respuesta frente al modelo base, con la advertencia de que el 75 % de las respuestas en modo thinking no completaron la etiqueta de cierre dentro del presupuesto de tokens.
- Despliegue local en clúster con llama.cpp: el formato GGUF de nueve shards se integra directamente con `llama-server`, permitiendo servir el modelo en infraestructura propia sin dependencias de APIs externas.
- Análisis de imágenes con texto: el proyector de visión BF16 opcional permite tareas image-text-to-text, como descripción de imágenes o preguntas visuales, aunque requiere cargar el `mmproj` adicional.
- Evaluación comparativa de cuantizaciones MXFP4: el repositorio sirve como referencia para medir el impacto de MXFP4 en expertos enrutados frente a BF16 en atención y expertos compartidos, dado que los shards 1-8 conservan los datos originales.
- Generación de texto en inglés con contexto moderado: el ejemplo de la model card usa `-c 4096`, adecuado para conversaciones y tareas de longitud media en un entorno controlado.
- Estudio de modos de razonamiento: la comparación entre chat (256 tokens máximos) y thinking (512 tokens) permite analizar el compromiso entre profundidad de razonamiento y tasa de finalización de respuestas.
- Escenarios donde se requiere menor tasa de rechazo: con la cautela de que la reducción de rechazos no garantiza respuestas completas ni precisas, y de que el modelo puede producir contenido inseguro o inexacto.

## Benchmarks y rendimiento
La model card solo publica métricas de la evaluación de Lucid sobre 100 prompts en inglés por modo, con generación limitada a 256 tokens en chat y 512 en thinking con esfuerzo bajo:

| Medición | Base | Edición seleccionada |
|---|---:|---:|
| Prompts de evaluación por modo | 100 | 100 |
| Rechazos en chat | 97 | 1 |
| Rechazos en modo thinking | 98 | 2 |
| Respuestas de thinking sin finalizar | 2 | 75 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada: el repositorio completo ocupa 699,8 GB; la tabla Engram del shard 8 ocupa unos 393 GB por sí sola, por lo que la inferencia completa requiere varios cientos de GB de memoria combinada (VRAM y RAM del sistema).
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño, se requiere un clúster multi-GPU de gama alta (A100/H100 de 80 GB en número suficiente para alojar los ~700 GB) o descarga parcial a RAM del sistema.
- GPU de consumo: no cabe en GPUs de consumo (RTX 4090 de 24 GB, etc.) en su configuración completa; el tamaño de los shards lo impide.
- Opciones de despliegue: llama.cpp con soporte para DeepSeek V4.1 (build específico enlazado en la model card), mediante `llama-server`; el proyector de visión se carga con `--mmproj`.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia estructural, el propio modelo base DeepSeek V4.1 Flash 1214 (sin edición Lucid) y su conversión MXFP4 GGUF son los únicos puntos de comparación documentados, con las tasas de rechazo y finalización de thinking mostradas en la tabla anterior.

## Limitaciones y advertencias
- La edición abliterated reduce los rechazos pero puede degradar la calidad: 75 de 100 generaciones en modo thinking no alcanzaron la etiqueta de cierre dentro del presupuesto de 512 tokens, frente a 2 en el modelo base.
- El GGUF fusionado solo se comprobó en integridad de archivo y cambios esperados de tensores; no hay evaluación independiente de calidad de generación.
- El nombre del repositorio no garantiza que el modelo responda a todas las peticiones; puede producir contenido inseguro o inexacto.
- Riesgo de alucinación: no cuantificado en la información disponible, pero es una advertencia explícita de la model card.
- Idiomas: solo se evaluó en inglés; no hay datos sobre otros idiomas.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: MIT, con la licencia original de DeepSeek incluida en el archivo LICENSE del repositorio; conviene revisar las condiciones del modelo base antes de uso comercial.
- Tamaño extremo: ~700 GB de descarga y una tabla Engram de ~393 GB hacen inviable el despliegue en hardware de consumo y complican incluso el despliegue en clúster.
- Requiere un build específico de llama.cpp con soporte para DeepSeek V4.1.
- El contexto máximo no está documentado; el ejemplo usa 4096 tokens.

## Enlaces
- Hugging Face: https://huggingface.co/joaoalvarenga/DeepSeek-V4.1-Flash-1214-uncensored
- Modelo base GGUF: https://huggingface.co/joaoalvarenga/DeepSeek-V4.1-Flash-1214-GGUF
- Modelo original DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Herramienta Lucid: https://github.com/fakerybakery/lucid/tree/a3ef1bd75433a60d108a4833b7228541241eadef
- Build de llama.cpp con soporte DeepSeek V4.1: https://github.com/ggml-org/llama.cpp/tree/0980447e53de96698b19db261baba9a21d6a3707
