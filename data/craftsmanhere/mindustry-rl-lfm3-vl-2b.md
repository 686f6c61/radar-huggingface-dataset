# craftsmanHere/Mindustry-RL-LFM3-VL-2B

## Resumen
Mindustry-RL-LFM3-VL-2B es una política de aprendizaje por refuerzo (REINFORCE) entrenada para jugar al videojuego Mindustry, no un modelo de lenguaje generativo al uso. El autor, craftsmanHere, exporta una cabeza de política de apenas 29.208 bytes (`policy.safetensors`) que elige una de cuatro órdenes posibles a partir del estado vivo del juego; los controladores en Java se encargan de ejecutar la orden (movimiento, selección de objetivos, construcción y pasos del tutorial).

El "LFM3-VL-2B" del nombre hace referencia a LiquidAI/LFM3-VL-2B, un modelo congelado que se usó únicamente en fase offline para puntuar 344 entradas sintéticas (tarjetas de misión y de situación, sin capturas de pantalla ni resultados reales) y generar embeddings en caché. Durante el juego no se necesita ni ese modelo, ni sus pesos, ni GPU, ni PyTorch: solo Python 3.10+, JDK 17+ y las librerías numpy y safetensors.

El repositorio tiene un tamaño de 0,1 GB (mayoritariamente vídeo y diagramas en `media/`), 0 descargas y 0 likes en el momento de la consulta, y carece de licencia declarada. Su relevancia es más metodológica que práctica: documenta de forma transparente un experimento RL con resultados discretos, ya que la política entrenada solo captura 1 de 35 misiones en evaluación greedy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de política (softmax de 4 acciones) sobre embeddings en caché de LFM3-VL-2B + 20 valores de estado en vivo; controladores en Java |
| Parametros totales | No disponible (el fichero exportado `policy.safetensors` ocupa 29.208 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; decide por estado de juego) |
| Tipos de cuantizacion | No disponible (pesos en safetensors de precisión nativa del head) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (`policy.safetensors`) |

## Arquitectura y entrenamiento
La política es una cabeza entrenable que combina features precalculadas con 20 valores de estado en vivo del juego para ajustar las puntuaciones de cuatro órdenes. En Serpulo las órdenes son acumular recursos, construir torretas Duo, fortificar o lanzar una salida aérea; en Erekir son desarrollar logística de mineral, ampliar energía y silicio, defender o movilizar tanques. La señal de features proviene de LFM3-VL-2B (commit `f0d0e1d`), que puntuó offline 344 entradas sintéticas de imagen/texto: cuatro órdenes candidatas para cada una de 36 tarjetas de misión y 50 tarjetas de situación, sin capturas ni resultados reales. Los embeddings y puntuaciones se cachearon y el modelo base permaneció congelado.

El entrenamiento se realizó con REINFORCE: una partida por misión nombrada con semilla 7301, limitada a 28.900 ticks, que produjo 137 decisiones, 0 capturas, 4 derrotas y 31 timeouts (retorno descontado acumulado de −0,039). Solo se actualizó la cabeza con Adam cada lote de siete partidas (learning rate 0,000375, límite de norma de gradiente 1, peso de entropía 0,025). La recompensa por decisión combina una puntuación terminal (+3 captura, −2 derrota, 0 en otro caso) más `0,97 × potencial_siguiente − potencial_actual`, donde el potencial mide salud del núcleo, núcleos enemigos, unidades supervivientes, construcción, inventario, bajas, oleadas y objetivos. El descuento es de 0,97 por decisión, con resta de la media móvil de retornos previos en el mismo planeta.

## Capacidades
- Selección de una de cuatro órdenes estratégicas en Mindustry a partir del estado vivo del juego.
- Juego headless sobre el motor real de Mindustry v146, descargado y verificado contra `engine.sha256` en el primer uso.
- Ejecución de órdenes mediante controladores Java incluidos: movimiento, targeting, construcción y pasos del tutorial.
- Compatibilidad con dos planetas y sus campañas: Serpulo (18 misiones) y Erekir (17 misiones).
- Soporte del tutorial de Erekir (`--sector onset`) y de ejecuciones acotadas (`--max-ticks 7300`).
- No dispone de generación de texto, visión en tiempo real, tool calling ni capacidades de agente fuera del bucle de juego.

## Casos de uso
- Investigación en RL aplicado a videojuegos: sirve como ejemplo reproducible de pipeline REINFORCE con features congeladas de un VLM y entorno real headless, útil para comparar metodologías de entrenamiento.
- Evaluación de políticas de juego automatizado: el script `play.py` permite lanzar partidas con semilla fija (`--seed 9901`) y medir capturas, derrotas y timeouts sobre las 35 misiones.
- Benchmarking de agentes en Mindustry: la tabla de resultados por planeta (Serpulo 18 misiones, Erekir 17) establece una línea base pública frente a la que comparar nuevas políticas.
- Educación en sistemas de control basados en estado: la arquitectura (features cacheadas + valores en vivo → softmax de 4 acciones) es un caso didáctico de cómo separar percepción costosa y decisión ligera.
- Integración en scripts de automatización de pruebas del motor: el runner compila fuentes Java y ejecuta Mindustry v146 de forma headless, útil para validar cambios del servidor sin interfaz gráfica.
- Reproducción de experimentos con hardware mínimo: al no requerir GPU ni PyTorch, cualquier máquina con Python 3.10+ y JDK 17+ puede reproducir la evaluación de la política.

## Benchmarks y rendimiento
Evaluación greedy con semilla 9901 sobre las mismas misiones nombradas del entrenamiento (semilla reservada, mapas no): un inicio independiente por mapa, con límite de 180.000 ticks para mapas con objetivo de oleadas y 72.000 en el resto (36.100 para Origin, Stronghold, Siege y Crossroads).

| Planeta | Misiones | Capturas | Derrotas | Timeouts | Retorno descontado |
| --- | ---: | ---: | ---: | ---: | ---: |
| Serpulo | 18 | 1 | 16 | 1 | −26,324 |
| Erekir | 17 | 0 | 6 | 11 | −9,431 |
| **Total** | **35** | **1** | **22** | **12** | **−35,755** |

Comparación antes/después del entrenamiento en Ground Zero, Frozen Forest, Onset e Intersect con la misma semilla y plazos: ambas políticas capturan solo Ground Zero (1/4), y la suma de retornos descontados pasa de −0,814 a −0,753. La orden de mayor puntuación permaneció idéntica en los 252 estados registrados, por lo que el entrenamiento no demuestra mejora en juego greedy.

| Actualización Adam | 1 | 2 | 3 | 4 | 5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Decisiones | 28 | 28 | 26 | 27 | 28 |
| Pérdida de política | −1,079477 | 1,896985 | 0,010588 | no disponible (dato truncado en la model card) | no disponible |

## Requisitos de hardware
- VRAM: no se requiere GPU; la inferencia de la política es en CPU con numpy (fichero de 29.208 bytes) más la ejecución del motor Java.
- GPU recomendadas: ninguna imprescindible; cualquier CPU moderna es suficiente.
- Cabe en cualquier equipo de consumo: el cuello de botella es el motor Mindustry headless (JVM), no la red neuronal.
- Requisitos de software: Python 3.10+, JDK 17+ con `java` y `javac` en el PATH, `numpy` y `safetensors`, y la CLI de Hugging Face para la descarga.
- Opciones de despliegue: ejecución directa con `python play.py --sector groundZero --seed 9901`; no hay integración con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles. El límite de 180.000 ticks por misión determina la duración; el trabajo asíncrono del motor puede alterar resultados incluso con la misma semilla.

## Comparativa con modelos similares
No se han identificado en la información disponible políticas RL públicas para Mindustry ni modelos comparables en la misma categoría (agentes de juego con features de VLM congelado), por lo que la comparativa cuantitativa no está disponible. Como referencia funcional, el propio LFM3-VL-2B (LiquidAI) es un modelo de visión-lenguaje de 2B parámetros, pero no es equivalente: aquí solo se emplea como extractor offline de features, no como agente.

## Limitaciones y advertencias
- Rendimiento muy bajo en evaluación greedy: 1 captura de 35 misiones, 22 derrotas y 12 timeouts; el autor señala explícitamente que el entrenamiento no demuestra mejora en juego greedy.
- Colapso de estrategia: la política elige siempre acumular en Serpulo y defender en Erekir; nunca cambia de estrategia ni reduce el número de núcleos enemigos.
- Evaluación sobre los mismos mapas del entrenamiento (solo la semilla es nueva): los resultados no garantizan generalización a mapas inéditos.
- No es un modelo de lenguaje: no tiene contexto textual, ni soporte multilingüe declarado, ni uso fuera del bucle de Mindustry.
- Ausencia de licencia declarada: no hay condiciones explícitas para uso comercial o redistribución, lo que impide asumir permisos.
- Dependencia externa del motor Mindustry v146 (descargado de GitHub en el primer uso) y de JDK 17+; cambios en el motor pueden romper el runner.
- No abre la interfaz de escritorio ni controla una partida existente: solo ejecuta partidas en un guardado de práctica nuevo.
- El "2B" del nombre puede inducir a error: no se cargan parámetros de 2B durante el juego.
- Compatibilidad informativa: el nombre normalizado "LFM3" en el repo corresponde al tag `lfm3-vl`; verificar la correspondencia con `LiquidAI/LFM3-VL-2B` en el commit citado.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/craftsmanHere/Mindustry-RL-LFM3-VL-2B
- Vídeo de demostración (90 s): https://huggingface.co/craftsmanHere/Mindustry-RL-LFM3-VL-2B/resolve/main/media/mindustry-rl-90s.mp4
- Diagrama de entrenamiento (PNG): https://huggingface.co/craftsmanHere/Mindustry-RL-LFM3-VL-2B/resolve/main/media/training.png
- Fuente Mermaid del diagrama: https://huggingface.co/craftsmanHere/Mindustry-RL-LFM3-VL-2B/resolve/main/media/training.mmd
- Modelo base congelado (LiquidAI/LFM3-VL-2B, commit `f0d0e1d`): https://huggingface.co/LiquidAI/LFM3-VL-2B/tree/f0d0e1df7bbbfad5bee7ea013f07ab1e9045645e
- Release de Mindustry v146: https://github.com/Anuken/Mindustry/releases/tag/v146
- Documentación de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
