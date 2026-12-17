# gmjelle/voltorb-flip-reader

## Resumen

Voltorb Flip reader es un par de redes neuronales convolucionales ligeras desarrolladas por gmjelle para alimentar un solucionador del minijuego Voltorb Flip de Pokémon. El repositorio contiene dos modelos independientes: un detector de esquinas del tablero (`voltorb-board.json`) y un lector de dígitos de las pistas (`voltorb-digits.json`), ambos con pesos cuantizados a int8 y pensados para ejecutarse íntegramente en el navegador del usuario.

El modelo resuelve un problema muy acotado de visión por computador: a partir de una foto o captura de pantalla de un tablero de Voltorb Flip, localiza las cuatro esquinas del tablero y clasifica los dígitos de las pistas (0-9) que aparecen en las filas y columnas. Con aproximadamente 90.000 pesos el detector de esquinas y unos 49.000 pesos el lector de dígitos, es un ejemplo de modelo de producción extremadamente compacto, con licencia Apache 2.0 y sin dependencias de infraestructura pesada.

Su relevancia radica en el enfoque de despliegue: modelos de menos de 150.000 parámetros en total, cuantizados a int8 con una escala por tensor y serializados en JSON, lo que permite inferencia en cliente sin GPU ni servidor. No es un modelo de lenguaje ni un modelo fundacional, sino un pipeline de visión especializado con un ciclo de reentrenamiento continuo a partir de las subidas de usuarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos CNN independientes: detector de esquinas (entrada 128×128 RGB, salida cuatro mapas de calor 32×32 con soft-argmax) y lector de dígitos (conv 16 → conv 32 → conv 64 → 64 → 10 sobre ventana 24×20 en escala de grises) |
| Parametros totales | ~90.000 (detector de esquinas) + ~49.000 (lector de dígitos) ≈ 139.000 en total |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de visión) |
| Tipos de cuantizacion | int8 con una escala por tensor (`int8 × scale`) |
| Idiomas soportados | no disponible (no aplica; entrada de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON con diccionario `{name: [scale, base64 int8]}`; nombres y formas siguen los módulos de PyTorch en `corner.py` y `cnn.py` |

## Arquitectura y entrenamiento

El detector de esquinas (`voltorb-board.json`) recibe una imagen en color de 128×128 píxeles con letterboxing y produce cuatro mapas de calor de 32×32, uno por esquina, sobre los que aplica soft-argmax para obtener coordenadas continuas. El lector de dígitos (`voltorb-digits.json`) recibe una ventana de 24×20 píxeles en escala de grises centrada en una pista y devuelve una distribución de probabilidad sobre los dígitos 0-9 mediante una pila convolucional de 16, 32 y 64 canales seguida de una capa densa de 64 unidades y una salida de 10 clases.

Ambas redes se entrenaron sobre el dataset `gmjelle/voltorb-flip`, compuesto por subidas de usuarios con las esquinas del tablero y las pistas anotadas, más fotos sintéticas generadas a partir de esas mismas subidas para aumentar la variabilidad de condiciones de captura. El autor indica que ambos modelos se reentrenan a medida que llegan nuevas subidas y que una nueva versión solo se publica si supera a la versión en producción en número de tableros etiquetados a mano leídos correctamente. No se documentan en la información disponible detalles sobre número de tokens, composición exacta del dataset, ni uso de RLHF o DPO (no aplica en un modelo de visión de esta naturaleza).

## Capacidades

- Detección de las cuatro esquinas de un tablero de Voltorb Flip en fotos o capturas de pantalla, con salida en coordenadas continuas mediante soft-argmax.
- Clasificación de dígitos 0-9 en ventanas de 24×20 píxeles en escala de grises correspondientes a las pistas de filas y columnas.
- Ejecución en navegador: los pesos en JSON con int8 y escala por tensor están diseñados para inferencia en cliente sin servidor.
- Pipeline de dos etapas: primero localización del tablero, después lectura de pistas sobre las regiones detectadas.
- Reentrenamiento continuo a partir de subidas de usuarios con validación contra tableros etiquetados a mano.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, capacidades multilingües ni modo de razonamiento extendido.

## Casos de uso

- Solucionador de Voltorb Flip en el navegador: el par de redes alimenta la aplicación del autor (vandevliet.me/voltorb-flip-solver), donde el usuario sube una foto del tablero y obtiene las pistas leídas para calcular la jugada óptima. La inferencia en cliente evita enviar imágenes a un servidor.
- Asistente de juego en movilidad: un jugador hace una foto de la pantalla de Nintendo DS o de un emulador y el modelo localiza el tablero y lee las pistas sin necesidad de introducirlas a mano.
- Digitalización de tableros para análisis: investigadores o aficionados que quieran estudiar partidas de Voltorb Flip pueden extraer automáticamente el estado del tablero desde capturas para construir datasets o estadísticas.
- Prueba de concepto de visión en el navegador: el repositorio sirve como ejemplo reproducible de cómo desplegar dos CNN de menos de 150.000 parámetros en int8 con JSON y base64, sin runtime de GPU ni servidor.
- Base para modelos similares de lectura de tableros: la arquitectura de detector de esquinas con soft-argmax más lector de dígitos por ventana es reutilizable para otros juegos de rejilla con pistas numéricas.
- Integración en extensiones o userscripts: al ser pesos JSON pequeños y con licencia Apache 2.0, se pueden empaquetar en una extensión de navegador que lea tableros directamente desde la página del emulador.
- Validación de pipelines de anotación: el ciclo de reentrenamiento con subidas de usuarios y comparación contra tableros etiquetados a mano sirve como referencia para diseñar flujos de mejora continua de modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que las puntuaciones por versión se publican en la sección "Model updates" del blog del autor (https://vandevliet.me/voltorb-flip-solver/), pero no se incluyen cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos (≈139.000 parámetros en int8, más escalas), por lo que cabe en cualquier dispositivo con unos pocos megabytes de memoria disponible.
- GPU recomendadas: no se requiere GPU; el modelo está diseñado para ejecutarse en CPU, incluido el navegador.
- Cabe en cualquier GPU consumer y en dispositivos sin GPU (móviles, portátiles, navegador).
- Opciones de despliegue: inferencia en navegador con los pesos JSON cargados desde el repositorio; el código de entrenamiento (`corner.py` y `cnn.py`) está en PyTorch, por lo que también se puede ejecutar en Python con PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de visión de este tamaño).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (detección de esquinas de tableros de juego y lectura de dígitos en ventanas pequeñas) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Dominio muy restringido: solo está entrenado para tableros de Voltorb Flip; no generaliza a otros juegos, tableros ni tipos de dígitos.
- Dependencia de la calidad de la imagen: el detector de esquinas asume una foto o captura con el tablero visible y letterboxeado a 128×128; condiciones de iluminación, perspectiva o recortes severos pueden degradar la localización.
- El lector de dígitos opera sobre ventanas de 24×20 en escala de grises, por lo que depende de que el detector de esquinas haya localizado correctamente el tablero y de que las pistas estén dentro de esas ventanas.
- Riesgo de alucinación en clasificación: al ser un clasificador de 10 clases, siempre devuelve una probabilidad sobre 0-9 aunque la ventana no contenga un dígito; no se documenta un mecanismo de rechazo.
- Sin datos de sesgo ni de evaluación por subgrupos: no hay información sobre sesgos conocidos ni sobre el rendimiento en distintos dispositivos o resoluciones.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero no se documentan garantías ni soporte del autor.
- Ciclo de reentrenamiento continuo: las versiones se actualizan a medida que llegan subidas, por lo que el comportamiento puede cambiar entre versiones; conviene fijar una versión concreta en producción.
- No es un modelo de lenguaje: no soporta texto, tool calling ni razonamiento; cualquier uso fuera de la lectura de tableros de Voltorb Flip queda fuera de su ámbito.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gmjelle/voltorb-flip-reader
- Dataset de entrenamiento: https://huggingface.co/datasets/gmjelle/voltorb-flip
- Blog del autor con el solucionador y la sección "Model updates": https://vandevliet.me/voltorb-flip-solver/
