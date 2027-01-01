# chrisluo5311/wonderduck-walk-flat-v2

## Resumen

Wonder Duck Walk Flat v2 es una política de aprendizaje por refuerzo para la locomoción bípeda del robot WonderDuck de Hiwonder, un pequeno robot con forma de pato de dos patas. La desarrolla chrisluo5311 y continúa el entrenamiento de la versión v1 (de la iteración 5.099 a la 11.999) en simulación mediante PPO con rsl_rl. Se distribuye como grafo ONNX autocontenido (`policy.onnx`) con normalización de observaciones integrada: entrada `obs` de forma `[1, 61]` y salida `actions` de forma `[1, 14]`.

El modelo resuelve el seguimiento de comandos de velocidad en el plano: avance, retroceso, desplazamiento lateral y giro. Frente a v1 mejora de forma marcada el ajuste a la velocidad comandada a bajas velocidades (por ejemplo, del 39% al 99% con un comando de 0,10 m/s hacia delante), eleva más los pies (17,4 mm de media frente a 10,9 mm) y reduce las caídas del 5,0% al 2,5% en la evaluación de 80 episodios. Es relevante para quien necesite una política de locomoción lista para simulación en MuJoCo/mjlab o como punto de partida para entrenamientos posteriores, aunque el propio autor advierte que no se ha probado en un robot físico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MLP de perceptrón multicapa 512-256-128 con activación ELU (política de RL, no un LLM) |
| Parámetros totales | No disponible (configuración de red 512-256-128; el fichero incluye actor y crítica en el checkpoint) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (observación de 61 valores por paso; control a 50 Hz) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (salida de acciones motoras) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`policy.onnx`) para inferencia; PyTorch (`checkpoints/model_11999.pt`) para reanudar entrenamiento |

## Arquitectura y entrenamiento

La política es una red MLP de tres capas (512-256-128) con activación ELU que mapea una observación de 61 dimensiones a 14 acciones motoras a 50 Hz. Se entrenó con PPO implementado en rsl_rl, con una pérdida de simetría izquierda-derecha, en la tarea `Mjlab-Velocity-Flat-Wonderduck` del repositorio `Hiwonder/wonderduck_rl` (commit `df35901`). El simulador es MuJoCo Warp a través de mjlab 1.3.0, con 4.096 entornos paralelos.

El entrenamiento partió del checkpoint `model_5099.pt` de Wonder Duck Walk v1 y avanzó 6.900 iteraciones (numeradas de 5.100 a 11.999), lo que supone 678.297.600 pasos de entorno sin contar los de v1, en unas 7,5 horas sobre una única NVIDIA GeForce RTX 3080 de 20 GB con semilla 42. Los comandos de entrenamiento cubrieron ±0,4 m/s en avance/retroceso, ±0,3 m/s en lateral y ±1,0 rad/s en giro. Entre las iteraciones 6.000 y 12.000 se incrementaron gradualmente los costes de refinamiento, como los relativos a objetivos articulares abruptos y pasos bajos.

## Capacidades

- Seguimiento de comandos de velocidad en plano: avance, retroceso, desplazamiento lateral y giro con velocidades angulares y lineales dentro de los rangos entrenados.
- Locomoción bípeda estable sobre terreno plano con empujes aleatorios, fricción y masa variables y ruido en sensores.
- Marcha con mayor elevación de pie (17,4 mm de media) y mayor avance por paso (79 mm) que la versión anterior.
- Inferencia autocontenida: el grafo ONNX incorpora la normalización de observaciones.
- Capacidad de reanudación del entrenamiento gracias al checkpoint completo (actor, crítica, optimizador) y al fichero `agent.yaml` con los hiperparámetros de PPO y red.
- No dispone de capacidades de texto, visión, tool calling, agentes ni multilingüismo; su uso es exclusivamente motor.

## Casos de uso

- Control de locomoción en simulación: ejecutar `policy.onnx` en un entorno MuJoCo Warp/mjlab con la observación de 61 valores del robot WonderDuck para validar comportamientos de marcha antes de transferirlos a hardware.
- Base para entrenamientos posteriores: reanudar desde `model_11999.pt` con `agent.yaml` para especializar la política en terrenos con obstáculos, como hace la variante Mat Sill v1.
- Evaluación comparativa de políticas: utilizar la política como referencia en pruebas de seguimiento de velocidad y estabilidad frente a v1 y a la política teacher de locomoción.
- Aprendizaje e investigación en RL: estudiar el efecto de los costes de refinamiento incremental en la calidad de la marcha usando los registros y curvas de entrenamiento incluidos.
- Integración en pipelines de robótica simulada: exportar el grafo ONNX a un runtime compatible (onnxruntime) dentro de un bucle de control a 50 Hz.
- Generación de demostraciones y material didáctico: reproducir el vídeo `replay.mp4` para ilustrar comandos de avance, giro y lateral en un entorno controlado.

## Benchmarks y rendimiento

Puntuación media de recompensa total por episodio de 20 segundos en el entorno de entrenamiento, con empujes aleatorios, fricción y masa variables y ruido en sensores, sin ruido de exploración. ± es un error estándar.

| Métrica | v1 | v2 | Teacher de marcha |
|---|---|---|---|
| Puntuación, 80 episodios | 139,0 ± 4,2 | 171,2 ± 2,3 | 180,7 ± 2,6 |
| Caídas, 80 episodios | 5,0% | 2,5% | 2,5% |
| Puntuación, 240 episodios | No medido | 170,1 ± 1,4 | 182,9 ± 1,2 |

Porcentaje de velocidad alcanzada respecto al comando (12 patos simulados por comando, sin empujes, media sobre 8 s tras 2 s de arranque; errores estándar de 1 a 5 puntos; ninguna caída):

| Comando | v1 | v2 | Teacher de marcha |
|---|---|---|---|
| Avance 0,10 m/s | 39% | 99% | 96% |
| Avance 0,15 m/s | 53% | 89% | 95% |
| Avance 0,20 m/s | 56% | 74% | 85% |
| Avance 0,30 m/s | 57% | 55% | 76% |
| Retroceso 0,15 m/s | 62% | 91% | 105% |
| Izquierda 0,10 m/s | 50% | 92% | 84% |
| Izquierda 0,20 m/s | 44% | 69% | 86% |
| Derecha 0,20 m/s | 47% | 68% | 82% |
| Giro izquierda 0,5 rad/s | 83% | 96% | 103% |
| Giro izquierda 1,0 rad/s | 85% | 98% | 103% |
| Giro derecha 1,0 rad/s | 85% | 97% | 102% |

Marcha en plano para comandos de avance de 0,12 a 0,18 m/s:

| Métrica | v1 | v2 | Teacher de marcha |
|---|---|---|---|
| Elevación media del pie | 10,9 mm | 17,4 mm | 16,9 mm |
| Avance del pie por paso | 46 mm | 79 mm | 73 mm |

Pruebas fuera de distribución (esteras finas y umbrales de puerta; 40 ensayos por celda, porcentaje pasado / caído / atascado, comando de avance de 0,12 a 0,18 m/s):

| Obstáculo | v1 | v2 | Teacher de marcha |
|---|---|---|---|
| Plano | 100 / 0 / 0 | 100 / 0 / 0 | 100 / 0 / 0 |
| Estera de 4 mm | 60 / 0 / 40 | 90 / 0 / 10 | 92 / 0 / 8 |
| Estera de 6 mm | 48 / 0 / 52 | 72 / 0 / 28 | 92 / 0 / 8 |
| Umbral de 5 mm de alto y 3 cm de ancho | 68 / 0 / 32 | 78 / 0 / 22 | 95 / 0 / 5 |
| Umbral de 10 mm de alto y 3 cm de ancho | 2 / 0 / 98 | 50 / 0 / 50 | 85 / 2 / 12 |
| Umbral de 15 mm de alto y 3 cm de ancho | 8 / 0 / 92 | 12 / 68 / 20 | 55 / 38 / 8 |
| Umbral de 20 mm de alto y 3 cm de ancho | 0 / 5 / 95 | 5 / 88 / 8 | 2 / 92 / 5 |
| Umbral de 5 mm de alto y 10 cm de ancho | 68 / 0 / 32 | 82 / 0 / 18 | 98 / 0 / 2 |
| Umbral de 10 mm de alto y 10 cm de ancho | 0 / 0 / 100 | 45 / 0 / 55 | 85 / 2 / 12 |
| Umbral de 15 mm de alto y 10 cm de ancho | 8 / 0 / 92 | 2 / 88 / 10 | 42 / 48 / 10 |
| Umbral de 20 mm de alto y 10 cm de ancho | 0 / 5 / 95 | 0 / 92 / 8 | 5 / 95 / 0 |

Los valores son porcentajes redondeados y con 40 ensayos el intervalo de confianza del 95% llega a aproximadamente ±15 puntos.

## Requisitos de hardware

- Inferencia en CPU o GPU: el grafo ONNX es muy ligero (MLP de 512-256-128, observación de 61 valores y 14 acciones), por lo que cabe en cualquier hardware con onnxruntime; no se publican requisitos específicos de VRAM.
- Entrenamiento completo: una NVIDIA GeForce RTX 3080 de 20 GB durante unas 7,5 horas con 4.096 entornos paralelos.
- Cabe en GPU de consumo: sí, el propio entrenamiento se realizó sobre una RTX 3080; no se publican cifras para otras GPU.
- Despliegue: onnxruntime para la política exportada; para reanudar entrenamiento, PyTorch con el checkpoint `model_11999.pt` y rsl_rl en mjlab 1.3.0.
- Latencia y throughput: control a 50 Hz; no se publican latencias de inferencia medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / observación | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wonder Duck Walk Flat v2 | Política MLP 512-256-128, PPO | Observación de 61 valores | Puntuación 171,2 ± 2,3; caídas 2,5% | Apache-2.0 | Hugging Face (`chrisluo5311/wonderduck-walk-flat-v2`) |
| Wonder Duck Walk v1 | Política MLP, PPO | No disponible | Puntuación 139,0 ± 4,2; caídas 5,0% | No disponible (mismo autor) | Hugging Face (`chrisluo5311/wonderduck-walk-v1`) |
| Walking teacher | Política de profesor incluida en el código | No disponible | Puntuación 180,7 ± 2,6; caídas 2,5% | No disponible | Repositorio `Hiwonder/wonderduck_rl` (`teachers/walking.onnx`) |
| Wonder Duck Walk Mat Sill v1 | Política derivada de v2 para obstáculos | No disponible | No disponible | No disponible | Hugging Face (`chrisluo5311/wonderduck-walk-mat-sill-v1`) |

## Limitaciones y advertencias

- Solo simulación: el autor declara que la política no se ha probado en un robot físico; cualquier uso en hardware requiere validación y calibración propias.
- Entrenada exclusivamente en plano: fuera de distribución presenta caídas elevadas ante umbrales altos (por ejemplo, 88% de caídas con umbral de 20 mm en v2 frente a un comportamiento de atasco en v1).
- Rendimiento desigual por comando: alcanza solo el 55% de la velocidad comandada en avance a 0,30 m/s y el 68-69% en desplazamientos laterales de 0,20 m/s.
- Queda unos 13 puntos de puntuación por debajo del teacher de marcha, con más atascos en esteras y umbrales.
- Los rangos de comandos entrenados son ±0,4 m/s en avance/retroceso, ±0,3 m/s en lateral y ±1,0 rad/s en giro; fuera de ellos el comportamiento no está garantizado.
- Las mediciones con 40 ensayos tienen intervalos de confianza de hasta ±15 puntos, por lo que las diferencias pequeñas en las pruebas de obstáculos deben interpretarse con cautela.
- No hay datos sobre sesgos ni alucinación porque no es un modelo de lenguaje; no ofrece capacidades de texto, visión ni razonamiento simbólico.
- Licencia Apache-2.0, que permite uso comercial con atribución; conviene revisar las condiciones del código de entrenamiento (`Hiwonder/wonderduck_rl`) por separado.

## Enlaces

- Hugging Face: https://huggingface.co/chrisluo5311/wonderduck-walk-flat-v2
- Política ONNX: https://huggingface.co/chrisluo5311/wonderduck-walk-flat-v2/resolve/main/policy.onnx
- Vídeo de demostración: https://huggingface.co/chrisluo5311/wonderduck-walk-flat-v2/resolve/main/replay.mp4
- Versión anterior: https://huggingface.co/chrisluo5311/wonderduck-walk-v1
- Variante para esteras y umbrales: https://huggingface.co/chrisluo5311/wonderduck-walk-mat-sill-v1
- Código de entrenamiento: https://github.com/Hiwonder/wonderduck_rl
