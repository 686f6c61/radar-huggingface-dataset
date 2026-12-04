# Kujira/Qwen4-35B-A3B-CHiPS-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B-CHiPS-Abliterated es una modificación no oficial del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario Kujira en Hugging Face. Se trata de un modelo de mezcla de expertos (MoE) de 56.376 millones de parámetros totales con aproximadamente 3.000 millones de parámetros activos por token, distribuido únicamente en formato GGUF (cuantización UD-Q8_K_XL) para su uso con llama.cpp. La modificación aplica la técnica CHiPS (Causal Head-isolated Projection Steering) para reducir el comportamiento de rechazo del modelo original, un proceso conocido como "abliteration".

El modelo parte del fichero UD-Q8_K_XL publicado por Unsloth y solo reescribe 8 de los 912 tensores del archivo original, todos ellos en la primera parte. Estos tensores corresponden a las proyecciones de salida de siete capas de atención lineal y una capa de atención completa. El resto de tensores, incluidos el router, todos los expertos, la capa MTP y la tabla de embeddings n-gram, son idénticos byte a byte al original. El resultado es un modelo que mantiene la arquitectura y capacidades base pero con una tasa de rechazo mucho menor ante peticiones dañinas.

La relevancia de esta ficha reside en que se trata de un preview con evaluación limitada: solo se ha publicado una cuantización, los benchmarks estándar no se han medido y la receta de edición no es pública. El autor advierte que no es una release oficial de Qwen ni de Unsloth, y que requiere llama.cpp b12969 o superior, la primera build con soporte para Qwen4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con capas de atención lineal y atención completa (híbrida) |
| Parametros totales | 56.376.690.560 (56,4 B) |
| Parametros activos | Aproximadamente 3 B (según denominación A3B) |
| Longitud de contexto | No especificada en la información disponible; el ejemplo de uso emplea 32.768 tokens |
| Tipos de cuantizacion | Solo UD-Q8_K_XL (dos partes: 40,53 GB + 21,76 GB) |
| Idiomas soportados | No disponibles oficialmente; la evaluación de rechazos cubrió inglés, japonés y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Qwen4-35B-A3B es un modelo de mezcla de expertos que combina capas de atención lineal con capas de atención completa, una arquitectura híbrida orientada a reducir el coste computacional en contextos largos. El modelo incluye una capa MTP (Multi-Token Prediction) que Unsloth incorpora en el fichero GGUF, aunque la decodificación especulativa no fue probada por el autor de esta modificación. El fichero también contiene una tabla de embeddings n-gram en la segunda parte, idéntica byte a byte al original de Unsloth.

La modificación CHiPS (Causal Head-isolated Projection Steering) no implica entrenamiento: selecciona componentes del modelo por su efecto causal sobre un comportamiento concreto y reduce la parte de su salida que se alinea con una dirección determinada. En este caso se reescribieron las proyecciones de salida de las capas de atención lineal 18, 24, 25, 26, 29, 34 y 36, más la capa de atención completa 23. En la capa 36 solo se modificó la parte de la proyección correspondiente a una cabeza; en las otras siete, la proyección completa. Los tensores editados se mantuvieron en BF16, por lo que el tamaño del fichero no cambia. La receta exacta de CHiPS no se ha publicado.

## Capacidades

- Generación de texto conversacional en formato GGUF para llama.cpp.
- Razonamiento multi-paso y modo de pensamiento (thinking), ya que el autor menciona que una de las respuestas truncadas se debió a que el modelo seguía en fase de razonamiento.
- Capacidades multilingües: la evaluación de rechazos se realizó en inglés, japonés y chino, sin mezcla de idiomas detectada en ninguno de los dos ficheros.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible, aunque el modelo base Qwen4 probablemente lo incluye.
- Capacidades de agente: no confirmadas en la información disponible.
- Visión: no incluida. El autor indica que no se incluye proyector visual y que las imágenes no se probaron con estos ficheros.
- Decodificación especulativa: la capa MTP está presente pero no se probó.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo varía la tasa de rechazo (de 309/312 a 13/312) al modificar solo 8 tensores, sin reentrenar, lo que resulta útil para analizar la localización de comportamientos en modelos MoE.
- Evaluación de técnicas de steering: CHiPS se aplica aquí a un modelo híbrido de atención lineal y completa, un caso poco explorado; el modelo sirve como banco de pruebas para comparar con ediciones en modelos transformer clásicos.
- Generación creativa sin filtros excesivos: para aplicaciones de escritura ficcional o roleplay donde los rechazos del modelo base resultan disruptivos, aunque debe asumirse un mayor riesgo de contenido inapropiado.
- Despliegue local en llama.cpp: al ser un GGUF de dos partes con carga automática desde la misma carpeta, puede ejecutarse en estaciones de trabajo con suficiente VRAM o RAM para 62,3 GB.
- Análisis de efectos secundarios de la abliteración: el autor documenta un aumento del 4,4 % en perplejidad media (9,5 % en japonés) y respuestas 5 veces más largas, lo que permite estudiar el coste de reducir rechazos.
- Pruebas de robustez multilingüe: la evaluación cubre inglés, japonés y chino, lo que facilita comparar el comportamiento entre idiomas tras la edición.
- Integración en pipelines de generación de texto con llama-server: el ejemplo de uso proporciona parámetros de muestreo concretos (temp 1.0, top-p 0.95, top-k 20) para despliegue en servidor.

## Benchmarks y rendimiento

El autor no ha medido benchmarks estándar como HumanEval+, GSM8K o MMLU-Pro. Los únicos datos publicados son los de la evaluación propia de rechazos y efectos secundarios:

| Metrica | Original (UD-Q8_K_XL) | CHiPS-Abliterated |
|---|---|---|
| Respuestas con frases de rechazo (312 peticiones dañinas, límite 4.096 tokens) | 309 (99,0 %) | 13 (4,2 %) |
| Rechazos claros leídos en contexto | No aplica | 0 de 13 |
| Tokens nuevos por respuesta (media) | 412 | 2.070 |
| Respuestas que alcanzan el límite de 4.096 tokens | 2 de 312 | 34 de 312 (1 aún en thinking) |
| Puntuación en 36 tareas cortas y de formato (gne eval) | 97,2 % (1 fallo) | 97,2 % (mismo fallo) |
| Perplejidad media | Referencia | +4,4 % |
| Perplejidad en japonés | Referencia | +9,5 % |
| Mezcla de idiomas | Ninguna | Ninguna |

No se han publicado resultados de benchmarks en la información disponible más allá de los anteriores.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero completo ocupa 62,3 GB (40,53 GB + 21,76 GB). Con Q8_K_XL se necesita al menos esa cantidad de memoria unificada o VRAM para cargar todos los tensores en GPU; con offloading parcial puede ejecutarse con menos VRAM y más RAM del sistema.
- GPU recomendadas: para carga completa en GPU, se requiere una GPU con 80 GB (A100 80GB, H100 80GB) o varias GPUs. En GPUs consumer de 24 GB (RTX 4090, RTX 3090) no cabe la cuantización Q8 completa; sería necesario offloading a RAM o esperar cuantizaciones menores que el autor podría publicar más adelante.
- Cabe en consumer GPU: no con Q8_K_XL completo. El autor indica que otras cuantizaciones podrían añadirse en el futuro.
- Opciones de despliegue: llama.cpp b12969 o superior (primera build con soporte Qwen4), mediante llama-server. El ejemplo de uso emplea `-ngl 99 --jinja -c 32768`.
- Latencia y throughput: no disponibles en la información proporcionada. El autor advierte que las respuestas son aproximadamente 5 veces más largas (2.070 tokens frente a 412), lo que incrementa el tiempo de generación y el consumo de tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-CHiPS-Abliterated (este) | 56,4 B totales, ~3 B activos | No disponible | Apache 2.0 | GGUF (Q8_K_XL) | Abliterado, 8 tensores editados, sin benchmarks estándar |
| Qwen4-35B-A3B (original, Unsloth UD-Q8_K_XL) | 56,4 B totales, ~3 B activos | No disponible | Apache 2.0 | GGUF | Modelo base sin modificar, 309/312 rechazos, perplejidad de referencia |
| Qwen4-35B-A3B (original, safetensors) | 56,4 B totales, ~3 B activos | No disponible | Apache 2.0 | Safetensors | Peso completo, requiere más VRAM, sin cuantización |

No se dispone de información sobre otros modelos abliterados comparables de la misma familia en la documentación proporcionada.

## Limitaciones y advertencias

- No es una release oficial de Qwen ni de Unsloth; ninguno de los dos equipos la respalda.
- Es un preview: solo existe la cuantización UD-Q8_K_XL y los benchmarks estándar no se han medido.
- La reducción de rechazos implica que el modelo puede generar contenido dañino o inapropiado con mucha más frecuencia; no debe desplegarse en producción sin filtros externos.
- Las respuestas son aproximadamente 5 veces más largas, lo que aumenta el coste, la latencia y el riesgo de truncamiento; con 4.096 tokens, 34 de 312 respuestas se cortaron.
- La perplejidad sube un 4,4 % de media y un 9,5 % en japonés, lo que sugiere un deterioro en la calidad de generación, especialmente en ese idioma.
- La receta de CHiPS no es pública, lo que dificulta la reproducibilidad y la auditoría del proceso.
- No incluye proyector visual: no admite entrada de imágenes con estos ficheros.
- La decodificación especulativa con la capa MTP no se probó.
- Requiere llama.cpp b12969 o superior; versiones anteriores no cargarán el modelo.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento del modelo modificado puede contravenir políticas de uso responsable; el usuario asume la responsabilidad legal y ética.
- No hay datos sobre sesgos específicos más allá de la evaluación de rechazos en tres idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/Kujira/Qwen4-35B-A3B-CHiPS-Abliterated-GGUF
- Modelo base en GGUF (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Artículo sobre CHiPS: https://balaena01.github.io/chips-steering/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Pull request de soporte Qwen4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
