# dollhouserobotics/more-shoes

## Resumen

`more-shoes` es un conjunto de checkpoints de políticas de control para el robot humanoide Unitree G1 (25 articulaciones actuadas), desarrollado por Dollhouse Robotics. No es un modelo de lenguaje: es un modelo de reinforcement learning entrenado para imitación de movimiento (motion tracking) en el que la política aprende a mantenerse de pie y a seguir trayectorias mientras el robot lleva puestas zapatillas deportivas. El problema que aborda es el desajuste entre simulación y realidad (sim-to-real gap) provocado por el calzado: el autor aplica domain randomization sobre la geometría y rigidez de las zapatillas durante el entrenamiento.

La innovación central es que en el 75 % de los episodios de entrenamiento el robot lleva un par de zapatillas simuladas aleatorias (bordes planos, balancín hacia la punta, bisel en el talón, entresuela más blanda o más firme, con geometrías derivadas de medidas publicadas y escaladas a tallas juveniles 4–5), y la política nunca recibe información sobre qué calzado lleva. El resultado es un tracker robusto que, según el autor, se mantiene quieto y recupera el equilibrio ante empujones manuales en un G1 real con zapatillas sobre un pórtico de seguridad, mientras que el tracker entrenado descalzo se desplaza unos 69 cm respecto a su posición inicial.

El repositorio pesa 19,2 GB y organiza cada ejecución de entrenamiento en su propia rama `run/<run-id>`; la rama `main` solo contiene la model card, la licencia y los recursos audiovisuales. Está publicado bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning para control de humanoide (motion tracker de etapa 1); no es un transformer de lenguaje |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a un modelo de control) |
| Tipos de cuantización | no disponible (checkpoints en PyTorch `.pt`) |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`policy_<step>.pt`), con `config.json`, `metrics.jsonl`, `manifest.json` con hashes SHA-256 y `complete.json` por checkpoint |

## Arquitectura y entrenamiento

El modelo es una política de control entrenada con reinforcement learning para el Unitree G1 de 25 articulaciones actuadas, dentro de un pipeline de motion tracking en dos etapas (estos checkpoints corresponden a la etapa 1). Se documentan dos variantes de representación latente: los checkpoints `gpc-mjlab` usan un latente FSQ (finite scalar quantization) y los de la rama `sa-push-tracker` usan el latente continuo de 32 dimensiones de SuperMimic. El entrenamiento incluye episodios con empujones (push episodes) y checkpoints reanudables hasta el paso 10 000.

La innovación técnica es la domain randomization sobre el calzado: en el 75 % de los episodios el robot lleva zapatillas simuladas con parámetros aleatorizados (bordes planos, balancín hacia la punta, bisel en el talón, entresuela de rigidez variable, geometrías escaladas a tallas juveniles 4–5) sin informar a la política de lo que lleva puesto. El checkpoint probado en robot es `run/p7-push-tracker-shoedr`, con latente FSQ, randomización de perfil de zapatilla y paso 20 000; la línea base descalza es `run/p6-push-tracker2`, paso 10 000. El número de tokens de entrenamiento no aplica; no se detalla el volumen total de pasos de simulación más allá de los checkpoints publicados.

## Capacidades

- Control de locomoción y equilibrio de un humanoide Unitree G1 de 25 articulaciones actuadas.
- Motion tracking: seguimiento de trayectorias de referencia de movimiento.
- Robustez ante perturbaciones: recuperación de empujones manuales en robot real (según el autor).
- Robustez ante variación de calzado: mantiene postura y seguimiento con zapatillas no vistas durante el entrenamiento.
- Variante con latente continuo de 32 dimensiones (SuperMimic) y variante con latente FSQ.
- Checkpoints reanudables para continuar entrenamiento (ramas con `resume_noreplay.pt`).
- No soporta tool calling, agentes, multilingüismo, visión ni audio: es un controlador motor.

## Casos de uso

- Investigación en sim-to-real para humanoides: usar los checkpoints como línea base para estudiar cómo la randomización de calzado reduce el desajuste entre simulación y robot físico.
- Benchmark de robustez postural: comparar el tracker con zapatillas (`p7-push-tracker-shoedr`) frente al descalzo (`p6-push-tracker2`) bajo los mismos empujones en simulación, usando `docs/shoe-randomization-results.md`.
- Punto de partida para fine-tuning: reanudar desde los checkpoints publicados (hasta el paso 10 000 en las ramas con latente continuo) para añadir nuevas condiciones de dominio, como superficies o calzado adicional.
- Validación de pipelines de entrenamiento: las ramas `run/smoke*-sa-push-tracker` sirven como ejecuciones cortas de humo para verificar que el trainer de latente continuo funciona antes de lanzar entrenamientos largos.
- Demostración de control en pórtico de seguridad: reproducir el montaje del vídeo (G1 real con zapatillas sobre gantry) para evaluar estabilidad y recuperación ante perturbaciones con límites de par reducidos.
- Estudio de representaciones latentes: comparar el latente FSQ de `gpc-mjlab` con el latente continuo de 32 dimensiones de SuperMimic en la misma tarea de tracking.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente describe una observación cualitativa en robot real: el tracker entrenado descalzo se desplaza aproximadamente 69 cm respecto a su posición inicial, mientras que el tracker con randomización de zapatillas se mantiene quieto y recupera el equilibrio ante empujones manuales. La comparación en simulación de ambos trackers se remite a `docs/shoe-randomization-results.md`, sin cifras incluidas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño de los checkpoints individuales no se detalla en la información proporcionada (el repositorio completo ocupa 19,2 GB, pero incluye múltiples ramas y artefactos).
- GPU recomendadas: no disponible. Para entrenamiento de políticas de RL en simulación se suele requerir GPU dedicada, pero el autor no especifica modelos concretos.
- Cabe en GPU de consumo: no confirmado por el autor; no disponible.
- Opciones de despliegue: los checkpoints son PyTorch (`.pt`) con `config.json` resuelto (`Stage1Cfg`); los de latente FSQ `gpc-mjlab` requieren el repositorio `gpc-mjlab` y no pueden cargarse con el código de latente continuo de este repositorio.
- Latencia y throughput: no disponibles.
- Requisitos de seguridad en robot real: pórtico o arnés, zona despejada de personas, parada de emergencia accesible y arranque con ganancias y límites de par reducidos.

## Comparativa con modelos similares

| Modelo | Tipo | Hardware objetivo | Contexto / representación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dollhouserobotics/more-shoes` | Política RL de motion tracking con randomización de calzado | Unitree G1 (25 actuaciones) | Latente FSQ o continuo 32-D; checkpoints hasta paso 20 000 | Apache 2.0 | Hugging Face + GitHub |
| `run/p6-push-tracker2` (misma familia) | Línea base descalza | Unitree G1 | Latente FSQ; paso 10 000 | Apache 2.0 | Rama del mismo repositorio |
| SuperMimic (referencia citada) | Método de imitación con latente continuo | Humanoides | Latente continuo 32-D | no disponible | Referenciado por el autor, sin ficha propia en la información |

No se dispone de datos de benchmarks ni de especificaciones de modelos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- Sin garantía para uso en robot real: los modelos se entregan "tal cual", sin garantía de ningún tipo, según la licencia Apache 2.0; el autor no garantiza cómo se comportarán las políticas en un robot físico.
- Riesgo físico: un humanoide ejecutando una política aprendida puede moverse de forma repentina, caer y causar lesiones graves o daños materiales; es responsabilidad del despliegue probar primero en simulación, mantener personas alejadas, usar pórtico o arnés, tener parada de emergencia a mano y arrancar con ganancias y límites de par reducidos.
- Incompatibilidad de checkpoints: los de latente FSQ `gpc-mjlab` no pueden cargarse con el código de latente continuo de este repositorio; hay que usar `gpc-mjlab`.
- Cobertura de dominio limitada: la randomización se calibró con geometrías de zapatillas escaladas a tallas juveniles 4–5; no se documenta su validez para otras tallas, tipos de calzado o superficies.
- Idiomas, sesgos y alucinación: no aplica, al no ser un modelo lingüístico.
- La rama `main` no contiene checkpoints; hay que navegar a las ramas `run/<run-id>` para obtener los pesos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la cláusula de exención de garantía traslada todo el riesgo de seguridad al desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dollhouserobotics/more-shoes
- Artículo "More SHOES": https://www.dollhouserobots.com/posts/more-shoes
- Código en GitHub: https://github.com/DollhouseRobotics/more-shoes
- Resultados de randomización de zapatillas: https://github.com/DollhouseRobotics/more-shoes/blob/main/docs/shoe-randomization-results.md
- Vídeo de demostración: https://huggingface.co/dollhouserobotics/more-shoes/resolve/main/assets/more-shoes-robot.mp4
