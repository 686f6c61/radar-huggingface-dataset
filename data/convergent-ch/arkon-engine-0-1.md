# Convergent-ch/Arkon-Engine-0.1

## Resumen

Arkon Engine 0.1 es un motor de ajedrez neuronal de 10.079.442 parámetros desarrollado por AlpinaAI (publicado en Hugging Face bajo la cuenta Convergent-ch). Se trata de un modelo entrenado desde inicialización aleatoria que juega ajedrez estándar sobre un tablero completo de 8×8, e incluye tanto una interfaz web local en el navegador como una interfaz UCI básica para integrarse en GUIs de ajedrez.

El modelo emplea una red residual que recibe la posición (piezas, turno, derechos de enroque, casilla de captura al paso y reloj de medio movimiento) y predice una política de movimientos junto con un valor de posición. Fue entrenado con 15.000 posiciones etiquetadas por Stockfish 18, de las cuales 13.509 se usaron para entrenamiento y 1.491 se reservaron para selección de checkpoints.

Su relevancia es limitada pero instructiva: es un ejemplo pequeño, reproducible y de código abierto de cómo entrenar un motor de ajedrez neuronal desde cero con supervisión de un motor tradicional, útil como base educativa o punto de partida para experimentos de game playing con PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red residual (residual network) con cabezas de política y valor |
| Parametros totales | 10.079.442 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada estructurada de posición de ajedrez, no texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`arkon-0.1.safetensors`) |

## Arquitectura y entrenamiento

Arkon Engine 0.1 es una red residual que codifica el estado completo de una posición de ajedrez: piezas en el tablero, lado al que le toca mover, derechos de enroque, casilla de captura al paso y reloj de medio movimiento. A partir de esa representación, la red produce dos salidas: una política de movimientos y un valor de posición. En inferencia, el motor filtra por movimientos legales, comprueba jaque mate inmediato y evalúa hasta seis continuaciones candidatas.

El entrenamiento partió de inicialización aleatoria y utilizó 15.000 posiciones distintas etiquetadas por Stockfish 18 como profesor, divididas en 13.509 para entrenamiento y 1.491 reservadas por partida para la selección de checkpoints. No se menciona uso de RLHF, DPO ni aprendizaje por refuerzo en la información disponible. El repositorio incluye los informes de entrenamiento y de partidas como referencia.

## Capacidades

- Juego de ajedrez estándar sobre tablero completo de 8×8.
- Predicción de política de movimientos y evaluación de posición (valor).
- Selección entre movimientos legales con detección de jaque mate inmediato.
- Evaluación de hasta seis continuaciones candidatas durante la búsqueda.
- Interfaz web local en el navegador (juegas con blancas, Arkon con negras).
- Interfaz UCI básica para integración en GUIs de ajedrez.
- Comando de movimiento para una posición individual a partir de un FEN.
- Ejecución en CPU por defecto, con opción `--device cuda`.
- No dispone de capacidades de lenguaje, visión, audio, tool calling ni razonamiento multi-paso fuera del ámbito del ajedrez.

## Casos de uso

- Análisis de posiciones individuales: mediante `python arkon.py move "<FEN>"` se obtiene un movimiento para una posición concreta, útil para scripts de análisis por lotes de partidas o estudios.
- Integración en GUIs de ajedrez: el comando `python arkon.py uci` expone una interfaz UCI básica que permite usar Arkon como motor dentro de aplicaciones compatibles con UCI.
- Entorno de aprendizaje y experimentación: al ser un modelo pequeño (10M de parámetros) entrenado desde cero con pesos en safetensors, sirve como base reproducible para estudiar entrenamiento supervisado de motores de ajedrez con Stockfish como profesor.
- Demostración interactiva en navegador: el paquete de juego (`play.py --open`) levanta un tablero local en `http://127.0.0.1:8793/` donde un usuario juega con blancas contra el motor, adecuado para pruebas y presentaciones.
- Benchmark de referencia para motores neuronales pequeños: sus resultados frente a un jugador material de una jugada (2 victorias, 3 tablas y 3 partidas sin terminar por límite de movimientos en 8 partidas) pueden usarse como línea base al comparar variantes de entrenamiento.
- Prototipado de pipelines de evaluación de ajedrez: los informes de entrenamiento y de partidas incluidos permiten reproducir el flujo de etiquetado con Stockfish 18 y la selección de checkpoints por partida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (Elo, MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato de rendimiento reportado es un enfrentamiento de ocho partidas contra un jugador material simple de una jugada: dos victorias de Arkon, tres tablas y tres partidas sin terminar por alcanzar el límite de movimientos. El propio autor indica que estos resultados no establecen una calificación Elo.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 10.079.442 parámetros y pesos en safetensors el modelo ocupa del orden de decenas de MB, y el repositorio completo pesa 0,1 GB.
- GPU recomendadas: no se especifican; el dispositivo por defecto es CPU y existe la opción `--device cuda` para los comandos UCI y de movimiento individual.
- Cabe en cualquier GPU consumer y también en CPU; la interfaz web del tablero funciona en CPU.
- Opciones de despliegue: ejecución local con Python 3.10 o superior (`play.py` para el tablero web, `arkon.py uci` para UCI, `arkon.py move "<FEN>"` para posiciones sueltas). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros motores de ajedrez neuronales ni con alternativas de la misma categoría.

## Limitaciones y advertencias

- Entrenado con solo 15.000 posiciones etiquetadas por Stockfish 18, un volumen muy reducido para un motor de ajedrez competitivo.
- Los resultados frente a un jugador material de una jugada (2 victorias, 3 tablas, 3 sin terminar) no permiten estimar fuerza de juego ni Elo.
- La búsqueda es fija y corta en la interfaz UCI, con evaluación de hasta seis continuaciones candidatas.
- La licencia no está indicada, por lo que no se puede confirmar el uso comercial ni las condiciones de redistribución.
- No hay información sobre sesgos, alucinación en el sentido de modelos de lenguaje (no aplica) ni sobre limitaciones de idioma (no es un modelo lingüístico).
- Al estar entrenado con Stockfish 18 como profesor, el estilo de juego y las evaluaciones heredan las características del motor docente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de adopción comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Convergent-ch/Arkon-Engine-0.1
- Paquete de juego incluido en el repositorio: `Arkon-Engine-0.1-play.zip` (referenciado en la model card)
- Pesos: `arkon-0.1.safetensors` (incluido en el repositorio)
- Informes de entrenamiento y de partidas: incluidos en el repositorio como referencia (sin URL directa en la información disponible)
