# dreamtensor/zils-lite-1231a

## Resumen

`zils-lite-1231a` es un modelo de decisión de la familia Zils, publicado por el usuario dreamtensor y orientado a tareas de clasificación estructurada: preguntas de sí/no, elección entre opciones y puntuación (score). Se construye a partir de `vllm-sr/d3-lite` y de `joamCriff123/zils-lite-l1226a` (a su vez derivado de `Qwen/Qwen3.5-0.8B`), reutilizando el tokenizador, el formato de prompt y la cabeza de lectura (readout) de d3-lite.

Técnicamente es un fine-tuning de un modelo de ~853 millones de parámetros (0,85B) con licencia Apache 2.0, entrenado durante 1.979 pasos sobre aproximadamente 95 millones de tokens con datos de decisiones tipadas de `tasksource` y respuestas de tipo soft target de Zils Relay. Conserva los pesos de visión sin cambios respecto al modelo base.

Su relevancia es más experimental que de producción: se trata de una contribución al pool d3-lite cuyo efecto aún no ha sido medido, y el propio autor advierte de que la calibración depende de la distribución de evaluación. Para desarrolladores, es un caso de estudio sobre ajuste fino de modelos pequeños con objetivos suaves y de cómo reutilizar un tokenizador y un protocolo de prompt ajenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Qwen/Qwen3.5-0.8B (arquitectura interna exacta no disponible) |
| Parametros totales | 852.985.920 (~0,85B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan conversiones GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 1,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de `joamCriff123/zils-lite-l1226a`, un derivado de `vllm-sr/d3-lite` y de `Qwen/Qwen3.5-0.8B`, y reutiliza el tokenizador, el formato de prompt y la lógica de readout de d3-lite para responder a preguntas de sí/no, elección y puntuación. Los pesos de visión no se han modificado respecto al punto de partida.

El ajuste fino se realizó durante 1.979 pasos sobre aproximadamente 95 millones de tokens, y la publicación corresponde al checkpoint promediado (averaged checkpoint) a su escala original. Las fuentes de entrenamiento son `tasksource/tasksource-jev-typed-decisions` (filas de entrenamiento marcadas para uso comercial y filtradas por fuente) y `zils-ai/zils-relay-answers` (soft targets reconstruidos a partir de las preguntas públicas). No se documenta si hubo RLHF, DPO u otras fases de alineación, ni innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Respuestas de decisión tipadas: preguntas de sí/no, elección entre alternativas y puntuación (score), en el formato definido por el pool Zils d3-lite.
- Reutilización del protocolo de prompt y readout de `vllm-sr/d3-lite`, lo que permite integrarlo en el mismo pipeline que ese modelo.
- Herencia de las capacidades del modelo base `Qwen/Qwen3.5-0.8B`, aunque el ajuste está orientado a tareas de decisión.
- Pesos de visión presentes y sin modificar, aunque no se documenta el uso previsto de la modalidad visual.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multietapa: no documentado.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Moderación y filtrado binario: usar el modelo como clasificador sí/no sobre pares texto-criterio, aprovechando que el readout de d3-lite devuelve decisiones tipadas en lugar de texto libre.
- Enrutamiento de peticiones: decodificar una elección entre varias rutas o etiquetas (por ejemplo, categoría de ticket o destino de una consulta) con el modo `choice` del readout.
- Puntuación de relevancia en búsqueda: aplicar el modo `score` para asignar una puntuación a pares consulta-documento antes de un reordenamiento más costoso.
- Etiquetado asistido de datasets: generar decisiones sobre grandes volúmenes con un modelo de 0,85B desplegable en una sola GPU consumer, revisando después las muestras de forma humana.
- Punto de partida para experimentos de fine-tuning: dado que reproduce un procedimiento concreto (1.979 pasos, ~95M tokens, checkpoint promediado), sirve como línea base reproducible para estudiar el efecto de añadir datos propios.
- Evaluación de calibración: útil para medir cómo se degrada la calibración cuando cambia la distribución de evaluación, según advierte el propio autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 852.985.920 parámetros, en fp16/bf16 se requieren aproximadamente 1,7 GB de pesos, más memoria para activaciones y KV cache. En cuantización de 8 bits serían ~0,9 GB y en 4 bits ~0,5 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: no documentadas por el autor. Por tamaño, cualquier GPU con 4-8 GB de VRAM libre debería bastar en precisión nativa.
- Cabe en GPU consumer: sí, previsiblemente en cualquier tarjeta con 4 GB o más (por ejemplo, RTX 3050 6 GB, RTX 4060, RTX 4090), sujeto a la longitud de contexto real, que no se documenta.
- Opciones de despliegue: no se especifican. Los pesos están en safetensors y son compatibles con cargadores estándar de transformers; vLLM o llama.cpp requerirían verificar compatibilidad con la cabeza de readout de d3-lite, dato no disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dreamtensor/zils-lite-1231a | ~0,85B | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-0.8B | ~0,8B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (modelo base) |
| vllm-sr/d3-lite | No disponible | No disponible | No disponible | No disponible en esta ficha | Hugging Face |
| joamCriff123/zils-lite-l1226a | No disponible | No disponible | No disponible | No disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- Calibración dependiente de la distribución de evaluación: el autor lo señala explícitamente; las puntuaciones no deben interpretarse como probabilidades calibradas fuera del dominio esperado.
- Instrucciones largas, aritmética y temas poco frecuentes pueden producir respuestas incorrectas.
- El propio autor indica que su contribución al pool d3-lite aún no ha sido medida y que esta entrega sirve para probar el efecto de usar únicamente ejemplos públicos.
- Se recomienda revisión humana obligatoria para decisiones con consecuencias.
- Sesgos conocidos: no documentados, pero heredados previsiblemente del modelo base Qwen3.5-0.8B y de las fuentes de entrenamiento filtradas por origen.
- Riesgo de alucinación: relevante si se usa fuera del formato de decisión previsto (sí/no, elección, score).
- Idiomas soportados no declarados; no hay garantía de comportamiento multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el dataset `tasksource` se filtró por fuente y solo con filas marcadas para uso comercial; conviene revisar las condiciones de los datasets enlazados antes de redistribuir derivados.
- Metadatos incompletos: sin pipeline declarado, sin idiomas, sin benchmarks y con 0 descargas y 0 likes en el Hub, lo que sugiere que es una publicación reciente (creada el 2026-12-30) y sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dreamtensor/zils-lite-1231a
- Modelo base d3-lite: https://huggingface.co/vllm-sr/d3-lite
- Modelo base intermedio: https://huggingface.co/joamCriff123/zils-lite-l1226a
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de decisiones tipadas: https://huggingface.co/datasets/tasksource/tasksource-jev-typed-decisions
- Dataset de respuestas Zils Relay: https://huggingface.co/datasets/zils-ai/zils-relay-answers
