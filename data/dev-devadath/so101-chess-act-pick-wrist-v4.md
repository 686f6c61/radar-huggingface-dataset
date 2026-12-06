# Dev-devadath/so101-chess-act-pick-wrist-v4

## Resumen

so101-chess-act-pick-wrist-v4 es una política de robótica entrenada con el algoritmo ACT (Action Chunking Transformer) para un brazo robótico SO-101 que juega al ajedrez sobre un tablero físico. Lo desarrolla el usuario Dev-devadath y resuelve una tarea muy concreta: coger piezas de ajedrez de sus casillas mediante una cámara de muñeca y un estado articular de 6 dimensiones. No es un modelo de lenguaje ni un modelo multimodal generalista, sino un checkpoint de control motor entrenado por imitación.

El modelo se presenta como la política de recogida (pick) actual del proyecto so101-chess, afinada a partir de una versión anterior (v3) sobre 247 episodios del dataset propio so101-chess-pick-wrist-v4, con 30.000 pasos de entrenamiento y una tasa de aprendizaje de 1e-5. Su relevancia es acotada pero práctica: documenta con transparencia un caso real de manipulación robótica de precisión con resultados medidos (13 recogidas, 9 al primer intento) y con limitaciones explícitas.

Con 51.668.614 parámetros y un tamaño de repositorio de 0,2 GB, es un modelo ligero pensado para ejecutarse en el bucle de control de un robot físico, no para inferencia en servidor. Su interés para desarrolladores e investigadores está en el enfoque de chunking de acciones con ensamblado temporal y en la honestidad de sus métricas de éxito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de cámara de muñeca y estado de 6 dimensiones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; modelo de robótica) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

La política se basa en ACT, un transformer que predice trozos de acciones (chunks) de longitud 100 en lugar de una acción por paso, lo que reduce el error de acumulación y suaviza el control. La entrada combina la imagen de la cámara de muñeca y el estado articular de 6 dimensiones; la salida son objetivos articulares. En ejecución se recomienda ensamblado temporal: re-predecir en cada fotograma con un coeficiente de 0,01, activado con la opción `--ensemble` del proyecto so101-chess.

El entrenamiento parte de la versión v3 y se afina sobre los 247 episodios del dataset Dev-devadath/so101-chess-pick-wrist-v4 durante 30.000 pasos con lr 1e-5. Se construyó con lerobot en el commit `5c43fa1c` (0.5.2 dev). El autor documenta un intento de reentrenamiento con ángulos articulares relativos al inicio de cada recogida, pensado para forzar el apuntado visual, que empeoró el resultado (1 acierto de 5) y no se publicó.

## Capacidades

- Control motor de precisión para una tarea de pick-and-place sobre un tablero de ajedrez: descender, agarrar y levantar piezas.
- Percepción visual desde cámara de muñeca combinada con estado propioceptivo de 6 dimensiones.
- Predicción de chunks de acción de longitud 100 con ensamblado temporal para suavizar la ejecución.
- Recogida de piezas que el propio brazo ha colocado previamente.
- Recuperación mediante reintentos desde una posición de hover desplazada unos milímetros.
- No soporta tool calling, función calling, agentes, razonamiento multi-paso ni capacidades multilingües: es una política de control, no un modelo generativo de texto.

## Casos de uso

- Automatización de partidas de ajedrez con brazo SO-101: la política ejecuta la fase de recogida de piezas dentro del pipeline so101-chess, que gestiona el hover por cinemática inversa a 8 cm y delega en el modelo el descenso, agarre y elevación.
- Demostración de aprendizaje por imitación en robótica de bajo coste: sirve como referencia reproducible de un flujo lerobot completo (dataset, entrenamiento ACT, evaluación en robot real) para laboratorios y aficionados.
- Investigación en ensamblado temporal de acciones: el checkpoint permite estudiar el efecto del coeficiente de ensemble (0,01) y de la frecuencia de re-predicción sobre la tasa de éxito en agarres.
- Benchmark de manipulación de precisión subcentimétrica: útil para comparar estrategias de apuntado visual frente a control posicional fijo en tareas donde la pieza puede estar unos milímetros desplazada.
- Base para afinar políticas de pick en otros dominios de tablero: al estar entrenada sobre una vista de muñeca con almohadillas de garra concretas, puede servir de inicialización para tareas similares de recogida de objetos pequeños.
- Docencia y divulgación: el modelo y su model card documentan de forma explícita fallos y reintentos, lo que lo convierte en un caso práctico para enseñar evaluación honesta de políticas robóticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados en la información disponible. El autor reporta una evaluación cualitativa en una partida registrada:

| Metrica | Resultado |
|---|---|
| Recogidas totales en partida registrada | 13 |
| Agarres al primer intento | 9 |
| Agarres tras reintento desde hover desplazado | 3 |
| Recogidas abandonadas | 1 |
| Casillas problematicas | e2, d2, e4 (aciertos irregulares) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors y un repositorio de 0,2 GB, el modelo cabe holgadamente en cualquier GPU de consumo actual.
- GPU recomendadas: no disponible; por tamaño, una GPU de consumo moderna es suficiente, aunque la latencia del bucle de control depende también de la cámara y del robot.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con varios GB de VRAM; el cuello de botella real es la latencia del lazo de control, no la memoria.
- Opciones de despliegue: lerobot (commit `5c43fa1c`, 0.5.2 dev) con el script `chess/play.py` del repositorio so101-chess y la opción `--ensemble`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros checkpoints ACT para SO-101 ni métricas comparables de políticas de pick sobre tablero de ajedrez.

## Limitaciones y advertencias

- Las casillas e2, d2 y e4 son irregulares: la política va casi siempre a la misma pose por casilla en lugar de apuntar a la pieza, de modo que un desplazamiento de pocos milímetros decide el resultado.
- Solo funciona desde la pose de inicio prevista: hover por cinemática inversa a 8 cm sobre la pieza con las mordazas abiertas; desde otra pose inicial no hace nada útil.
- Espera las mismas almohadillas de garra en la vista de muñeca; cambiarlas invalida la política.
- El reentrenamiento con ángulos relativos al inicio empeoró el rendimiento (1 agarre de 5) y no se publicó, lo que indica fragilidad del enfoque de apuntado.
- Riesgo de alucinación no aplica en el sentido de texto, pero sí existe riesgo de acciones erróneas en producción: el sistema so101-chess mitiga con reintentos desde un inicio desplazado y evitando abrir con el peón de e.
- Licencia apache-2.0: permite uso comercial y modificaciones con atribución; conviene revisar las dependencias de lerobot y del proyecto so101-chess.
- Sin datos de sesgos, idiomas ni cuantización porque no aplican a este tipo de modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dev-devadath/so101-chess-act-pick-wrist-v4
- Dataset: https://huggingface.co/datasets/Dev-devadath/so101-chess-pick-wrist-v4
- Repositorio del proyecto: https://github.com/Dev-devadath/so101-chess
- Librería lerobot: no disponible en la información proporcionada
