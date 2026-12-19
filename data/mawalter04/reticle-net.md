# Mawalter04/reticle-net

## Resumen

ReticleNet es un modelo de clasificación de vídeo desarrollado por Mawalter04 (cuenta de Hugging Face) que estima la probabilidad de que un jugador haya utilizado un cheat de puntería (aim assist, aimbot o wallhack) a partir únicamente de grabaciones de gameplay, sin acceso a registros del juego. El modelo centra su análisis en la retícula: para cada fotograma extrae dos vistas en escala de grises centradas en ella (una amplia que cubre el 0,8 del ancho del vídeo y otra ampliada sobre el 0,2 central con 4x de detalle) de 64 x 64 píxeles, junto con el desplazamiento de la retícula respecto al fotograma anterior.

La arquitectura es una red neuronal en PyTorch (el repositorio incluye `reticle_net.py` y `reticle_net.pt`) que procesa clips de 2 segundos a 60 fps y devuelve un logit por clip; la puntuación final de un vídeo se obtiene promediando la salida sobre el 20 % de clips de 2 segundos con solapamiento del 50 % que resultan más sospechosos. Está entrenado exclusivamente con datos sintéticos de un entrenador de puntería 2D, con cheats simulados, y se distribuye como punto de partida para aprendizaje por transferencia a otros juegos.

Su relevancia actual es limitada pero concreta: propone un enfoque ligero y centrado en la retícula para detección de trampas en videojuegos sin depender de telemetría del servidor, un problema relevante para plataformas de torneos y anti-cheat que solo disponen de repeticiones de vídeo. El repositorio no tiene descargas ni likes y no publica resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal en PyTorch con codificador por fotograma (`encoder`), módulo de mezcla (`mix`), módulo temporal (`temporal`) y cabeza de clasificación (`head`); detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; procesa clips de 120 fotogramas (2 s a 60 fps) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vídeo, no de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`reticle_net.pt`) |

## Arquitectura y entrenamiento

ReticleNet es un clasificador de vídeo por clips. Cada fotograma se representa mediante dos vistas en escala en grises de 64 x 64 píxeles centradas en la retícula (una que cubre el 0,8 del ancho del vídeo y otra que cubre el 0,2 central con 4x de detalle), más un vector de movimiento de la retícula de dos componentes (x, y) en píxeles de un vídeo de 640 de ancho, transformado con `sign(d) * log(1 + abs(d))`. La entrada al modelo tiene forma `[batch, 120, 2, 64, 64]` para las vistas y `[batch, 120, 2]` para el movimiento. El codificador procesa cada fotograma por separado y los módulos `mix`, `temporal` y `head` agregan la información a lo largo del clip, produciendo un logit por clip al que se aplica una sigmoide.

El entrenamiento se realizó con datos de un entrenador de puntería 2D simple (un objetivo cada vez, el jugador hace clic), grabado en sesiones de 60 segundos y re-renderizado como vídeo de 640 x 480 a 60 fps. El conjunto incluye juego limpio y cheats simulados: aim assist suave, aim assist fuerte, aimbot de tipo snap, wallhack y combinaciones, con una intensidad aleatoria por sesión. El overlay del wallhack no se dibuja, por lo que el modelo debe reconocerlo a partir del comportamiento. Las etiquetas son binarias por sesión (0 = limpio, 1 = trampa) y el entrenamiento usa bolsas de clips de 2 segundos por sesión, de modo que una sesión con trampa solo necesita parecer trampa en algunos de sus clips. No se documenta el número de tokens, sesiones ni la existencia de RLHF o DPO (no aplica a un modelo de clasificación).

## Capacidades

- Clasificación binaria de vídeo de gameplay: devuelve una puntuación de sospecha de trampa por vídeo, promediando los clips más sospechosos.
- Detección de cheats simulados: aim assist suave y fuerte, aimbot de tipo snap y wallhack (este último inferido por comportamiento, sin overlay visible).
- Análisis basado solo en vídeo: no requiere registros del juego ni telemetría del servidor.
- Localización de la retícula por color: la función `score_video` espera una retícula verde, como en el juego de entrenamiento.
- Soporte de aprendizaje por transferencia: el codificador (`model.encoder`) se puede congelar y reentrenar `mix`, `temporal` y `head` con footage etiquetado de otro juego.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, capacidades de agente ni multilingüismo.

## Casos de uso

- Revisión previa de repeticiones en torneos: el modelo puntúa clips de 2 segundos y permite priorizar qué grabaciones revisa un árbitro humano, gracias a que solo necesita el vídeo de la partida y no logs del servidor.
- Filtrado de footage para revisión manual en plataformas anti-cheat: la puntuación sirve para ordenar sesiones y seleccionar el 20 % de clips más sospechosos, reduciendo el volumen de vídeo que debe ver un moderador.
- Punto de partida para transfer learning en un juego concreto: congelando `model.encoder` y reentrenando `mix`, `temporal` y `head` con footage etiquetado del nuevo juego, se adapta el detector a retículas y estilos de puntería distintos.
- Investigación en detección de trampas basada en vídeo: el diseño centrado en la retícula (vistas amplia y ampliada más vector de movimiento) es un baseline reproducible para comparar enfoques de anti-cheat con datos sintéticos.
- Generación de datos sintéticos de entrenamiento: el pipeline de entrenador 2D con cheats simulados y etiquetas por sesión se puede replicar para crear conjuntos etiquetados de otras mecánicas.
- Análisis forense de clips aislados: al trabajar con ventanas de 2 segundos, se puede aplicar a fragmentos cortos extraídos de repeticiones sin necesidad de la partida completa.
- Detección de wallhack por comportamiento: al no dibujarse el overlay, el modelo aprende patrones de movimiento de retícula compatibles con información no visible, útil para escenarios donde el cheat no deja rastro visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se publicaron resultados de evaluación y que la precisión reportada se apoya en unas pocas decenas de sesiones reservadas, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el modelo procesa clips de 120 fotogramas con vistas de 64 x 64, por lo que se espera un consumo bajo, pero no hay cifras publicadas.
- GPU recomendadas: no disponible; por el tamaño de las entradas (dos vistas de 64 x 64 por fotograma) es previsible que funcione en GPU consumer, aunque no se especifica.
- Cabe en GPU consumer: no disponible (no confirmado por el autor).
- Opciones de despliegue: PyTorch con `huggingface_hub` para descargar `reticle_net.py` y `reticle_net.pt`; dependencias `torch`, `numpy` e `imageio-ffmpeg`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de detección de cheats basada en vídeo ni resultados que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Entrenado en un solo juego (entrenador de puntería 2D) y con cheats simulados; nunca se ha probado en un juego real ni con software de cheat real.
- Muy pocos jugadores en el conjunto de datos: "limpio" equivale en gran medida a "limpio para esos jugadores", por lo que se esperan falsos positivos en personas que apuntan de forma distinta.
- Conjunto de evaluación pequeño: la precisión reportada se basa en unas pocas decenas de sesiones reservadas.
- La puntuación no es una probabilidad calibrada; debe compararse con puntuaciones de footage que se sepa limpio.
- No debe usarse como evidencia para banear o acusar a nadie; como máximo, para seleccionar footage que revise una persona.
- `score_video` espera una retícula verde; en juegos con retículas de otro color o sin retícula visible en el centro, la localización fallará.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución y sin garantía.
- Riesgo de alucinación no aplica (modelo de clasificación), pero sí el riesgo de clasificaciones erróneas por sobreajuste al dominio sintético.

## Enlaces

- Hugging Face: https://huggingface.co/Mawalter04/reticle-net
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
