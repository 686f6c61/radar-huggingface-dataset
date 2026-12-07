# Dev-devadath/so101-chess-act-pick-wrist-v3

## Resumen

so101-chess-act-pick-wrist-v3 es una política de control robótico entrenada con el algoritmo ACT (Action Chunking with Transformers) para un brazo robot SO-101 que juega al ajedrez sobre un tablero físico. Lo desarrolla el usuario Dev-devadath y está publicado en Hugging Face bajo licencia Apache 2.0. No es un modelo de lenguaje: es un modelo de imitación (behavior cloning) que mapea observaciones visuales y de estado a comandos de articulaciones del brazo.

La política es específica para la tarea de recoger piezas de ajedrez: recibe la imagen de una cámara montada en la muñeca del robot y un vector de estado de 6 dimensiones, y produce objetivos de articulaciones en forma de chunk de 100 acciones. Está pensada para ejecutarse con ensamblado temporal (re-predicción en cada frame con coeficiente 0,01), lo que suaviza la ejecución y mejora la robustez frente a variaciones de posición.

El modelo tiene 51.668.614 parámetros (unos 51,7 millones) y un tamaño de repositorio de 0,2 GB. Es la tercera iteración de una serie de políticas de recogida con cámara de muñeca; el autor la conserva como línea base de la versión v4, que corrige sus principales debilidades. Su relevancia es acotada: sirve como referencia reproducible para quien trabaje con el stack LeRobot y el brazo SO-101 en tareas de manipulación pick-and-place.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; produce chunks de 100 acciones) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Entradas | imagen de cámara de muñeca + estado de 6 dimensiones |
| Salidas | objetivos de articulaciones, chunk de 100 acciones |
| Libreria | lerobot (commit 5c43fa1c, 0.5.2 dev) |
| Dataset de entrenamiento | Dev-devadath/so101-chess-pick-wrist-v4 (primeras 205 episodios) |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

La arquitectura es ACT, un transformer diseñado para clonación de comportamiento que predice secuencias de acciones (chunks) en lugar de acciones individuales, lo que reduce el error acumulado y permite un control más estable. La política consume la imagen de la cámara de muñeca y un vector de estado de 6 dimensiones, y emite objetivos de articulaciones en chunks de 100 pasos. En inferencia se recomienda ensamblado temporal: re-predicción en cada frame con coeficiente 0,01, activado mediante la opción `--ensemble` del repositorio so101-chess.

El entrenamiento se realizó desde cero durante 100.000 pasos sobre 122 episodios del dataset so101-chess-pick-wrist-v4, seguido de dos fine-tunes de 30.000 pasos cada uno a medida que se añadían demostraciones, hasta cubrir las primeras 205 episodios. Los datos corresponden a la primera ronda de la tarea (d1/h1, posición inicial, rangos 1-2 completos del tablero). No se documenta uso de RLHF, DPO ni otras técnicas de alineación, algo coherente con un modelo de imitación supervisada.

## Capacidades

- Manipulación robótica pick-and-place: descender, agarrar y levantar piezas de ajedrez desde posiciones de salida sobre el tablero.
- Percepción visual limitada a la cámara de muñeca, con la que localiza la pieza objetivo en la vista.
- Control de articulaciones en chunks de 100 acciones con ensamblado temporal para suavizar la ejecución.
- Funcionamiento desde una pose de hover predefinida (IK a 8 cm sobre la pieza, mandíbulas abiertas).
- Ejecución fiable en casillas de salida con piezas vecinas alrededor.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No incorpora modo de razonamiento, visión general, audio ni otras capacidades fuera de la tarea de manipulación.

## Casos de uso

- Recogida de piezas en casillas de salida: la política está entrenada específicamente para descender, agarrar y levantar piezas situadas en los rangos 1-2 desde la posición inicial, con vecinos alrededor, lo que la hace adecuada para automatizar la fase de captura en un montaje de ajedrez robótico.
- Línea base reproducible para investigación en imitación: al ser la versión de referencia de la serie, permite comparar mejoras de la v4 y de futuras iteraciones bajo el mismo stack LeRobot y el mismo conjunto de demostraciones.
- Validación de pipelines de entrenamiento ACT: sirve para verificar que el flujo de entrenamiento desde cero más fine-tunes incrementales produce políticas ejecutables en hardware real.
- Pruebas de ensamblado temporal: útil para evaluar el efecto del coeficiente 0,01 y la re-predicción por frame en la suavidad y estabilidad del movimiento del brazo SO-101.
- Docencia y demostraciones de robótica de imitación: su tamaño reducido (51,7 M de parámetros, 0,2 GB) y su licencia permisiva facilitan su uso en entornos académicos y talleres con hardware de bajo coste.
- Integración en el repositorio so101-chess: se descarga y ejecuta con los comandos documentados (`hf download` y `chess/play.py --ensemble --skill 3`), lo que permite incorporarla a pruebas de regresión del sistema completo de juego.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta una evaluación cualitativa: mejor que las versiones v1 y v2 en las casillas de salida con vecinos alrededor, y débil en el centro del tablero y sobre piezas colocadas por el propio brazo (desviadas 10-20 mm del centro), por falta de demostraciones en esas situaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros y pesos safetensors de 0,2 GB, la huella en memoria es muy reducida y cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no se especifican; cualquier GPU con soporte para PyTorch y LeRobot es suficiente. Una RTX 4090 o superior no aporta ventaja significativa frente a tarjetas más modestas para este tamaño.
- Cabe en GPU de consumo: sí, con amplio margen, dado el reducido número de parámetros.
- Opciones de despliegue: LeRobot (commit 5c43fa1c, 0.5.2 dev) y el repositorio so101-chess; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. La ejecución requiere re-predicción en cada frame con ensamblado temporal, lo que condiciona los requisitos de tiempo real del bucle de control.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| so101-chess-act-pick-wrist-v3 | 51,7 M | chunk de 100 acciones | Pick de piezas de ajedrez, cámara de muñeca | Apache 2.0 | Hugging Face |
| so101-chess-act-pick-wrist-v4 | no disponible | no disponible | Pick de piezas de ajedrez, versión corregida | no disponible | Hugging Face (dataset referenciado) |
| Versiones v1 y v2 de la serie | no disponible | no disponible | Pick de piezas de ajedrez | no disponible | no disponible |

La comparativa se limita a las iteraciones de la propia serie, ya que no se dispone de datos de modelos alternativos comparables en la información proporcionada. El autor recomienda v4 sobre v3 para uso general, reservando v3 como línea base.

## Limitaciones y advertencias

- Cobertura espacial limitada: funciona bien en las casillas de salida con vecinos, pero es débil en el centro del tablero y sobre piezas colocadas por el propio brazo con desviación de 10-20 mm, por ausencia de demostraciones en esas zonas.
- Dependencia estricta de la pose inicial: solo opera desde un hover IK a 8 cm sobre la pieza con las mandíbulas abiertas; desde otra pose no produce resultados útiles.
- Dependencia del hardware: espera las mismas almohadillas de mandíbula en la vista de la cámara de muñeca; cambios en la herramienta o en la cámara invalidan la política.
- Sin capacidades de lenguaje ni razonamiento: no debe evaluarse como modelo conversacional ni usarse para tareas fuera de la manipulación entrenada.
- Riesgo de fallo por distribución fuera de entrenamiento: al ser clonación de comportamiento pura, generaliza mal ante posiciones, iluminación o piezas no vistas durante el entrenamiento.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías sobre el rendimiento en entornos distintos del montaje so101-chess.
- Versión superada: el propio autor indica que debe usarse v4 para trabajo real, lo que desaconseja desplegar v3 en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dev-devadath/so101-chess-act-pick-wrist-v3
- Repositorio so101-chess: https://github.com/Dev-devadath/so101-chess
- Dataset de entrenamiento: https://huggingface.co/datasets/Dev-devadath/so101-chess-pick-wrist-v4
- LeRobot: https://github.com/huggingface/lerobot
