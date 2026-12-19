# latentport/LPCompact-Qwen3-14B

## Resumen

LPCompact-Qwen3-14B es un selector de compactación de memoria de atención aprendido, desarrollado por Simon P. Villani (LatentPort) sobre el modelo base Qwen/Qwen3-14B. No es un modelo de lenguaje completo, sino un artefacto de inferencia que se expone a través de la API `state.compact()` de la librería LatentPort (versión 0.4.7 o superior) y que permite reducir el almacenamiento KV de la caché de atención durante la inferencia de contexto largo.

El selector puntúa los valores de atención en las capas 3, 15 y 31, y LatentPort recopila las claves y valores seleccionados en las cuarenta capas de atención del modelo, preservando las posiciones originales y el reloj lógico de continuación. El resultado es una compactación con ratio por defecto de 8× (configurable a 4×), con activación normal a partir de 32.768 posiciones físicas y una longitud lógica máxima de 40.960 tokens.

Su relevancia actual radica en que aborda el cuello de botella de memoria KV en despliegues de contexto largo: reduce el almacenamiento de la caché de atención sin modificar los pesos del modelo base, y el resultado compactado admite append, guardado/carga y fork. El repositorio contiene únicamente el selector (`model.safetensors`, con 393.473 parámetros) y `config.json`; los pesos de Qwen3-14B se distribuyen por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Selector de compactación de memoria de atención sobre Qwen/Qwen3-14B (transformer); puntúa valores de atención en capas 3, 15 y 31 |
| Parametros totales | 393.473 (solo el selector; los pesos de Qwen3-14B son independientes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens de longitud lógica máxima; activación normal de la compactación a partir de 32.768 posiciones físicas |
| Tipos de cuantizacion | Compatible con BF16, NF4 y GGUF (según etiquetas del Hub); ruta cualificada: inferencia de texto en BF16 con una sola secuencia |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (selector y código LatentPort); los modelos base Qwen y las dependencias mantienen sus licencias upstream |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

LPCompact es un selector de compactación de memoria de atención aprendido que opera sobre Qwen/Qwen3-14B. Puntúa los valores de atención en tres capas concretas (3, 15 y 31), y el runtime de LatentPort recopila las claves y valores seleccionados en las cuarenta capas de atención, conservando las posiciones originales y el reloj lógico de continuación. La política preserva las primeras y últimas 512 posiciones, con un suelo de 1.024 posiciones. El ratio por defecto es 8×, y puede ajustarse a 4× para retener más memoria.

El entrenamiento partió de un modelo base Qwen3-14B congelado en BF16, que proporcionó todas las características y la supervisión derivada de la atención. Se realizó un warm-up de etiquetas de registro con 16 historias independientes de 16K y 256 actualizaciones AdamW. El entrenamiento de utilidad utilizó 32 historias adicionales de 4K, 8K, 16K y 32K, con 32 preguntas de estudio disjuntas por historia y 1.024 actualizaciones. Las etiquetas estiman el cambio en la salida en espacio de valores de una cabeza cuando se elimina una entrada histórica. El selector desplegado toma únicamente tensores de estado.

## Capacidades

- Compactación de la caché KV de atención en contexto largo: reduce el almacenamiento de claves y valores con un ratio configurable (8× por defecto, 4× opcional).
- Puntuación de valores de atención en las capas 3, 15 y 31 para seleccionar qué entradas históricas conservar.
- Preservación de posiciones originales y del reloj lógico de continuación tras la compactación.
- Preservación de las primeras y últimas 512 posiciones de la historia, con un suelo de 1.024 posiciones.
- Soporte de append, guardado/carga y fork sobre el estado compactado.
- Controles de capacidad a nivel de sesión para reservar espacio a más entrada.
- Inferencia de texto en BF16 con una sola secuencia (ruta cualificada); compatibilidad declarada con NF4 y GGUF.
- No es un modelo generativo autónomo: las capacidades de generación, razonamiento, código o tool calling dependen del modelo base Qwen3-14B.

## Casos de uso

- Atención al cliente con historiales largos: se compacta el estado KV de conversaciones multi-turno de decenas de miles de tokens antes de continuar el diálogo, reduciendo el almacenamiento de la caché de atención hasta 8× y permitiendo mantener el contexto histórico sin agotar la VRAM.
- Análisis de repositorios y código: en tareas de búsqueda de funciones en repositorios extensos (uno de los paneles evaluados), se compacta la historia de contexto de código antes de formular preguntas de seguimiento, manteniendo el reloj lógico y las posiciones originales.
- Recuperación de documentos de dos saltos: para flujos de pregunta-respuesta sobre documentación extensa, se compacta el estado tras el prefill y se consulta el estado resultante, con la advertencia de que la compactación es con pérdida y dependiente de la tarea.
- Sesiones de investigación con bifurcación: gracias al soporte de fork y guardado/carga del estado compactado, se pueden explorar varias ramas de una misma sesión larga sin repetir el prefill completo.
- Búsqueda de registros estructurados: en consultas sobre registros tabulares o JSON extensos, la compactación permite retener el histórico relevante con un ratio de 8× y preservar las posiciones iniciales y finales de la ventana.
- Optimización de despliegues vLLM: integración en pipelines de inferencia con vLLM para reducir la huella de memoria KV en cargas de trabajo de contexto largo, reservando capacidad de sesión para más entrada entrante.
- Evaluación de agentes de múltiples pasos: al soportar append sobre el estado compactado, se puede encadenar la compactación entre pasos de un agente para mantener el contexto operativo acotado.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación con selector congelado frente a modelo BF16 sin comprimir; ocho sondas por historia, ocho historias independientes por longitud; decodificación greedy):

| Tokens de historia | Memoria completa | Compactación 8× | Respuestas de memoria completa retenidas |
| ---: | ---: | ---: | ---: |
| 16.384 | 44/64 | 24/64 | 21/44 |
| 32.768 | 55/64 | 50/64 | 50/55 |

| Tarea (ambas longitudes combinadas) | Memoria completa | Compactación 8× | Perdidas tras compactar | Ganadas tras compactar |
| --- | ---: | ---: | ---: | ---: |
| Búsqueda de funciones en repositorio | 32/32 | 23/32 | 9 | 0 |
| Última decisión | 32/32 | 18/32 | 14 | 0 |
| Búsqueda de registros estructurados | 26/32 | 25/32 | 3 | 2 |
| Búsqueda de documentos de dos saltos | 9/32 | 8/32 | 2 | 1 |

La evaluación a 16K fuerza deliberadamente la compactación por debajo del umbral de activación de la release, y su pérdida de respuestas es la razón por la que la activación normal comienza a 32K. Los resultados provienen de una única semilla de entrenamiento y de tareas sintéticas de recuperación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; depende del modelo base Qwen3-14B y del backend. La compactación reduce el almacenamiento KV de atención, no los pesos del modelo base ni toda la memoria de trabajo pico.
- GPU recomendadas: no disponible en la información proporcionada; la ruta cualificada requiere CUDA PyTorch y dependencias del backend BF16.
- GPU de consumo: no disponible; el modelo base de 14B en BF16 no cabe en GPUs de consumo típicas sin cuantización, y se declara compatibilidad con NF4 y GGUF, aunque la ruta cualificada es BF16.
- Opciones de despliegue: runtime LatentPort 0.4.7 o superior con Python 3.11+ y CUDA PyTorch; etiquetas de compatibilidad con vLLM, NF4 y GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas publicadas frente a otros selectores de compactación de caché KV en la información proporcionada. Como referencia del modelo base sobre el que opera:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LPCompact-Qwen3-14B (selector) | 393.473 (selector) sobre Qwen3-14B | 40.960 tokens lógicos | Apache-2.0 | Hugging Face (55 descargas, 0 likes) |
| Qwen/Qwen3-14B | 14B (modelo base) | No disponible en esta ficha | Licencia upstream de Qwen | Hugging Face |
| Otros selectores de compactación KV | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La compactación es con pérdida y dependiente de la tarea: en el panel de "última decisión" se perdieron 14 de 32 respuestas correctas con memoria completa.
- Reduce el almacenamiento KV de atención, pero no los pesos del modelo base ni toda la memoria de trabajo pico.
- Un origen compactado no puede pasarse actualmente a un bridge.
- La calidad medida en un modelo, backend o panel de tareas no debe asumirse para otro.
- Los resultados proceden de una única semilla de entrenamiento y de tareas sintéticas de recuperación; las respuestas exactas dependen del modelo base y de la historia.
- La activación normal de la compactación comienza a 32.768 posiciones físicas; por debajo de ese umbral las historias cortas no se modifican por defecto, y forzar la compactación a 16K degrada el rendimiento.
- La ruta cualificada es inferencia de texto en BF16 con una sola secuencia y configuración de posiciones nativa; otros backends (NF4, GGUF) están declarados como compatibles, pero no cualificados.
- Licencia Apache-2.0 para el selector y el código LatentPort; los modelos base Qwen y las dependencias del runtime conservan sus licencias upstream, que deben verificarse para uso comercial.
- Sesgos conocidos: no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/latentport/LPCompact-Qwen3-14B
- Repositorio GitHub de LatentPort: https://github.com/LatentPort/latentport
- Paquete PyPI: https://pypi.org/project/latentport/
- Guía de instalación: https://github.com/LatentPort/latentport/blob/main/docs/installation.md
- Documentación de la API: https://github.com/LatentPort/latentport/blob/main/docs/api.md
- Perfil del autor: https://au.linkedin.com/in/simon-villani
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
