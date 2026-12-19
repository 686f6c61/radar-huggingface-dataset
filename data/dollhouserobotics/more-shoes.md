# dollhouserobotics/more-shoes

## Resumen

`more-shoes` es un conjunto de checkpoints de políticas de control para el robot humanoide Unitree G1 (25 articulaciones actuadas), desarrollado por Dollhouse Robotics. No es un modelo de lenguaje: es un modelo de aprendizaje por refuerzo para seguimiento de movimiento (*motion tracking*) entrenado con aleatorización de dominio sobre el calzado. El problema que resuelve es la brecha entre simulación y realidad cuando el robot lleva zapatillas: una política entrenada descalza puede caminar en simulación pero fallar o desplazarse de forma no deseada al calzar zapatillas reales.

La innovación principal es que, en el 75 % de los episodios de entrenamiento, el robot lleva un par de zapatillas simuladas aleatorias (bordes planos, balancín hacia la punta, bisel en el talón, entresuela más blanda o más firme, con geometrías publicadas escaladas a tallas juveniles 4–5), y la política nunca recibe información sobre qué calzado lleva. El checkpoint `run/p7-push-tracker-shoedr` (paso 20.000) se probó en un G1 real con zapatillas sobre un arnés de seguridad: se mantiene de pie y recupera empujones manuales, mientras que el tracker entrenado descalzo se desplaza unos 69 cm de su posición inicial.

El repositorio ocupa 2,4 GB y se distribuye bajo licencia Apache 2.0. Cada ejecución de entrenamiento vive en su propia rama `run/<run-id>`; la rama `main` solo contiene la model card, la licencia y los recursos audiovisuales, sin checkpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo para seguimiento de movimiento (motion tracking) sobre Unitree G1 de 25 articulaciones actuadas; latente FSQ en los checkpoints `gpc-mjlab` y latente continuo de 32 dimensiones en las ejecuciones con SuperMimic |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (checkpoints en PyTorch `.pt`) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`policy_<step>.pt`), con `config.json`, `metrics.jsonl`, `manifest.json` con hashes SHA-256 y `complete.json` por checkpoint |

## Arquitectura y entrenamiento

El modelo es una política de control entrenada mediante aprendizaje por refuerzo para imitar y seguir trayectorias de movimiento humano en el Unitree G1. Los checkpoints de la rama `run/p7-push-tracker-shoedr` usan el entrenador `gpc-mjlab` con un latente FSQ (finite scalar quantization) y aleatorización de perfil de zapatilla; el checkpoint publicado corresponde al paso 20.000. La rama `run/p6-push-tracker2` es la línea base descalza entrenada con el mismo entrenador `gpc-mjlab` y latente FSQ, en el paso 10.000. La rama `run/sa-push-tracker` usa el latente continuo de 32 dimensiones de SuperMimic con episodios de empuje y checkpoints reanudables hasta el paso 10.000.

La técnica destacada es la aleatorización de dominio sobre el calzado: en el 75 % de los episodios el robot lleva zapatillas simuladas con parámetros geométricos y de rigidez muestreados (bordes planos, balancín hacia la punta, bisel en el talón, entresuela más blanda o más firme), escalados a partir de geometrías publicadas de zapatillas de talla juvenil 4–5. La política no observa qué zapatilla lleva, de modo que debe aprender una estrategia robusta a la variación del calzado. Los checkpoints FSQ de `gpc-mjlab` no son cargables por el código de latente continuo de este repositorio; deben usarse con `gpc-mjlab`.

## Capacidades

- Seguimiento de movimiento (*motion tracking*) para el humanoide Unitree G1 con 25 articulaciones actuadas.
- Mantenerse de pie y mantener la posición con zapatillas puestas (el tracker `run/p7-push-tracker-shoedr` se queda quieto y recupera empujones manuales en el robot real).
- Recuperación de perturbaciones: los checkpoints incluyen episodios de empuje (*push episodes*).
- Robustez a variación de calzado no observada: bordes planos, balancín en la punta, bisel en el talón y rigidez de entresuela variable.
- Entrenamiento con aleatorización de dominio sobre geometría y rigidez de zapatillas escaladas a tallas juveniles 4–5.
- Reanudación de entrenamiento: las ejecuciones de latente continuo incluyen `resume_noreplay.pt` para reanudar desde `ms-train-stage1`.
- No dispone de capacidades de generación de texto, visión, audio, tool calling ni razonamiento multi-paso; es exclusivamente un modelo de control motor.

## Casos de uso

- Despliegue de un tracker de movimiento en un Unitree G1 real calzado con zapatillas: usar `run/p7-push-tracker-shoedr` (paso 20.000) como política de referencia para mantener la postura y recuperar empujones en un robot con zapatillas, validado previamente en simulación y con arnés.
- Investigación en simulación a realidad (*sim-to-real*) para robótica humanoide: comparar el tracker con aleatorización de calzado frente a la línea base descalza `run/p6-push-tracker2` en simulación usando `docs/shoe-randomization-results.md` como protocolo de evaluación.
- Estudio de aleatorización de dominio sobre propiedades físicas del contacto: reutilizar el muestreo de geometría y rigidez de zapatillas para entrenar políticas robustas a variaciones de fricción, dureza y perfil de suela.
- Desarrollo de trackers con latente continuo: partir de `run/sa-push-tracker` (latente continuo de 32 dimensiones de SuperMimic con episodios de empuje) y reanudar el entrenamiento desde `resume_noreplay.pt` hasta el paso 10.000.
- Evaluación de recuperación ante perturbaciones: emplear los episodios de empuje de los checkpoints para medir la capacidad de recuperación del G1 ante empujones externos en banco de pruebas.
- Reproducibilidad de experimentos: cada rama `run/` incluye `run.json` con el commit de código, la configuración, las semillas y las revisiones del dataset, lo que permite reproducir exactamente cada ejecución de entrenamiento.
- Integración en pipelines de entrenamiento con `gpc-mjlab`: cargar los checkpoints FSQ (`policy_<step>.pt` con su `config.json` resuelto de `Stage1Cfg`) para continuar el entrenamiento o evaluar métricas registradas en `metrics.jsonl`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta una observación cualitativa en robot real: el tracker entrenado descalzo se desplaza unos 69 cm de su posición inicial al llevar zapatillas, mientras que el tracker con aleatorización de calzado (`run/p7-push-tracker-shoedr`) se mantiene quieto y recupera empujones manuales. La comparación en simulación de ambos trackers está en `docs/shoe-randomization-results.md`, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 2,4 GB, pero el tamaño de cada checkpoint individual (`policy_<step>.pt`) no se detalla en la información proporcionada.
- GPU recomendadas: no disponible. El entrenamiento se realiza con `gpc-mjlab` (simulación basada en MuJoCo/MJLab) y no se especifican requisitos de GPU.
- Cabe en GPU de consumo: no disponible; no se indica el tamaño de la política ni los requisitos de memoria.
- Opciones de despliegue: los checkpoints son ficheros PyTorch `.pt` pensados para cargarse con `gpc-mjlab` (checkpoints FSQ) o con el código de latente continuo del repositorio `DollhouseRobotics/more-shoes` (ejecuciones con SuperMimic). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de control motor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `dollhouserobotics/more-shoes` (`run/p7-push-tracker-shoedr`) | Tracker de movimiento para Unitree G1 con aleatorización de calzado | no disponible | no aplica | Probado en robot real: se mantiene de pie y recupera empujones con zapatillas | Apache 2.0 | Hugging Face (ramas `run/`) |
| `dollhouserobotics/more-shoes` (`run/p6-push-tracker2`) | Línea base descalza del mismo repositorio | no disponible | no aplica | En robot real con zapatillas se desplaza unos 69 cm de su posición inicial | Apache 2.0 | Hugging Face (rama `run/p6-push-tracker2`) |
| `dollhouserobotics/more-shoes` (`run/sa-push-tracker`) | Tracker con latente continuo de 32 dimensiones (SuperMimic) y episodios de empuje | no disponible | no aplica | No disponible | Apache 2.0 | Hugging Face (rama `run/sa-push-tracker`) |

No se dispone de información sobre otros modelos comparables de seguimiento de movimiento para el Unitree G1 en la información proporcionada.

## Limitaciones y advertencias

- Sin garantía para uso en robot real: los modelos se distribuyen "tal cual", sin garantía de ningún tipo, según la licencia Apache 2.0. No hay garantía sobre cómo se comportarán las políticas en un robot físico.
- Riesgo de seguridad: un humanoide ejecutando una política aprendida puede moverse de forma repentina, caerse y causar lesiones graves o daños. El despliegue exige probar primero en simulación, mantener a las personas alejadas del robot, usar arnés o gantry, tener una parada de emergencia al alcance y empezar con ganancias y límites de par reducidos.
- Incompatibilidad de checkpoints: los checkpoints FSQ de `gpc-mjlab` no pueden cargarse con el código de latente continuo de este repositorio; deben usarse con `gpc-mjlab`.
- La rama `main` no contiene checkpoints: solo la model card, la licencia y los recursos; los checkpoints están en las ramas `run/<run-id>`.
- El entrenamiento solo cubre zapatillas simuladas escaladas a tallas juveniles 4–5; no se documenta cobertura de otras tallas, tipos de calzado ni condiciones de suelo.
- No se documentan sesgos, límites de contexto ni restricciones de idioma porque no aplican a un modelo de control motor.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ausencia de garantía traslada toda la responsabilidad de seguridad al desplegador.

## Enlaces

- Hugging Face: https://huggingface.co/dollhouserobotics/more-shoes
- Artículo: https://www.dollhouserobots.com/posts/more-shoes
- Código: https://github.com/DollhouseRobotics/more-shoes
- Resultados de aleatorización de calzado: https://github.com/DollhouseRobotics/more-shoes/blob/main/docs/shoe-randomization-results.md
- Vídeo de demostración: https://huggingface.co/dollhouserobotics/more-shoes/resolve/main/assets/more-shoes-robot.mp4
