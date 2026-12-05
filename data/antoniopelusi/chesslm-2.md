# antoniopelusi/chesslm

## Resumen

chesSLM (chess Small Language Model) es un modelo de lenguaje decoder-only de 101.307.136 parámetros entrenado desde cero por el desarrollador independiente antoniopelusi para jugar al ajedrez. No es un modelo de propósito general: su vocabulario está formado por un token por jugada en notación algebraica estándar (SAN), más los tokens especiales `<pad>` y `<bos>`, y su tarea es predecir la siguiente jugada de una partida. La arquitectura sigue el patrón transformer clásico con 10 capas, tamaño oculto de 896, 14 cabezas de atención (cabeza de 64), activación GELU, Pre-LayerNorm, embeddings atados y RoPE para las posiciones.

El modelo se entrenó en dos fases sobre el dataset `antoniopelusi/chesslm-dataset`: primero con todas las partidas y después con partidas entre jugadores de 2500 ELO o más. En tiempo de inferencia aplica una máscara de jugadas legales mediante `python-chess`, lo que garantiza que las jugadas generadas cumplan las reglas, y se comunica con el exterior mediante el protocolo UCI, lo que permite integrarlo como motor en cualquier GUI de ajedrez compatible (por ejemplo CuteChess). El autor reporta un nivel aproximado de 1650 ELO de Stockfish a temperatura 0.0.

Su relevancia es doble: por un lado, demuestra que un modelo de ~100M de parámetros puede jugar a un nivel de club razonable cuando se restringe el espacio de salida a jugadas legales; por otro, sirve como caso de estudio de entrenamiento desde cero de un SLM de dominio específico, con licencia Apache 2.0 y pesos en safetensors. El repositorio ocupa 0,4 GB y no registra descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con Pre-LayerNorm, RoPE y embeddings atados |
| Parametros totales | 101.307.136 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 704 jugadas |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | uci (notacion algebraica estandar de ajedrez) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`chesslm_model.safetensors`) y vocabulario JSON (`chesslm_vocab.json`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 10 capas con tamaño oculto 896 y 14 cabezas de atención de dimensión 64. Usa GELU en la feed-forward con factor de expansión 4× sobre el tamaño oculto, Pre-LayerNorm, codificación posicional rotatoria (RoPE) y atado de embeddings de entrada y salida. El vocabulario es mínimo: un token por jugada en SAN, más `<pad>` (id 0) y `<bos>` (id 1). La longitud de contexto es de 704 jugadas, suficiente para cubrir una partida completa.

El entrenamiento se realizó desde cero sobre el dataset `antoniopelusi/chesslm-dataset` en dos etapas: una primera sobre todas las partidas y una segunda de ajuste sobre partidas entre jugadores de 2500 ELO o más. No se mencionan en la información disponible datos sobre número de tokens, composición exacta del dataset, ni uso de RLHF o DPO. La innovación práctica más destacable no está en la arquitectura sino en el pipeline de inferencia: una máscara de jugadas legales calculada con `python-chess` restringe la distribución del modelo a jugadas válidas, y la salida se expone mediante UCI. El código de entrenamiento y el log completo (`training.log`) están en el repositorio de GitHub del autor.

## Capacidades

- Generación de jugadas de ajedrez en notación algebraica estándar, un token por jugada.
- Predicción de la siguiente jugada dada una partida parcial o completa, con contexto de hasta 704 jugadas.
- Juego legal garantizado en tiempo de inferencia mediante máscara de jugadas legales con `python-chess`.
- Integración como motor UCI en GUIs de ajedrez (CuteChess y otras compatibles).
- Nivel de juego reportado de aproximadamente 1650 ELO de Stockfish a temperatura 0.0.
- No soporta tool calling, function calling, agentes, visión, audio ni capacidades multilingües de propósito general.
- No dispone de modo de razonamiento explícito ni de etiquetas think.

## Casos de uso

- Motor de ajedrez integrado en GUI: se añade `./chesslm.py` como engine UCI en CuteChess u otra GUI compatible y se juega contra él con el directorio del repositorio como working directory; la máscara de jugadas legales evita salidas ilegales.
- Análisis de partidas históricas: dado un PGN convertido a SAN, el modelo puede puntuar la probabilidad de cada jugada y señalar jugadas poco probables como candidatas a error, útil para revisión amateur.
- Entrenamiento de jugadores de club: al tener un nivel aproximado de 1650 ELO, sirve como sparring de dificultad intermedia para practicar aperturas y medios juegos sin depender de Stockfish.
- Investigación en SLMs de dominio: al ser un modelo de ~100M entrenado desde cero con vocabulario restringido, es una base reproducible para estudiar tokenización por acción, enmascaramiento de salidas y ajuste en dos fases.
- Benchmarking de pipelines de ajedrez: su formato de salida SAN y su integración UCI permiten usarlo como componente de test en herramientas de validación de motores y de parsers de notación.
- Demostraciones educativas: por su tamaño reducido y su licencia Apache 2.0, se puede desplegar en entornos docentes para ilustrar cómo un transformer predice secuencias con un vocabulario cerrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado por el autor es el nivel de juego aproximado de 1650 ELO de Stockfish a temperatura 0.0, sin detallar el procedimiento de medición, el número de partidas ni el control de tiempo.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 0,4 GB para los pesos, más overhead de activaciones y del motor de ajedrez; en la práctica cabe en cualquier GPU consumer.
- VRAM estimada en fp16/bf16: alrededor de 0,2 GB para los pesos.
- GPU recomendadas: no se especifican; cualquier GPU con al menos 1-2 GB de VRAM es suficiente, e incluso la inferencia en CPU es viable dado el tamaño.
- Cabe en GPU consumer: sí, en cualquier modelo con 2 GB o más (GTX 1050, RTX 3050, RTX 4090, etc.).
- Opciones de despliegue: el repositorio oficial incluye `chesslm.py` con soporte UCI y un `make setup` para preparar el entorno; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y al no publicarse pesos en GGUF no se puede usar directamente con llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Nivel de juego | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chesSLM (antoniopelusi/chesslm) | 101.307.136 | 704 jugadas | ~1650 ELO Stockfish a temperatura 0.0 | Apache 2.0 | Hugging Face y GitHub |
| Stockfish (motor clasico) | no aplica (motor alfa-beta) | no aplica | superior a 3500 ELO en versiones recientes | GPLv3 | stockfishchess.org |
| Leela Chess Zero (redes pequenas) | variable segun red | no aplica | variable segun red y hardware | GPLv3 | lczero.org |
| Maia Chess (redes de nivel humano) | variable segun red | no aplica | modela niveles humanos de 1100 a 1900 ELO | GPLv3 (codigo), licencias propias en pesos | maiachess.com |

La comparación es solo orientativa: chesSLM es un modelo de lenguaje de dominio específico, no un motor de búsqueda, y su nivel de juego no es directamente comparable con motores alfa-beta o redes entrenadas con MCTS. No se dispone de datos de benchmarks que permitan una comparación cuantitativa con Maia u otras redes de nivel humano.

## Limitaciones y advertencias

- El modelo solo genera jugadas en SAN; no produce texto libre, análisis en lenguaje natural ni explicaciones.
- El nivel de juego reportado (~1650 ELO) se mide contra Stockfish a temperatura 0.0 y no está respaldado por un protocolo de evaluación detallado en la información disponible.
- La calidad depende de la máscara de jugadas legales de `python-chess`; sin ella, el modelo puede emitir jugadas ilegales o tokens fuera del vocabulario.
- El contexto máximo es de 704 jugadas, adecuado para partidas completas pero no para análisis de variantes largas sin reiniciar el estado.
- El vocabulario es cerrado y específico del ajedrez; el modelo no sirve para otras tareas de generación de texto.
- Riesgo de alucinación en el sentido de jugadas legales pero estratégicamente débiles, especialmente en posiciones poco representadas en el dataset de entrenamiento.
- No se documentan sesgos de estilo de juego, sesgos de apertura ni evaluación de robustez frente a posiciones artificiales.
- La licencia Apache 2.0 permite uso comercial, pero el modelo depende de `python-chess` (GPLv3) para la máscara de legalidad, lo que puede afectar a la distribución conjunta del software.
- El repositorio no registra descargas y tiene un solo like en el momento de la consulta; no hay evidencia de validación externa ni de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/antoniopelusi/chesslm
- Dataset: https://huggingface.co/datasets/antoniopelusi/chesslm-dataset
- GitHub (código de entrenamiento y log): https://github.com/antoniopelusi/chesslm
- safetensors: https://github.com/huggingface/safetensors
- CuteChess (GUI UCI): https://github.com/cutechess/cutechess
