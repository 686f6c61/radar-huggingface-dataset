# Mawalter04/reticle-net

## Resumen

ReticleNet es un modelo de clasificación de vídeo diseñado para detectar posibles trampas de puntería (aim assist, aimbot) y wallhacks en grabaciones de juego, analizando únicamente el vídeo y sin acceso a logs del juego. Lo desarrolla Mawalter04 y se publica en Hugging Face bajo licencia MIT, con la intención explícita de servir como punto de partida para transfer learning en otros títulos. El modelo no procesa la pantalla completa: para cada fotograma utiliza una vista en escala de grises de 64 x 64 píxeles centrada en la mira y el desplazamiento de la mira respecto al fotograma anterior.

La arquitectura combina un codificador espacial por fotograma (`model.encoder`) con un módulo temporal (`model.temporal`) y una cabeza de clasificación (`model.head`) que emite un logit por clip de 120 fotogramas (2 segundos a 60 fps). El entrenamiento se realizó sobre un entrenador de puntería 2D simple, con sesiones limpias y sesiones con trampas simuladas (soft aim assist, strong aim assist, snap aimbot, wallhack y combinaciones), etiquetadas por sesión como 0 (limpio) o 1 (trampa).

Es relevante ahora porque aborda un problema práctico de la industria del videojuego (anti-cheat basado en evidencia visual) con un diseño deliberadamente agnóstico al juego: la mira es el centro de la pantalla en cualquier FPS, de modo que las mismas entradas existen en cualquier metraje. No obstante, el propio autor advierte que no se ha probado en juegos reales ni con software de trampas real, y que la salida no es una probabilidad calibrada ni constituye evidencia para sancionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador espacial por fotograma + módulo temporal + cabeza de clasificación (clasificación de vídeo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; clips de 120 fotogramas (2 s a 60 fps) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch, `reticle_net.pt`) |
| Idiomas soportados | no disponible (no procesa texto; entrada visual) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

El modelo es un clasificador de vídeo de dos ramas de entrada. La primera rama recibe `views`, un tensor `[batch, 120, 64, 64]` con valores entre 0 y 1: una vista en grises centrada en la mira que cubre un cuadrado de 0,8 veces el ancho del vídeo, reescalado a 64 x 64, a 60 fps y 120 fotogramas por clip. La segunda rama recibe `motion`, un tensor `[batch, 120, 2]` con el desplazamiento (x, y) de la mira respecto al fotograma anterior, en píxeles de un vídeo de 640 de ancho, transformado mediante `sign(d) * log(1 + abs(d))`. El codificador espacial procesa vistas individuales; el módulo temporal y la cabeza procesan el clip completo y emiten un logit por clip (aplicar sigmoid).

El entrenamiento se realizó sobre grabaciones de un entrenador de puntería 2D con objetivos que aparecen de uno en uno, en sesiones de 60 segundos re-renderizadas como vídeo de 640 x 480 a 60 fps. El conjunto incluye juego limpio y sesiones con trampas simuladas: soft aim assist, strong aim assist, snap aimbot, wallhack y combinaciones, con intensidad de trampa aleatoria por sesión. El overlay del wallhack no se dibuja en los vídeos, por lo que esta trampa debe reconocerse por comportamiento. Las etiquetas son una por sesión (0 = limpio, 1 = trampa). No se documenta el número de tokens ni de sesiones, ni el uso de RLHF/DPO (no aplica a esta tarea). La innovación destacable es el diseño centrado en la mira, que hace que las entradas existan en cualquier FPS y facilita el transfer learning.

## Capacidades

- Clasificación binaria de clips de vídeo de gameplay: puntuación de 0 (parece limpio) a 1 (parece trampa) por sesión, promediando la salida sobre clips de 2 segundos con solapamiento del 50 %.
- Detección de aim assist suave y fuerte, snap aimbot y wallhack (este último inferido por comportamiento, no por overlay).
- Extracción de la mira por color: `score_video` espera una mira verde, como en el juego de entrenamiento.
- Transfer learning: el codificador espacial (`model.encoder`) puede congelarse y reentrenarse el resto (`model.temporal`, `model.head`) con metraje etiquetado de otro juego.
- Entrada agnóstica al juego: vista centrada en la mira y desplazamiento de la mira existen en cualquier FPS.
- No soporta tool calling, function calling, agentes, multi-step reasoning, texto, visión general, audio ni modo thinking; es exclusivamente un clasificador de vídeo.

## Casos de uso

- Revisión asistida de reportes de trampas: usar la puntuación del modelo para priorizar clips de una cola de revisión manual, seleccionando el metraje que un humano debe examinar en lugar de revisar todo.
- Filtrado previo en torneos amateur: aplicar el modelo a las grabaciones de las partidas y marcar sesiones con puntuación alta para revisión por árbitros, nunca para sanción automática.
- Transfer learning a un título concreto: congelar `model.encoder` y reentrenar `model.temporal` y `model.head` con metraje etiquetado del juego objetivo, partiendo de los pesos publicados.
- Investigación en detección de trampas: usar el modelo como línea base reproducible en experimentos sobre detección visual de aim assist y wallhack.
- Análisis de comportamiento de la mira: aprovechar la rama `motion` (desplazamiento por fotograma) para estudiar patrones de movimiento de cámara asociados a asistencia de puntería.
- Prototipado de pipelines de anti-cheat: integrar `score_video` en un script que procese sesiones de 60 segundos y genere una puntuación por sesión como primer filtro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que no se publicaron resultados de evaluación y que la precisión reportada se apoya en unas pocas docenas de sesiones reservadas, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y no se documenta el número de parámetros.
- GPU recomendadas: no disponibles; al ser un codificador espacial sobre vistas de 64 x 64 y clips de 120 fotogramas, es previsible que quepa en GPU de consumo, pero no hay datos publicados que lo confirmen.
- ¿Cabe en GPU de consumo? No confirmado por el autor; por la forma de las entradas (tensores pequeños) es plausible, pero no disponible.
- Opciones de despliegue: PyTorch con el script `reticle_net.py` del repositorio; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de detección de trampas por vídeo ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Entrenado en un solo juego (un entrenador de puntería 2D) y con trampas simuladas para ese estudio; no se ha probado en ningún juego real ni con software de trampas real.
- Muy pocos jugadores: las sesiones humanas provienen de un número muy reducido de personas, por lo que "limpio" significa en gran medida "limpio para ellos"; es esperable un alto índice de falsos positivos en jugadores que apuntan de forma distinta o mejor.
- Conjunto de evaluación pequeño: la precisión reportada se basa en unas pocas docenas de sesiones reservadas.
- Vista gruesa: un objetivo ocupa solo unos pocos píxeles en la vista de 64 x 64, por lo que la asistencia de puntería sutil es el caso más difícil.
- La puntuación no es una probabilidad calibrada; debe compararse con puntuaciones de metraje conocido como limpio y elegir un umbral a partir de esa distribución.
- Requiere una mira verde para la extracción automática con `score_video`; otras miras exigen alimentar la red directamente.
- No constituye evidencia: no se debe banear ni acusar a nadie basándose en la salida del modelo; como mucho, usarla para seleccionar metraje para revisión humana.
- Licencia MIT: permite uso comercial, pero sin garantías del autor sobre idoneidad para producción.

## Enlaces

- Hugging Face: https://huggingface.co/Mawalter04/reticle-net
- Repositorio de pesos y script: https://huggingface.co/Mawalter04/reticle-net/tree/main (incluye `reticle_net.py` y `reticle_net.pt`)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
