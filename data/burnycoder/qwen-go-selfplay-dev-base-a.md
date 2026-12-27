# BurnyCoder/qwen-go-selfplay-dev-base-a

## Resumen

`qwen-go-selfplay-dev-base-a` es un experimento de investigación publicado por el usuario de Hugging Face BurnyCoder que aplica aprendizaje por refuerzo mediante auto-juego (self-play) con búsqueda en árbol de Monte Carlo (MCTS) sobre el modelo base Qwen/Qwen3.5-0.8B-Base, con el objetivo de que el modelo aprenda a jugar al Go. El problema que aborda es concretamente la pregunta experimental de si un modelo de lenguaje afinado con RL por auto-juego puede superar a su propio checkpoint inicial cuando ambos jugadores disponen de la misma búsqueda, probando los dos colores y repitiendo la mayoría de victorias en aperturas nuevas.

Es relevante porque se trata de un repositorio de desarrollo, no de un modelo listo para producción: el propio autor indica que se han entrenado 3 ejecuciones de desarrollo y que 0 de 180 ejecuciones del estudio han sido evaluadas (0/60 iniciales, 0/120 diferidas). El único registro liberado es `dev-control-base-A-03`, con 48 actualizaciones de optimizador y 32 partidas en 62,1 minutos de tiempo de bloque registrado, con puntuaciones de partida pendientes de verificación.

Las dimensiones del modelo base son las de Qwen3.5-0.8B-Base (aproximadamente 0,8 mil millones de parámetros); el experimento no utiliza la parte de visión del modelo original y los pesos se exportan como tensores de texto personalizados para un reproductor específico, no en formatos estándar como safetensors o GGUF. El tamaño del repositorio figura como 0,0 GB en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-0.8B-Base); se usa únicamente la torre de texto, sin la parte de visión |
| Parametros totales | Aproximadamente 0,8 mil millones (modelo base Qwen3.5-0.8B-Base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se exportan como tensores de texto personalizados) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Tensores de texto personalizados por carpeta de ejecución; las variantes LoRA y solo-cabezas requieren el original congelado indicado |
| Pipeline | reinforcement-learning |
| Dataset de entrenamiento | BurnyCoder/qwen-go-selfplay |
| Modelo base | Qwen/Qwen3.5-0.8B-Base (revisión dc7cdfe2ee4154fa7e30f5b51ca41bfa40174e68) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B-Base y se entrena con aprendizaje por refuerzo en régimen de auto-juego: cada partida utiliza búsqueda en árbol (MCTS) para ambos colores, la política aprende de la distribución mejorada por la búsqueda y la cabeza de valor se ajusta con las recompensas terminales con signo. El estudio contempla entrenar primero un Qwen post-entrenado con búsqueda y después repetir de forma independiente desde Base. La evaluación comienza con búsqueda habilitada antes del juego directo sobre emparejamientos idénticos. El diseño y las intervenciones están preregistrados en el repositorio GitHub del proyecto.

En el piloto post-entrenado, con búsqueda en ambos lados, el Qwen entrenado perdió las 32 partidas frente a su checkpoint inicial; sin búsqueda, el jugador entrenado obtuvo 1,5/32 puntos (4,69%; 1 victoria, 1 empate, 30 derrotas), y el checkpoint inicial puntuó más en ambos modos. Esta comparación usa una única semilla de desarrollo. El último registro, `dev-control-base-A-03`, completó 32 partidas y 48 actualizaciones de optimizador en 62,1 minutos de tiempo de bloque registrado, con puntuaciones pendientes de verificación. La proyección condicional de tiempo de entrenamiento es de 5,57 h por modelo y 1.003,3 h para las asignaciones no entrenadas, aplicando el tiempo medio registrado por ejecución completa, excluyendo evaluaciones, generación del profesor, subidas e interrupciones.

## Capacidades

- Jugar al Go en tablero 9x9 con komi 7 (ejemplo liberado con estado de tablero en texto y elección de jugada).
- Selección de jugada con búsqueda MCTS estándar sobre la política y el valor exportados; el ejemplo del checkpoint `dev-control-base-A-03` elige B3 en tablero vacío.
- Registro de probabilidades y visitas de búsqueda durante el auto-juego para trazabilidad (no se genera justificación verbal de la jugada).
- Evaluación en dos modos: con búsqueda habilitada y juego directo, sobre emparejamientos idénticos.
- Capacidad de carga y recarga verificable mediante el reproductor fijado y el manifiesto `reload.json` con logits, valores y visitas exactos.
- No se documentan capacidades de generación de texto general, razonamiento, código, matemáticas, visión, audio, tool calling ni multi-step reasoning en la información disponible.
- Idiomas soportados: no disponibles.

## Casos de uso

- Reproducción de investigación en RL con auto-juego: el repositorio permite verificar el checkpoint final y reproducir la búsqueda sobre tablero vacío mediante `uv run --no-sync go-study play dev-control-base-A-03`, lo que sirve como punto de partida para estudiar si el RL con MCTS mejora la política frente al checkpoint inicial.
- Análisis de decisiones de búsqueda: los archivos `reload.json` exponen logits, valores y visitas exactas, lo que permite depurar la política y el valor del modelo en posiciones concretas durante el auto-juego.
- Generación de partidas sintéticas para ampliar el dataset de auto-juego `BurnyCoder/qwen-go-selfplay` con nuevas aperturas y colores, alimentando iteraciones posteriores del estudio.
- Inspección interactiva de tableros: la web del proyecto (`#moveTrace`) muestra probabilidades y visitas durante el auto-juego, útil para docencia o validación cualitativa de la política.
- Control experimental de referencia: los registros `dev-control` sirven como línea base controlada frente a las variantes post-entrenadas y las 180 ejecuciones pendientes del estudio.
- Pruebas de infraestructura de entrenamiento: la estimación de coste (5,57 h por modelo, 1.003,3 h proyectadas) permite dimensionar experimentos de RL con MCTS sobre modelos de menos de 1.000 millones de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento documentados son partidas de Go:

| Modo | Resultado del jugador entrenado | Resultado del checkpoint inicial |
|---|---|---|
| Con búsqueda en ambos lados (piloto post-entrenado) | 0/32 partidas | 32/32 partidas |
| Sin búsqueda (piloto post-entrenado) | 1,5/32 puntos (4,69%; 1 victoria, 1 empate, 30 derrotas) | Mayor puntuación |
| dev-control-base-A-03 (32 partidas, 48 actualizaciones) | Pendiente de verificación | Pendiente de verificación |

Los datos anteriores corresponden a una única semilla de desarrollo y el autor los califica explícitamente como evidencia de desarrollo, no como resultados confirmados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un modelo base de unos 0,8 mil millones de parámetros en precisión completa se sitúa en el entorno de 3-4 GB, aunque el formato de exportación personalizado y el requisito de CUDA deben consultarse en la guía de reproducción del proyecto.
- GPU recomendadas: no disponible; el repositorio exige un entorno CUDA para restaurar y ejecutar el reproductor.
- Cabe en GPU de consumo: por tamaño de parámetros, sí sería esperable en RTX 3060/4060/4090, pero no está confirmado en la documentación.
- Opciones de despliegue: reproductor propio `go-study` del repositorio GitHub (`uv run --no-sync go-study play ...`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos personalizado no es compatible con ellos.
- Latencia y throughput: no disponibles. Como referencia de coste computacional, en el piloto `dev-pilot-post-A-02` las partidas con búsqueda tardaron 53,8 minutos y las directas 3,2 minutos.

## Comparativa con modelos similares

No disponible. No hay información en la documentación sobre modelos comparables de la misma categoría (RL con MCTS para Go sobre un LLM de ~0,8B). Como referencia, el propio autor compara el modelo con su checkpoint inicial Qwen/Qwen3.5-0.8B-Base, que es el punto de partida experimental, no un competidor externo.

## Limitaciones y advertencias

- Estado experimental: 0/180 ejecuciones del estudio evaluadas, 0/60 iniciales, 0/120 diferidas, 0 modelos de estudio entrenados y 180 evaluaciones pendientes; solo hay 3 ejecuciones de desarrollo entrenadas.
- Evidencia insuficiente de fuerza: el autor advierte que las recompensas de juego o una recarga exitosa no establecen fuerza; las puntuaciones verificadas del registro `dev-control-base-A-03` están pendientes.
- El piloto post-entrenado muestra un rendimiento peor que el checkpoint inicial (0/32 con búsqueda; 1,5/32 sin búsqueda), por lo que no debe asumirse mejora por el RL.
- Los resultados proceden de una única semilla de desarrollo.
- Formato de pesos no estándar: los tensores personalizados requieren el reproductor fijado del proyecto y no encajan en pipelines habituales de safetensors/GGUF.
- Las variantes LoRA y solo-cabezas requieren el original congelado indicado.
- No se utiliza el modelo de visión original.
- No se genera justificación verbal de las jugadas: el modelo produce probabilidades y valores, no razonamiento en texto.
- Proyecciones de tiempo que excluyen evaluaciones, generación del profesor, subidas e interrupciones; no son cotas.
- Sesgos, alucinaciones y limitaciones de idioma: no disponibles.
- Licencia Apache 2.0: uso comercial permitido según la licencia, pero el modelo no está validado para producción.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/qwen-go-selfplay-dev-base-a
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base/tree/dc7cdfe2ee4154fa7e30f5b51ca41bfa40174e68
- Dataset de auto-juego: https://huggingface.co/datasets/BurnyCoder/qwen-go-selfplay
- Historiales de partidas: https://huggingface.co/datasets/BurnyCoder/qwen-go-selfplay/tree/main/runs/dev-control-base-A-03
- Manifiesto de recarga: https://huggingface.co/BurnyCoder/qwen-go-selfplay-dev-base-a/resolve/main/dev-control-base-A-03/reload.json
- Repositorio GitHub: https://github.com/BurnyCoder/selfplay-reinforcement-learning-llm-go
- Progreso del estudio: https://github.com/BurnyCoder/selfplay-reinforcement-learning-llm-go/blob/22eec34144df9d18f6f00a2f8980a430634260d3/reports/progress.md
- Preregistro del diseño: https://github.com/BurnyCoder/selfplay-reinforcement-learning-llm-go/blob/22eec34144df9d18f6f00a2f8980a430634260d3/reports/preregistration.md
- Cronograma cara a cara: https://github.com/BurnyCoder/selfplay-reinforcement-learning-llm-go/blob/main/reports/runs.md#head-to-head-priority
- Decisiones del piloto post-entrenado: https://github.com/BurnyCoder/selfplay-reinforcement-learning-llm-go/blob/22eec34144df9d18f6f00a2f8980a430634260d3/reports/experiments/dev-pilot-post-A-02/decisions.md
- Código del reproductor: https://github.com/BurnyCoder/selfplay-reinforcement-learning-llm-go/blob/22eec34144df9d18f6f00a2f8980a430634260d3/src/go_study/model.py
- Guía de reproducción: https://github.com/BurnyCoder/selfplay-reinforcement-learning-llm-go/blob/22eec34144df9d18f6f00a2f8980a430634260d3/docs/reproduce.md
- Tableros interactivos: https://burnycoder.github.io/selfplay-reinforcement-learning-llm-go/#moveTrace
