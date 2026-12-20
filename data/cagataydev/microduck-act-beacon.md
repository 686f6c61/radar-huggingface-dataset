# cagataydev/microduck-act-beacon

## Resumen

MicroDuck ACT Beacon es una política de control robótico entrenada mediante aprendizaje por imitación que permite a un robot bípedo simulado (MicroDuck) acercarse a un marcador visual (rojo o azul) indicado explícitamente y detenerse orientado hacia él. Lo desarrolla el usuario de Hugging Face cagataydev y se publica bajo el pipeline `robotics` con la librería LeRobot. El modelo resuelve una tarea de navegación y posicionamiento guiada por una señal de color, con evaluación rigurosa en escenarios no vistos.

Técnicamente es una política ACT (Action Chunking with Transformers) estándar de LeRobot: un codificador de imagen ResNet-18 seguido de un transformer con objetivo de entrenamiento variacional, con 17,9 millones de parámetros entrenados desde inicialización aleatoria. El modelo no procesa lenguaje natural: recibe la consigna de color como dos valores adicionales en el vector de estado, junto con una vista RGB frontal de 128×128 y 15 ángulos articulares.

Su relevancia radica en la reproducibilidad y la evaluación controlada: el autor publica 64/64 aproximaciones exitosas y 32/32 pares completos en 32 escenas no vistas, con métricas de orientación, distancia y deriva, además de scripts de evaluación en bucle cerrado y comparativas frente a políticas SmolVLA y líneas base de control. Es un ejemplo de referencia para investigar aprendizaje por imitación en robótica simulada con MuJoCo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers): codificador de imagen ResNet-18 + transformer con objetivo variacional |
| Parametros totales | 17.940.995 (metadatos del Hub); 17.919.235 entrenados según la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control; ventana de observación de un paso, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje natural; la consigna es un valor numérico de color) |
| Licencia | MIT (código y pesos); la geometría del simulador incluida conserva CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La política sigue la implementación estándar de ACT en LeRobot 0.5.1: un codificador ResNet-18 procesa una vista RGB frontal sintética de 128×128 píxeles estabilizada, y un transformer genera trozos de acción (action chunks) con el objetivo variacional característico de ACT. Todos los pesos parten de inicialización aleatoria. El adaptador de entrada añade el color objetivo como dos valores adicionales al vector de estado, que también incluye 15 ángulos articulares y la meta. En cada decisión el modelo predice ocho comandos de velocidad a 10 Hz y ejecuta los dos primeros antes de volver a observar; la velocidad de avance se recorta a 0,36 m/s, la lateral es cero y la tasa de giro se limita a ±1,52 rad/s. Las velocidades predichas por debajo de 0,067 m/s activan una parada. La marcha VelStand congelada se ejecuta a 50 Hz y MuJoCo integra a 200 Hz.

El entrenamiento utilizó 2.048 demostraciones del dataset `cagataydev/microduck-beacon-demonstrations` y 64 episodios de validación separados, con 2.400 actualizaciones de 2.400 posibles y tamaño de lote 64, ejecutado en Hugging Face Jobs sobre una NVIDIA A100-SXM4-80GB. La selección del checkpoint se hizo por el menor error normalizado de comando en escenas de validación. Ninguna escena de test aparece en entrenamiento ni validación. Las coordenadas exactas se ocultan a las políticas aprendidas; el profesor de coordenadas que sirve de referencia sí usa verdad de terreno.

## Capacidades

- Navegación guiada por color: se acerca al marcador rojo o azul solicitado y se detiene orientado hacia él.
- Cambio de objetivo: ante la misma escena inicial con el color invertido, resuelve ambos casos (32/32 pares completos).
- Control de marcha bípeda de alto nivel: emite comandos de velocidad (avance y giro) que delega en una marcha VelStand congelada a 50 Hz.
- Percepción visual sintética: procesa una vista RGB frontal de 128×128 píxeles.
- Cumplimiento de criterios de éxito: termina erguido, orientado dentro de 0,42 rad, a una distancia de 14–30 cm y con deriva inferior a 3,5 cm en el último medio segundo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es una política de control, no un modelo de lenguaje.
- No lee instrucciones en lenguaje natural; la consigna de color llega como valor numérico en el estado.

## Casos de uso

- Investigación en aprendizaje por imitación: sirve como referencia reproducible de ACT en LeRobot, con scripts de entrenamiento (`source.tar.gz`) y evaluación en bucle cerrado (`beacon_eval.py`) para comparar variantes de política bajo las mismas condiciones.
- Evaluación de robustez ante cambio de consigna: el protocolo de pares (misma escena con color invertido) permite medir si una política condicionada por señal realmente atiende al objetivo y no a sesgos del escenario.
- Desarrollo de adaptadores de entrada para robótica simulada: el adaptador incluido (`beacon_policy.py`) muestra cómo inyectar una señal de tarea en el vector de estado de una política ACT sin modificar la arquitectura.
- Benchmark de políticas alternativas: el repositorio incluye comparativas con SmolVLA y SmolVLA Paired sobre las mismas escenas, útil para estudiar el efecto de cambios de muestreo, capas entrenables y tasas de aprendizaje.
- Docencia y divulgación en robótica: el vídeo de repetición y la reconstrucción de poses en MuJoCo permiten ilustrar el ciclo percepción-decisión-marcha en un robot bípedo simulado.
- Línea base para control clásico: las comparativas frente al profesor de coordenadas (verdad de terreno) y a líneas base de velocidad fija cuantifican la brecha entre control aprendido y control geométrico.
- Prototipado de tareas de "ir y quedarse" en simulación: la lógica de parada por umbral de velocidad (0,067 m/s) y los criterios de éxito sirven de plantilla para tareas de posicionamiento con marcadores virtuales.

## Benchmarks y rendimiento

Resultados de la model card en 32 escenas no vistas (64 ejecuciones, dos por escena con color invertido):

| Controlador | Aciertos | Pares completos | Erguido | Rango final mediano |
|---|---:|---:|---:|---:|
| ACT (este modelo) | 64/64 | 32/32 | 64/64 | 22,5 cm |
| Profesor de coordenadas (verdad de terreno) | 64/64 | 32/32 | 64/64 | 22,2 cm |
| Stop on a Dime · señal fija | 12/64 | 0/32 | 64/64 | 28,0 cm |
| VelStand · recto | 0/64 | 0/32 | 64/64 | 46,3 cm |

Comparativa entre políticas entrenadas:

| Checkpoint | Aciertos | Pares completos |
|---|---:|---:|
| ACT | 64/64 | 32/32 |
| SmolVLA | 31/64 | 7/32 |
| SmolVLA · Paired | 53/64 | 22/32 |

Los dos SmolVLA parten de los mismos pesos base; la variante Paired cambia muestreo, capas entrenables, tasas de aprendizaje, duración y semilla, por lo que la diferencia no es atribuible a un único factor. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño (17,9 millones de parámetros, repositorio de 0,1 GB) es previsible que quepa en cualquier GPU de consumo, aunque el dato no está confirmado.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una NVIDIA A100-SXM4-80GB mediante Hugging Face Jobs.
- GPU de consumo: no disponible de forma explícita; el tamaño del checkpoint sugiere compatibilidad con GPUs de consumo, sin cifras publicadas.
- Opciones de despliegue: evaluación mediante los scripts incluidos (`beacon_eval.py`) con Python 3.12 y LeRobot 0.5.1, más MuJoCo como simulador. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a una política de control).
- Latencia y throughput: no disponible; la política predice comandos a 10 Hz, ejecuta dos antes de reobservar y la marcha subyacente corre a 50 Hz, con integración del simulador a 200 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento (pares completos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MicroDuck ACT Beacon | Política ACT (imagen + estado) | 17,9 M | no aplica | 32/32 | MIT (geometría del simulador CC BY-NC-SA 4.0) | Hugging Face |
| MicroDuck SmolVLA Beacon | Política VLA (lee la frase) | no disponible | no disponible | 7/32 | no disponible | Hugging Face |
| MicroDuck SmolVLA Beacon Paired | Política VLA (lee la frase) | no disponible | no disponible | 22/32 | no disponible | Hugging Face |
| Stop on a Dime PPO | Política PPO con señal fija | no disponible | no aplica | 0/32 | no disponible | Hugging Face |

La diferencia clave es la interfaz de consigna: ACT recibe un valor numérico de color, mientras que SmolVLA lee la instrucción en lenguaje natural. En esta tarea concreta, ACT supera a ambas variantes de SmolVLA y a la línea base PPO.

## Limitaciones y advertencias

- Solo simulación: el rendimiento en robots físicos es desconocido y la model card indica explícitamente mantener el checkpoint fuera de hardware real.
- No lee lenguaje natural: la consigna de color llega como valor numérico; no hay comprensión de frases.
- Evaluación limitada al dominio de test: cambia la semilla de disposición pero mantiene el mismo modelo de cámara, dos colores y cuatro plantillas de instrucción; el rendimiento con objetos no familiares es desconocido.
- Requiere adaptador de cámara y la marcha VelStand subyacente; el cargador de políticas articulares a 50 Hz del panel espera otro formato.
- Los marcadores son virtuales y sin fuerzas de contacto.
- Riesgo de sobreajuste a la distribución sintética de observaciones RGB y a las condiciones de iluminación y proyección del simulador.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: el código y los pesos son MIT, pero la geometría del robot incluida en el simulador conserva CC BY-NC-SA 4.0, lo que limita el uso comercial de esos componentes.
- Los resultados pueden variar con la precisión numérica y las versiones de las librerías.
- El modelo tiene 5 descargas y 0 likes en el Hub; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-act-beacon
- Dataset de demostraciones: https://huggingface.co/datasets/cagataydev/microduck-beacon-demonstrations
- Colección MicroDuck VLA: https://huggingface.co/collections/cagataydev/microduck-vla-6b25d25d4f572e3dc34f0d03
- Política SmolVLA Beacon: https://huggingface.co/cagataydev/microduck-smolvla-beacon
- Política SmolVLA Beacon Paired: https://huggingface.co/cagataydev/microduck-smolvla-beacon-paired
- Política Stop on a Dime PPO: https://huggingface.co/cagataydev/microduck-079-stop-on-a-dime
- Políticas MicroDuck de Pollen Robotics: https://huggingface.co/pollen-robotics/microduck-policies
- Repositorio MicroDuck RL de Pollen Robotics: https://github.com/pollen-robotics/microduck_rl
- Vídeo de repetición: https://huggingface.co/cagataydev/microduck-act-beacon/resolve/main/replay.mp4
- Vídeo comparativo ACT frente a SmolVLA: https://huggingface.co/cagataydev/microduck-act-beacon/resolve/main/comparison.mp4
- Pesos: https://huggingface.co/cagataydev/microduck-act-beacon/resolve/main/model.safetensors
- Resultados de evaluación: https://huggingface.co/cagataydev/microduck-act-beacon/resolve/main/evaluation.json
- Ensayos de control: https://huggingface.co/cagataydev/microduck-act-beacon/resolve/main/controls.json
- Métricas de entrenamiento: https://huggingface.co/cagataydev/microduck-act-beacon/resolve/main/training.json
- Adaptador de entrada: https://huggingface.co/cagataydev/microduck-act-beacon/resolve/main/beacon_policy.py
- Evaluación en bucle cerrado: https://huggingface.co/cagataydev/microduck-act-beacon/resolve/main/beacon_eval.py
- Código de entrenamiento: https://huggingface.co/cagataydev/microduck-act-beacon/resolve/main/source.tar.gz
- Sumas de verificación: https://huggingface.co/cagataydev/microduck-act-beacon/resolve/main/SHA256SUMS
- Licencia: https://huggingface.co/cagataydev/microduck-act-beacon/resolve/main/LICENSE
- Créditos: https://huggingface.co/cagataydev/microduck-act-beacon/resolve/main/licenses/README.md
