# aayush0325/tinychess-1m

## Resumen

TinyChess 1M es un modelo neuronal de ajedrez de tamano minimo (1.062.595 parametros) desarrollado por aayush0325 y publicado en Hugging Face. Su objetivo es predecir el movimiento humano mas probable en una posicion dada de ajedrez, asi como estimar el resultado de la partida (victoria, tablas o derrota) para el jugador que mueve, todo en un unico pase forward sobre CPU. Se entrena desde cero mediante imitacion supervisada sobre partidas de Lichess con jugadores de nivel 2000+ y dispone de una variante adicional afinada con recompensas de Stockfish mediante policy gradient.

El modelo es relevante por su enfoque en interpretabilidad y eficiencia extrema: con apenas 4.1 MiB en FP32 cabe en cualquier dispositivo y permite estudiar como una red pequena representa conceptos ajedrecisticos como ataques, clavadas o derechos especiales. Incluye una demo web interactiva con visualizacion de atencion y permite silenciar cabezas de atencion para analizar su contribucion. Es un modelo de investigacion, no un motor de ajedrez de proposito general.

La arquitectura es un transformer encoder de seis bloques con anchura 128, cuatro cabezas y MLP GELU de anchura 384, con embeddings de casilla aprendidos y RoPE 2D sobre queries y keys. El modelo produce logits sobre 64 x 88 acciones (incluyendo subpromociones) y normaliza solo sobre acciones legales. Se distribuye en tres checkpoints: el modelo por defecto con features de ataque, una variante solo con piezas y una variante afinada con RL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de 6 bloques, anchura 128, 4 cabezas, MLP GELU de anchura 384, RoPE 2D, embeddings de casilla aprendidos |
| Parametros totales | 1.062.595 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el estado es un tablero de 64 casillas, no una secuencia de texto) |
| Tipos de cuantizacion | No disponible; los pesos se publican en FP32 |
| Idiomas soportados | No aplica (modelo especifico de ajedrez) |
| Licencia | No disponible |
| Formato de pesos | safetensors (FP32), codigo PyTorch incluido en el repositorio |

## Arquitectura y entrenamiento

El modelo procesa un tablero de 64 casillas como una secuencia de 64 tokens. Cada token codifica la ocupacion mediante un codigo de 16 vias, los derechos de enroque y la captura al paso. La variante por defecto anade 12 flags geometricos de ataque (seis tipos de pieza por bando, incluyendo defensores clavados), mientras que la variante "pieces only" enmascara esos 12 flags antes de la proyeccion de entrada. Las posiciones con negras a mover se reflejan en rango y se intercambian colores para que las piezas del jugador que mueve siempre avancen hacia la octava fila. Se emplean seis bloques pre-layer-norm con RoPE 2D: la mitad de cada cabeza de 32 dimensiones rota por columna y la otra mitad por fila. La prediccion de movimientos se obtiene mediante un producto escalar origen-destino que genera 64 x 88 logits (incluyendo 24 claves extra de subpromocion), normalizados exclusivamente sobre acciones legales. Un mean pooling alimenta una cabeza de tres clases para predecir victoria, tablas o derrota, independiente de la seleccion de movimientos y que no constituye una puntuacion en centipeones.

El entrenamiento es de imitacion supervisada sobre el dataset nikaata007/chessnet-lichess-2000plus (partidas de Lichess con jugadores de nivel 2000+). Se entrenaron desde cero dos modelos supervisados emparejados (con y sin features de ataque) y un tercero afinado con recompensas de Stockfish mediante 512 actualizaciones de policy gradient. La evaluacion usa 50.000 filas de test disjuntas por partida, con un filtro de huella de tablero de 64 bits que excluye coincidencias de entrenamiento y deja 39.915 filas novedosas. No se menciona uso de RLHF ni DPO en el sentido de modelos de lenguaje; el ajuste con Stockfish es un refuerzo especifico del dominio.

## Capacidades

- Prediccion de movimientos legales de ajedrez en un unico pase forward, con ranking top-k sobre acciones legales.
- Prediccion del resultado de la partida (victoria, tablas, derrota) para el jugador que mueve, mediante una cabeza de tres clases independiente.
- Codificacion de derechos especiales (enroque, captura al paso) y, en la variante por defecto, de 12 flags geometricos de ataque incluyendo defensores clavados.
- Inferencia en CPU sin dependencia de Stockfish en tiempo de ejecucion.
- Analisis de interpretabilidad: la demo permite inspeccionar la atencion por cabeza y silenciar cabezas individuales para estudiar su contribucion.
- Soporte de tres checkpoints intercambiables (por defecto, solo piezas, RL) con la misma API de carga.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues; es un modelo especifico de ajedrez.

## Casos de uso

- Analisis de partidas humanas: dado un tablero, el modelo devuelve los movimientos mas probables segun el estilo de jugadores de nivel 2000+, util para estudiar decisiones humanas en posiciones concretas con probabilidades calibradas (por ejemplo, Qh8# con 59,8% en la posicion de mate documentada).
- Investigacion en interpretabilidad: la demo web y el codigo permiten abrir una posicion, seleccionar una cabeza de atencion y silenciarla para observar como cambia la prediccion, lo que facilita estudiar la representacion de ataques y clavadas en redes pequenas.
- Ensenanza de ajedrez asistida por ordenador: el modelo puede integrarse en tutores o visores que muestren al alumno los movimientos humanos mas probables y la estimacion de resultado, sin necesidad de GPU ni de motor de ajedrez externo.
- Comparacion de paradigmas de entrenamiento: al incluir checkpoints supervisados y afinados con RL, sirve para estudiar como el refuerzo con Stockfish afecta a la imitacion humana (el checkpoint RL baja el top-1 del 52,89% al 52,55% y el NLL de 1,430 a 1,521).
- Despliegue en dispositivos de bajos recursos: con 4,1 MiB en FP32 y aproximadamente 5,2 ms de latencia mediana en CPU de un solo hilo (Ryzen 7 7435HS, batch uno), cabe en navegadores via WebAssembly (la demo oficial es web) y en sistemas embebidos.
- Generacion de datasets sinteticos de ajedrez: el modelo puede etiquetar posiciones con movimientos probables y resultados esperados para aumentar corpus de entrenamiento de otros modelos o para filtrar posiciones por dificultad.
- Analisis de posiciones de mate: el subconjunto de evaluacion de mate (posiciones donde el humano dio jaque mate) permite usar el modelo para detectar patrones de mate humano, con 95 de 112 mates encontrados en la variante por defecto.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Modelo | Top 1 | Top 3 | Move NLL | Novel top 1 | Mate encontrado | Mediana CPU |
|---|---:|---:|---:|---:|---:|---:|
| Solo piezas | 52,85% | 81,18% | 1,432 | 52,74% | 94/112 | 5,31 ms |
| Features de ataque (por defecto) | 52,89% | 81,24% | 1,430 | 52,84% | 95/112 | 5,27 ms |
| Tras RL | 52,55% | 80,96% | 1,521 | 52,49% | 90/112 | 5,22 ms |

Notas de la evaluacion: top-k mide la coincidencia con el movimiento humano en 50.000 filas de test disjuntas por partida; el juego legal uniforme da un top-1 esperado del 6,05%; el NLL esta en nats; el subconjunto de mate son posiciones donde el humano dio jaque mate; los tiempos de CPU incluyen codificacion y ranking legal en un hilo de Ryzen 7 7435HS, batch uno, 500 llamadas tras 20 de calentamiento. Ademas, cada modelo jugo 192 partidas contra Stockfish 17.1 (32 aperturas con colores invertidos en cada ajuste de UCI_Elo, un hilo, hash de 16 MiB, 10.000 nodos por movimiento); los resultados detallados de victorias/empates/derrotas no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,1 MiB en FP32; no requiere GPU.
- GPU recomendadas: no aplica; el modelo esta disenado para CPU. Cualquier GPU moderna puede ejecutarlo pero no aporta ventaja significativa.
- Cabe en cualquier GPU consumer e incluso en navegador via WebAssembly (demo oficial web).
- Opciones de despliegue: paquete `tinychess` incluido en el repositorio (PyTorch), demo web oficial, demo offline en ZIP, y ejecucion via `python -m tinychess.play`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: mediana de 5,27 ms por llamada en un hilo de Ryzen 7 7435HS, batch uno, incluyendo codificacion y ranking legal (500 llamadas tras 20 de calentamiento).

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. TinyChess 1M es un modelo de investigacion especifico de ajedrez de tamano minimo; no se han facilitado resultados de otros modelos de ajedrez neuronal (como Leela Chess Zero, Maia o variantes de transformers de ajedrez) para establecer una comparacion cuantitativa. Los unicos puntos de referencia internos son las tres variantes del propio modelo (solo piezas, features de ataque y RL) y el juego legal uniforme (6,05% de top-1 esperado).

## Limitaciones y advertencias

- Modelo de investigacion, no un motor de ajedrez competitivo: su objetivo es imitar movimientos humanos de nivel 2000+, no jugar al maximo nivel.
- Rendimiento limitado: top-1 del 52,89% frente al movimiento humano; el modelo acierta el movimiento humano aproximadamente la mitad de las veces.
- El ajuste con RL con Stockfish empeora ligeramente las metricas de imitacion (top-1 52,55%, NLL 1,521) y reduce los mates encontrados (90/112 frente a 95/112), por lo que no es adecuado como sustituto del modelo por defecto para imitacion.
- La cabeza de resultado predice victoria/tablas/derrota del jugador que mueve y no es una puntuacion en centipeones; no debe interpretarse como evaluacion de motor.
- Licencia no disponible: se desconoce si permite uso comercial; es necesario contactar con el autor antes de usarlo en produccion.
- No soporta texto, vision, audio ni capacidades multilingues; su uso esta restringido al dominio del ajedrez.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (campo `verified: false` en el model-index).
- Depende del paquete `tinychess` para codificacion y enmascarado legal; no es compatible con pipelines estandar de Hugging Face Transformers.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/aayush0325/tinychess-1m
- Demo web: https://tinychess-1m.vercel.app/
- Demo offline (ZIP): https://github.com/aayush0325/tinychess/releases/latest/download/TinyChess-demo.zip
- Informe de investigacion: https://tinychess-1m.vercel.app/report.pdf
- Codigo de entrenamiento y evaluacion: https://github.com/aayush0325/tinychess
- Dataset: https://huggingface.co/datasets/nikaata007/chessnet-lichess-2000plus
- Paper de referencia (arxiv:2402.04494): https://arxiv.org/abs/2402.04494
- Ejemplo de estudio de mate: https://tinychess-1m.vercel.app/?study=mate
- Pesos por defecto: https://huggingface.co/aayush0325/tinychess-1m/resolve/main/model.safetensors
- Pesos solo piezas: https://huggingface.co/aayush0325/tinychess-1m/resolve/main/pieces/model.safetensors
- Pesos tras RL: https://huggingface.co/aayush0325/tinychess-1m/resolve/main/rl/model.safetensors
