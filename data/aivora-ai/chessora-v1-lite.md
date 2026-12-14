# aivora-ai/chessora-v1-lite

## Resumen

Chessora V1 Lite es una red neuronal de política y valor para ajedrez desarrollada por aivora-ai. Dada una posición, el modelo puntúa movimientos candidatos (cabezal de política) y predice logits de victoria, tablas o derrota (cabezal de valor). No es un modelo de lenguaje ni un transformer: es una red convolucional residual personalizada (`ChessNet`) pensada para integrarse en el proyecto Chess-Engine, que se encarga de la legalidad de los movimientos y puede añadir búsqueda por encima de la red.

El modelo se distribuye como un único checkpoint en Safetensors (`chess-model5.safetensors`) de aproximadamente 0,1 GB, con la configuración de arquitectura embebida en los metadatos del archivo. La entrada son 18 planos que codifican piezas, turno, derechos de enroque y casilla de captura al paso; la salida de política son logits sobre las clases de movimiento del modelo, que deben restringirse siempre a movimientos legales.

Es relevante como pieza de infraestructura para experimentación en IA de juegos: ofrece un motor de evaluación entrenado con licencia MIT, formato de pesos abierto y una integración mínima vía Python, sin dependencia de la librería Transformers. No se han publicado resultados de fuerza de juego ni de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional residual personalizada (`ChessNet`) con adaptador de política |
| Parametros totales | 50,1 millones segun la model card; 25.470.280 segun los metadatos del Hub (dato contradictorio) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de 18 planos por posición) |
| Tipos de cuantizacion | no disponible (solo se publican pesos Safetensors; no se documentan variantes GGUF, INT8 ni FP16) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Safetensors (`chess-model5.safetensors`), con `model_config` en metadatos |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional residual (`ChessNet`) con dos cabezales: uno de política, que emite logits sobre las clases de movimiento definidas por el modelo, y otro de valor, que emite tres logits (victoria, tablas, derrota). La representación de entrada usa 18 planos que codifican la posición de las piezas, el lado al que le toca mover, los derechos de enroque y la casilla de captura al paso. La configuración de la red se guarda como JSON en los metadatos del checkpoint, de modo que la instancia se reconstruye con `ChessNet(**model_config)`.

No se documentan en la información disponible el volumen de tokens o posiciones de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de refuerzo, destilación o ajuste fino supervisado. Tampoco se describen innovaciones como decodificación especulativa o atención lineal, que no aplican a este tipo de red. La única indicación operativa es que la selección de movimiento debe restringirse a movimientos legales y que la fuerza de juego depende de la profundidad de búsqueda y del control de tiempo del motor que envuelve a la red.

## Capacidades

- Evaluación de posiciones de ajedrez mediante un cabezal de valor con tres clases (victoria, tablas, derrota).
- Puntuación de movimientos candidatos mediante un cabezal de política sobre las clases de movimiento del modelo.
- Integración con búsqueda: el proyecto Chess-Engine permite añadir búsqueda sobre la red (el ejemplo de la model card usa `depth=3`).
- Gestión de legalidad delegada al motor anfitrión: el modelo no genera movimientos legales por sí mismo.
- Codificación completa de reglas relevantes en la entrada: turno, enroques y captura al paso.
- Ejecución en CPU o GPU mediante selección automática de dispositivo (`get_device("auto")`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso en lenguaje natural, visión, audio ni capacidades multilingües.

## Casos de uso

- Análisis de posiciones en herramientas de ajedrez: cargar el checkpoint con Safetensors y `ChessNet`, evaluar la posición con el cabezal de valor y ordenar movimientos legales por logit de política para mostrar las mejores opciones al usuario.
- Motor de ajedrez local con búsqueda: usar `choose_move` con una profundidad configurable (por ejemplo, 3) para generar movimientos en partidas contra humano o entre motores, ajustando profundidad y tiempo según el hardware.
- Generación de datasets etiquetados: recorrer posiciones de partidas y almacenar la distribución de política y los logits de valor como etiquetas para entrenar o destilar otros modelos.
- Evaluación comparativa de motores: emplear el cabezal de valor como función de evaluación independiente para contrastar decisiones de otros motores sobre un conjunto fijo de posiciones.
- Aplicaciones educativas: explicar por qué un movimiento es preferible mostrando la diferencia de logits entre movimientos legales y la predicción de resultado de la posición.
- Prototipado de investigación en IA de juegos: sustituir o combinar la red con búsquedas tipo MCTS o alfa-beta para estudiar el efecto de la profundidad y de la función de evaluación en la fuerza de juego.
- Integración en pipelines de análisis por lotes: procesar grandes volúmenes de posiciones en GPU con un modelo de 50 millones de parámetros y un checkpoint de 0,1 GB, sin dependencias de la librería Transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se reclama ninguna calificación Elo ni resultado de benchmark verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada: muy reducida; con 50,1 millones de parámetros en FP32 el checkpoint ocupa aproximadamente 0,2 GB y en FP16 alrededor de 0,1 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU moderna (RTX 3060 en adelante, A100, H100) es suficiente. La latencia vendrá dominada por la búsqueda, no por la red.
- GPU consumer: sí, cabe en tarjetas de gama baja y en CPU.
- Opciones de despliegue: carga directa con `safetensors` y PyTorch a través del proyecto Chess-Engine; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La model card señala que la fuerza de juego depende de la profundidad de búsqueda, el control de tiempo y la evaluación del motor anfitrión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chessora V1 Lite | 50,1 M (model card) / 25,47 M (metadatos Hub) | no aplica | CNN residual política-valor | MIT | Hugging Face, Safetensors |
| Leela Chess Zero (redes) | variable segun red | no aplica | CNN residual con MCTS | GPL y otras segun componente | Descarga publica, formato propio |
| Stockfish NNUE | del orden de decenas de millones | no aplica | red neuronal eficiente con alfa-beta | GPLv3 | Codigo abierto y binarios |
| Maia Chess | variable segun version | no aplica | CNN orientada a juego humano | AGPL y otras segun version | Publica |

No se dispone de datos de rendimiento comparables para Chessora V1 Lite, por lo que la comparación se limita a enfoque, licencia y disponibilidad.

## Limitaciones y advertencias

- No se reclama ni se ha verificado de forma independiente ninguna calificación Elo; la fuerza real de juego es desconocida.
- El rendimiento depende críticamente de la profundidad de búsqueda, el control de tiempo y la evaluación del motor anfitrión.
- Los logits de política no son movimientos de ajedrez: deben filtrarse siempre contra los movimientos legales de la posición.
- Existe una discrepancia entre los parámetros declarados en la model card (50,1 millones) y los metadatos del Hub (25.470.280); conviene verificar el checkpoint antes de usarlo en producción.
- No se documentan sesgos de entrenamiento, composición del dataset ni procedencia de los datos, lo que dificulta auditar el comportamiento del modelo.
- No es un modelo de lenguaje: no admite instrucciones en lenguaje natural, tool calling ni razonamiento multi-paso.
- La licencia del repositorio es MIT, pero la model card advierte de que deben revisarse los términos del proyecto y del dataset antes de redistribuir un paquete combinado o los datos de entrenamiento.
- El pipeline del Hub está etiquetado como `any-to-any` y la tarea personalizada como `other`, lo que puede provocar expectativas incorrectas sobre su uso con la librería Transformers; no dispone de widget de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aivora-ai/chessora-v1-lite
- Checkpoint: https://huggingface.co/aivora-ai/chessora-v1-lite/blob/main/chess-model5.safetensors
- Proyecto Chess-Engine: no disponible (referenciado en la model card sin URL)
- Paper, blog o demo: no disponible
