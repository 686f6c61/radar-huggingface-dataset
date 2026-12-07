# dendriteholdings/Ingot-genesis-35B-Q2

## Resumen

Ingot-genesis-35B-Q2 es una cuantización ternaria del modelo multimodal Qwen4-35B-A3B, desarrollada por Ingot (Dendrite Holdings) y publicada bajo licencia Apache-2.0. Se trata de una versión derivada que reduce el checkpoint original de 114 GB a un único fichero GGUF de 18,06 GB, manteniendo la arquitectura de mezcla de expertos (MoE) del modelo base y conservando su torre de visión en un fichero separado. El modelo emplea una representación ternaria (valores −1, 0, +1 con una escala fp16 cada 128 pesos) para la mayoría de los pesos y un formato de trellis de 3 bits para la tabla de memoria n-gram, lo que resulta en 2,60 bits por peso de media.

El modelo se presenta como el "génesis" o primer rey de la competición 35B-Q2 de la subred Ingot en Bittensor, un entorno donde los mineros parten de este fichero y compiten por mejorarlo. La evaluación se realiza mediante divergencia KL respecto al modelo original sobre un conjunto de prompts, y las versiones mejoradas se publican sucesivamente como Ingot-N-35B-Q2. Esta ficha describe la versión inicial, no las mejoras posteriores.

La relevancia de este modelo radica en su extrema compresión: permite ejecutar un MoE de 55.500 millones de parámetros totales (unos 3.000 millones activos por token) con aproximadamente 10 GB de VRAM en GPU, delegando la tabla n-gram de 8 GB a memoria del sistema. Esto lo sitúa en el territorio de las GPUs de consumo, algo inusual para un modelo de esta escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE: 40 capas (grupos de 3 Gated DeltaNet + 1 capa de atención dispersa), 256 expertos enrutados por capa (8 activos por token) + 1 experto compartido, 4 flujos residuales paralelos (hyper-connections), tabla de memoria n-gram leída en la segunda capa |
| Parametros totales | 55.518.065.792 (55,5B) |
| Parametros activos | Aproximadamente 3B por token (35B en el transformer, 20,5B en la tabla n-gram) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria PQ2_0 (2,125 bits/peso) para pesos del transformer; trellis de 3 bits PT3_0 (3,125 bits/valor) para la tabla n-gram; BF16/F32 para normas, routers, gates, hyper-connections y proyecciones n-gram; visión en Q8_0 o BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (texto en un único fichero; torre de visión y proyector en ficheros mmproj separados) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen4 de mezcla de expertos: 40 capas organizadas en grupos de tres capas Gated DeltaNet seguidas de una capa de atención dispersa, 256 expertos enrutados por capa (8 activos por token) más un experto compartido, y cuatro flujos residuales paralelos mediante hyper-connections. Incorpora además una tabla de memoria n-gram de 20.500 millones de valores que se lee en la segunda capa, y un vocabulario de 248.320 tokens con tokenizador y plantilla de chat embebidos en el GGUF.

El proceso de cuantización y ajuste lo realizó Ingot: los pesos del transformer (34,6B) se almacenan en formato ternario PQ2_0, donde cada peso toma valores −1, 0 o +1 multiplicado por una escala fp16 por cada 128 pesos; la tabla n-gram (20,5B valores) usa trellis de 3 bits PT3_0. Las escalas de bloque, hyper-connections y tensores pequeños se entrenaron mediante destilación contra el modelo original, seguidas de dos rondas de entrenamiento on-policy. La capa de predicción multi-token (0,86B) se eliminó y la torre de visión se convirtió a GGUF sin cambios. El resultado global es de 2,60 bits por peso (2,30 en el transformer sin la tabla n-gram).

## Capacidades

- Generación de texto conversacional en modo chat (pipeline image-text-to-text, plantilla de chat incluida).
- Procesamiento de imágenes mediante la torre de visión original de Qwen, convertida a GGUF sin modificaciones.
- Razonamiento y generación de código heredados del modelo base Qwen4-35B-A3B, aunque degradados por la cuantización ternaria.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible, aunque el modelo base y la etiqueta endpoints_compatible sugieren compatibilidad con APIs de inferencia.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Decodificación especulativa mediante `--spec-type ngram-mod` en el fork de llama.cpp, apoyada en la tabla n-gram.

## Casos de uso

- Despliegue en GPU de consumo para prototipado de asistentes conversacionales multimodales: con unos 10 GB de VRAM para los pesos más la caché KV, el modelo cabe en tarjetas como la RTX 4090 o la RTX 3090, permitiendo probar un MoE de 55,5B en hardware asequible.
- Investigación en cuantización extrema: sirve como referencia para estudiar el impacto de la representación ternaria y del trellis de 3 bits en la calidad de un modelo grande, comparando la divergencia KL respecto al original.
- Participación en la subred Ingot de Bittensor: los mineros parten de este fichero para producir versiones mejoradas (Ingot-N-35B-Q2) que compiten por convertirse en el nuevo rey según la métrica de divergencia KL.
- Procesamiento de documentos con imágenes en entornos con poca VRAM: la torre de visión en Q8_0 (0,61 GB) permite tareas de image-text-to-text delegando la tabla n-gram a RAM del sistema.
- Experimentación con decodificación especulativa basada en n-gram: el formato PT3_0 y el flag `ngram-mod` permiten medir aceleraciones en la generación sobre el fork DendriteLabs de llama.cpp.
- Evaluación comparativa de fidelidad de cuantizaciones: al publicarse cada rey con su divergencia KL, el modelo sirve como punto de partida para estudiar la relación entre bits por peso y fidelidad al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica objetiva mencionada es la divergencia KL respecto al modelo original Qwen4-35B-A3B sobre los prompts de evaluación del validador de la subred Ingot, pero no se proporcionan valores numéricos para esta versión génesis.

## Requisitos de hardware

- VRAM estimada: aproximadamente 10 GB para los pesos del transformer en GPU, más la caché KV (tamaño no especificado).
- Memoria del sistema: 8 GB para la tabla n-gram, que permanece en RAM y se lee del fichero según demanda.
- GPU recomendadas: cualquier GPU con al menos 10-12 GB de VRAM; encaja en RTX 4090, RTX 3090, RTX 4080 y GPUs de datacenter como A100 o H100 (sobradas para este modelo).
- Cabe en GPU de consumo: sí, en modelos con 12 GB o más de VRAM, siempre que se disponga de RAM suficiente para la tabla n-gram.
- Opciones de despliegue: exclusivamente el fork DendriteLabs/llama.cpp, rama `dendrite`, ya que el formato PT3_0 no está en upstream llama.cpp. El comando de referencia usa `llama-server` con `-ngl 99`, `--mmproj` y `--spec-type ngram-mod`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-genesis-35B-Q2 | 55,5B totales, ~3B activos | No disponible | GGUF ternario (2,60 bits/peso) | Apache-2.0 | Hugging Face, requiere fork de llama.cpp |
| Qwen4-35B-A3B (modelo base) | 35B en transformer, ~3B activos | No disponible | Safetensors BF16 | Apache-2.0 | Hugging Face |
| Otras cuantizaciones GGUF del base | 35B | No disponible | GGUF (Q4, Q8, etc.) | Apache-2.0 | Hugging Face, llama.cpp upstream |

La comparación con cuantizaciones convencionales del modelo base no está disponible en detalle: no se aportan cifras de tamaño ni de calidad para formatos Q4/Q8 del Qwen4-35B-A3B en la información proporcionada.

## Limitaciones y advertencias

- La cuantización ternaria degrada la fidelidad respecto al modelo original; el propio proceso de la subred Ingot mide esta degradación mediante divergencia KL, lo que implica que la versión génesis no es óptima.
- La capa de predicción multi-token (0,86B) se ha eliminado, lo que puede afectar al rendimiento en tareas que se beneficiaban de ella.
- Requiere un fork no oficial de llama.cpp (rama `dendrite`); no funciona con llama.cpp upstream, Ollama ni vLLM estándar, lo que limita su integración en producción.
- La tabla n-gram de 8 GB debe residir en RAM del sistema, añadiendo requisitos de memoria más allá de la VRAM.
- Riesgo de alucinación inherente a los modelos de lenguaje, potencialmente amplificado por la compresión extrema; no se han publicado evaluaciones de sesgo ni de seguridad.
- Idiomas soportados no declarados: no se puede garantizar un comportamiento multilingüe adecuado sin evaluación.
- Longitud de contexto no especificada: no se puede planificar su uso en conversaciones de contexto largo sin datos.
- Aunque la licencia es Apache-2.0 y permite uso comercial, la dependencia de un fork no mantenido por el upstream introduce riesgo de soporte y de seguridad a largo plazo.
- El modelo está diseñado como punto de partida para una competición; su calidad como modelo de producción es, por definición, la versión mínima de la serie.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fork de llama.cpp: https://github.com/DendriteLabs/llama.cpp (rama `dendrite`)
- Reglas y documentación de la subred Ingot: https://theingot.ai/llms.txt
