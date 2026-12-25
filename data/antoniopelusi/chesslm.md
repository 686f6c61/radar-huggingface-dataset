# antoniopelusi/chesSLM

## Resumen

PlyGPT (publicado como `antoniopelusi/chesSLM`) es un modelo de lenguaje decoder-only de aproximadamente 101 millones de parámetros entrenado desde cero para jugar al ajedrez. Lo desarrolla el usuario de Hugging Face antoniopelusi y su idea central es tratar cada movimiento (ply) como un token: el modelo predice el siguiente movimiento de una partida escrita en notación algebraica estándar, con un token por jugada.

El modelo se entrenó en dos fases sobre el conjunto de datos `antoniopelusi/plygpt-dataset`, primero con todas las partidas y después con partidas de jugadores de 2500 ELO o más. En tiempo de juego aplica una máscara de legalidad mediante `python-chess` y habla el protocolo UCI, por lo que puede usarse como motor en cualquier interfaz de ajedrez compatible. Con los ajustes por defecto (temperatura 0 y opción Assist activada) alcanza aproximadamente 1800 ELO frente a Stockfish; sin la búsqueda auxiliar, unos 1500 ELO.

Es relevante porque demuestra que un modelo de lenguaje pequeño, con un vocabulario restringido al dominio y entrenamiento específico, puede comportarse como un motor de ajedrez razonable sin necesidad de arquitecturas de búsqueda tradicionales, y con un tamaño de pesos de unos 0,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con RoPE y Pre-LayerNorm |
| Parametros totales | 101.307.136 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 704 movimientos (plies) |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | No disponible (el dominio es notacion algebraica de ajedrez y UCI) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y `vocab.json` |

## Arquitectura y entrenamiento

PlyGPT es un transformer decoder-only de 10 capas, dimensión oculta de 896 y 14 cabezas de atención de tamaño 64. Usa activación GELU en la capa feed-forward con dimensión 4 × hidden size, normalización Pre-LayerNorm, codificación posicional rotatoria (RoPE) y embeddings de entrada y salida compartidos (tied). El vocabulario contiene un token por movimiento más los tokens especiales `<pad>` (id 0) y `<bos>` (id 1), y la ventana de contexto es de 704 movimientos.

El entrenamiento se realizó en dos etapas sobre el dataset `antoniopelusi/plygpt-dataset`: una primera etapa con todas las partidas y una segunda de ajuste con partidas entre jugadores de 2500 ELO o superior. En inferencia, una máscara de legalidad generada con `python-chess` garantiza que los movimientos propuestos cumplan las reglas, y una búsqueda determinista pequeña de 3 plies más capturas (solo material) descarta movimientos que pierdan material o permitan mate, controlable mediante la opción `Assist` (0 o 1, por defecto 1). El nivel de juego se midió con partidas de CuteChess de 1000 encuentros contra Stockfish 19 limitado a un ELO cercano al del motor, con profundidad fija de 8 y una incertidumbre de aproximadamente ±20 ELO.

## Capacidades

- Generación de movimientos de ajedrez en notación algebraica estándar, un token por movimiento.
- Juego como motor UCI, integrable en interfaces compatibles con UCI como CuteChess.
- Garantía de legalidad de movimientos mediante máscara externa con `python-chess`.
- Búsqueda determinista auxiliar (3 plies más capturas) para evitar pérdida de material y mates permitidos.
- Dos modos de juego: con asistencia (Assist 1) y sin asistencia (Assist 0).
- No se documentan capacidades generales de lenguaje natural, tool calling, agentes, visión ni audio; el dominio es exclusivamente el ajedrez.

## Casos de uso

- Motor de ajedrez para análisis y práctica: integrar `plygpt.py` como motor UCI en CuteChess u otras interfaces para jugar contra un oponente de nivel intermedio (en torno a 1500-1800 ELO), con la ventaja de un peso de solo 0,4 GB.
- Entrenamiento y experimentación en modelado de lenguaje sobre dominios cerrados: sirve como caso de estudio reproducible, con código y registro de entrenamiento completos en GitHub, para probar pipelines de tokenización por eventos discretos.
- Investigación educativa en IA y ajedrez: permite comparar un enfoque puramente de modelado de secuencias frente a motores con búsqueda, midiendo el impacto de la asistencia en el ELO obtenido.
- Prototipos de bots de ajedrez en servidores o aplicaciones: al ser un modelo pequeño y determinista (temperatura 0), resulta adecuado para entornos con recursos limitados que necesitan movimientos legales y razonables.
- Evaluación de estrategias de post-procesado: la combinación de máscara de legalidad y búsqueda heurística de material es un ejemplo práctico de cómo imponer restricciones simbólicas sobre la salida de un modelo de lenguaje.
- Benchmarking de motores de bajo ELO: permite generar partidas controladas contra motores limitados a ELO similar, útil para evaluar pipelines de torneos automáticos y protocolos UCI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única medida reportada en la model card es el nivel de juego estimado en enfrentamientos de CuteChess: aproximadamente 1800 ELO con los ajustes por defecto (temperatura 0, Assist 1) y unos 1500 ELO con el modelo solo (temperatura 0, Assist 0), con una incertidumbre de ±20 ELO, sobre 1000 partidas contra Stockfish 19 limitado a un ELO cercano y profundidad fija de 8.

## Requisitos de hardware

- VRAM para inferencia en precisión de los pesos publicados (safetensors): aproximadamente 0,4 GB de pesos más el contexto de 704 movimientos, por lo que caben holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU moderna con al menos 2-4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090, A100, H100); el modelo no necesita GPUs de gama alta.
- Cabe en GPU consumer y también en CPU para partidas con tiempos por jugada moderados.
- Opciones de despliegue: el repositorio de GitHub incluye `plygpt.py` como motor UCI; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del hardware y de la búsqueda auxiliar de 3 plies más capturas.

## Comparativa con modelos similares

No hay información proporcionada sobre modelos comparables de la misma categoría (modelos de lenguaje dedicados al ajedrez) ni sobre sus parámetros, contexto, rendimiento o licencia.

| Modelo | Parametros | Contexto | ELO/rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PlyGPT (`chesSLM`) | 101.307.136 | 704 plies | ~1800 ELO (Assist 1), ~1500 ELO (Assist 0) | Apache 2.0 | Hugging Face y GitHub |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo está restringido al dominio del ajedrez y a la notación algebraica estándar; no es un modelo de lenguaje general.
- Los movimientos deben filtrarse con una máscara de legalidad externa (`python-chess`) para garantizar reglas; la salida del modelo por sí sola puede producir jugadas ilegales si no se aplica dicha máscara.
- El nivel de juego depende de la búsqueda auxiliar: sin `Assist`, el ELO estimado baja a en torno a 1500.
- El ELO se midió frente a Stockfish 19 limitado y con profundidad fija de 8, por lo que no es directamente comparable con medidas de otros motores o condiciones.
- La ventana de contexto está limitada a 704 movimientos, lo que puede afectar a partidas muy largas.
- No se documentan datos de sesgo, riesgo de alucinación en el sentido lingüístico habitual, ni capacidades multilingües; el modelo no está pensado para generar texto fuera del dominio.
- Licencia Apache 2.0, permisiva para uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento (`plygpt-dataset`) por si existieran restricciones adicionales no reflejadas en la model card.
- Las descargas indicadas en el Hub son 0 y los likes 3, lo que sugiere un modelo reciente y poco validado por la comunidad; conviene realizar pruebas propias antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/antoniopelusi/chesSLM
- Dataset: https://huggingface.co/datasets/antoniopelusi/plygpt-dataset
- Repositorio GitHub: https://github.com/antoniopelusi/plygpt
- safetensors: https://github.com/huggingface/safetensors
