# craftsmanHere/Mindustry-RL-LFM3-VL-2B

## Resumen

Mindustry-RL-LFM3-VL-2B es un experimento de aprendizaje por refuerzo que adapta el modelo de visión y lenguaje LiquidAI LFM3-VL-2B como acondicionador de una política de juego para Mindustry, el juego de estrategia y automatización de fábricas. El autor, craftsmanHere, mantiene congelados los pesos de LFM3-VL-2B y entrena únicamente una pequeña cabeza de política que ajusta las puntuaciones de cuatro órdenes de alto nivel a partir de rasgos extraídos de tarjetas de misión y situación, procesadas offline por el modelo de visión.

El artefacto entrenado y distribuido en el repositorio no es un checkpoint completo del modelo de lenguaje, sino un fichero `policy.safetensors` de 29.208 bytes que puede ejecutarse con NumPy y `safetensors`, sin necesidad de PyTorch, de GPU ni de los propios pesos de LFM3. La ejecución real del juego se delega en scripts Java que se comunican con el servidor de Mindustry v146 en modo headless.

Su relevancia es metodológica más que de rendimiento: documenta con detalle un flujo completo de RL sobre un modelo de visión-lenguaje congelado, incluyendo la evaluación honesta de que la política entrenada no mejora la selección codiciosa de órdenes respecto a la inicial y solo captura 1 de 35 misiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de política (MLP implícita no detallada) sobre rasgos congelados de LiquidAI LFM3-VL-2B |
| Parametros totales | 29.208 bytes de pesos en `policy.safetensors` para la cabeza de política; pesos del modelo base no incluidos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (`policy.safetensors`); scripts Java y Python para el entorno de ejecución |

## Arquitectura y entrenamiento

El sistema se compone de tres piezas. Primero, LiquidAI LFM3-VL-2B, en la revisión `f0d0e1d`, puntúa offline cuatro órdenes posibles para cada una de 36 tarjetas de misión y 50 tarjetas de situación, generando 344 entradas sintéticas de imagen y texto sin capturas de pantalla ni resultados de partidas reales. De esas tarjetas se guardan tanto las puntuaciones como los embeddings numéricos. Segundo, una cabeza de política entrenada combina esos rasgos guardados con 20 valores en vivo del estado del juego para puntuar cuatro órdenes específicas por planeta: en Serpulo, acumular recursos, construir torretas Duo, fortificar o lanzar una incursión aérea; en Erekir, desarrollar logística de minerales, ampliar energía y producción de silicio, defender o movilizar tanques. Tercero, scripts Java ejecutan la orden elegida en el motor real de Mindustry v146 en modo headless, gestionando movimiento, apuntado, construcción y pasos de tutorial.

El entrenamiento usa REINFORCE sobre la cabeza de política, con actualizaciones cada lote de siete partidas, convirtiendo las puntuaciones en probabilidades mediante softmax y muestreando una orden para explorar alternativas. Las partidas de entrenamiento usan los mismos mapas que la evaluación pero con semillas distintas; la semilla 9901 se reserva para evaluación. La evaluación cubre 35 inicios independientes, 18 en Serpulo y 17 en Erekir, con un total de 1 captura, 22 derrotas, 12 tiempos agotados y una suma de retornos descontados de −35,755. En la comparación antes y después del entrenamiento sobre Ground Zero, Frozen Forest, Onset e Intersect, ambas políticas capturan solo Ground Zero (1/4) y la suma de retornos descontados pasa de −0,814 a −0,753, una diferencia que el propio autor no considera evidencia de mejora.

## Capacidades

- Selección de órdenes de alto nivel en Mindustry entre cuatro opciones por planeta (Serpulo y Erekir), a partir de rasgos de tarjetas de misión y situación y de 20 valores de estado en vivo.
- Ejecución de la orden elegida mediante scripts Java contra el servidor de Mindustry v146 en modo headless, incluyendo movimiento, apuntado, construcción y pasos de tutorial.
- Evaluación offline de tarjetas ilustradas de misión y situación usando LFM3-VL-2B con pesos congelados.
- Juego greedy determinista por defecto, con muestreo softmax disponible durante el entrenamiento.
- Inferencia de la cabeza de política sin PyTorch ni GPU, usando solo NumPy y `safetensors`.
- No se documentan capacidades de generación de texto libre, tool calling, agentes multi-paso, multilingüismo ni visión en tiempo real dentro del artefacto distribuido.

## Casos de uso

- Reproducción de experimentos de RL sobre modelos de visión-lenguaje congelados: el repositorio permite descargar la política y el runner con `hf download craftsmanHere/Mindustry-RL-LFM3-VL-2B --exclude 'media/*'` y ejecutar `python play.py --sector groundZero --seed 9901` con Python 3.10+, JDK 17+ y los paquetes `numpy` y `safetensors`.
- Investigación sobre extracción de rasgos de tarjetas mediante VLM offline: el flujo de puntuar 36 tarjetas de misión y 50 de situación con LFM3-VL-2B y guardar embeddings es replicable para otros dominios con decisiones discretas.
- Docencia y demostraciones de REINFORCE: la cabeza de política de 29.208 bytes y las actualizaciones cada siete partidas ofrecen un caso compacto y trazable de RL con recompensas dispersas.
- Benchmarking de agentes en entornos de estrategia con servidor headless: el runner descarga y verifica el JAR de Mindustry v146 contra `engine.sha256` y compila las fuentes Java, lo que facilita ejecuciones reproducibles en CI.
- Análisis de colapso de política: el hallazgo de que la política elige la misma orden principal en las 252 instantáneas grabadas sirve como estudio de caso sobre estancamiento en RL con acciones discretas.
- Evaluación de costes de despliegue sin GPU: la política se ejecuta en CPU con NumPy, útil para entornos donde no hay acelerador disponible y solo se necesita la capa de decisión.

## Benchmarks y rendimiento

Resultados de la evaluación del autor en 35 inicios independientes en modo práctica, con semilla 9901 reservada para evaluación y juego greedy por defecto:

| Planeta | Misiones | Capturas | Derrotas | Tiempos agotados | Suma de retornos descontados |
|---|---:|---:|---:|---:|---:|
| Serpulo | 18 | 1 | 16 | 1 | −26,324 |
| Erekir | 17 | 0 | 6 | 11 | −9,431 |
| Total | 35 | 1 | 22 | 12 | −35,755 |

Once de los doce tiempos agotados obtuvieron retornos positivos por progreso parcial, aunque ninguno contó como captura. En la comparación antes y después del entrenamiento sobre Ground Zero, Frozen Forest, Onset e Intersect con la misma semilla y límites de tiempo, ambas políticas capturaron solo Ground Zero (1/4) y la suma de retornos descontados pasó de −0,814 a −0,753. Sobre 252 estados grabados idénticos, las políticas inicial y entrenada coincidieron en la orden principal en todas las ocasiones. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- La cabeza de política (`policy.safetensors`, 29.208 bytes) se ejecuta en CPU con NumPy y `safetensors`; no requiere GPU ni PyTorch.
- El repositorio ocupa 0,1 GB en total, excluyendo los ficheros multimedia de `media/*`.
- Se requiere Python 3.10 o superior, la CLI de Hugging Face y un JDK 17 o superior con `java` y `javac` en el PATH.
- El runner descarga el servidor de Mindustry v146 desde GitHub y lo verifica con `engine.sha256`; se recomienda reservar espacio en disco y permitir la descarga en el primer arranque.
- La generación offline de rasgos con LFM3-VL-2B no forma parte del runner distribuido; si se desea reproducir esa fase, sus requisitos de VRAM no están documentados en la información disponible.
- Opciones de despliegue documentadas: ejecución directa con `play.py` (modo headless del servidor Java). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Mindustry-RL-LFM3-VL-2B | Cabeza de política RL sobre VLM congelado | 29.208 bytes (cabeza) | No disponible | 1/35 capturas; 22 derrotas; 12 timeouts | No disponible | Hugging Face, 79 descargas, 1 like |
| LiquidAI LFM3-VL-2B | Modelo de visión-lenguaje | No disponible en la información | No disponible | Puntuación offline de tarjetas; no juega por sí mismo | No disponible en la información | Hugging Face, revisión `f0d0e1d` |
| Política inicial (antes de entrenar) | Cabeza de política sin RL | No disponible | No disponible | 1/4 en la comparación antes/después; mismas decisiones que la entrenada en 252 estados | No disponible | Incluida implícitamente en el experimento |

## Limitaciones y advertencias

- La política entrenada no supera a la inicial en selección greedy: en 252 estados grabados idénticos eligió la misma orden principal en todas las ocasiones, y en la comparación antes/después ambas capturaron solo Ground Zero (1/4).
- El autor indica explícitamente que la pequeña mejora en la suma de retornos descontados (−0,814 a −0,753) no establece que el entrenamiento haya mejorado el juego greedy.
- En la evaluación de 35 inicios solo se capturó 1 misión, con 22 derrotas y 12 tiempos agotados; el número de núcleos enemigos nunca descendió.
- El motor realiza parte del trabajo de forma asíncrona, por lo que incluso ejecuciones con la misma semilla pueden diferir.
- Las 344 entradas sintéticas de tarjetas de misión y situación no incluían capturas de pantalla ni resultados de partidas, lo que limita la fiabilidad de las puntuaciones offline.
- El límite de tiempo es de 180.000 ticks de simulación en misiones con objetivo de oleadas, 72.000 ticks en el resto y 36.100 ticks en Origin, Stronghold, Siege y Crossroads; agotar el límite cuenta como timeout.
- La licencia no está declarada en la información disponible, por lo que el uso comercial no puede asumirse.
- El repositorio no distribuye los pesos de LFM3-VL-2B ni una implementación del pipeline de generación de rasgos, solo la cabeza de política y el runner de juego.
- Los requisitos de VRAM, latencia, sesgos e idiomas no están documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/craftsmanHere/Mindustry-RL-LFM3-VL-2B
- Modelo base LiquidAI LFM3-VL-2B (revisión `f0d0e1d`): https://huggingface.co/LiquidAI/LFM3-VL-2B/tree/f0d0e1df7bbbfad5bee7ea013f07ab1e9045645e
- Vídeo del experimento: https://huggingface.co/craftsmanHere/Mindustry-RL-LFM3-VL-2B/resolve/main/media/mindustry-rl-90s.mp4
- Diagrama de entrenamiento: https://huggingface.co/craftsmanHere/Mindustry-RL-LFM3-VL-2B/resolve/main/media/training.png
- Fuente Mermaid del diagrama: https://huggingface.co/craftsmanHere/Mindustry-RL-LFM3-VL-2B/resolve/main/media/training.mmd
- Servidor Mindustry v146: https://github.com/Anuken/Mindustry/releases/tag/v146
- Documentación de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
