# craftsmanHere/Mindustry-RL-Qwen3.5-2B

## Resumen
Mindustry-RL-Qwen3.5-2B es un artefacto de investigación publicado por el usuario craftsmanHere que no distribuye un modelo de lenguaje completo, sino una cabeza de política entrenada para el juego Mindustry v146. El autor toma Qwen3.5-2B con los pesos congelados, puntúa 36 tarjetas de misión y 50 tarjetas de situación, y entrena un módulo pequeño (`policy.safetensors`, 29 208 bytes) que combina esas puntuaciones con 20 variables de estado del juego para elegir una de cuatro órdenes posibles. Los scripts en Java ejecutan movimiento, apuntado, construcción y tutoriales sobre el motor real, que se ejecuta sin interfaz gráfica.

El resultado experimental es modesto: en 35 arranques independientes el agente consigue 2 capturas y 21 derrotas, con 12 tiempos agotados y una suma de retornos descontados de −28,115. El interés no está en el rendimiento, sino en la metodología: reutilizar las representaciones de un LLM congelado como fuente de características y aplicar REINFORCE a una cabeza ligera. El despliegue no requiere GPU, PyTorch ni el modelo Qwen en tiempo de ejecución.

Es relevante ahora como ejemplo reproducible de RL con modelos congelados y porque separa explícitamente la inferencia pesada offline de la política desplegada; conviene leerlo como un prototipo, no como un sistema para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-2B congelado como extractor de características fuera de línea; cabeza de política de agregación de características con salida de 4 puntuaciones (una por orden) |
| Parametros totales | Qwen3.5-2B: 2 000 millones (estimación según el nombre; no confirmado). Cabeza de política: 29 208 bytes |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos distribuidos se cargan con NumPy y safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponibles (el artefacto juega a Mindustry; no se documenta soporte lingüístico) |
| Licencia | no disponible |
| Formato de pesos | safetensors (archivo `policy.safetensors`) |

## Arquitectura y entrenamiento
La innovación no reside en el Transformer, sino en la descomposición del problema en dos piezas. El LM Qwen3.5-2B (revisión `15852e8`) se evalúa una vez sobre 344 entradas sintéticas de imagen y texto compuestas por 36 tarjetas de misión y 50 de situación; ninguna de estas entradas contiene capturas de pantalla ni resultados reales de partida. Se guardan las puntuaciones para las cuatro órdenes posibles y los embeddings numéricos de las tarjetas. En tiempo de juego, la cabeza entrena solo sobre esas características cacheadas más 20 valores de estado en vivo.

Las órdenes son específicas por planeta: en Serpulo, acumular recursos, construir torretas Duo, fortificar o realizar una salida aérea; en Erekir, desarrollar logística de mineral, expandir producción de energía y silicio, defender o movilizar tanques. Las puntuaciones se convierten en probabilidades con softmax y se muestrean, y cada siete partidas REINFORCE actualiza únicamente la cabeza con las recompensas obtenidas. El motor Java v146 se ejecuta headless, con los scripts gestionando el control de bajo nivel.

## Capacidades
- Jugar a Mindustry v146 en modo sin interfaz: selecciona una de cuatro órdenes por paso de decisión.
- Control de bajo nivel delegado en Java: movimiento, apuntado, construcción y pasos de tutorial.
- Gestión de recursos, construcción de torretas Duo, fortificación y logística de mineral, energía y silicio según el planeta activo.
- Evaluación offline de tarjetas de misión y situación mediante el LM congelado para generar características.
- Ejecución sin GPU, sin PyTorch y sin cargar Qwen en tiempo de ejecución.
- Ejecución con semilla configurable (`--seed`) y límite de ticks por partida (`--max-ticks`).
- No soporta tool calling, function calling, agentes multi-paso, visión en línea ni capacidades multilingües.

## Casos de uso
- Investigación sobre RL con modelos congelados: reutilizar las representaciones de un LLM como prior sobre acciones discretas y entrenar solo una cabeza ligera, evitando el coste de ajustar los 2 000 millones de parámetros.
- Benchmark reproducible de agentes de juego: el repositorio fija versión de motor (v146), semilla reservada (9901), límites de ticks y reglas de captura, lo que permite comparar políticas bajo condiciones idénticas.
- Prototipado de pipelines de bajo coste: el archivo de política ocupa 29 208 bytes y se ejecuta con Python, NumPy y safetensors, útil para demostrar RL sin infraestructura de GPU.
- Educación y demostraciones sobre REINFORCE: el ciclo de siete partidas por actualización y la separación entre características cacheadas y estado en vivo hacen el método fácil de mostrar.
- Estudio de desalineación entre política y acciones: el autor documenta que en todos los mapas el agente mantiene su orden inicial mientras los scripts se adaptan, lo que sirve para analizar la rigidez de políticas pequeñas.
- Reproducción de entornos Java headless: `play.py` descarga el JAR de Mindustry v146, verifica su sum SHA-256 y compila las fuentes Java incluidas, un patrón exportable a otros experimentos con motores no Python.

## Benchmarks y rendimiento
Resultados publicados en la model card sobre 35 arranques independientes en modo práctica, con semilla 9901 reservada para evaluación:

| Planeta | Misiones | Capturas | Derrotas | Tiempos agotados | Suma de retornos descontados |
|---|---:|---:|---:|---:|---:|
| Serpulo | 18 | 2 | 13 | 3 | −14.350 |
| Erekir | 17 | 0 | 8 | 9 | −13.765 |
| Total | 35 | 2 | 21 | 12 | −28.115 |

Comparativa antes y después del entrenamiento sobre cuatro misiones con la misma semilla y límites de tiempo (Ground Zero, Frozen Forest, Onset e Intersect):

| Métrica | Política inicial | Política entrenada |
|---|---:|---:|
| Capturas | 1/4 | 2/4 |
| Suma de retornos descontados | −0.802 | 3.004 |

Adicionalmente, ambas políticas mostraron órdenes distintas en 12 de los mismos 327 estados de juego registrados durante la evaluación. El autor advierte de que una única semilla no permite estimar la frecuencia de éxito de la defensa con torretas y que el motor ejecuta parte del trabajo de forma asíncrona, por lo que ejecuciones con la misma semilla pueden divergir.

## Requisitos de hardware
- VRAM: no se requiere GPU para ejecutar la política; los pesos distribuidos son 29 208 bytes cargados con NumPy y safetensors.
- GPU recomendadas: ninguna; el entrenamiento y la evaluación de Qwen3.5-2B para las 344 entradas offline no documentan hardware empleado.
- GPU de consumo: el artefacto cabe en CPU y RAM mínimas; no se documenta el hardware usado para generar los embeddings con el LM.
- Entorno de ejecución: Python 3.10 o superior, `numpy`, `safetensors`, Hugging Face CLI y JDK 17 o superior con `java` y `javac` en el PATH.
- Despliegue: scripts propios `play.py` con el JAR de Mindustry v146 descargado y verificado contra `engine.sha256`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el límite de simulación es de 180 000 ticks en misiones con objetivo de oleadas y 72 000 en el resto (36 100 en Origin, Stronghold, Siege y Crossroads).

## Comparativa con modelos similares

| Modelo | Enfoque | Parámetros | Contexto | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| Mindustry-RL-Qwen3.5-2B | Cabeza RL sobre LM congelado, órdenes discretas en Mindustry v146 | Política: 29 208 bytes; LM base 2 000 millones (estimación) | no disponible | no disponible | 2 capturas en 35 arranques; retornos descontados −28,115 |
| Qwen3.5-2B (base) | LM de propósito general | 2 000 millones (estimación) | no disponible | no disponible en la información proporcionada | no comparable: no fue evaluado como política de juego |
| Otros agentes RL de Mindustry | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de referencias adicionales de agentes de la misma categoria en la información proporcionada.

## Limitaciones y advertencias
- Rendimiento bajo documentado: 2 capturas de 35 arranques, 21 derrotas y 12 tiempos agotados; la generalización es mínima.
- Rigidez de la política: según la model card, en todos los mapas mantuvo su orden inicial mientras los scripts se adaptaban, y el recuento de núcleos enemigos nunca disminuyó.
- Evaluación acotada a una única semilla: el propio autor señala que los resultados no permiten estimar la tasa de éxito; además, la asincronía del motor introduce variación entre ejecuciones idénticas.
- La penetración del turret defense en Frozen Forest puede no replicarse fuera de ese mapa.
- Número de entrenamiento reducido (actualizaciones cada siete partidas, 35 arranques independientes) y sin datos de barrido de hiperparámetros.
- Las 344 entradas de tarjetas son sintéticas y no contienen capturas ni resultados reales, por lo que la señal del LM congelado no se valida contra partidas.
- Los clips de juego del vídeo provienen de repeticiones asistidas anteriores y la campaña de seis sectores usó cabezas y rutas distintas; esas capturas no cuentan para la puntuación de esta política.
- Licencia: no disponible; no se confirma permiso de uso comercial.
- Idiomas: no disponibles; el modelo no se publica para tareas de texto o generación.
- Sin cuantizaciones documentadas ni benchmarks estándar (MMLU, HumanEval, GSM8K): no debe compararse con LLM de propósito general.
- Dependencia estricta de la versión v146 del motor, de la API de los scripts Java incluidos y de JDK 17 o superior.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/craftsmanHere/Mindustry-RL-Qwen3.5-2B
- Política entrenada: https://huggingface.co/craftsmanHere/Mindustry-RL-Qwen3.5-2B/resolve/main/policy.safetensors
- Vídeo de experimento y partidas: https://huggingface.co/craftsmanHere/Mindustry-RL-Qwen3.5-2B/resolve/main/media/mindustry-rl-90s.mp4
- Diagrama de entrenamiento: https://huggingface.co/craftsmanHere/Mindustry-RL-Qwen3.5-2B/resolve/main/media/training.png
- Código fuente Mermaid del diagrama: https://huggingface.co/craftsmanHere/Mindustry-RL-Qwen3.5-2B/resolve/main/media/training.mmd
- Qwen3.5-2B, revisión utilizada: https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- Mindustry v146, release del servidor JAR: https://github.com/Anuken/Mindustry/releases/tag/v146
- Guía de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
