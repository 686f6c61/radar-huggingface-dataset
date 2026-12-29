# haileyok/decoy-1

## Resumen
decoy-1 es un clasificador binario/multiclase publicado por el usuario haileyok que estima si una cuenta nueva de Bluesky es un bot no declarado o un perfil falso. En concreto, distingue tres clases: `target` (texto generado por un modelo de lenguaje publicado como si fuera una persona, o cuentas falsas/plantilladas), `feed` (salida mecánica abierta como noticias, clima, precios o mirrors) y `person` (todo lo demás, incluidas personas que programan sus publicaciones).

El sistema no es un modelo de lenguaje generativo, sino un pipeline de clasificación que combina cinco modelos LightGBM promediados sobre características de comportamiento (ritmo de publicación, claves de registro, destinatarios de respuestas, enlaces, texto repetido, perfil) con tres pequeños transformers promediados que leen las publicaciones en orden, embebidas con el encoder congelado `microsoft/harrier-oss-v1-270m`. Ambas ramas se combinan con el mismo peso.

Es relevante porque aborda la detección de bots en redes descentralizadas (AT Protocol/Bluesky) desde el primer post de una cuenta, en CPU, y porque documenta explícitamente sus límites y tasas de error. No obstante, el propio autor advierte de que una bandera es una conjetura y no una prueba: en comprobaciones ciegas, aproximadamente una de cada seis cuentas marcadas no pudo confirmarse como bot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador híbrido: 5 modelos LightGBM promediados sobre características heurísticas + 3 pequeños transformers promediados sobre embeddings de texto (encoder congelado `microsoft/harrier-oss-v1-270m`) |
| Parametros totales | No disponible (el modelo incluye cinco GBDT y tres transformers pequeños; tamaño del repo indicado: 0.0 GB) |
| Parametros activos | No aplica (no es un MoE) |
| Longitud de contexto | No disponible (evalúa cuentas en el 1.º, 3.º, 5.º, 10.º, 20.º y 50.º post) |
| Tipos de cuantizacion | No disponible (ejecuta en CPU; el encoder se descarga en la primera ejecución) |
| Idiomas soportados | Multilingüe (solo se verificó de forma independiente en inglés) |
| Licencia | MIT |
| Formato de pesos | No disponible explícitamente; la stack se describe en `model/stack.json` y se carga mediante el paquete `decoy` |
| Tarea | Clasificación en tres clases (`target`, `feed`, `person`) con puntuaciones que suman 1 |
| Entrada | Eventos de cuenta Bluesky/AT Protocol (texto, tiempos, respuestas, enlaces, perfil) |
| Umbral de bandera | Entre 0.88 y 0.94 según el número de publicaciones (definido en `model/stack.json`) |

## Arquitectura y entrenamiento
decoy-1 combina dos ramas. La rama de comportamiento usa cinco modelos LightGBM promediados sobre características construidas a mano: ritmo de publicación, record keys, a quién responde y con qué rapidez, enlaces, texto repetido y datos de perfil. La rama de texto embebe cada publicación con el encoder congelado `microsoft/harrier-oss-v1-270m` y pasa la secuencia a tres pequeños transformers promediados que leen las publicaciones en orden junto con sus marcas temporales. Las dos ramas se fusionan con pesos iguales. Ni el handle, ni el DID, ni el nombre del servidor se utilizan como características.

El entrenamiento se realizó con 16.448 cuentas creadas antes de diciembre de 2026: 941 `target`, 120 `feed` y 15.387 cuentas presumiblemente humanas. El dataset no es público porque contiene publicaciones de personas reales. Muchas etiquetas de bots proceden de la etiqueta pública `undisclosed-bot` del Bot Tag Labeler; el resto de etiquetas de clase fueron generadas por agentes de IA (Claude) leyendo cuentas, no por anotadores humanos. El autor reconoce que las cuentas "presumiblemente humanas" son cuentas sin etiquetar y que algunas probablemente sean bots no etiquetados. No se menciona el uso de RLHF o DPO.

## Capacidades
- Clasificación de cuentas nuevas de Bluesky en `target`, `feed` o `person`, con puntuaciones que suman 1.
- Evaluación incremental de una cuenta en su 1.º, 3.º, 5.º, 10.º, 20.º y 50.º post.
- Detección de texto de modelo de lenguaje publicado como si procediera de una persona, cuentas falsas y cuentas plantilladas.
- Distinción de salida mecánica abierta (noticias, clima, precios, mirrors, bots de utilidad).
- Extracción de características de comportamiento: ritmo de publicación, record keys, patrones de respuesta, enlaces, texto repetido y perfil.
- Flujo en vivo: conversión de eventos de Jetstream en entrada del modelo mediante `decoy.stream.normalise` y `decoy.predict.Decoy`.
- Ejecución en CPU; dispositivo CUDA opcional.
- Multilingüe a nivel de encoder (verificación independiente solo en inglés).
- No es un modelo generador: no produce texto, código, razonamiento conversacional ni tiene tool calling o capacidad de agentes.

## Casos de uso
- Moderación de cuentas nuevas en una instancia de Bluesky: ejecutar `score_account.py` o el flujo de Jetstream sobre cuentas recién creadas y revisar manualmente aquellas con `target` por encima del umbral (0.88-0.94).
- Triaje de spam y bots no declarados en flujos de la API pública de Bluesky: la rama de comportamiento detecta patrones de respuesta rápida a desconocidos y cadenas plantilladas.
- Separación de cuentas de servicio legítimas (feeds de noticias, clima, precios) de cuentas que simulan ser personas, usando la clase `feed` frente a `target`.
- Señal auxiliar en pipelines de confianza y reputación: las puntuaciones pueden ordenar cuentas para revisión humana, con la advertencia de que no son probabilidades calibradas.
- Investigación sobre detección de bots en AT Protocol: permite reproducir el enfoque y comparar métricas sobre nuevas cuentas, con el código y los umbrales publicados en `model/stack.json`.
- Monitorización en tiempo real de la red mediante Jetstream: el ejemplo del README recorre eventos de una cuenta y emite `flagged`, `target`, `feed` y `person` tras cada post.
- Auditoría retrospectiva limitada de cuentas nuevas (creadas en una ventana reciente), siempre partiendo del primer post, ya que el modelo no ha sido probado con cuentas consolidadas.

## Benchmarks y rendimiento
Prueba de diciembre de 2026 (cuentas creadas desde el 1 de diciembre de 2026, evaluadas una vez con el modelo congelado; porcentaje marcado hasta la publicación indicada, con intervalos del 95 %):

| Hasta el | Bots etiquetados detectados | Personas presumidas marcadas |
|---|---|---|
| 5.º post | 56 % [46, 65] | 2,1 % [1,6, 2,8] |
| 10.º post | 60 % [51, 69] | 2,7 % [2,1, 3,5] |
| 20.º post | 64 % [53, 73] | 2,8 % [2,2, 3,7] |

- Detecta el 90 % de los bots que publican mediante API frente al 52 % de los que publican desde la app, hasta el 20.º post.
- Precisión de la bandera: de 120 cuentas marcadas leídas a ciegas por una IA, 100 eran bots o falsos (83 % [76, 89]), 15 eran ambiguas, 4 eran feeds y 1 era una persona. En la misma lectura, 13 de 30 cuentas no marcadas también fueron juzgadas bots, por lo que hay muchos falsos negativos.
- Regla más estricta (marcada en todos los puntos de control hasta el momento y al menos dos veces): acertó en 47 de 52 casos (90 % [79, 96]), aunque la regla se eligió después de ver estos resultados.
- AUC en casos difíciles: 0,91 para personas que escriben sobre IA frente a 0,95 global.
- No detectó ninguna de las 45 cuentas de una red coordinada de guías de producto.

No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- Inferencia en CPU: el modelo está diseñado para ejecutarse en CPU, según el autor.
- VRAM estimada: no disponible; el encoder auxiliar `microsoft/harrier-oss-v1-270m` se descarga en la primera ejecución.
- GPU: `device="cuda"` es opcional en `decoy.predict.Decoy`; no se detallan GPU recomendadas.
- GPU de consumo: no disponible; no se especifica compatibilidad con RTX 4090 u otras.
- Despliegue: paquete `decoy` con `score_account.py` y `decoy.stream.normalise` / `decoy.predict.Decoy`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el modelo evalúa puntos de control en los posts 1, 3, 5, 10, 20 y 50.

## Comparativa con modelos similares
No disponible. En la información proporcionada no se citan modelos comparables de detección de bots o spam en Bluesky/AT Protocol.

## Limitaciones y advertencias
- Los bots son raros, por lo que los falsos positivos acumulan impacto: marcar entre un 2 y un 3 % de personas reales de una red grande es un número alto.
- Una bandera es una conjetura, no una prueba: en la comprobación ciega, aproximadamente una de cada seis cuentas marcadas no pudo confirmarse como bot, y alguna persona real aparece marcada.
- Casos difíciles: pequeñas empresas y creadores con publicaciones pulidas o asistidas por IA, y personas que usan planificadores o publican mediante scripts propios.
- Tema: en casos difíciles, las personas que escriben sobre IA se separan peor (AUC 0,91 frente a 0,95 global).
- Evalúa una cuenta a la vez: no detectó ninguna de las 45 cuentas de una red coordinada de guías de producto.
- Personas que piden ayuda a menudo copian palabras de otros y pueden parecer plantilladas; el modelo no distingue una estafa de una familia necesitada.
- Solo cuentas nuevas: no está probado con cuentas consolidadas y da respuestas erróneas si solo ve una parte tardía del historial; siempre hay que empezar por el primer post.
- Solo el inglés se comprobó de forma independiente; el encoder es multilingüe, pero no deben asumirse los mismos resultados en otros idiomas.
- Las etiquetas y las lecturas de comprobación fueron generadas mayoritariamente por IA; pocas cuentas se revisaron a mano.
- Las características y los límites son públicos, por lo que los operadores de bots pueden adaptarse; se espera que el rendimiento empeore con el tiempo.
- La lectura vía API pública omite likes, follows, publicaciones borradas y horas de llegada, que sí usa el modelo en el flujo en vivo; en 29 cuentas (104 puntuaciones) la diferencia fue de 0,010 en la mediana y 0,037 en el percentil 90, con un cambio de bandera.
- Licencia MIT: permite uso comercial, pero el autores pide explícitamente no usar el modelo para ciertos fines (el README se corta en la sección "Please don't").

## Enlaces
- Hugging Face: https://huggingface.co/haileyok/decoy-1
- Encoder de texto: https://huggingface.co/microsoft/harrier-oss-v1-270m
- Bot Tag Labeler: https://bsky.app/profile/bottags.bsky.social
- Jetstream: https://github.com/bluesky-social/jetstream
