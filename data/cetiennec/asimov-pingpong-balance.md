# cetiennec/asimov-pingpong-balance

## Resumen

Asimov-pingpong-balance es una política de aprendizaje por refuerzo (PPO) entrenada para que el robot humanoide Asimov 1 mantenga una pelota de ping-pong de 40 mm sobre una pala de tenis de mesa que sostiene con la mano derecha, usando únicamente la cámara de su cabeza como sensor. Lo desarrolla el usuario cetiennec y se publica bajo licencia MIT en Hugging Face, con un repositorio de 0,1 GB que incluye pesos en PyTorch, código de despliegue, utilidades de calibración y activos de hardware imprimibles en 3D.

El modelo resuelve un problema clásico de control dinámico de contacto: equilibrar un objeto esférico sobre una superficie plana con un brazo robótico de múltiples grados de libertad, en condiciones de ruido visual, latencia de red y perturbaciones externas. La propuesta es un pipeline completo de sim-to-real: la política se entrena en MuJoCo con un modelo de simulación ajustado a las características medidas del robot real (cinemática del brazo, ruido y latencia de la cámara), y se despliega sobre el hardware con un bucle de control a 50 Hz que corre en un Mac conectado por Wi-Fi.

La relevancia actual está en que demuestra un flujo de trabajo reproducible de extremo a extremo para robótica humanoide: calibración guiada, ejecución segura con watchdog y handover al controlador de equilibrio del fabricante, y alternativas de controlador (PPO y MPC) para el mismo problema. No es un modelo de lenguaje: es un artefacto de política de control con pesos neuronales, por lo que las métricas de rendimiento son de equilibrio físico, no de benchmarks de NLP.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política neuronal entrenada con PPO (arquitectura exacta no disponible) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantización | no disponible (pesos PyTorch nativos) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (checkpoints `.pt`) |

## Arquitectura y entrenamiento

La política `albert_v3_final` se entrena con PPO en un simulador MuJoCo configurado para replicar el robot Albert: cinemática del brazo medida, ruido y latencia de la cámara de cabeza, y condiciones variables de apoyo (colgado de un pórtico o de pie). El entrenamiento incluye perturbaciones explícitas (empujones, golpecitos y sacudidas) para robustecer la política frente a contactos imprevistos. Existe una variante `albert_v4` afinada con la cinemática del brazo medida el 2026-11-22, y un controlador MPC sin entrenamiento que se ofrece como alternativa cuando la pala oscila.

El pipeline de inferencia combina un detector de pelota sobre la imagen de la cámara de cabeza, un predictor de trayectoria de la pelota y la política que genera consignas articulares a 50 Hz. Todo el cómputo se ejecuta en un Mac (Apple silicon o Intel) o en Linux, con el robot enviando estados articulares por UDP y recibiendo consignas por Wi-Fi. La seguridad está integrada: ante Ctrl+C, error, caída de SSH o inclinación fuera del límite del watchdog, el brazo vuelve a una pose de reposo y el robot se entrega al controlador de equilibrio de Menlo.

## Capacidades

- Equilibrado dinámico de una pelota de ping-pong de 40 mm sobre una pala de tenis de mesa con la mano derecha.
- Percepción basada únicamente en la cámara de cabeza, con detector y predictor de pelota integrados.
- Control a 50 Hz de consignas articulares del brazo sobre el robot Asimov 1.
- Robustez ante perturbaciones: entrenado con empujones, golpecitos y sacudidas en simulación.
- Operación en dos modos: colgado de un pórtico (primeras pruebas) o de pie con las piernas en una postura estable bajo control articular.
- Recuperación automática tras caída de la pelota: la política espera y reanuda el equilibrado cuando se vuelve a colocar la bola.
- Handover seguro al controlador de equilibrio del fabricante al finalizar o ante fallo.
- Controlador alternativo MPC sin entrenamiento para comparar comportamiento.
- Ejecución en simulación completa (cámara renderizada, detector, predictor, política, brazo) sin necesidad de robot.

## Casos de uso

- Investigación en sim-to-real para robótica de contacto: el repositorio ofrece un caso completo y reproducible de transferencia de una política PPO desde MuJoCo a un humanoide real, con calibración documentada y registro de datos de ejecución reales.
- Benchmark de control dinámico: comparar PPO (`albert_v3_final`, `albert_v4`) frente a MPC sobre el mismo hardware y las mismas condiciones, usando los logs a 50 Hz que genera cada ejecución.
- Desarrollo de pipelines de percepción: el detector y el predictor de pelota sobre la cámara de cabeza sirven como base para experimentar con visión en robots humanoides con latencia y ruido reales.
- Pruebas de seguridad y watchdog en robots: el código implementa parada segura, retorno a pose de reposo y handover al controlador del fabricante, útil como referencia para despliegues con humanos cerca.
- Docencia y demostraciones: el modo simulación (`--sim --hand`) permite ejecutar el pipeline completo en un portátil sin robot, con vídeo de salida, lo que facilita clases y demos.
- Replicación de hardware: el repositorio incluye el soporte de pala imprimible en 3D (STL), la plantilla de calibración en A4 y el tablero de ajedrez para calibración de cámara, lo que permite reproducir el montaje físico en un Asimov 1.
- Generación de datos para aprendizaje: cada ejecución produce logs CSV a 50 Hz, detecciones de cámara, grabación del robot y cámara cruda, reutilizables para entrenar o evaluar nuevas políticas.

## Benchmarks y rendimiento

Resultados publicados por el autor en el robot real, ejecuciones de 60 s con la pelota recolocada a mano tras cada caída:

| Fecha | Controlador | Equilibrado en 60 s | Captura más larga |
|---|---|---|---|
| 2026-11-20 | `albert_v2A`, de pie | 57 s | 46 s |
| 2026-11-22 | `albert_v3_final` | 57,2 s | 56,3 s |
| 2026-11-22 | `albert_v4` | 45,5 s | 31,3 s |
| 2026-11-23 | MPC, en pórtico | 56,9 s | 55,6 s |
| 2026-11-23 | MPC | 59,8 s | 59,8 s |

El autor advierte que los resultados dependen fuertemente de la calibración del día: la misma política mantuvo la pelota entre 6 y 57 s en una misma tarde. En simulación, con `--hand` y 60 s de ejecución, se esperan unos 50 s de equilibrado.

## Requisitos de hardware

- Robot Asimov 1 con menlo-sdk configurado (`menlo setup`), pórtico o cuerda para las primeras ejecuciones.
- Pala de tenis de mesa con goma roja, pelota blanca de 40 mm, soporte impreso en 3D (PETG, PLA+ o PA12, 6 paredes o 100 % de relleno) y tornillería M4 x 10 más bridas de 4,8 mm.
- Ordenador de control: Mac con Apple silicon o Intel, o Linux, en la misma red Wi-Fi del robot, con `uv` instalado.
- VRAM estimada para inferencia: no disponible; el repositorio no documenta requisitos de GPU y el cómputo descrito se ejecuta en CPU del Mac.
- GPU recomendadas: no disponible.
- Despliegue: scripts Python del propio repositorio (`albert.run_policy`), con opción de ejecución en el ordenador del robot (`albert/ONBOARD.md`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: bucle de control a 50 Hz; los estados articulares llegan por UDP y las consignas se envían por Wi-Fi, con la advertencia de que ejecutar en el ordenador del robot da una temporización más estable.

## Comparativa con modelos similares

| Modelo | Tipo | Hardware objetivo | Sensores | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| asimov-pingpong-balance (`albert_v3_final`) | Política PPO + MPC alternativo | Asimov 1 | Cámara de cabeza | MIT | Hugging Face, con código y activos de hardware |
| Controlador de equilibrio de Menlo | Control propietario del fabricante | Asimov 1 | no disponible | no disponible | Incluido con el robot |
| Políticas de equilibrado de objetos en humanoides de otros grupos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de terceros con la misma tarea y hardware en la documentación proporcionada.

## Limitaciones y advertencias

- Altísima sensibilidad a la calibración: el propio autor reporta variaciones de 6 a 57 s de equilibrado con la misma política en una misma tarde.
- Dependencia del hardware concreto: el modelo está ajustado al Asimov 1 y a su cámara de cabeza; no es transferible a otros robots sin reentrenamiento.
- Requiere pórtico o cuerda para las primeras ejecuciones y E-Stop al alcance; no está pensado para operación desatendida.
- La variante `albert_v4` rinde peor que `albert_v3_final` en las pruebas publicadas (45,5 s frente a 57,2 s), pese a estar afinada con mediciones más recientes.
- El controlador MPC supera ligeramente a la política PPO en las pruebas publicadas (59,8 s frente a 57,2 s), lo que sugiere que la política neuronal no es la opción óptima en todos los casos.
- No hay información sobre sesgos, alucinación o comportamiento multilingüe porque no es un modelo de lenguaje; esas categorías no aplican.
- Licencia MIT: permite uso comercial y modificación, pero el repositorio no ofrece garantías ni soporte; los riesgos de seguridad física en el robot recaen en el operador.
- El repositorio tiene 0 descargas y 3 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es mínima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cetiennec/asimov-pingpong-balance
- Dataset de ejecuciones reales: https://huggingface.co/datasets/cetiennec/asimov-pingpong-albert
- Demo en el navegador (Space): https://huggingface.co/spaces/cetiennec/asimov-pingpong-balance
- Repositorio del robot Asimov 1: https://github.com/menloresearch/asimov-1
- Documentación de calibración: `docs/calibration.md` (dentro del repositorio del modelo)
- Documentación del controlador MPC: `docs/mpc.md` (dentro del repositorio del modelo)
- Guía de ejecución en el robot: `albert/ONBOARD.md` (dentro del repositorio del modelo)
- Instalador uv: https://docs.astral.sh/uv/
