# Maximilian228/Geode-Ternary-Bonsai-2-2B

## Resumen

Geode-Ternary-Bonsai-2-2B es un paquete de pesos optimizado para Geode, una aplicación Android que ejecuta modelos de lenguaje íntegramente en el teléfono, sin nube ni cuenta de usuario. Lo publica Maximilian228 y deriva de Ternary Bonsai 2 2B de PrismML, que a su vez es una versión con pesos ternarios (cada peso vale -1, 0 o +1 multiplicado por una escala por cada grupo de 64) del Qwen3.5-2B del equipo Qwen. El resultado es un modelo de 2.000 millones de parámetros que ocupa aproximadamente medio gigabyte en su pack principal.

La relevancia del modelo radica en su formato: no es un GGUF convencional, sino un layout propio de Geode (`geode.json` describe los ficheros) que el motor de la aplicación lee directamente, sin recuantizar. Conserva la arquitectura híbrida Gated DeltaNet más atención del Qwen3.5 original y mantiene el vocabulario, además de incluir un codificador de visión en 8 bits que permite el análisis de imágenes. Está pensado para teléfonos ARMv8.2 de 64 bits con Android 11 o superior y al menos 4 GB de RAM.

El modelo se distribuye bajo licencia Apache-2.0, igual que sus antecesores, y su caso de uso principal es la inferencia local en dispositivos móviles con aceleración por NPU (Hexagon en Snapdragon), GPU o CPU, con modos de ejecución que reparten la carga entre varias unidades de cómputo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Gated DeltaNet + atención (heredada de Qwen3.5-2B) |
| Parámetros totales | 20.480 (dato reportado en safetensors; el modelo base es de 2B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Pesos ternarios (códigos de 2 bits con escala fp16 por grupo de 64); codificador de visión en 8 bits (GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato propio de Geode (`geode.json`), no GGUF; no carga en otros runtimes |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Qwen3.5-2B: un diseño híbrido que combina capas Gated DeltaNet con capas de atención, lo que reduce el coste computacional en secuencias largas manteniendo la calidad del modelado. Sobre esa base, PrismML aplicó una cuantización ternaria en la que cada peso se representa con un código de 2 bits (-1, 0 o +1) y una escala fp16 compartida por cada grupo de 64 pesos, con las entradas rotadas mediante Hadamard tal como las entrega PrismML. El codificador de visión, que en BF16 es idéntico bit a bit al de Qwen3.5, se cuantizó con GPTQ a 8 bits, reduciendo el error relativo de salida frente al original de 0,0882 a 0,0367 sobre 24 imágenes de validación.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo original. La aportación de este repositorio no es entrenamiento nuevo, sino la conversión del GGUF de PrismML al layout de ficheros de Geode, reordenando los tensores y manteniendo los mismos valores ternarios y escalas. El pack incluye arranques (`T2/prefix/`) reconstruidos para los pesos actualizados.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imágenes mediante el codificador de visión opcional (análisis de fotos).
- Coincidencia de vocabulario y diseño con otros modelos Qwen de Geode, lo que facilita el intercambio.
- Ejecución en seis modos de cómputo: CPU, GPU, NPU, CPU+GPU, NPU+GPU y NPU+CPU.
- Decodificación con borradores extraídos de la conversación en tareas de edición de texto (drafts verificados).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional sin conexión: el modelo gestiona diálogos multi-turno directamente en el teléfono, sin enviar datos a la nube, lo que resulta adecuado para usuarios preocupados por la privacidad y para entornos sin conectividad.
- Análisis de fotos en el dispositivo: con el codificador de visión activado, puede describir o interpretar imágenes capturadas con la cámara del teléfono, útil en aplicaciones de accesibilidad o inventario doméstico.
- Edición y reescritura de texto: el modo de borradores extraídos de la conversación permite reescribir fragmentos con respuestas coherentes y verificadas, adecuado para corrección de estilo o resúmenes rápidos.
- Dictado y transcripción asistida: combinado con el reconocimiento de voz del sistema, puede reformatear o resumir notas de voz sin salir del dispositivo.
- Aprendizaje de idiomas: conversación guiada y corrección de frases en el móvil, con latencia baja gracias a la NPU y sin coste de API.
- Prototipado de aplicaciones Android con IA local: desarrolladores que quieran integrar un modelo de 2B en una app mediante Geode pueden usar este pack como referencia de rendimiento y consumo de memoria (unos 0,9 GB en ejecución).
- Asistencia en tareas de oficina móvil: redacción de correos, resúmenes de documentos cortos y generación de listas, con la ventaja de que el modelo cabe en medio gigabyte de almacenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Sí se ofrecen métricas de fidelidad y velocidad del motor Geode:

| Métrica | Valor |
|---|---|
| KL frente a llama.cpp con el GGUF de PrismML (texto de código, todas las posiciones) | 0,00024 en NPU; 0,00037 en CPU |
| Velocidad de prompt en Snapdragon 8 Elite (466 tokens, greedy) | ~500 tokens/s en NPU; 140 tokens/s en CPU |
| Velocidad de respuesta en Snapdragon 8 Elite | ~53 tokens/s; 62-63 tokens/s en repetición de conversación con borradores |
| Memoria en ejecución | ~0,9 GB (incluida la copia de pesos de la NPU) |
| Error relativo del codificador de visión (GPTQ vs BF16) | 0,0367 sobre 24 imágenes |

Prueba de los seis modos en RedMagic 10 Pro (Snapdragon 8 Elite, 16 GB), prompt de 1.300 tokens y respuesta de 48 tokens:

| Modo | Prompt (tokens/s) | Respuesta (tokens/s) |
|---|---|---|
| CPU | 244 | 88,7 |
| GPU | 176 | 45,1 |
| NPU | 393 | 42,1 |
| CPU + GPU | 180 | 94,7 |
| NPU + GPU | 639 | 47,2 |
| NPU + CPU | 731 | 88,4 |

## Requisitos de hardware

- Almacenamiento: 0,9 GB para el pack T2 (0,50 GiB de pesos + 0,33 GiB de visión); el codificador de visión es opcional y, desactivado, no consume memoria.
- RAM: 4 GB o más en el teléfono; en ejecución el modelo ocupa unos 0,9 GB.
- Procesador: ARM de 64 bits con instrucciones de producto escalar (ARMv8.2); sistema Android 11 o superior.
- Aceleración: NPU Hexagon en Snapdragon 8 Elite (medido), GPU y CPU; el modo NPU+CPU alcanza 731 tokens/s de prompt.
- Despliegue: exclusivamente mediante la aplicación Geode (versión 0.10.4 o superior; visión desde 0.10.13). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato es propietario.
- Latencia: la respuesta ronda los 42-95 tokens/s según el modo; el prompt varía entre 176 y 731 tokens/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| Geode-Ternary-Bonsai-2-2B | 2B (ternario) | No disponible | Geode | Apache-2.0 | Solo app Geode (Android) |
| Ternary Bonsai 2 2B (PrismML) | 2B (ternario) | No disponible | GGUF | Apache-2.0 | llama.cpp y otros runtimes GGUF |
| Qwen3.5-2B | 2B | No disponible | Safetensors | Apache-2.0 | vLLM, TGI, llama.cpp, etc. |

La comparación se limita a las variantes del mismo modelo base, ya que no se dispone de datos de benchmarks frente a alternativas de otros fabricantes. La diferencia clave es el formato: el pack de Geode solo funciona en su aplicación, mientras que el GGUF de PrismML y el modelo original de Qwen son portables a otros entornos.

## Limitaciones y advertencias

- El formato es propietario de Geode: no se puede cargar en llama.cpp, vLLM, Ollama ni otras herramientas estándar.
- Requiere Android 11+ y ARMv8.2; no funciona en iOS, x86 ni en teléfonos antiguos.
- El modelo base es de 2B parámetros, por lo que su capacidad de razonamiento y conocimiento factual es limitada en comparación con modelos mayores.
- Riesgo de alucinación inherente a los modelos de lenguaje; la model card advierte explícitamente de que las respuestas pueden ser erróneas.
- No se dispone de información sobre sesgos, idiomas soportados ni evaluación de seguridad.
- El codificador de visión es opcional y su precisión es menor que la del original en BF16 (error relativo 0,0367), aunque mejor que la versión Q8_0 previa.
- Las velocidades publicadas varían aproximadamente un 15 % según la temperatura del teléfono.
- La licencia Apache-2.0 permite uso comercial, pero se debe mantener la atribución a PrismML y al equipo Qwen.
- El repositorio tiene muy poca tracción (61 descargas, 0 likes) y fue creado en noviembre de 2026, por lo que la comunidad y el soporte son reducidos.

## Enlaces

- [Hugging Face: Maximilian228/Geode-Ternary-Bonsai-2-2B](https://huggingface.co/Maximilian228/Geode-Ternary-Bonsai-2-2B)
- [Modelo base: prism-ml/Ternary-Bonsai-2-2B-gguf](https://huggingface.co/prism-ml/Ternary-Bonsai-2-2B-gguf)
- [Modelo original: Qwen/Qwen3.5-2B](https://huggingface.co/Qwen/Qwen3.5-2B)
- [Sitio de Geode](https://geode.tifu.xyz)
- [Tabla pública de velocidades de Geode](https://geode.tifu.xyz/board)
- [Geode en Google Play](https://play.google.com/store/apps/details?id=xyz.tifu.geode)
