# dollhouserobotics/G1-25-DOF-GPC

## Resumen

G1 25-DoF Generative Pretrained Controller (GPC) es un conjunto de políticas de control para el robot humanoide Unitree G1, desarrollado por Dollhouse Robotics. No es un modelo de lenguaje: es un controlador de movimiento entrenado con aprendizaje por refuerzo en MJLab (MuJoCo Warp) que genera trayectorias articulares para 25 grados de libertad (12 de piernas, 3 de cintura y 10 de brazos) mediante un prior de movimiento autorregresivo sobre códigos discretos.

El repositorio contiene todas las etapas de un único entrenamiento realizado entre el 21 y el 22 de noviembre de 2026 sobre una sola GPU RTX 5090: un rastreador de movimiento de etapa 1 con cuello de botella FSQ de 16 escalares, un prior de etapa 2 (transformer de anchura 1024, 3 capas y 8 cabezas que predice el siguiente código FSQ) y adaptadores de tarea (CoLA) entrenados sobre el prior congelado para joystick, tumbarse, agacharse y caída segura.

Su relevancia radica en que demuestra que un prior de movimiento generativo para un humanoide de 25 DoF puede entrenarse en menos de 48 horas en una GPU de consumo, y en que exporta una interfaz ONNX fp32 estable (opset 18, CPU) que se ejecuta a 50 Hz con observaciones de 10 frames de 81 valores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (etapa 2: anchura 1024, 3 capas, 8 cabezas) sobre codigos FSQ de 16 escalares; rastreador de etapa 1 estilo SuperMimic; adaptadores CoLA y MLP de cabeza |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 10 frames de historia de observacion (81 valores por frame) |
| Tipos de cuantizacion | no disponible; los grafos ONNX se distribuyen en fp32 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 18, fp32), PyTorch nativo (`policy_*.pt`), bundle Miniverse (`base.mini`) |

## Arquitectura y entrenamiento

El sistema se organiza en dos etapas más adaptadores. La etapa 1 es un rastreador de movimiento entrenado al estilo SuperMimic con un cuello de botella FSQ (Finite Scalar Quantization) de 16 escalares que discretiza el movimiento en códigos. La etapa 2 es un transformer de anchura 1024, 3 capas y 8 cabezas que realiza predicción del siguiente token sobre los códigos FSQ del rastreador, lo que convierte el control en un problema de modelado autorregresivo de secuencias de movimiento. Sobre el prior congelado se entrenan adaptadores CoLA (joystick, get-down, crouch, safe-fall) y un modelo MLP de movimiento de cabeza a partir del historial del cuerpo.

Los datos de entrenamiento son aproximadamente 55,8 horas de movimiento humano reorientado (retargeted), repartidas en 24.467 clips (incluyendo copias espejadas) procedentes de cuatro conjuntos privados de Dollhouse construidos a partir de BONES-SEED y de capturas propias de incorporación: `dollhouse-g1-bones-15hrs-basic` (15,6 h), `dollhouse-g1-bones-advanced` (24,4 h), `dollhouse-g1-bones-floor` (15,6 h) y `dollhouse-g1-getups` (0,2 h). Los datos de movimiento no se distribuyen en el repositorio; solo se publica el listado `data/bones-seed-motions.csv` con 24.373 clips de BONES-SEED (4.040 basic, 13.234 advanced, 7.099 floor) y 18.009 tomas distintas emparejando espejos, procedentes de `bones-studio/seed` revisión `2f59b20`.

## Capacidades

- Control de locomoción y equilibrio de un humanoide Unitree G1 con 25 articulaciones (12 de piernas, 3 de cintura, 10 de brazos) a 50 Hz.
- Seguimiento de movimiento (motion tracking) con un 99,8 % de éxito en la evaluación de entrenamiento y un 94,3 % de aprobación en una comprobación de calidad de contacto sobre 1.079 ventanas.
- Generación de movimiento libre (free-running) con el prior: falla o se atasca en el 4,3 % de los episodios y se recupera de un empujón de 9,8 m/s el 76 % de las veces.
- Adaptadores de tarea: joystick (velocidad y dirección de marcha comandadas), get-down (tumbarse boca arriba con impacto bajo; 99,7 % de éxito y fuerza pico contra el suelo de 1,44 kN), crouch (99,2 % de éxito con pelvis a 0,53 m) y safe-fall (tumbado en todas las evaluaciones, fuerza pico de 1,82 kN).
- Modelo opcional de movimiento de cabeza (MLP desde el historial del cuerpo) en el directorio `head/`.
- Interfaz ONNX con observación `robot_state` de dimensión [1, 67] (posición de pelvis 3, cuaternión WXYZ 4, velocidad lineal mundial 3, velocidad angular del cuerpo 3, 27 posiciones articulares y 27 velocidades articulares) e historial de 10 frames de 81 valores (25 offsets de posición, 25 velocidades, giroscopio 3, gravedad proyectada 3 y acción previa 25).
- Control por posición con PD: objetivo `default_q + action_scale × action`, con acciones recortadas a ±5.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Investigación en control de humanoides en simulación: usar el prior de etapa 2 como generador de movimiento libre en MuJoCo Warp para estudiar estabilidad, recuperación ante perturbaciones y distribución de contactos sin entrenar desde cero.
- Desarrollo de adaptadores de tarea: congelar el prior y entrenar nuevos CoLA para tareas específicas (por ejemplo, transporte de objetos o gestos) reutilizando el rastreador y los códigos FSQ, lo que reduce el coste de entrenamiento a una sola GPU.
- Control teleoperado con joystick: el adaptador `cola/joystick` traduce comandos de velocidad y dirección de marcha en trayectorias articulares a 50 Hz, adecuado para pilotar el G1 en remoto dentro de un entorno simulado o con supervisión.
- Secuencias de apagado seguro: los adaptadores `cola/get-down` y `cola/safe-fall` permiten llevar el robot a una postura tumbada con impacto controlado (fuerza pico de 1,44 kN y 1,82 kN respectivamente), útil como rutina previa a mantenimiento o parada.
- Agachado y transiciones de postura: `cola/crouch` coloca la pelvis a 0,53 m con un 99,2 % de éxito, aplicable a tareas de recogida o inspección a baja altura.
- Animación de la cabeza en robots de exhibición: el modelo MLP de `head/` genera movimiento de cabeza (pan y tilt) a partir del historial del cuerpo para hacer más natural la interacción en demostraciones.
- Integración en visores web: el bundle `base.mini` (Miniverse) permite ejecutar la política en un visor de navegador para validar comportamiento antes de pasar a simulación completa o hardware.
- Evaluación comparativa de políticas: los registros `metrics.jsonl`, tablas Arrow y grabaciones Rerun incluidos en cada carpeta de ejecución sirven para reproducir y comparar curvas de entrenamiento entre variantes.

## Benchmarks y rendimiento

Resultados en simulación publicados en la model card:

| Modelo | Checkpoint | Resultado en simulacion |
|---|---|---|
| Stage 1 tracker (SuperMimic, FSQ 16) | step 117194 | 99,8 % de éxito de seguimiento en evaluación de entrenamiento; 94,3 % de aprobación en comprobación de calidad de contacto sobre 1.079 ventanas |
| Stage 2 prior (transformer 1024x3x8) | step 32000 | Falla o se atasca en el 4,3 % de episodios en marcha libre; recuperación ante empujón de 9,8 m/s del 76 % |
| Joystick CoLA | step 1500 | Camina a la velocidad comandada y gira hacia la dirección comandada |
| Get-down CoLA | step 2000 | Boca arriba en el 99,7 % de las evaluaciones; fuerza pico contra el suelo de 1,44 kN |
| Crouch CoLA | step 2000 | 99,2 % de éxito; pelvis a 0,53 m |
| Safe-fall CoLA | step 2000 | Tumbado en todas las evaluaciones; fuerza pico contra el suelo de 1,82 kN |

No se han publicado resultados de benchmarks estandarizados (tipo MMLU, HumanEval o GSM8K) porque el modelo no es de lenguaje. Todos los resultados son de simulación, no de robot físico.

## Requisitos de hardware

- Inferencia: los grafos ONNX son fp32 y se ejecutan en el proveedor CPU de ONNX Runtime; el tamaño del repositorio es de 18,2 GB, aunque ese total incluye todos los checkpoints, métricas y grabaciones de todas las etapas.
- VRAM estimada para inferencia: no disponible de forma explícita; al ejecutarse en CPU no requiere GPU para la inferencia exportada.
- GPU recomendadas para entrenamiento: una RTX 5090 fue suficiente para todas las etapas del entrenamiento (del 21 al 22 de noviembre de 2026).
- Cabe en GPU de consumo: sí, el entrenamiento completo se realizó en una RTX 5090.
- Opciones de despliegue: ONNX Runtime (proveedor CPU), PyTorch nativo con los checkpoints `policy_*.pt`, y el visor de navegador Miniverse mediante `base.mini`.
- Latencia y throughput: la política se ejecuta a 50 Hz; la simulación corrió a 200 Hz manteniendo la acción de la política durante 4 pasos de física. No se publican cifras de latencia por llamada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / observacion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G1 25-DoF GPC (Dollhouse Robotics) | no disponible | 10 frames x 81 valores | 99,8 % tracking; 4,3 % fallo en marcha libre; recuperacion 76 % ante 9,8 m/s | Apache 2.0 | Hugging Face, ONNX + PyTorch |
| SuperMimic (referencia de entrenamiento del rastreador) | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |
| BONES-SEED (dataset de movimiento, no politica) | no aplica | no aplica | no aplica | no disponible | Hugging Face (`bones-studio/seed`, rev. `2f59b20`) |

No se dispone de datos suficientes en la información proporcionada para comparar con otras políticas de control de humanoides (por ejemplo, controladores de Unitree o políticas de locomoción publicadas) en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Sin garantía para uso en robot físico: los modelos se distribuyen "tal cual" bajo Apache 2.0 y el autor no garantiza su comportamiento en hardware real. Una política aprendida puede moverse de forma súbita, caer y causar lesiones graves o daños; se recomienda probar primero en simulación, mantener a las personas alejadas, usar grúa o arnés, tener una parada de emergencia al alcance y empezar con ganancias y límites de par reducidos.
- El robot se entrenó como variante Dollhouse G1 con dos articulaciones de cabeza (`head_pan_joint`, `head_tilt_joint`) mantenidas a cero; la interfaz ONNX exportada no tiene entradas de cabeza y sus dos entradas en `position_targets` son siempre cero.
- En un G1 estándar de 29 DoF, las articulaciones de wrist pitch y wrist yaw (cuatro en total) no forman parte de la política: hay que mantenerlas a cero o amortiguarlas y fijarlas.
- Las ganancias PD, escalas de acción y postura por defecto provienen del modelo del robot y del código de entrenamiento; deben identificarse en el hardware propio antes de confiar en ellas.
- Los datos de movimiento de entrenamiento no se distribuyen y proceden de conjuntos privados; solo se publica el listado de clips de BONES-SEED.
- Todos los resultados son de simulación; no hay validación publicada en robot físico.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, código, visión, audio ni multilingües, y no aplica el riesgo típico de alucinación textual.
- El repositorio ocupa 18,2 GB al incluir todas las etapas, checkpoints, métricas y grabaciones; para desplegar solo la política conviene descargar únicamente la carpeta de la etapa o adaptador necesarios.

## Enlaces

- Hugging Face: https://huggingface.co/dollhouserobotics/G1-25-DOF-GPC
- Artículo SuperGPC: https://www.dollhouserobots.com/posts/super-gpc
- Repositorio de código: https://github.com/DollhouseRobotics/super-gpc
- Dataset BONES-SEED: https://huggingface.co/datasets/bones-studio/seed (revisión `2f59b20`)
- Listado de clips: https://huggingface.co/dollhouserobotics/G1-25-DOF-GPC/blob/main/data/bones-seed-motions.csv
- Vídeo de vista previa: https://huggingface.co/dollhouserobotics/G1-25-DOF-GPC/resolve/main/assets/supergpc-preview.mp4
