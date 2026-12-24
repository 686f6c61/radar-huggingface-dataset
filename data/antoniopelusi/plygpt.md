# antoniopelusi/plygpt

## Resumen
PlyGPT es un modelo de lenguaje decoder-only de 101.307.136 parámetros entrenado desde cero para jugar al ajedrez, desarrollado por antoniopelusi. A diferencia de los motores de ajedrez clásicos basados en búsqueda, PlyGPT trata las jugadas como tokens: predice la siguiente jugada de una partida escrita en notación algebraica estándar (SAN), un token por jugada, con un vocabulario reducido formado por una entrada por jugada más `<pad>` y `<bos>`.

El modelo se entrenó en dos fases sobre el dataset `antoniopelusi/plygpt-dataset`: primero con todas las partidas y después solo con partidas entre jugadores de 2500 ELO o superior. En tiempo de inferencia, una máscara de jugadas legales de `python-chess` garantiza movimientos conformes a las reglas, y el motor habla UCI, integrándose en cualquier interfaz de ajedrez compatible. Con la configuración por defecto (temperatura 0, `Assist` 1) alcanza aproximadamente 1800 ELO de Stockfish; sin asistencia (temperatura 0, `Assist` 0), unos 1500 ELO.

Su relevancia radica en que es un ejemplo compacto de un SLM especializado en un dominio cerrado y estructurado, con tan solo 0,4 GB de repositorio y licencia Apache 2.0, lo que permite ejecutarlo en hardware muy modesto y estudiarlo como caso de aplicación de modelos de lenguaje a juegos de reglas estrictas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con RoPE y atención completa |
| Parámetros totales | 101.307.136 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 704 movimientos (tokens) |
| Tipos de cuantización | No disponible (el repo solo distribuye `model.safetensors` en precisión completa; la model card no documenta cuantizaciones GGUF u otras) |
| Idiomas soportados | UCI (notación de ajedrez en notación algebraica estándar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), con la arquitectura en los metadatos del archivo; `vocab.json` con el mapeo token a id (`<pad>` = 0, `<bos>` = 1) |

## Arquitectura y entrenamiento
PlyGPT es un transformer decoder-only de 10 capas, tamaño oculto 896 y 14 cabezas de atención de dimensión 64 (head size 64). Usa normalización Pre-LayerNorm, posiciones rotatorias (RoPE), feed-forward con activación GELU de 4 veces el tamaño oculto y embeddings de entrada y salida compartidos (tied). El vocabulario asigna un token por cada jugada más los tokens especiales `<pad>` y `<bos>`, de modo que generar una partida equivale a predecir la secuencia de jugadas.

El entrenamiento se realizó en dos etapas: una primera sobre todas las partidas del dataset `antoniopelusi/plygpt-dataset` y una segunda de ajuste sobre partidas disputadas por jugadores de 2500 ELO o más, lo que concentra la distribución hacia jugadas de mayor calidad. No se especifica el número total de tokens de entrenamiento ni el uso de RLHF o DPO en la información disponible. En inferencia se aplica una máscara de jugadas legales mediante `python-chess` para garantizar legalidad, y un pequeño filtro determinista de búsqueda de 3 jugadas más capturas (solo material) descarta jugadas que pierden material o permiten mate cuando la opción `Assist` está activada (valor por defecto 1). El nivel ELO declarado se midió con torneos de CuteChess de 1000 partidas contra Stockfish 19 limitado a un ELO cercano al del motor, a profundidad fija 8, con una incertidumbre aproximada de ±20 ELO.

## Capacidades
- Generación de jugadas de ajedrez en notación algebraica estándar (SAN), un token por jugada.
- Predicción de secuencias de partida completas con una ventana de hasta 704 movimientos.
- Juego legal garantizado mediante máscara de movimientos de `python-chess`.
- Protocolo UCI: el script `plygpt.py` puede añadirse como motor en interfaces UCI como CuteChess.
- Modo asistido (`Assist=1`, por defecto) con búsqueda determinista de 3 jugadas más capturas y filtrado por material y detección de mate.
- Modo puro (`Assist=0`) que juega únicamente con la distribución del modelo, con un nivel estimado de unos 1500 ELO.
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento general fuera del dominio del ajedrez. Aunque el pipeline del Hub es text-generation, su vocabulario está restringido a tokens de jugada.

## Casos de uso
- Análisis de partidas en herramientas propias: el modelo puede ser utilizado como generador de alternativas en una GUI personalizada que llame al motor por UCI y compare la jugada del modelo con la jugada real, gracias a su máscara de legalidad y a su ventana de 704 movimientos para partidas largas.
- Integración en GUIs de ajedrez: al implementar UCI, `plygpt.py` se registra como motor en CuteChess u otras interfaces y se puede usar como sparring de nivel intermedio sin depender de Stockfish.
- Docencia y entrenamiento principiante: con el modo asistido activado, el motor evita mates inmediatos y pérdidas de material, lo que lo hace adecuado para prácticas guiadas con jugadores de nivel inicial-intermedio.
- Estudio de arquitecturas SLM especializadas: su código y pesos completos permiten reproducir el entrenamiento desde cero sobre un dominio de reglas estrictas y comparar el impacto de la segunda fase de ajuste con partidas de alto ELO.
- Benchmarking de agentes de ajedrez personalizados: su nivel medido (~1800 ELO con asistencia) y la incertidumbre reportada (±20 ELO) lo convierten en una referencia reproducible para evaluar otros modelos o motores ligeros con torneos CuteChess de 1000 partidas.
- Generación de datos sintéticos de partidas: el modelo puede muestrear partidas completas por temperatura, filtrando por legalidad con `python-chess`, lo que resulta útil para aumentar datasets de ajedrez o validar herramientas de PGN.
- Demostraciones educativas de tokenización no textual: como cada jugada es un token, sirve para explicar conceptos de modelado de lenguaje sobre secuencias simbólicas en cursos de machine learning.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada por el autor es el nivel ELO estimado (~1800 ELO con `Assist` 1 y temperatura 0; ~1500 ELO con `Assist` 0 y temperatura 0) obtenido con 1000 partidas en CuteChess contra Stockfish 19 limitado a profundidad 8, con una incertidumbre aproximada de ±20 ELO.

## Requisitos de hardware
- VRAM estimada para inferencia en precisión completa: aproximadamente 1 GB para los pesos (101,3 millones de parámetros) más los buffers de KV cache para una ventana de hasta 704 tokens, que son pequeños por la dimensión oculta de 896.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; también puede ejecutarse en CPU con latencias aceptables para el uso típico de un motor de ajedrez.
- GPU consumer: cabe con holgura en RTX 4090, RTX 3090, modelos de 8-12 GB y tarjetas de gama baja como RTX 3060; en tarjetas integradas depende de la memoria compartida y el tiempo por jugada.
- Opciones de despliegue: el repositorio de GitHub incluye `plygpt.py` con soporte UCI y un flujo de instalación (`make setup`, `./plygpt.py --getmodel`). No se documentan despliegues con vLLM, llama.cpp, Ollama o TGI, y no se distribuyen cuantizaciones GGUF.
- Latencia y throughput: no disponibles de forma explícita; al ser un modelo de 101 millones de parámetros con vocabulario mínimo, cada generación de jugada implica un único paso corto de decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PlyGPT | 101,3 M | 704 movimientos | SLM entrenado desde cero sobre partidas en SAN; motor UCI con asistencia opcional | Apache 2.0 | Hugging Face y GitHub de antoniopelusi |
| Stockfish 19 | No disponible (motor clásico, no neuronal) | No aplica | Búsqueda alfa-beta con evaluación; referencia de nivel en las pruebas del autor | GPLv3 (según proyecto Stockfish) | Distribución binaria y código fuente del proyecto |
| Modelos tipo Leela Chess Zero | No disponible en la información proporcionada | No aplica | Redes neuronales entrenadas por refuerzo | GPLv3 (según proyecto Lc0, no verificado en esta búsqueda) | Proyecto independiente |

No se dispone en la información proporcionada de otros modelos de lenguaje del mismo tamaño y dominio (ajedrez en SAN) con los que comparar directamente. La comparativa con motores clásicos no es equivalente en metodología: PlyGPT predice jugadas como tokens y depende de una máscara de legalidad, mientras que Stockfish y Lc0 son motores de búsqueda.

## Limitaciones y advertencias
- Sesgos conocidos: no se han documentado, aunque al entrenarse en dos fases con partidas de 2500+ ELO la distribución puede favorecer estilos y aperturas presentes en el dataset.
- Riesgo de alucinación: el modelo puede predecir jugadas ilegales; por ello la máscara de `python-chess` es obligatoria para uso como motor. Su vocabulario está restringido a tokens de jugada, por lo que no produce texto libre.
- Limitaciones de contexto: la ventana es de 704 movimientos; partidas más largas no pueden representarse completas. El modelo no tiene conocimiento general ni multilingüe más allá de UCI/SAN.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos del dataset `antoniopelusi/plygpt-dataset` y de las dependencias del repositorio (como `python-chess`) antes de redistribuir.
- Caveats de producción: el nivel ELO está medido con condiciones específicas (1000 partidas, Stockfish 19 limitado, profundidad 8) y no equivale a un ELO oficial FIDE; el rendimiento puede variar con la configuración de temperatura, la opción `Assist` y el estado inicial de la partida. El repositorio tiene un tamaño pequeño (0,4 GB) y descargas bajas en el momento de la consulta, sin garantía de mantenimiento continuo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/antoniopelusi/plygpt
- Dataset: https://huggingface.co/datasets/antoniopelusi/plygpt-dataset
- Repositorio de GitHub (código de entrenamiento y `training.log`): https://github.com/antoniopelusi/plygpt
- Biblioteca safetensors: https://github.com/huggingface/safetensors
- Referencia de `python-chess` (citada en la model card): no se proporciona URL directa en la información disponible.
