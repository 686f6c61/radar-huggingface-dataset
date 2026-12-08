# lowerkey/bard-small

## Resumen

Bard Small es un modelo de lenguaje de 137M parámetros desarrollado por lowerkey, entrenado desde cero para un propósito muy específico: gestionar aventuras de texto interactivas. No es un modelo de propósito general, sino un componente de juego que lee y escribe un formato estructurado propio, donde cada turno incluye narración, cambios de estado del jugador y un conjunto de opciones. Su relevancia radica en que demuestra que un modelo pequeño puede ejecutarse íntegramente en el navegador del usuario, sin servidor, garantizando privacidad total y latencia baja en un caso de uso concreto.

El modelo resuelve un problema de ingeniería interesante: los números no pasan por el tokenizador. Cada secuencia de dígitos se convierte en un token `<|num|>` y el valor real viaja en un segundo tensor paralelo, lo que permite al modelo razonar sobre cantidades (dinero, inventario) de forma más fiable que un tokenizador convencional. Esta decisión de diseño implica que la API estándar `generate()` de transformers no es utilizable directamente; el autor proporciona métodos propios (`begin`, `act`, `play`).

Con licencia Apache 2.0, 43 descargas y un repositorio de 0,3 GB, Bard Small es un artefacto de nicho orientado a ficción interactiva y storytelling, no una alternativa a modelos generalistas. Su formato de contexto estructurado y su naturaleza experimental lo hacen más adecuado para prototipos de juegos y demostraciones técnicas que para producción general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con integración numérica en dos flujos (token ids + valores numéricos); no es parte de transformers, requiere `trust_remote_code=True` |
| Parámetros totales | 136.721.664 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; el autor menciona carga en bf16) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 0,3 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de 137M parámetros entrenado desde cero, pero con una modificación sustancial en la interfaz de entrada: el modelo recibe dos tensores, `input_ids` y `number_values`. Cada racha de dígitos en el texto se colapsa en un único token `<|num|>`, y el valor numérico real se transporta por un segundo flujo. Una red pequeña convierte ese valor en un vector que se suma al embedding del token, y otra red pequeña predice los dígitos cuando el modelo necesita escribir un número. Esto explica por qué no existe `generate()` estándar y por qué se requiere código personalizado.

El modelo lee y escribe un formato de texto estructurado con bloques `<|start|>ROLE<|content|>...<|end|>`, donde ROLE es `state`, `story` o `player`. Solo el modelo escribe bloques `story`, que contienen narración, cambios de variables (`<|vars|>` con operaciones `<|add|>` o `<|set|>`) y opciones (`<|choices|>`). Los bloques `state` y `player` los escribe el juego. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de narración de ficción interactiva en inglés, con continuidad limitada a pocos turnos.
- Producción de opciones de acción para el jugador tras cada turno narrativo.
- Sugerencia de cambios de estado del jugador (dinero, objetos) mediante operaciones estructuradas.
- Manejo numérico desacoplado del tokenizador, con representación explícita de cantidades.
- Formato de contexto estructurado con roles y marcadores como tokens únicos.
- Soporte de streaming de texto mediante callback `on_text`.
- Reproducibilidad de partidas mediante semilla (`seed`).
- Serialización y deserialización de partidas con `Tale.to_dict()` y `Tale.from_dict()`.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Prototipado de aventuras de texto en navegador: el modelo cabe en un espacio web (Space) y se ejecuta en el cliente, lo que permite demos jugables sin backend y sin que los datos del usuario salgan de su máquina.
- Juegos de ficción interactiva con estado persistente: el formato de bloques `state`/`story`/`player` permite llevar inventario y dinero entre turnos, útil para prototipos de roguelikes narrativos o aventuras conversacionales.
- Investigación sobre representación numérica en modelos pequeños: el diseño de doble flujo (token `<|num|>` más tensor de valores) sirve como caso de estudio para experimentos de aritmética y control de cantidades en LLMs de baja escala.
- Educación y demostraciones de inferencia local: un modelo de 137M ejecutable en CPU en pocos segundos es adecuado para talleres sobre despliegue de transformers, tokenización personalizada y `trust_remote_code`.
- Generación de contenido narrativo asistida: el modelo puede usarse desde Python para producir borradores de escenas con opciones, integrable en herramientas de escritura o generadores de misiones para juegos de rol de mesa.
- Pruebas de formatos estructurados: el esquema de bloques con marcadores como tokens únicos es un banco de pruebas para validar parsers y pipelines de datos estructurados en proyectos de NLP.
- Experimentos de privacidad por diseño: al ejecutarse en el navegador, sirve para estudiar arquitecturas de inferencia sin servidor en aplicaciones sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 136,7M parámetros; en bf16 ocupa aproximadamente 0,27 GB de pesos, más overhead de activaciones y el flujo numérico adicional. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor menciona que un turno tarda aproximadamente un segundo en GPU.
- Cabe en consumer GPU: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares; también en CPU.
- Latencia en CPU: unos pocos segundos por turno según el autor.
- Opciones de despliegue: transformers con `trust_remote_code=True`; el autor probó con transformers 4.46 y 5.19. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el diseño de doble tensor probablemente complica su uso con esos motores.
- Throughput estimado: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Bard Small | 136,7M | no disponible | Apache 2.0 | Ficción interactiva con estado numérico | Hugging Face, Space, navegador |
| GPT-2 small | 124M | 1024 tokens | MIT | Generación de texto general | Hugging Face, ampliamente soportado |
| DistilGPT-2 | 82M | 1024 tokens | Apache 2.0 | Generación de texto general destilada | Hugging Face |
| TinyLlama | 1,1B | 2048 tokens | Apache 2.0 | LLM general pequeño | Hugging Face, múltiples motores |

La comparación es aproximada: Bard Small no compite en capacidades generales con estos modelos, sino en un nicho de ficción interactiva con formato estructurado y manejo numérico explícito. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El propio autor reconoce que el modelo "pierde el hilo rápidamente" en partidas de más de unos pocos turnos.
- Puede generar cambios de estado inconsistentes, como restar 400 de dinero cuando el jugador solo tiene 100; el autor indica que el bloque `<|vars|>` es solo una sugerencia y el juego debe validarlo.
- Solo soporta inglés; no hay capacidades multilingües declaradas.
- No es un modelo de propósito general: no soporta tool calling, agentes, visión ni razonamiento multi-paso.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio del autor; conviene auditar los archivos `.py` antes de usarlo en producción.
- La API estándar `generate()` no funciona por el diseño de doble tensor; hay que usar los métodos propios del modelo.
- Riesgo de alucinación narrativa y de coherencia limitada por el tamaño (137M parámetros).
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y la falta de validación desaconsejan su uso en producción sin controles adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lowerkey/bard-small
- Juego en navegador: https://slop.szymon.space
- Space de demostración: https://huggingface.co/spaces/lowerkey/stochastic-lands-of-prophecy
