# albralemam/akkah-gemma-4-e4b

## Resumen

AKKAH (إكة) es un ajuste fino del modelo google/gemma-4-E4B-it desarrollado por albralemam para la aplicación AKKAH Baloot. Se trata de un asistente on-device especializado en responder preguntas sobre el juego de cartas saudí Baloot, tanto en árabe saudí como en inglés. El modelo parte de la base instructiva de Gemma 4 E4B y se ha adaptado mediante LoRA sobre un conjunto de preguntas y respuestas construido a partir de las reglas propias de la aplicación, tras lo cual se fusionó y cuantizó para su despliegue en teléfonos.

La relevancia de este modelo reside en su enfoque de despliegue local: se distribuye en formato GGUF (Q4_K_M) para llama.cpp y en un fichero LiteRT-LM para GPUs Android, lo que permite inferencia en dispositivo sin conexión. El modelo conserva la licencia Apache 2.0 del modelo base y declara soporte para árabe e inglés.

Con 7.518.069.290 parámetros totales en safetensors, es un modelo de tamaño medio orientado a tareas conversacionales acotadas, no a razonamiento general. La información pública disponible sobre arquitectura interna, datos de entrenamiento y rendimiento es muy limitada, por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de google/gemma-4-E4B-it; no se detalla en la model card) |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); fichero LiteRT-LM para GPU Android |
| Idiomas soportados | ar, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF, LiteRT-LM |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base más allá de identificarlo como google/gemma-4-E4B-it. El proceso de adaptación consistió en un ajuste fino con LoRA sobre un conjunto de preguntas y respuestas sobre Baloot construido a partir de las reglas de la propia aplicación AKKAH. Posteriormente, los pesos adaptados se fusionaron con el modelo base y se cuantizaron para su ejecución en dispositivos móviles.

No se especifica el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO adicionales más allá del ajuste instructivo heredado del modelo base. Tampoco se detallan innovaciones técnicas propias como decodificación especulativa o mecanismos de atención alternativos.

## Capacidades

- Generación de texto conversacional centrada en preguntas y respuestas sobre el juego saudí Baloot.
- Soporte de árabe saudí e inglés, según los idiomas declarados en la model card.
- Ejecución on-device: distribución en GGUF Q4_K_M para llama.cpp y en LiteRT-LM para GPUs Android.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que sugiere integración con infraestructura de inferencia estándar.
- Capacidad de razonamiento general, código, matemáticas, visión, tool calling o agentes: no disponible en la información proporcionada.

## Casos de uso

- Asistente dentro de la aplicación AKKAH Baloot: el modelo responde dudas sobre reglas y jugadas del juego en árabe saudí e inglés, aprovechando su ajuste específico sobre el dominio.
- Consulta de reglas sin conexión: al ejecutarse en dispositivo mediante GGUF o LiteRT-LM, permite resolver dudas del juego en entornos sin conectividad.
- Soporte a jugadores noveles: puede explicar conceptos básicos de Baloot en conversaciones multi-turno en árabe saudí.
- Integración en apps Android: el fichero LiteRT-LM está pensado para GPUs de teléfonos, lo que facilita su inclusión en una aplicación móvil nativa.
- Prototipado con llama.cpp: el GGUF Q4_K_M permite probar el modelo en estaciones de trabajo o dispositivos de borde antes de desplegarlo en producción.
- Localización bilingüe de contenidos del juego: puede generar explicaciones paralelas en árabe e inglés para materiales de ayuda de la aplicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 7.518 millones de parámetros, una cuantización Q4_K_M requiere del orden de 4-5 GB de memoria, aunque este cálculo no está confirmado por el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: el autor indica despliegue en GPUs Android mediante LiteRT-LM, lo que sugiere viabilidad en hardware móvil; no se detallan modelos concretos de GPU de escritorio.
- Opciones de despliegue: llama.cpp (GGUF Q4_K_M) y LiteRT-LM para Android.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| albralemam/akkah-gemma-4-e4b | 7.518.069.290 | no disponible | apache-2.0 | Hugging Face (GGUF, LiteRT-LM) |
| google/gemma-4-E4B-it (base) | no disponible | no disponible | apache-2.0 | Hugging Face |
| Alternativas de dominio específico | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar rendimiento con modelos de la misma categoría.

## Limitaciones y advertencias

- El ajuste está especializado en Baloot; su rendimiento fuera de ese dominio probablemente sea inferior al del modelo base, aunque no se aportan datos que lo cuantifiquen.
- Riesgo de alucinación en reglas del juego: al ser un ajuste sobre un dataset propio, puede generar respuestas incorrectas si la pregunta se sale de las reglas cubiertas en el entrenamiento.
- Idiomas limitados a árabe e inglés; no se declara soporte para otras lenguas.
- Longitud de contexto no documentada, lo que dificulta planificar conversaciones largas o documentos extensos.
- Sin datos de benchmarks ni evaluaciones publicadas, la calidad real del modelo no está verificada de forma independiente.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Gemma 4 E4B conviene revisar los términos del modelo base por si imponen condiciones adicionales.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/albralemam/akkah-gemma-4-e4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
