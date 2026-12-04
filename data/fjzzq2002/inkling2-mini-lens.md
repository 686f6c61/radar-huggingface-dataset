# fjzzq2002/inkling2-mini-lens

## Resumen

Inkling2-mini-lens es un conjunto de artefactos de interpretabilidad (no un modelo generativo completo) publicado por el usuario fjzzq2002 para el modelo base `thinkingmachines/Inkling-2-Mini`. Se trata de "traductores de baja dimension" que permiten leer, en puntos intermedios del cómputo, la distribución de siguiente token que el modelo produciría: es decir, una variante entrenada de la técnica conocida como logit lens. El paquete incluye tres familias de ficheros safetensors: dos de tipo lens (bagIf-A y probe-int-A) y una de mapas de "reinicio a mitad de bucle" (restart).

El interés es doble. Por un lado, sirve como entrada a la Looped Lens Challenge de NDIF, un reto de investigación orientado a interpretar modelos con capas recurrentes o "looped". Por otro, demuestra una metodología concreta: ajustar matrices de bajo rango (256 dimensiones internas sobre un estado oculto de 2304) para que la cabeza de salida del propio modelo, aplicada a una visita intermedia del bucle, reproduzca la distribución final. El repositorio es pequeño (0,1 GB) y se distribuye con licencia MIT.

La relevancia práctica es acotada pero clara para quien trabaje en interpretabilidad mecanicista: ofrece un punto de partida reproducible para inspeccionar el estado interno de Inkling-2-Mini en las visitas 34 a 47, con la advertencia explícita del autor de que los mapas de reinicio tienden a releer el prompt (94-99 % de los casos en su prueba de intercambio de estados) en lugar de decodificar el estado en la visita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Traductores lineales de bajo rango (V, U, b) aplicados sobre el estado oculto de un modelo transformer con bucle; no es un modelo generativo |
| Parametros totales | No disponible como modelo; por visita: V [2304, 256] + U [256, 2304] + b [2304] (aprox. 1,18 M por visita en lens); en restart: X [2304, 16] + Y [16, 2304] + z [2304] |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base Inkling-2-Mini) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Cada "lens" define una readout sobre el estado oculto `h` (float32) en la posición de lectura de una visita concreta: `readout = lm_head(norm(x + (x V) U + b))`, con `x = h`, donde `norm` y `lm_head` son la normalización final y el unembedding del propio Inkling-2-Mini. Con V, U y b a cero la operación degenera en el logit lens clásico; el ajuste añade una corrección de bajo rango de 256 dimensiones sobre un estado de 2304. Los ficheros cubren las visitas 36 y 43-47 (bagIf-A), 43-47 (probe-int-A) y 34, 36, 38, 39, 40 (restart).

El entrenamiento se realizó con el modelo base congelado. `bagIf-A` se ajustó solo con prompts de chat genéricos, tomando como objetivo las distribuciones de siguiente token del propio modelo sobre sus primeros 16 tokens greedy tras el prefill "Sure! The intermediate result is:" (con bloque de pensamiento vacío y cerrado), eliminando palabras funcionales y fragmentos de palabra. `probe-int-A` se entrenó con preguntas plantilla (aritmética, desplazamientos de día/mes, meses de festivos, aritmética de dos pasos) hacia el token intermedio. `restart-34-40` aprende mapas de edición de estado a RMS unitario (`h' = rms(h) * (x + (x X) Y + z)`) y reejecuta las capas restantes sobre todo el prompt; se entrenó con preguntas plantilla y prompts de chat genéricos.

## Capacidades

- Lectura intermedia de la distribución de siguiente token en visitas concretas del bucle de Inkling-2-Mini (logit lens corregido).
- Edición de estado a mitad de bucle y reejecución del resto del modelo (mapas restart).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como tal; el artefacto está orientado al análisis de razonamiento aritmético de dos pasos.
- Capacidades multilingües: no disponible.
- Capacidades especiales: conjunto de artefactos de interpretabilidad para la Looped Lens Challenge de NDIF; no genera texto por sí mismo.

## Casos de uso

- Investigación en interpretabilidad mecanicista: inspeccionar qué distribución de siguiente token "cree" el modelo en las visitas 43-47 sin ejecutar el resto de capas, usando `probe-int-A` sobre preguntas plantilla.
- Análisis de razonamiento aritmético: con `probe-int-A`, comprobar si el token intermedio de una operación de dos pasos es linealmente legible en visitas intermedias, y en qué visita emerge.
- Comparación de metodologías de lens: usar `bagIf-A` (entrenado con chat genérico) frente a `probe-int-A` (entrenado con plantillas) para medir cuánto del rendimiento del lens depende de la distribución de entrenamiento.
- Reproducción de la Looped Lens Challenge: los ficheros sirven como entrada evaluable en el reto de NDIF, permitiendo comparar métricas con otras propuestas.
- Estudio de mapas de reinicio: emplear `restart-34-40` para experimentar con edición de estado a mitad de bucle y medir el efecto en la salida final del modelo.
- Auditoría de fiabilidad de lenses: replicar la prueba de intercambio de estados del autor (introducir el estado de otro prompt) para cuantificar si un lens decodifica el estado o relee el prompt; el autor reporta 94-99 % de relectura en restart.
- Docencia y divulgación: material compacto (0,1 GB) para explicar logit lens y ajuste de traductores de bajo rango sobre un modelo real con bucle.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato cuantitativo reportado por el autor es la prueba de intercambio de estados para los mapas restart: los readouts nombran el intermedio del prompt anfitrión entre el 94 % y el 99 % de las veces.

## Requisitos de hardware

- VRAM estimada para el lens en sí: despreciable (0,1 GB de repo; cada visita ronda 1,18 M de parámetros en float32).
- VRAM para el modelo base Inkling-2-Mini: no disponible en la información proporcionada; condiciona por completo el requisito real.
- GPU recomendadas: no disponible para el modelo base; el lens puede ejecutarse en CPU o en cualquier GPU una vez cargado el modelo.
- ¿Cabe en GPU de consumo? El lens sí; el modelo base depende de su tamaño, que no se especifica.
- Opciones de despliegue: carga directa con `safetensors` y el framework del modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Tipo | Dimension interna | Visitas cubiertas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| inkling2-mini-lens (bagIf-A) | Lens de bajo rango | 256 | 36, 43-47 | MIT | Hugging Face |
| inkling2-mini-lens (probe-int-A) | Lens de bajo rango | 256 | 43-47 | MIT | Hugging Face |
| inkling2-mini-lens (restart-34-40) | Mapas de edición de estado | 16 | 34, 36, 38, 39, 40 | MIT | Hugging Face |
| Logit lens clásico | Proyección directa con lm_head | 0 (sin ajuste) | Cualquiera | N/A | Implementación propia |

No se dispone de información sobre otras entradas comparables de la Looped Lens Challenge ni sobre lenses alternativos para Inkling-2-Mini.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para texto, código, visión ni ninguna tarea de inferencia estándar.
- Los mapas restart "releen" mayoritariamente el prompt (94-99 % en la prueba de intercambio de estados) en lugar de decodificar el estado en la visita; el autor lo advierte explícitamente.
- Los lenses están ajustados a distribuciones concretas (chat genérico con prefill específico, o plantillas aritméticas); su validez fuera de esas condiciones no está documentada.
- El rendimiento depende de detalles internos de Inkling-2-Mini (normalización final, unembedding, numeración de visitas); cambios en el modelo base invalidan los artefactos.
- No hay datos publicados de sesgos, alucinación o cobertura idiomática del modelo base en esta información.
- Licencia MIT permite uso comercial de los artefactos, pero no otorga derechos sobre el modelo base, cuya licencia no se detalla aquí.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria; tratar los resultados como preliminares.

## Enlaces

- [Hugging Face: fjzzq2002/inkling2-mini-lens](https://huggingface.co/fjzzq2002/inkling2-mini-lens)
- Modelo base: `thinkingmachines/Inkling-2-Mini` (referenciado en la model card; enlace directo no disponible)
- Looped Lens Challenge de NDIF (referenciado en la model card; enlace directo no disponible)
