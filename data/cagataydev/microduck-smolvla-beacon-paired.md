# cagataydev/microduck-smolvla-beacon-paired

## Resumen

MicroDuck · SmolVLA · Paired Beacon es una política de imitación para robótica desarrollada por el usuario cagataydev, un fine-tune del modelo base lerobot/smolvla_base de LeRobot. Su tarea es llevar a un robot caminante simulado (MicroDuck) hasta un marcador virtual del color solicitado mediante una instrucción corta en inglés, y detenerse orientado hacia él. La política recibe una imagen RGB sintética de 128 × 128, 15 ángulos articulares y la frase de tarea, y predice comandos de velocidad a 10 Hz.

El modelo tiene 450.046.176 parámetros totales, de los cuales 180.503.712 se entrenaron en este fine-tune. Se entrenó con 2.048 demostraciones en MuJoCo y se evaluó en 32 escenas no vistas, con dos ejecuciones por escena (color invertido): obtuvo 53/64 aproximaciones correctas y 22/32 pares completos. Es relevante como ejemplo de condicionamiento por lenguaje en políticas VLA pequeñas y de evaluación rigurosa de seguimiento de instrucciones en robótica simulada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action), política de imitación sobre lerobot/smolvla_base |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | inglés (instrucciones cortas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |
| Parametros entrenados en este fine-tune | 180.503.712 |
| Frecuencia de control | 10 Hz (predice 8 comandos, ejecuta los 2 primeros) |
| Entrada | imagen RGB 128 × 128, 15 ángulos articulares, frase de tarea |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint oficial lerobot/smolvla_base, inicializado desde el commit 5e8d12a6e2975b0e5e5fce7c8caf47c371d257b6. La red recibe la frase de tarea a través de su tokenizador, sin ninguna señal numérica de objetivo. En este segundo fine-tune se actualizaron también el conector visual y las capas de lenguaje 8 a 14. Doce de las 32 filas de cada batch usan pares con imágenes e ruido de flujo inicial idénticos pero instrucciones distintas, para forzar la dependencia de la instrucción.

El entrenamiento usó 2.048 demostraciones del dataset cagataydev/microduck-beacon-demonstrations y 64 episodios de validación separados, durante 1.600 de 1.600 actualizaciones con batch 32, en Hugging Face Jobs sobre una NVIDIA H200 con LeRobot 0.5.1. La selección de checkpoint se hizo por el menor error normalizado de comando en escenas de validación; ninguna escena de test aparece en entrenamiento ni validación. El adaptador predice ocho comandos de velocidad a 10 Hz y ejecuta los dos primeros antes de volver a observar; la velocidad frontal se limita a 0,36 m/s, la lateral es cero y la tasa de giro se acota a ±1,52 rad/s. Velocidades predichas por debajo de 0,067 m/s disparan una parada. La marcha VelStand congelada de pollen-robotics/microduck-policies corre a 50 Hz y MuJoCo integra a 200 Hz.

## Capacidades

- Navegación robótica simulada: aproximarse a un marcador virtual y detenerse orientado hacia él.
- Condicionamiento por lenguaje natural: interpreta instrucciones cortas en inglés para seleccionar el color objetivo (rojo o azul).
- Control de un robot caminante simulado en MuJoCo mediante comandos de velocidad (frontal y giro).
- Política de imitación entrenada con demostraciones, sin refuerzo.
- Evaluación reproducible con scripts incluidos (beacon_language.py, evaluation.json, controls.json).
- Capacidad limitada de generalización a paráfrasis: con frases no vistas bajó a 26/64 aproximaciones y 6/32 pares completos.
- No soporta tool calling, agentes, visión general ni otras capacidades de un LLM convencional.

## Casos de uso

- Investigación en políticas VLA pequeñas: sirve como referencia reproducible para estudiar cómo el condicionamiento por lenguaje afecta a la selección de objetivos en robótica simulada.
- Evaluación de seguimiento de instrucciones: el protocolo de pares (misma escena con color invertido) permite medir si la política realmente usa la instrucción o elige siempre el mismo lado.
- Benchmark de baselines en robótica simulada: los controles incluidos (coordinate teacher, Stop on a Dime, VelStand) permiten comparar políticas condicionadas por lenguaje frente a controladores con señales fijas.
- Estudio de sensibilidad a paráfrasis: el script beacon_language.py permite repetir pruebas con plantillas de instrucción nuevas y medir la degradación.
- Desarrollo de pipelines de imitación con LeRobot: el repositorio incluye configuración, métricas de entrenamiento y código de evaluación reutilizable para otros fine-tunes de smolvla_base.
- Docencia y prototipado en robótica: el modelo y su evaluación completa (vídeo, JSON de ensayos, comparativa con ACT) son un ejemplo cerrado de extremo a extremo para enseñar VLA en simulación.

## Benchmarks y rendimiento

Resultados de evaluación en 32 escenas no vistas, dos ejecuciones por escena con color invertido:

| Controlador | Aciertos | Pares completos | Erguido | Rango final mediano |
|---|---:|---:|---:|---:|
| SmolVLA · Paired (este modelo) | 53/64 | 22/32 | 64/64 | 22,8 cm |
| Coordinate teacher (ground truth) | 64/64 | 32/32 | 64/64 | 22,2 cm |
| Stop on a Dime · señal fija | 12/64 | 0/32 | 64/64 | 28,0 cm |
| VelStand · recto | 0/64 | 0/32 | 64/64 | 46,3 cm |

Comparativa entre políticas entrenadas:

| Checkpoint | Aciertos | Pares completos |
|---|---:|---:|
| ACT | 64/64 | 32/32 |
| SmolVLA | 31/64 | 7/32 |
| SmolVLA · Paired | 53/64 | 22/32 |

Prueba de paráfrasis (mismas 32 escenas, cuatro plantillas sustituidas por frases no vistas): 26/64 aproximaciones y 6/32 pares completos.

Criterios de éxito por ejecución: terminar erguido, orientado al marcador correcto dentro de 0,42 rad, con rango de 14 a 30 cm, deriva inferior a 3,5 cm en el último medio segundo y centro del tronco a al menos 11,5 cm de ambos marcadores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 450 M de parámetros en safetensors (repo de 1,2 GB) cabe holgadamente en GPU de consumo.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en NVIDIA H200.
- Cabe en GPU de consumo: sí, por tamaño de pesos, aunque la información no da cifras de VRAM medidas.
- Opciones de despliegue: librería LeRobot (0.5.1 en entrenamiento); el repositorio incluye scripts de evaluación con MuJoCo y la marcha VelStand de pollen-robotics/microduck-policies.
- Latencia y throughput: no disponibles; el control opera a 10 Hz y la marcha a 50 Hz, con integración MuJoCo a 200 Hz.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (pares completos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolVLA · Paired (este) | 450 M | no disponible | 22/32 | Apache 2.0 | Hugging Face |
| SmolVLA (fine-tune previo) | 450 M | no disponible | 7/32 | Apache 2.0 | Hugging Face |
| ACT (microduck-act-beacon) | no disponible | no disponible | 32/32 | no disponible | Hugging Face |
| lerobot/smolvla_base (base) | no disponible | no disponible | no evaluado en esta tarea | no disponible | Hugging Face |

La comparativa entre los dos SmolVLA no permite atribuir la mejora a un único cambio: el run paired modifica muestreo, capas entrenables, tasas de aprendizaje, duración y semilla.

## Limitaciones y advertencias

- Checkpoint experimental: una política que elija siempre el mismo lado puede aprobar un ensayo por escena sin seguir el color solicitado; hay que leer con cuidado la métrica de pares completos.
- Solo simulación: no hay evidencia de transferencia a robot físico.
- Sensibilidad a la formulación: con paráfrasis no vistas el rendimiento cae de 53/64 a 26/64 aproximaciones y de 22/32 a 6/32 pares.
- Sesgo de datos: entrenado con 2.048 demostraciones y solo dos colores objetivo; no se documenta generalización a otros marcadores o instrucciones más complejas.
- Coordenadas exactas retenidas: las políticas aprendidas no reciben la posición del objetivo, solo la imagen y la frase.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la información no detalla condiciones adicionales del dataset ni de la marcha VelStand.
- Resultados dependientes de precisión numérica y versiones de librerías, según el autor.
- Idiomas: instrucciones únicamente en inglés; no hay soporte multilingüe documentado.
- Riesgo de alucinación en el sentido de LLM: no aplica; el riesgo es de selección errónea de objetivo o parada incorrecta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-smolvla-beacon-paired
- Dataset de demostraciones: https://huggingface.co/datasets/cagataydev/microduck-beacon-demonstrations
- Modelo base: https://huggingface.co/lerobot/smolvla_base/tree/5e8d12a6e2975b0e5e5fce7c8caf47c371d257b6
- Colección MicroDuck VLA: https://huggingface.co/collections/cagataydev/microduck-vla-6b25d25d4f572e3dc34f0d03
- Checkpoint ACT comparable: https://huggingface.co/cagataydev/microduck-act-beacon
- Checkpoint SmolVLA previo: https://huggingface.co/cagataydev/microduck-smolvla-beacon
- Baseline PPO Stop on a Dime: https://huggingface.co/cagataydev/microduck-079-stop-on-a-dime
- Marcha VelStand: https://huggingface.co/pollen-robotics/microduck-policies
- Vídeo de reproducción: https://huggingface.co/cagataydev/microduck-smolvla-beacon-paired/resolve/main/replay.mp4
- Comparativa ACT y SmolVLA: https://huggingface.co/cagataydev/microduck-smolvla-beacon-paired/resolve/main/comparison.mp4
- Ensayos de evaluación: https://huggingface.co/cagataydev/microduck-smolvla-beacon-paired/resolve/main/evaluation.json
- Ensayos de control: https://huggingface.co/cagataydev/microduck-smolvla-beacon-paired/resolve/main/controls.json
- Métricas de entrenamiento: https://huggingface.co/cagataydev/microduck-smolvla-beacon-paired/resolve/main/training.json
- Prompts de paráfrasis: https://huggingface.co/cagataydev/microduck-smolvla-beacon-paired/resolve/main/paraphrases/prompts.json
- Resultados de paráfrasis: https://huggingface.co/cagataydev/microduck-smolvla-beacon-paired/resolve/main/paraphrases/evaluation.json
- Código de prueba de lenguaje: https://huggingface.co/cagataydev/microduck-smolvla-beacon-paired/resolve/main/beacon_language.py
