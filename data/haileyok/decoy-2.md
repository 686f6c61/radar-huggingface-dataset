# haileyok/decoy-2

## Resumen

decoy-2 es un sistema de clasificación para detectar cuentas bot no declaradas y cuentas falsas o plantilla en Bluesky, la red social descentralizada basada en el protocolo ATProto. Lo desarrolla el usuario haileyok y sustituye a una versión anterior, decoy-1, manteniendo la misma mitad de análisis de texto pero con la mitad de comportamiento reentrenada sobre etiquetas más limpias. El modelo evalúa cuentas nuevas en sus publicaciones número 1, 3, 5, 10, 20 y 50, y puede ejecutarse en CPU.

Técnicamente no es un modelo de lenguaje generativo, sino un ensamblaje híbrido: cinco modelos LightGBM promediados sobre características de comportamiento hechas a mano (ritmo de publicación, claves de registro, destinatarios de respuestas, enlaces, texto repetido, perfil) combinados con peso igual con una rama de texto que embebe cada publicación mediante el codificador congelado microsoft/harrier-oss-v1-270m y la procesa con tres pequeños transformers promediados que leen las publicaciones en orden junto con sus marcas temporales. La salida son tres puntuaciones (`target`, `feed`, `person`) que suman 1 y que sirven para ordenar cuentas, no como probabilidades calibradas.

Su relevancia actual radica en que ataca un problema creciente en redes federadas: bots que publican a través de la aplicación oficial (no de la API) y que imitan lenguaje humano generado por modelos. Según la propia model card, decoy-2 mejora la detección de ese perfil concreto (80% de bots de app detectados en la publicación 20, frente al 52% de decoy-1), a costa de marcar más cuentas sin etiquetar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblaje híbrido: 5 modelos LightGBM promediados (rama de comportamiento) + codificador de texto congelado microsoft/harrier-oss-v1-270m y 3 transformers pequeños promediados (rama de texto), combinados con peso igual |
| Parametros totales | No disponible (el repositorio ocupa 0.0 GB y no se declara el recuento de parámetros del ensamblaje) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible; procesa las publicaciones de una cuenta en orden hasta la publicación 50 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Multilingüe (etiqueta `multilingual`) |
| Licencia | MIT |
| Formato de pesos | No disponible (el repositorio incluye `model/stack.json` con los umbrales y un script `score_account.py`; no se detalla el formato de los artefactos) |

## Arquitectura y entrenamiento

La rama de comportamiento consiste en cinco modelos LightGBM promediados entrenados sobre características construidas a mano: ritmo de publicación, claves de registro, a quién responde la cuenta y con qué rapidez, enlaces, texto repetido y datos de perfil. La rama de texto embebe cada publicación con el codificador congelado microsoft/harrier-oss-v1-270m y tres transformers pequeños promediados leen las publicaciones en orden junto con su temporización. Ambas ramas se combinan con peso igual. Ni el handle, ni el DID, ni el nombre del servidor se usan como características.

Los datos de entrenamiento provienen de cuentas creadas antes de diciembre de 2026 y no se publican porque contienen publicaciones de personas reales. La mitad de comportamiento se reentrenó con 1.088 cuentas `target`, 134 `feed` y 15.242 presuntas personas; la mitad de texto, igual que en decoy-1, usó 941 `target`, 120 `feed` y 15.387 presuntas personas. Muchas etiquetas de bot proceden de la etiqueta pública `undisclosed-bot` de Bot Tag Labeler; el resto de etiquetas de clase las generaron agentes de IA (Claude) leyendo cuentas, no personas. Como las "presuntas personas" son cuentas sin etiquetar y algunas son bots sin etiquetar, el 10% que más se parecía a bots en la rama de comportamiento se excluyó del entrenamiento en lugar de enseñarse como personas.

## Capacidades

- Clasificación de cuentas nuevas de Bluesky en tres clases: `target` (texto de modelo de lenguaje publicado como si fuera una persona, cuentas de producto, personas de IA, cuentas falsas o plantilla), `feed` (salida mecánica abierta: noticias, clima, precios, espejos, bots de utilidad) y `person` (el resto, incluidas personas que usan programador para sus propias publicaciones).
- Evaluación incremental en las publicaciones 1, 3, 5, 10, 20 y 50 de una cuenta.
- Detección de bots que publican a través de la aplicación oficial, no solo de los que usan la API.
- Procesamiento multilingüe del texto de las publicaciones.
- Ejecución en CPU, sin necesidad de GPU.
- Integración con el flujo en vivo de Jetstream para convertir eventos en entrada del modelo y puntuarlos.
- Script `score_account.py` que lee una cuenta a través de la API pública de Bluesky.
- No incluye generación de texto, razonamiento, código, visión, tool calling ni modo de pensamiento: es un clasificador, no un modelo generativo.

## Casos de uso

- Moderación de cuentas nuevas en Bluesky: puntuar cuentas en sus primeras publicaciones y usar el umbral de `target` (entre 0.92 y 0.97 según el número de publicaciones, en `model/stack.json`) para priorizar revisiones humanas antes de que el bot acumule alcance.
- Detección en tiempo real sobre Jetstream: normalizar eventos de una cuenta con `normalise` y llamar a `Decoy.score` para obtener puntuaciones a medida que la cuenta publica, útil en pipelines de confianza y seguridad.
- Análisis forense de campañas de spam: agrupar cuentas con puntuación `target` alta y comportamiento de respuesta a desconocidos para caracterizar operaciones coordinadas.
- Separación de bots de utilidad de bots encubiertos: la clase `feed` permite excluir de la moderación agresiva cuentas mecánicas declaradas (clima, precios, espejos) y concentrar el esfuerzo en `target`.
- Investigación sobre redes federadas: estudiar la prevalencia de texto generado por modelos en una red social descentralizada con un clasificador reproducible y de licencia MIT.
- Filtrado previo en herramientas de curación de contenido: marcar cuentas sospechosas antes de que entren en listas, feeds o recomendaciones, aprovechando que el modelo funciona en CPU y no requiere infraestructura de GPU.
- Auditoría de cuentas de marca o producto: detectar cuentas de producto y personas de IA que publican como si fueran personas, un perfil que la model card incluye explícitamente en `target`.

## Benchmarks y rendimiento

Prueba de diciembre: cuentas creadas a partir del 1 de diciembre de 2026, no vistas en entrenamiento. Se muestra el porcentaje marcado en o antes de una publicación dada, con intervalos del 95%.

| En la publicacion | Bots etiquetados detectados | decoy-1 | Cuentas de app sin etiquetar marcadas | decoy-1 |
|---|---|---|---|---|
| 5 | 68% [59, 76] | 56% | 4.8% [4.0, 5.7] | 2.1% |
| 10 | 79% [71, 86] | 60% | 5.9% [4.9, 7.0] | 2.7% |
| 20 | 82% [74, 89] | 64% | 6.1% [5.1, 7.3] | 2.8% |

- La mejora se concentra en bots que publican a través de la aplicación: 80% en la publicación 20 frente al 52% de decoy-1. Para bots que publican por API es 87% frente al 90% de decoy-1.
- Marca más del doble de cuentas de app sin etiquetar que decoy-1. Parte de la mejora viene de marcar más cuentas de app, no de ordenar mejor: en la publicación 20 el AUC frente a cuentas sin etiquetar elegidas al azar es 0.967, frente a 0.970 de decoy-1.
- Sobre todas las cuentas nuevas de dos semanas de diciembre, ambos modelos marcan una proporción similar (7.3% y 7.5%); los umbrales se fijaron para eso.
- Precisión de las marcas según dos lecturas ciegas de un lector de IA: de 44 cuentas que decoy-2 marca y decoy-1 no, 35 son bots o falsas (80%), 8 son dudosas y 1 es una persona. De 120 cuentas que marcó decoy-1, 100 son bots o falsas (83%), 15 dudosas, 4 feeds y 1 persona; decoy-2 sigue marcando 87 de las 100, además de 2 de los 4 feeds, la persona y 12 de las 15 dudosas.

## Requisitos de hardware

- Inferencia en CPU: la model card indica explícitamente que el modelo se ejecuta en CPU.
- GPU: no es necesaria; el código de ejemplo acepta `device="cuda"` si hay una disponible.
- VRAM estimada: no disponible; el repositorio ocupa 0.0 GB y no se declara el tamaño del ensamblaje.
- GPU recomendadas: no disponibles ni necesarias para el caso de uso previsto.
- Despliegue: script `score_account.py` para puntuar una cuenta vía la API pública de Bluesky, y la clase `decoy.predict.Decoy` para integrar en un pipeline propio sobre eventos de Jetstream. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se menciona que la primera ejecución descarga el codificador de texto microsoft/harrier-oss-v1-270m.
- Nota de fidelidad de la entrada: `score_account.py` no puede ver likes, follows, publicaciones borradas ni tiempos de llegada, que el modelo sí usa cuando lee el flujo en vivo. Medido con decoy-1 en 29 cuentas (104 puntuaciones), la diferencia fue de 0.010 en la mediana y 0.037 en el percentil 90, con un cambio de marca.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| decoy-2 | Clasificador híbrido LightGBM + transformers pequeños | No disponible | No disponible | 82% de bots etiquetados en la publicación 20; AUC 0.967 | MIT | Hugging Face (haileyok/decoy-2) |
| decoy-1 | Clasificador híbrido predecesor | No disponible | No disponible | 64% de bots etiquetados en la publicación 20; AUC 0.970 | No disponible en la información | Hugging Face (haileyok/decoy-1) |
| Bot Tag Labeler | Etiquetado de bots en Bluesky | No disponible | No disponible | No disponible | No disponible | Perfil de Bluesky (bottags.bsky.social) |

No se han identificado en la información proporcionada otros modelos comparables de detección de bots en Bluesky o ATProto.

## Limitaciones y advertencias

- Una marca es una conjetura, no una prueba. En comprobaciones ciegas, aproximadamente una de cada cinco cuentas marcadas no pudo confirmarse como bot, y algunas cuentas marcadas son personas reales.
- Los bots son raros, así que las falsas alarmas se acumulan: incluso un porcentaje pequeño de personas reales supone mucha gente en una red grande.
- Los umbrales están calibrados para marcar aproximadamente el 7.3-7.5% de todas las cuentas nuevas; si se necesitan menos marcas, hay que subir los límites en `model/stack.json`.
- Las puntuaciones ordenan cuentas y no son probabilidades calibradas.
- La model card advierte de que los pequeños negocios y creadores con publicaciones muy pulidas o asistidas por IA son un caso problemático (el texto de la model card se corta en ese punto).
- Las etiquetas de clase, salvo las procedentes de Bot Tag Labeler, las generaron agentes de IA (Claude), no personas.
- Las "presuntas personas" son cuentas sin etiquetar y algunas son bots sin etiquetar; en la rama de comportamiento se excluyó el 10% que más se parecía a bots.
- Los datos de entrenamiento no se publican porque contienen publicaciones de personas reales.
- El modelo está diseñado para cuentas nuevas y para las publicaciones 1, 3, 5, 10, 20 y 50; no se documenta su comportamiento en cuentas antiguas.
- `score_account.py` rechaza cuentas cuyas primeras publicaciones no puede alcanzar y no ve likes, follows, publicaciones borradas ni tiempos de llegada, lo que introduce diferencias frente a la lectura del flujo en vivo.
- Licencia MIT: permite uso comercial, pero la responsabilidad de usar las marcas sobre personas reales recae en quien despliega el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/haileyok/decoy-2
- decoy-1: https://huggingface.co/haileyok/decoy-1
- Codificador de texto: https://huggingface.co/microsoft/harrier-oss-v1-270m
- Jetstream: https://github.com/bluesky-social/jetstream
- Bot Tag Labeler: https://bsky.app/profile/bottags.bsky.social
