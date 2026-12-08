# GGUFGuy/blpgpt

## Resumen

blpgpt es un modelo de lenguaje de tipo decoder-only transformer de apenas 998.144 parámetros, entrenado desde cero por el autor independiente GGUFGuy. Se presenta explícitamente como un "modelo broma" (joke model) cuyo propósito es interpretar un personaje ficticio y cómico con estética `uwu`/`owo`/`:3`. No es un asistente: carece de conocimiento del mundo y no sigue instrucciones complejas. Su interés técnico radica en que, pese a su tamaño ridículo (menos de un millón de parámetros), mantiene una gramática sorprendentemente coherente y una consistencia de personaje notable, lo que lo convierte en un caso curioso de estudio sobre los límites mínimos del modelado de lenguaje.

La arquitectura es un transformer decoder-only con pre-LN, activación GELU, embeddings atados (tied embeddings) y codificación posicional RoPE con base 10.000. Tiene 6 capas, 4 cabezas de atención y una anchura de 112, con un tokenizador BPE a nivel de byte de vocabulario 768. Aunque el contexto máximo teórico es de 32.768 tokens, el modelo se entrenó únicamente a 128 tokens, por lo que su ventana efectiva es muy limitada.

El entrenamiento fue mínimo: 900 pasos con batch de 32, lo que supone unos 3,69 millones de tokens (aproximadamente 2,7 épocas sobre el dataset sintético `GGUFGuy/blpgpt-train`), alcanzando una pérdida de validación de 0,3531. Los pesos se distribuyen en fp32 en un único `model.safetensors` de unos 4 MB y no requieren la librería `transformers`. Es relevante ahora solo como curiosidad de investigación y como ejemplo didáctico de entrenamiento desde cero de un modelo conversacional de personaje.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | decoder-only transformer, pre-LN, GELU, tied embeddings, RoPE (base 10.000) |
| Parámetros totales | 998.144 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens máximo teórico; entrenado a 128 tokens |
| Tipos de cuantización | no disponible (pesos publicados en fp32) |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (fp32, ~4 MB) |
| Capas / cabezas / anchura | 6 / 4 / 112 |
| Tokenizador | byte-level BPE, vocabulario 768 |
| Precisión | fp32 |
| Entrenamiento | 900 pasos, batch 32, 3,69M tokens (~2,7 épocas) |
| Mejor pérdida de validación | 0,3531 |

## Arquitectura y entrenamiento

blpgpt es un transformer decoder-only de 6 capas con normalización previa (pre-LN), activación GELU, embeddings atados entre entrada y salida, y codificación posicional rotatoria (RoPE) con base 10.000. La anchura del modelo es de 112 con 4 cabezas de atención, lo que da una dimensión por cabeza de 28. El tokenizador es un BPE a nivel de byte con un vocabulario de solo 768 tokens, extremadamente compacto. El modelo se define en un `model.py` propio y se carga directamente desde el safetensors local sin dependencia de `transformers`.

El entrenamiento consistió en 900 pasos con batch de 32 sobre el dataset sintético `GGUFGuy/blpgpt-train`, totalizando unos 3,69 millones de tokens (unas 2,7 épocas) y alcanzando una pérdida de validación de 0,3531. No se documenta el uso de RLHF, DPO ni ninguna técnica de alineación; el dataset es de diálogo sintético con plantillas, lo que explica la consistencia de personaje pero también la tendencia a la repetición. No se mencionan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés con un personaje ficticio consistente (estética `uwu`/`owo`/`:3`).
- Mantenimiento de gramática y coherencia de personaje relativamente alta para su tamaño.
- Diálogo multi-turno de carácter lúdico y superficial.
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- Capacidad multilingüe nula: solo inglés.
- No tiene visión, audio ni modo de razonamiento (thinking mode).
- No posee conocimiento factual del mundo.

## Casos de uso

- Demostración didáctica de entrenamiento desde cero: sirve para explicar en un curso o taller cómo se construye un transformer decoder-only mínimo, con su tokenizador, bucle de entrenamiento y carga de pesos sin `transformers`.
- Prueba de concepto de personaje conversacional: permite experimentar con la creación de un personaje con voz propia a partir de un dataset sintético pequeño, evaluando hasta qué punto 998k parámetros bastan para mantener el tono.
- Benchmark de infraestructura ligera: al ocupar ~4 MB y cargarse en CPU sin dependencias pesadas, es útil para validar pipelines de inferencia mínimos o pruebas de integración en entornos con recursos casi nulos.
- Generación de texto creativo de broma: puede emplearse para producir respuestas cómicas con estética `uwu` en bots de demostración o prototipos de entretenimiento, siempre con revisión humana.
- Estudio de sobreajuste y repetición: su tendencia a repetir y a responder solo tangencialmente al prompt lo convierte en un caso práctico para analizar el comportamiento de modelos muy pequeños sobre datos templados.
- Ejemplo de modelo "joke" en catálogos y comparativas: útil como referencia extrema de la escala inferior en estudios sobre leyes de escalado o sobre el mínimo viable para generar lenguaje gramatical.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en fp32 (pesos de ~4 MB más activaciones y tokenizador); cabe en cualquier GPU, CPU o incluso en entornos embebidos.
- GPU recomendadas: ninguna en particular; funciona en CPU sin problema. Cualquier GPU consumer (incluso integradas) es más que suficiente.
- Cabe en GPU consumer: sí, en todas, incluidas las más antiguas y de gama baja.
- Opciones de despliegue: carga directa con PyTorch mediante el `model.py` y `chat.py` incluidos; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; por el tamaño, la latencia sería despreciable en cualquier hardware moderno.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| blpgpt | 998.144 | 32.768 (entrenado a 128) | en | CC-BY-4.0 | Personaje cómico, joke model |
| GPT-2 small | ~124M | 1.024 | en | MIT | Modelo de lenguaje generalista |
| TinyStories-1M | ~1M | 512 | en | MIT | Generación de cuentos infantiles |
| SmolLM-135M | ~135M | 2.048 | en | Apache-2.0 | Modelo pequeño generalista |

La comparación es orientativa: blpgpt es dos órdenes de magnitud menor que GPT-2 small y está especializado en un personaje concreto, no en lenguaje general. Frente a TinyStories-1M comparte escala pero difiere en dominio y licencia. No se dispone de datos de rendimiento comparables publicados para blpgpt.

## Limitaciones y advertencias

- Modelo muy pequeño: razonamiento débil, sin fiabilidad factual y vocabulario limitado.
- Entrenado sobre diálogo sintético con plantillas, por lo que las respuestas pueden ser repetitivas o solo vagamente relacionadas con el prompt.
- Solo inglés; no soporta otros idiomas.
- Contexto efectivo muy reducido pese al máximo teórico de 32.768 tokens: el entrenamiento a 128 tokens limita la coherencia en conversaciones largas.
- Riesgo alto de alucinación y de invención de contenido sin base factual.
- No debe usarse en producción, en tareas de seguridad crítica ni en contextos que requieran exactitud.
- El personaje incluye temática de "diaper lover" presentada como humor cozy y SFW; todos los personajes son adultos (21+) y sintéticos, pero conviene revisar la adecuación al contexto de uso.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el propio autor desaconseja su uso en producción.
- Sesgos: al derivarse de un dataset sintético de personaje, puede reproducir estereotipos asociados al arquetipo y carece de diversidad lingüística.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GGUFGuy/blpgpt
- Dataset de entrenamiento: https://huggingface.co/datasets/GGUFGuy/blpgpt-train
