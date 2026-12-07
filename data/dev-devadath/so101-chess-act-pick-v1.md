# Dev-devadath/so101-chess-act-pick-v1

## Resumen

so101-chess-act-pick-v1 es una política de robótica basada en ACT (Action Chunking Transformer) entrenada para que un brazo robótico SO-101 realice la tarea de coger piezas de ajedrez sobre un tablero físico. Lo desarrolla el usuario Dev-devadath y se distribuye a través de Hugging Face con licencia Apache 2.0, empaquetado en formato lerobot con pesos safetensors de aproximadamente 51,7 millones de parámetros.

El modelo resuelve una subtarea concreta dentro de un sistema mayor de ajedrez robótico: el *pick* o agarre de una pieza. Recibe como entrada las imágenes de dos cámaras (muñeca y cenital) junto con un estado de 6 dimensiones, y produce como salida objetivos articulares en forma de *chunk* de 100 acciones que se ejecutan en bucle abierto. Se entrenó desde cero sobre el dataset so101-chess-pick-v1 durante 100.000 pasos con los valores por defecto de ACT en lerobot.

Es relevante como ejemplo de política de manipulación de bajo coste y código abierto para brazos SO-101, aunque el propio autor advierte de que solo funciona correctamente sobre un tablero casi vacío y falla en partidas reales. Ha quedado superado por políticas posteriores que usan únicamente la vista de muñeca.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) con backbone ResNet-18 |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de imitación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado lerobot) |

## Arquitectura y entrenamiento

La arquitectura es ACT, un transformer de *action chunking* que predice secuencias de acciones en lugar de pasos individuales. El modelo usa un backbone visual ResNet-18 para procesar dos cámaras (muñeca y cenital) y combina esa información con un estado de 6 dimensiones. La salida es un *chunk* de 100 acciones articulares que se reproducen en bucle abierto, con `n_action_steps` fijado en 100.

El entrenamiento se realizó desde cero sobre el dataset Dev-devadath/so101-chess-pick-v1, con 100.000 pasos, tamaño de lote 8, learning rate 1e-5, precisión mixta (amp) y los valores por defecto de ACT en lerobot. Se ejecutó en una GPU RTX 4000 SFF Ada, con una pérdida que descendió de 6,8 a 0,025. El modelo se construyó con lerobot en el commit `5c43fa1c` (versión 0.5.2 dev).

## Capacidades

- Manipulación robótica de tipo *pick*: descender, agarrar y levantar piezas de ajedrez.
- Entrada multimodal: dos cámaras (muñeca y cenital) más estado de 6 dimensiones.
- Salida de objetivos articulares en *chunks* de 100 acciones ejecutadas en bucle abierto.
- Funciona sobre un tablero casi vacío con piezas de rangos 1 a 5.
- No soporta *tool calling*, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- Requiere una pose inicial concreta: *hover* de cinemática inversa a 8 cm sobre la pieza con las mordazas abiertas.

## Casos de uso

- Demostración de agarre de piezas en un tablero casi vacío: el modelo ejecuta el ciclo descender-agarrar-levantar sobre piezas de rangos 1 a 5 con una tasa de éxito de 10 de 10 en el primer intento.
- Investigación en imitación robótica: sirve como referencia de entrenamiento ACT desde cero con lerobot para quienes replican el *pipeline*.
- Prototipado de sistemas de ajedrez robótico: se integra en el *setup* so101-chess como habilidad de agarre dentro de un sistema mayor.
- Evaluación de políticas con múltiples cámaras: útil para estudiar cómo la vista cenital y la de muñeca contribuyen al agarre (y sus sesgos).
- Base para *fine-tuning*: al estar entrenado desde cero y con licencia Apache 2.0, puede servir de punto de partida para políticas de agarre más robustas.
- Docencia en robótica de manipulación: ejemplo reproducible de entrenamiento y despliegue con SO-101 y lerobot.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Exito en primer intento (tablero casi vacío, rangos 1-5) | 10 de 10 |
| Tiempo por agarre | 3,3-4,1 s |
| Exito en partida real (piezas negras en filas 7-8) | falla; los agarres se desplazan ~media casilla hacia el brazo |
| Perdida de entrenamiento | 6,8 -> 0,025 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 M de parámetros y backbone ResNet-18, la huella es reducida y cabe en GPU de consumo.
- GPU de entrenamiento usada: RTX 4000 SFF Ada.
- GPU recomendadas: cualquier GPU de consumo moderna es suficiente para inferencia; para entrenamiento se usó una RTX 4000 SFF Ada.
- Cabe en GPU de consumo: sí, por el tamaño del modelo.
- Opciones de despliegue: lerobot (librería nativa, comando `chess/play.py`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y *throughput*: tiempo de agarre de 3,3-4,1 s por pieza; no se publican más métricas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| so101-chess-act-pick-v1 | 51,7 M | no aplica | 10/10 en tablero casi vacío; falla en partida real | Apache 2.0 | Hugging Face |
| Políticas posteriores *wrist-only* del mismo autor | no disponible | no aplica | superan a esta según el autor | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Falla en partidas reales: con las piezas negras en las filas 7-8, los agarres se desplazan aproximadamente media casilla hacia el brazo.
- Solo funciona desde una pose inicial concreta (hover de 8 cm con mordazas abiertas); no es útil desde otra pose.
- Espera las mismas almohadillas de mordaza en la vista de muñeca que en el entrenamiento.
- Ejecución en bucle abierto con *chunk* de 100 acciones, sin corrección visual durante la ejecución.
- Entrenado solo sobre tablero casi vacío; no ha visto un tablero completo.
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento ni multilingües.
- Riesgo de alucinación: no aplica en el sentido habitual, pero sí hay riesgo de generalización errónea fuera de la distribución de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías de rendimiento en producción.
- Superseded por las políticas *wrist-only* del mismo autor; se recomienda usar aquellas para nuevos desarrollos.

## Enlaces

- Hugging Face: https://huggingface.co/Dev-devadath/so101-chess-act-pick-v1
- Dataset: https://huggingface.co/datasets/Dev-devadath/so101-chess-pick-v1
- Repositorio del proyecto: https://github.com/Dev-devadath/so101-chess
