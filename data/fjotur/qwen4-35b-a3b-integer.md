# fjotur/Qwen4-35B-A3B-integer

## Resumen

Qwen4-35B-A3B-integer es una conversión a aritmética entera del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario fjotur para el motor distribuido Fjotur. Se trata de un modelo de tipo mixture-of-experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos, aunque las cifras exactas de parámetros no se detallan en la información disponible. El objetivo de esta conversión es que todos los cálculos de inferencia se realicen con números enteros, de modo que el motor produzca resultados reproducibles y idénticos entre distintos tipos de hardware.

La relevancia de esta publicación es acotada: no es un modelo entrenado desde cero ni un ajuste fino, sino un artefacto de cuantización y conversión derivado de un GGUF Q3_K_M de bartowski, que a su vez parte de los pesos originales de Qwen. Solo tiene sentido si se va a utilizar con el motor Fjotur, que descarga el archivo automáticamente y fija la versión por commit y hash sha256. El repositorio ocupa 60,8 GB e incluye un único archivo de pesos en formato NumPy `.npz` de 28,3 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) tipo transformer, según el modelo base Qwen4-35B-A3B; detalles internos no disponibles |
| Parametros totales | 35B (según nombre del modelo base); desglose no disponible |
| Parametros activos | 3B (según nombre del modelo base); desglose no disponible |
| Longitud de contexto | 131.072 posiciones (según la tabla de posiciones del modelo convertido) |
| Tipos de cuantizacion | Conversión a enteros: valores de 8 bits escalados por bloques de 32 columnas (`values.run`); pesos en bloque heredados del GGUF Q3_K_M sin recuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NumPy `.npz` (archivo `Qwen--Qwen4-35B-A3B.npz`, 28,3 GiB) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un MoE de Qwen con 35B parámetros totales y 3B activos por token. Esta versión concreta no ha sido entrenada: es el resultado de dos pasos de conversión. Primero se parte del GGUF `Qwen4-35B-A3B-Q3_K_M.gguf` de bartowski (commit `beca70cfdea2`), del que se toman los pesos cuantizados en bloque tal cual, manteniendo sus escalas como enteros. Después, lo que ese GGUF conserva en coma flotante y el resto del modelo se convierte a enteros mediante la conversión de referencia de Fjotur (`reference/` en el repositorio del proyecto). Los valores que alimentan las sumas grandes del modelo se almacenan en 8 bits, escalados por ejecuciones de 32 columnas.

El autor documenta una comparación posición a posición frente a los pesos originales de Qwen sobre 8 conversaciones escritas a mano en el formato de chat del modelo: en 1.562 de 1.802 posiciones (86,7 %) ambos modelos dan el mismo token más probable, y en 1.178 de 1.316 (89,5 %) cuando el modelo está redactando su respuesta final. La divergencia media entre distribuciones del siguiente token es de 0,1433 nats. Esta métrica mide la similitud del cálculo sobre un texto dado, no la tasa de coincidencia de respuestas completas. Las conversaciones usadas tienen menos de 300 tokens, por lo que el comportamiento más allá de 8.192 posiciones no está verificado experimentalmente.

## Capacidades

- Generación de texto autoregresiva en el formato de chat del modelo base.
- Razonamiento y respuesta a instrucciones heredados del modelo Qwen4-35B-A3B original.
- Ejecución con aritmética entera exclusiva en el motor Fjotur, con salida reproducible entre dispositivos medidos.
- Contexto nominal de hasta 131.072 posiciones, aunque el comportamiento en ventanas largas no está validado por el autor.
- Soporte de tool calling, agentes, visión, audio o modos de razonamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Inferencia distribuida con Fjotur: el caso de uso principal y previsto. El motor agrupa varias máquinas del usuario y reparte la ejecución de este modelo, con la ventaja de que la aritmética entera evita diferencias numéricas entre GPUs, CPUs o NPUs.
- Reproducibilidad de resultados en entornos heterogéneos: al computarse solo con enteros, dos ejecuciones en hardware distinto sobre la misma petición producen el mismo texto, lo que facilita depuración y auditoría.
- Experimentación con cuantización extrema de MoE: sirve para estudiar el impacto de combinar un Q3_K_M con una reescalada entera de 8 bits por bloques de 32 columnas en un modelo de 35B.
- Despliegue sin dependencias de frameworks de coma flotante: el archivo `.npz` no tiene contenido ejecutable y puede leerse con NumPy, lo que simplifica la integración en entornos con restricciones de paquetes.
- Investigación en motores de inferencia enteros: el repositorio de Fjotur define el paso a paso del modelo en `reference/`, útil para implementar o validar kernels enteros.
- Evaluación comparativa de fidelidad de cuantización: el autor aporta una metodología (coincidencia de token más probable y divergencia en nats) reproducible sobre conversaciones propias.
- Uso como base para tareas de generación de texto general con un MoE de 3B activos si se dispone del motor Fjotur; fuera de él, el formato `.npz` no es directamente consumible por vLLM, llama.cpp u Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo aportado por el autor es la comparación de fidelidad frente a los pesos originales:

| Metrica | Valor |
|---|---|
| Coincidencia de token más probable (todas las posiciones) | 1.562 / 1.802 (86,7 %) |
| Coincidencia en posiciones de respuesta final | 1.178 / 1.316 (89,5 %) |
| Divergencia media entre distribuciones | 0,1433 nats |
| Longitud de las conversaciones evaluadas | menos de 300 tokens cada una (8 conversaciones) |

## Requisitos de hardware

- Tamaño del archivo de pesos: 28,3 GiB (30.410.599.286 bytes). No se especifica VRAM mínima de inferencia en la información disponible.
- El modelo está pensado para ejecutarse en el motor Fjotur, que reparte la carga entre varias máquinas, por lo que no requiere una única GPU con capacidad para los 28,3 GiB.
- GPU recomendadas: no disponible. No hay datos de latencia ni throughput medidos para esta conversión.
- Cabida en GPU de consumo: no confirmada. Con 28,3 GiB de pesos y overhead de activaciones y estado de KV, una GPU de 24 GB no bastaría por sí sola; con el reparto entre máquinas de Fjotur sí sería viable.
- Opciones de despliegue: Fjotur (motor objetivo, descarga el archivo fijado por commit y sha256). vLLM, llama.cpp, Ollama o TGI no están soportados según la documentación del repositorio, porque el formato es `.npz` entero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Uso previsto |
|---|---|---|---|---|---|
| fjotur/Qwen4-35B-A3B-integer | 35B totales, 3B activos | 131.072 | `.npz` entero | Apache 2.0 | Motor Fjotur |
| Qwen/Qwen4-35B-A3B | 35B totales, 3B activos | no disponible | safetensors | Apache 2.0 | Inferencia general |
| bartowski/Qwen4-35B-A3B-GGUF (Q3_K_M) | 35B totales, 3B activos | no disponible | GGUF | Apache 2.0 | llama.cpp y derivados |

La diferencia entre las tres versiones es el formato y la precisión numérica, no la arquitectura: comparten modelo base y licencia. El `.npz` entero de fjotur prioriza reproducibilidad y soporte en Fjotur a costa de compatibilidad; el GGUF de bartowski prioriza compatibilidad con el ecosistema llama.cpp; los safetensors originales de Qwen son la referencia en coma flotante.

## Limitaciones y advertencias

- El modelo no es equivalente al original: por la cuantización a enteros, en un 13,3 % de las posiciones evaluadas el token más probable difiere del que elige el modelo en coma flotante.
- La fidelidad medida se limita a conversaciones de menos de 300 tokens; el comportamiento en ventanas de hasta 131.072 posiciones no está validado.
- Solo es utilizable con el motor Fjotur. No es un checkpoint estándar de transformers, vLLM ni llama.cpp; cargarlo en esos frameworks requiere conversión adicional.
- La cuantización de origen es Q3_K_M, agresiva para un MoE, con la pérdida de precisión que ello conlleva, agravada por la conversión a enteros de 8 bits.
- Riesgo de alucinación y sesgos propios del modelo base Qwen4-35B-A3B; no se documentan evaluaciones de seguridad específicas para esta conversión.
- Idiomas soportados no documentados en esta versión; debe consultarse la ficha del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero los textos legales corresponden a Qwen y se copian sin cambios.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni de mantenimiento continuado.
- El autor indica que el archivo no contiene contenido ejecutable, pero conviene verificar el sha256 `9a00bfbdd76da8d2528e3971806eb9c8720d7d1d1541bbcdb5ca13ac7588c7d6` antes de usarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fjotur/Qwen4-35B-A3B-integer
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- GGUF de origen: https://huggingface.co/bartowski/Qwen4-35B-A3B-GGUF/tree/beca70cfdea28322e3ed11e224848936fb0ccfc6
- Proyecto Fjotur: https://github.com/fjotur/fjotur
