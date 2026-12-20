# cagataydev/microduck-smolvla-beacon

## Resumen

MicroDuck · SmolVLA Beacon es un checkpoint de política robótica de visión-lenguaje-acción (VLA) publicado por el usuario cagataydev, obtenido mediante fine-tuning de `lerobot/smolvla_base` sobre un conjunto de 2.048 demostraciones sintéticas en simulación MuJoCo. La tarea que resuelve es concreta: un robot bípedo caminante (MicroDuck) debe aproximarse a un marcador virtual identificado por color y detenerse orientado hacia él, recibiendo la instrucción en inglés como frase corta. El modelo cuenta con 450.046.176 parámetros totales, de los cuales se entrenaron 99.880.992 (el experto de acciones y la proyección de estado), y se distribuye en formato safetensors bajo licencia Apache 2.0.

Su relevancia radica en que evalúa una capacidad difícil en políticas VLA pequeñas: el cambio de objetivo condicionado por lenguaje. Cada una de las 32 escenas no vistas se ejecuta dos veces desde el mismo estado inicial invirtiendo el color solicitado, de modo que solo se considera éxito completo si ambas ejecuciones acaban correctamente. El checkpoint obtiene 31/64 aproximaciones y 7/32 pares completos, frente a 64/64 y 32/32 de un profesor basado en coordenadas reales y 0/32 de dos líneas base con consigna fija. El propio autor lo etiqueta como checkpoint experimental y advierte de que una política que siempre elija el mismo lado puede aprobar un ensayo por escena sin seguir realmente el color pedido.

Se trata, por tanto, de un modelo de investigación en simulación, no de un controlador listo para hardware físico: requiere un adaptador de cámara, una marcha subyacente (VelStand de Pollen Robotics) y un pipeline de inferencia específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política VLA SmolVLA de LeRobot (experto de acciones sobre representación visión-lenguaje; base `lerobot/smolvla_base`) |
| Parametros totales | 450.046.176 |
| Parametros activos | No aplica (no es MoE); 99.880.992 parámetros entrenados en el fine-tuning |
| Longitud de contexto | No disponible (la entrada es una frase corta en inglés más observación visual y estado) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (instrucciones cortas); no se documentan otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`); repositorio de 1,2 GB |

## Arquitectura y entrenamiento

El modelo parte de la política oficial SmolVLA de LeRobot, inicializada desde `smolvla_base` (commit `5e8d12a6e2975b0e5e5fce7c8caf47c371d257b6`). La red recibe la frase de tarea a través de su tokenizador, sin ninguna señal numérica de objetivo: el color solicitado llega únicamente como texto. En cada decisión, la entrada consiste en una vista RGB frontal estabilizada de 128 × 128 píxeles, 15 ángulos articulares y el objetivo textual; las coordenadas exactas se ocultan a las políticas aprendidas. El adaptador predice ocho comandos de velocidad a 10 Hz y ejecuta los dos primeros antes de volver a observar. La velocidad frontal se limita a 0,36 m/s, la lateral es cero y la velocidad de guiñada queda acotada a ±1,52 rad/s; las velocidades predichas por debajo de 0,067 m/s disparan una parada. La marcha VelStand congelada se ejecuta a 50 Hz y MuJoCo integra la simulación a 200 Hz.

El fine-tuning actualiza el experto de acciones y la proyección de estado, con 1.800 de 1.800 actualizaciones seleccionadas y tamaño de lote 32, sobre 2.048 demostraciones y 64 episodios de validación separados. El cómputo se realizó con Hugging Face Jobs sobre NVIDIA H200 y LeRobot 0.5.1. La selección del checkpoint usa el menor error de comando normalizado en escenas de validación, y ninguna escena de test aparece en los datos de entrenamiento o validación. Existe una variante hermana, `microduck-smolvla-beacon-paired`, que parte de los mismos pesos base pero cambia muestreo, capas entrenables, tasas de aprendizaje, duración de entrenamiento y semilla; el autor señala que la comparación entre ambas no permite atribuir la diferencia a un solo cambio.

## Capacidades

- Control robótico bípedo en simulación: aproximación a un marcador virtual y parada orientada hacia él.
- Condicionamiento por lenguaje natural: interpreta una frase corta en inglés para seleccionar el marcador solicitado (color).
- Cambio de objetivo entre episodios: la misma política se evalúa con el color invertido desde el mismo estado inicial.
- Fusión de observación visual y estado propioceptivo: imagen RGB frontal de 128 × 128 más 15 ángulos articulares.
- Salida de comandos de velocidad a 10 Hz (ocho comandos predichos, dos ejecutados por ciclo).
- No dispone de tool calling, function calling, modo de razonamiento explícito, capacidades de audio ni generación de texto libre.
- Capacidad multilingüe no disponible: solo se documenta inglés para la instrucción.

## Casos de uso

- Investigación en políticas VLA condicionadas por lenguaje: el checkpoint sirve como referencia reproducible para medir si una política pequeña (450 M de parámetros) puede seguir instrucciones de objetivo en lugar de memorizar una trayectoria fija, gracias al protocolo de pares con color invertido.
- Estudio de sesgo de lado: al ejecutar cada escena dos veces con el objetivo cambiado, se puede detectar si el modelo elige siempre el mismo marcador; útil para diseñar métricas de evaluación más estrictas en robótica simulada.
- Línea base para comparar arquitecturas: el autor compara ACT (cue numérico) y SmolVLA (frase) sobre el mismo caminante; el checkpoint sirve para reproducir esa comparativa con `beacon_eval.py`.
- Desarrollo de adaptadores de observación: el repositorio incluye `beacon_policy.py` como adaptador de entrada, útil como plantilla para conectar cámaras sintéticas o reales a políticas LeRobot.
- Docencia y divulgación en robótica: el replay en MuJoCo con vista de poses articulares y vista RGB sintética permite explicar el bucle percepción-decisión-acción con un caso acotado de 3,8 segundos por segmento.
- Pruebas de integración de pipelines LeRobot: el modelo ejercita la carga de safetensors, el procesador original de SmolVLA y la evaluación en bucle cerrado con una marcha fija, lo que resulta útil para validar versiones de la librería (0.5.1) y su reproducibilidad.

## Benchmarks y rendimiento

Evaluación en 32 escenas no vistas, cada una ejecutada dos veces con el color solicitado invertido. Un par completo exige dos éxitos; cada ejecución debe terminar erguida, orientada al marcador correcto con un error inferior a 0,42 rad, a una distancia de 14–30 cm y con menos de 3,5 cm de deriva en el último medio segundo. El centro del tronco debe mantenerse a al menos 11,5 cm de ambos marcadores.

| Controlador | Aciertos | Pares completos | Erguido | Distancia final mediana |
| --- | ---: | ---: | ---: | ---: |
| SmolVLA (este checkpoint) | 31/64 | 7/32 | 64/64 | 23,6 cm |
| Profesor por coordenadas (ground truth) | 64/64 | 32/32 | 64/64 | 22,2 cm |
| Stop on a Dime · consigna fija | 12/64 | 0/32 | 64/64 | 28,0 cm |
| VelStand · recto | 0/64 | 0/32 | 64/64 | 46,3 cm |

Comparación entre políticas entrenadas sobre el mismo caminante:

| Checkpoint | Aciertos | Pares completos |
| --- | ---: | ---: |
| ACT (`microduck-act-beacon`, cue numérico de color) | 64/64 | 32/32 |
| SmolVLA (este checkpoint) | 31/64 | 7/32 |
| SmolVLA · Paired (`microduck-smolvla-beacon-paired`) | 53/64 | 22/32 |

Las líneas base con consigna fija no reciben el color solicitado: Stop on a Dime PPO recibe 0,19 m/s hacia delante durante 2,2 s y VelStand recto recibe 0,32 m/s durante 1,5 s, tras lo cual ambas pasan a velocidad cero. Sus resultados miden éxito incidental.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; con 450 M de parámetros en safetensors (repositorio de 1,2 GB), la inferencia en precisión nativa debería caber holgadamente en GPUs de consumo, pero no se publican mediciones.
- GPU recomendadas: no disponibles. El entrenamiento se realizó en NVIDIA H200 mediante Hugging Face Jobs; no se documentan requisitos de inferencia.
- GPU de consumo: no se confirma compatibilidad ni modelo concreto; el autor no publica pruebas en RTX 4090 u otras.
- Opciones de despliegue: el flujo documentado es LeRobot 0.5.1 con Python 3.12, ejecutando `python beacon_eval.py smolvla --checkpoint . --output local-evaluation` tras instalar `requirements.txt`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. Se conocen las frecuencias del bucle (decisiones a 10 Hz, marcha a 50 Hz, integración MuJoCo a 200 Hz), pero no tiempos medidos de inferencia.
- Requiere además un adaptador de cámara, la marcha VelStand de Pollen Robotics descargada desde un repositorio fijado y el procesador original de SmolVLA.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento en la tarea | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| MicroDuck · SmolVLA Beacon | 450.046.176 totales (99.880.992 entrenados) | Frase corta en inglés + RGB 128×128 + 15 ángulos | 31/64 aciertos, 7/32 pares | Apache 2.0 | Hugging Face, 4 descargas |
| MicroDuck · SmolVLA Beacon Paired | Misma base SmolVLA | Igual | 53/64 aciertos, 22/32 pares | No disponible en la información | Hugging Face |
| MicroDuck · ACT Beacon | No disponible | Cue numérico de color + observación | 64/64 aciertos, 32/32 pares | No disponible en la información | Hugging Face |
| `lerobot/smolvla_base` | Base del fine-tuning | Instrucción en lenguaje natural + visión | No evaluado en esta tarea | No disponible en la información | Hugging Face |

## Limitaciones y advertencias

- Checkpoint experimental: el autor advierte explícitamente de que una política que siempre elija el mismo lado puede aprobar un ensayo por escena sin seguir el color solicitado; el dato relevante es 7/32 pares completos, no 31/64 aciertos.
- Solo simulación: el modelo no debe usarse en hardware físico. El cargador de políticas articulares a 50 Hz del panel espera un formato distinto.
- Dependencias obligatorias: necesita adaptador de cámara y la marcha subyacente VelStand; sin ellas no controla nada.
- Entrada restringida: una única vista RGB de 128 × 128 píxeles y una frase corta en inglés; no se documenta soporte multilingüe.
- Coordenadas ocultas: las políticas aprendidas no reciben la posición exacta de los marcadores, lo que limita la precisión frente al profesor por coordenadas (23,6 cm frente a 22,2 cm de distancia final mediana).
- Marcadores virtuales sin fuerzas de contacto: los postes del entorno son virtuales, por lo que el modelo no ha aprendido interacción física con ellos.
- Reproducibilidad: los resultados pueden variar según la precisión numérica y las versiones de las librerías.
- Sesgos: no se documentan sesgos de otro tipo; el sesgo de lado es el riesgo principal identificado por el autor.
- Licencia: Apache 2.0 para los pesos modificados, con créditos a Pollen Robotics (geometría) y Rhoban (datos de servos); conviene revisar `licenses/README.md` antes de un uso comercial.
- Riesgo de alucinación en el sentido habitual de modelos de lenguaje: no aplica, pero sí existe el riesgo de que la política ignore la instrucción de color y ejecute una trayectoria memorizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-smolvla-beacon
- Pesos: https://huggingface.co/cagataydev/microduck-smolvla-beacon/resolve/main/model.safetensors
- Dataset de demostraciones: https://huggingface.co/datasets/cagataydev/microduck-beacon-demonstrations
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Colección MicroDuck VLA: https://huggingface.co/collections/cagataydev/microduck-vla-6b25d25d4f572e3dc34f0d03
- Variante emparejada: https://huggingface.co/cagataydev/microduck-smolvla-beacon-paired
- Checkpoint ACT: https://huggingface.co/cagataydev/microduck-act-beacon
- Línea base Stop on a Dime PPO: https://huggingface.co/cagataydev/microduck-079-stop-on-a-dime
- Políticas MicroDuck de Pollen Robotics: https://huggingface.co/pollen-robotics/microduck-policies
- Replay en vídeo: https://huggingface.co/cagataydev/microduck-smolvla-beacon/resolve/main/replay.mp4
- Comparativa ACT frente a SmolVLA: https://huggingface.co/cagataydev/microduck-smolvla-beacon/resolve/main/comparison.mp4
- Evaluación completa: https://huggingface.co/cagataydev/microduck-smolvla-beacon/resolve/main/evaluation.json
- Ensayos de control: https://huggingface.co/cagataydev/microduck-smolvla-beacon/resolve/main/controls.json
- Métricas de entrenamiento: https://huggingface.co/cagataydev/microduck-smolvla-beacon/resolve/main/training.json
- Adaptador de entrada: https://huggingface.co/cagataydev/microduck-smolvla-beacon/resolve/main/beacon_policy.py
- Evaluación en bucle cerrado: https://huggingface.co/cagataydev/microduck-smolvla-beacon/resolve/main/beacon_eval.py
- Código de entrenamiento: https://huggingface.co/cagataydev/microduck-smolvla-beacon/resolve/main/source.tar.gz
- Sumas de verificación: https://huggingface.co/cagataydev/microduck-smolvla-beacon/resolve/main/SHA256SUMS
- Créditos y licencias: https://huggingface.co/cagataydev/microduck-smolvla-beacon/resolve/main/licenses/README.md
