# Localish/BotPsy-0.8B-browser-GGUF

## Resumen
BotPsy-0.8B-browser-GGUF es una cuantización de 6 bits del modelo BotPsy-0.8B de QVAC, publicada por el usuario Localish con el objetivo de ejecutarse dentro de un navegador web en portátiles y móviles. La variante reduce además el vocabulario original de 248.320 entradas a 118.000, eliminando principalmente fragmentos de escrituras no latinas, código de programación y secuencias de espacios en blanco. No se ha reentrenado: los pesos restantes son los del modelo original.

El modelo cuenta con 618.945.344 parámetros de pesos según los metadatos del Hub, se distribuye en un único archivo GGUF de 513.460.128 bytes (aproximadamente 0,5 GB) y está pensado para inferencia con llama.cpp y su integración en entornos web (los tags de la ficha incluyen endpoints_compatible, imatrix y conversational). La licencia es Apache 2.0, heredada del modelo base.

Su relevancia radica en el formato: un modelo de menos de 0,7 GB cuantizado a Q6_K con matriz de importancia, preparado para despliegue local en el navegador mediante llama.cpp, con una rebaja de vocabulario orientada a reducir el tamaño y el número de tokens en textos en alfabeto latino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (según modelo base qvac/BotPsy-0.8B-GGUFs; detalles de capas, atención y dimensiones no disponibles) |
| Parámetros totales | 618.945.344 (metadatos del Hub) |
| Parámetros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q6_K con matriz de importancia (imatrix) generada con texto de Wikipedia; imatrix; archivo único `botpsy-0.8b-q6_k-w-v118.gguf` |
| Idiomas soportados | No disponibles oficialmente; la ficha indica que el texto en alfabeto latino se lee y escribe como con el vocabulario completo |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
Se trata de un modelo de generación de texto construido sobre el modelo base BotPsy-0.8B de QVAC, del que hereda toda la arquitectura y los pesos. Esta publicación no realiza entrenamiento adicional: únicamente cuantiza el archivo de 16 bits del autor a Q6_K mediante llama.cpp, empleando una matriz de importancia (imatrix) construida a partir de texto de Wikipedia. Además, reduce el vocabulario de 248.320 a 118.000 entradas, descartando principalmente piezas largas de otros alfabetos, código de programación y rachas de espacios en blanco.

La reducción de vocabulario altera la tokenización en aquello que se excluye: los textos en alfabeto latino se procesan igual que con el vocabulario original, pero el texto en otras escrituras y el código de programación ocupan más tokens y, por tanto, son más lentos de procesar. No hay información disponible sobre datos de entrenamiento (número de tokens, composición del dataset), fases de RLHF o DPO, ni innovaciones técnicas del modelo base más allá de los metadatos de la cuantización.

## Capacidades
- Generación de texto conversacional, heredada del modelo base y reflejada en el tag `conversational`.
- Ejecución local y en navegador mediante llama.cpp, con compatibilidad con endpoints (tag `endpoints_compatible`).
- Inferencia sobre un único archivo GGUF de aproximadamente 0,5 GB, adecuada para dispositivos con pocos recursos.
- Procesamiento de texto en alfabeto latino con la misma tokenización que el modelo original.
- Razonamiento y generación de código: no disponible como capacidad verificada; además, el código de programación se tokeniza peor tras la reducción de vocabulario.
- Soporte de tool calling, function calling y agentes: no disponible.
- Capacidades multilingües más allá del alfabeto latino: degradadas por la reducción de vocabulario; otros alfabetos generan más tokens y menor velocidad.
- Modo de razonamiento (etiquetas think), visión o audio: no disponibles en la información proporcionada.

## Casos de uso
- Asistente conversacional en navegador: el modelo puede ejecutarse íntegramente en el cliente mediante llama.cpp y WebAssembly/WASM, sin enviar datos a un servidor, gracias a un único archivo GGUF de 0,5 GB y cuantización Q6_K.
- Chat local en portátiles y móviles: el tamaño reducido de los pesos permite inferencia en dispositivos consumer sin GPU dedicada, con la cuantización Q6_K como compromiso entre calidad y huella de memoria.
- Prototipado de aplicaciones web con IA en el cliente: los tags `endpoints_compatible` y `llama.cpp` permiten integrar el modelo en aplicaciones que ya consumen APIs compatibles de generación de texto, sustituyendo la llamada remota por inferencia local.
- Aplicaciones de privacidad por diseño: al no requerir conexión a un servicio externo, es adecuado para procesar texto sensible del usuario dentro del navegador.
- Redacción y resumen de texto en español o en otras lenguas latinas: la tokenización de textos en alfabeto latino se mantiene con la del modelo completo, por lo que el rendimiento en estos idiomas no se ve afectado por la reducción de vocabulario.
- Educación y demostraciones técnicas: ejemplos didácticos de cuantización con imatrix y despliegue de LLM en el navegador, al documentar el proceso de conversión a Q6_K y la reducción de vocabulario.
- Uso offline en entornos sin conectividad: el archivo único se puede almacenar en caché en el dispositivo y servir sin red.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La ficha del modelo no incluye métricas de MMLU, HumanEval, GSM8K ni de perplejidad tras la cuantización o la reducción de vocabulario.

## Requisitos de hardware
- VRAM/RAM para inferencia: alrededor de 0,5 GB para el archivo GGUF en Q6_K, más las estructuras de contexto y el overhead de llama.cpp; en la práctica se recomienda disponer de al menos 1 a 2 GB de memoria disponible.
- GPU recomendadas: no disponible; por tamaño, cabe en cualquier GPU consumer con más de 1 GB de VRAM, incluidas iGPU modernas.
- Cabe en GPU consumer: sí, en tarjetas RTX 4090, RTX 3060, integradas (Intel/AMD) y en dispositivos Apple Silicon; en móviles y navegadores depende de la memoria del dispositivo y del soporte de llama.cpp en el entorno.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), servidores compatibles con endpoints; Ollama, vLLM o TGI no están documentados en la información disponible.
- Latencia y throughput: no disponibles. La ficha advierte de que el texto en escrituras no latinas y el código consumen más tokens y son más lentos tras la reducción de vocabulario.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización/Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| BotPsy-0.8B-browser-GGUF (este) | 618.945.344 | No disponible | Q6_K, GGUF, vocabulario de 118.000 | Apache 2.0 | Pensado para navegador; imatrix con Wikipedia |
| qvac/BotPsy-0.8B-GGUFs (modelo base) | No disponible | No disponible | GGUF, hasta 16 bits | Apache 2.0 (heredada) | Vocabulario original de 248.320 entradas; referencia para comparar calidad |
| Otros modelos GGUF de ~0,8B | No disponible | No disponible | GGUF | No disponible | No se dispone de datos de benchmarks para comparar rendimiento |

No se dispone de datos suficientes para una comparativa cuantitativa de rendimiento frente a otros modelos del mismo tamaño.

## Limitaciones y advertencias
- La reducción de vocabulario penaliza el texto en escrituras no latinas (árabe, cirílico, CJK, etc.) y el código de programación: ocupan más tokens y la generación es más lenta.
- No se ha realizado ajuste adicional tras la cuantización; la cuantización Q6_K introduce pérdida de precisión frente al archivo de 16 bits del autor original.
- No hay datos de benchmarks que respalden la calidad del modelo tras la cuantización y el recorte de vocabulario.
- Longitud de contexto no documentada: no se puede garantizar el manejo de conversaciones largas sin verificar el modelo base.
- Riesgo de alucinación y sesgos propios de un modelo de ~0,6B: no hay evaluación publicada en esta ficha.
- Idiomas soportados no declarados oficialmente; la única afirmación es que el texto en alfabeto latino se comporta como el modelo original.
- Licencia Apache 2.0: permite uso comercial, pero el crédito del modelo corresponde a QVAC y a su documentación original.
- El modelo se publica con 0 descargas y 0 likes; no hay evidencia de uso en producción ni de validación por terceros.
- Los tags indican `region:us` y `endpoints_compatible`, pero no se documenta el funcionamiento concreto de endpoints en la información proporcionada.

## Enlaces
- Hugging Face: https://huggingface.co/Localish/BotPsy-0.8B-browser-GGUF
- Modelo base en Hugging Face: https://huggingface.co/qvac/BotPsy-0.8B-GGUFs
- Repositorio de llama.cpp (formato GGUF e imatrix): no disponible en la información proporcionada.
