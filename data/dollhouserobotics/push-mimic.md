# dollhouserobotics/push-mimic

## Resumen

push-mimic es una colección de checkpoints de políticas de control para robótica humanoide, entrenadas por Dollhouse Robotics sobre una arquitectura de seguimiento de movimiento general denominada SuperMimic. El objetivo del modelo es que un robot humanoide Unitree G1 de 25 grados de libertad sea capaz de recuperarse de empujes externos mientras ejecuta un seguimiento de movimiento de referencia, sin sacrificar la calidad del tracking limpio. Se trata, por tanto, de un modelo de reinforcement learning aplicado a control motor, no de un modelo de lenguaje.

La innovación principal frente a BeyondMimic, el trabajo en el que se basa SuperMimic, es el tratamiento de los empujes. BeyondMimic descarta los empujes de velocidad de la raíz porque su modelo del mundo determinista no puede predecir una anulación de velocidad; aquí el empuje se modela como una fuerza horizontal aplicada al torso, y el modelo del mundo recibe la fuerza actuante como entrada, de modo que la imaginación reproduce el empuje. La política, sin embargo, nunca observa la fuerza directamente.

El modelo se distribuye como pesos de política en formato nativo PyTorch y exportaciones ONNX para inferencia, con un tamaño de repositorio de 6,1 GB repartido entre múltiples ramas de ejecución. Está publicado bajo licencia Apache 2.0 y todos los resultados proceden de simulación, sin garantía alguna para uso en robot físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SuperMimic (tracker de movimiento con modelo del mundo latente de 32 dimensiones continuas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de control temporal no especificada) |
| Tipos de cuantizacion | no disponible (exportación ONNX nativa, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no aplica; modelo de control motor) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch nativo (`policy_0008000.pt`) y ONNX (`step-8000/tracker.onnx`) |
| Robot objetivo | Unitree G1 de 25 grados de libertad (Dollhouse G1) |
| Dimensionalidad del latente | 32 dimensiones continuas |
| Entorno de entrenamiento | MJLab con RL de retorno imaginado basado en modelo |
| Datos de entrenamiento | ~15 horas de movimiento humano de BONES-SEED retargetizado al G1 (no distribuido) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SuperMimic, un tracker de movimiento general que combina una política de control con un modelo del mundo latente de 32 dimensiones continuas. El entrenamiento se realiza mediante reinforcement learning de retorno imaginado basado en modelo dentro de MJLab, sobre aproximadamente 15 horas de movimiento humano del dataset BONES-SEED retargetizado al robot Unitree G1 de 25 grados de libertad. Los datos de movimiento no se distribuyen con el modelo.

La contribución técnica central es la incorporación de empujes al bucle de entrenamiento. Una fracción de los resets (20% por defecto) parte de una pose de pie y recibe un único empuje de 50 a 250 N durante 0,1 a 0,3 s. El modelo del mundo recibe la fuerza actuante como entrada, lo que permite que la imaginación reproduzca el empuje, mientras que la política no observa la fuerza en ningún momento. El repositorio incluye numerosas recetas de entrenamiento (baseline, push-only, touchdown, slide-only, capture-point y variantes con ajustes de tilt, momento angular, margen de punto de captura y proporción de empujes), cada una en su propia rama `run/<run>`.

## Capacidades

- Seguimiento de movimiento humano de referencia sobre un humanoide Unitree G1 de 25 DoF.
- Recuperación de empujes horizontales sobre el torso de 50 a 250 N con duraciones de 0,1 a 0,3 s.
- Mantenimiento de la calidad de tracking limpio (99,5% de ventanas correctas en la receta recomendada frente a 99,2% del baseline sin empujes).
- Control de contacto de pies con costes explícitos de deslizamiento y touchdown en varias recetas.
- Estabilización de la orientación de la referencia (variantes yawfix y heading).
- Regulación de inclinación con banda muerta de 5 grados (receta cp-tilt5, inclinación pico de 10,5° a 250 N).
- Ejecución de inferencia exportada a ONNX para despliegue en Miniverse.
- No soporta tool calling, agentes, capacidades multilingües ni visión: es un controlador motor.

## Casos de uso

- Investigación en recuperación de empujes: comparar recetas (slide-only, capture-point, cp-tilt5) sobre el mismo robot simulado para aislar el efecto de cada coste y término de recompensa en la robustez frente a perturbaciones.
- Evaluación de trackers de movimiento: usar el baseline y las variantes con empujes como referencia para medir cuánto degrada la robustez añadida la calidad de tracking limpio (99,2% frente a 99,5%).
- Desarrollo de humanoides bípedos: emplear la receta slide-only como punto de partida para políticas que deban mantener los pies plantados durante la recuperación (deslizamiento de 0,10 m frente a 0,59 m del baseline a 250 N).
- Simulación a gran escala en MJLab: integrar los checkpoints en pipelines de evaluación automatizada con 4 direcciones de empuje y 8 headings, 32 rollouts por fuerza.
- Estudio de modelos del mundo para RL: analizar cómo la inclusión de la fuerza como entrada al modelo del mundo permite imaginar perturbaciones que un modelo determinista descarta.
- Despliegue experimental en el Unitree G1 bajo protocolo de seguridad: probar las políticas exportadas a ONNX en el robot físico con arnés, parada de emergencia y límites de par reducidos, asumiendo el riesgo y la ausencia de garantías.
- Docencia y divulgación en robótica: usar los rollouts y la comparativa de recetas publicadas como material para explicar recuperación de empujes en humanoides.

## Benchmarks y rendimiento

Resultados a la actualización 8000, pose de pie con brazos abajo, 4 direcciones de empuje × 8 headings (±15°), 32 rollouts por fuerza, empujes de 0,2 s en MuJoCo nativo. Tracking limpio medido sobre 7.180 ventanas de diez segundos.

| Run | Caídas 250 N | Touchdowns 100/150/200/250 N | Deslizamiento 250 N (m) | Aterrizaje a punto de captura 250 N (m) | Inclinación pico 250 N | Tracking limpio (pass / calidad) |
|---|---|---|---|---|---|---|
| baseline | 0% | 2,31 / 3,00 / 4,06 / 5,53 | 0,590 | 0,196 | 19,1° | 99,2% / 0,848 |
| capture-point | 0% | 3,00 / 3,00 / 2,91 / 3,03 | 0,161 | 0,118 | 17,2° | 99,6% / 0,851 |
| capture-point-heading | 0% | 2,22 / 2,25 / 2,25 / 2,78 | 0,119 | 0,134 | 16,4° | 99,6% / 0,852 |
| capture-point-seed2 | 0% | 2,34 / 2,19 / 2,19 / 2,75 | 0,146 | 0,108 | 15,7° | 99,4% / 0,847 |
| capture-point-yawfix | 0% | 2,25 / 2,19 / 2,22 / 2,31 | 0,144 | 0,104 | 15,3° | 99,5% / 0,848 |
| cp-clean | 0% | 2,41 / 2,34 / 2,25 / 2,69 | 0,121 | 0,083 | 16,4° | 99,3% / 0,849 |
| cp-margin | 0% | 2,22 / 2,31 / 2,69 / 3,03 | 0,172 | 0,163 | 14,5° | 99,6% / 0,848 |
| cp-momentum | 0% | 2,25 / 2,25 / 2,56 / 3,03 | 0,153 | 0,193 | 15,2° | 99,5% / 0,852 |
| cp-tilt5 | 0% | 2,41 / 2,28 / 2,00 / 2,09 | 0,098 | 0,098 | 10,5° | 99,6% / 0,852 |
| push-only | 0% | 1,72 / 2,22 / 2,59 / 2,53 | 0,418 | 0,299 | 8,5° | 99,1% / 0,845 |
| slide-only | 0% | 2,09 / 2,28 / 2,62 / 2,62 | 0,095 | 0,183 | 11,4° | 99,5% / 0,856 |
| slide-only-seed2 | 0% | 2,00 / 2,50 / 2,50 / 2,34 | 0,110 | 0,144 | 11,5° | 99,6% / 0,857 |
| tilt5-nocp | 0% | 2,22 / 2,12 / 2,25 / 2,66 | 0,107 | 0,188 | 9,4° | 99,4% / 0,853 |
| touchdown | 0% | 2,00 / 2,50 / 2,25 / 2,78 | 0,109 | 0,180 | 12,8° | 99,6% / 0,854 |
| push-share-05-seed3-1b45 | 0% | 2,22 / 2,41 / 2,41 / 2,38 | 0,128 | 0,130 | 10,2° | 99,7% / 0,850 |

La receta recomendada slide-only, a 250 N desde la pose de pie con brazos abajo, requiere 2,6 pasos y desliza los pies plantados 0,10 m, frente a 5,5 pasos y 0,59 m del baseline entrenado sin empujes, con el tracking limpio sin cambios (99,5% frente a 99,2%). Los resultados de la receta push-share-10-seed3-8ee7 están truncados en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño de la política individual no se detalla, aunque el repositorio completo ocupa 6,1 GB repartido entre ramas.
- GPU recomendadas: no disponibles en la información proporcionada; al ser un controlador de baja dimensionalidad, es probable que quepa en GPU de consumo, pero no se confirma.
- Cabe en GPU de consumo: no confirmado.
- Opciones de despliegue: inferencia ONNX (exportación Miniverse, `step-8000/tracker.onnx`) y carga de pesos nativos PyTorch mediante `hf_hub_download` con revisión `run/<run>`.
- Latencia y throughput: no disponibles; el control se ejecuta en MuJoCo nativo para evaluación, sin cifras publicadas de frecuencia de control.

## Comparativa con modelos similares

| Modelo | Arquitectura | Robot | Empujes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| push-mimic | SuperMimic con modelo del mundo latente (32 dim) | Unitree G1 (25 DoF) | Sí, fuerza sobre torso 50–250 N | Apache 2.0 | Hugging Face |
| BeyondMimic | Tracker con modelo del mundo determinista | Humanoide | No (descarta empujes de velocidad de raíz) | no disponible | no disponible |
| SuperMimic (base) | Tracker de movimiento general | Humanoide | No especificado | no disponible | no disponible |

No se dispone de datos de benchmarks de BeyondMimic ni de SuperMimic base en la información proporcionada para comparar numéricamente; la comparación se limita a la arquitectura y al tratamiento de empujes.

## Limitaciones y advertencias

- Todos los resultados proceden de simulación; no hay garantía alguna sobre el comportamiento en un robot físico. Un humanoide ejecutando una política aprendida puede moverse de forma súbita, caer y causar lesiones graves o daños materiales.
- El despliegue en robot real exige probar primero en simulación, mantener a las personas alejadas, usar grúa o arnés, tener una parada de emergencia al alcance y empezar con ganancias y límites de par reducidos.
- La política nunca observa la fuerza del empuje; la recuperación se basa en la respuesta del modelo del mundo durante el entrenamiento, no en una estimación explícita en inferencia.
- Los datos de movimiento BONES-SEED no se distribuyen con el modelo, lo que limita la reproducibilidad completa del entrenamiento.
- Cada receta se entrenó con una sola semilla salvo donde se indica (slide-only-seed2, capture-point-seed2, push-share-*-seed3), por lo que la varianza entre semillas no está caracterizada en la mayoría de configuraciones.
- El repositorio incluye numerosas ramas con resultados parciales; la información de la receta push-share-10-seed3-8ee7 está truncada.
- No se documentan sesgos ni riesgos de alucinación por tratarse de un controlador motor, pero sí existe riesgo de fallo de control y caída.
- La licencia Apache 2.0 permite uso comercial, pero el autor declara explícitamente la ausencia de garantías para uso en robot físico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dollhouserobotics/push-mimic
- Artículo: https://www.dollhouserobots.com/posts/push-mimic
- Código: https://github.com/DollhouseRobotics/push-mimic
- Resultados completos: https://github.com/DollhouseRobotics/push-mimic/blob/main/docs/results-2026-11-23.md
- SuperMimic: https://supermimic.github.io/
- Dataset BONES-SEED: https://bones.studio/datasets/seed
