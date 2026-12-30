# caozx1110/FlashMimic

## Resumen

FlashMimic es un checkpoint de simulación (Sim2Sim) para el seguimiento de movimiento de un robot humanoide Unitree G1 de 29 grados de libertad, desarrollado por caozx1110 y asociado al proyecto FlashMimic: Fast and Precise General Humanoid Motion Tracking with Model-Free RL. No se trata de un modelo de lenguaje sino de una política de aprendizaje por refuerzo que mapea una observación de 1749 dimensiones a una acción de 29 dimensiones sobre las articulaciones del robot.

El checkpoint está entrenado con el preset de simulación `configs/g1_default.yaml` (semilla 42) durante 5400,26 s (1,50 h) en una única NVIDIA H200 sobre 129 430 clips limpios de BONES-SEED para Unitree G1 29-DoF. El paquete se distribuye en PyTorch (`actor_ema.pt`) y ONNX estático (`policy.onnx` y `policy_with_decoder.onnx`), e incluye configuración de despliegue, informe de paridad y resumen de Sim2Sim en MuJoCo.

Su relevancia actual radica en el alto porcentaje de seguimiento reportado sobre BONES-SEED, el bajo error de posición local de pelvis y el rendimiento de inferencia en CPU (0,331 ms de media con ONNX Runtime de un solo hilo), lo que facilita validaciones de simulación a simulación sin GPU. El repositorio ocupa 0,1 GB y se publica bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo sin modelo (model-free RL) con red actor exportable; dimensiones de entrada y salida 1749 -> 29 según la model card |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje); entrada fija de 1749 dimensiones |
| Tipos de cuantizacion | no disponible; exportaciones en float32 (ONNX estático) y PyTorch EMA |
| Idiomas soportados | no aplica (modelo de robótica); idiomas no disponibles en la ficha de Hugging Face |
| Licencia | Apache-2.0, con atribuciones de terceros en `THIRD_PARTY_LICENSES.md` |
| Formato de pesos | PyTorch (`actor_ema.pt`) y ONNX estático (`policy.onnx`, `policy_with_decoder.onnx`) |

## Arquitectura y entrenamiento

El modelo pertenece a la categoría de seguimiento de movimiento humanoide con aprendizaje por refuerzo sin modelo. El actor recibe una observación de 1749 dimensiones y produce 29 acciones, una por cada grado de libertad del Unitree G1. El paquete incluye una variante ONNX con normalización Welford congelada fusionada y otra variante con decodificador integrado de residuo de referencia, soft-knee y VFF. La configuración de entrenamiento es `configs/g1_default.yaml` con semilla 42.

El entrenamiento se ejecutó durante 1,50 h (5400,26 s) en una NVIDIA H200, con 222 878 actualizaciones, un pico de VRAM de 93,67 GiB y 126 786,7 FPS, sobre 129 430 clips limpios de BONES-SEED para Unitree G1 29-DoF. El checkpoint corresponde a los pesos EMA (`actor_ema.pt`). La model card detalla verificaciones de exportación y de simulación a simulación en MuJoCo sobre `main@60a5963`, incluidas paridad PyTorch-ONNX, invariancia a guiñada y empujes multidireccionales, además de un protocolo de despliegue en hardware real con presets de dominio y comprobaciones de seguridad.

## Capacidades

- Control de movimiento humanoide para el Unitree G1 de 29 DoF: convierte observaciones del robot y referencias de movimiento en acciones articulares.
- Seguimiento preciso de clips de movimiento: 129 419 de 129 430 clips en modo Uni y 123 219 de 129 430 en modo Strict sobre BONES-SEED.
- Reconstrucción de trayectoria con bajo error local de pelvis: error de 8,38 mm en BONES-SEED y deriva de 57,2 mm.
- Acrobacias dinámicas: 50 de 58 volteretas, 28 de 28 volteretas hacia atrás y 42 de 42 en `flip42`.
- Invariancia a orientación: supera la prueba de guiñada de +73° con 500 de 500 muestras y qRMSE de 0,0482 rad.
- Robustez a perturbaciones externas: supera 3 de 3 empujes a 0,50 m/s en +X, -X y +Y.
- Exportación a ONNX con decodificador integrado y paridad numérica con PyTorch.
- Ejecución en CPU: latencia media de 0,331 ms por inferencia con ONNX Runtime de un solo hilo.
- No dispone de capacidades de lenguaje, visión, audio, tool calling ni razonamiento textual.

## Casos de uso

- Validación Sim2Sim de políticas antes de hardware: el paquete se carga directamente con `flashmimic-sim2sim --policy-dir` y ejecuta MuJoCo en CPU sin reorganizar archivos, lo que permite comprobar 8 clips y empujes antes de cualquier prueba física.
- Integración en un banco de pruebas de robótica con MuJoCo: el ONNX estático con decodificador integrado puede invocarse desde un bucle de simulación a 50 Hz gracias a su latencia de 0,331 ms, muy por debajo del presupuesto de 20 ms.
- Investigación sobre RL sin modelo aplicado a movimiento humanoide: el repositorio aporta el checkpoint EMA, las configuraciones y los informes de paridad para reproducir el entrenamiento con semilla fija.
- Demostración interactiva en navegador: el visor Viser en CPU (`deploy/sim2sim_viser.py`) permite visualizar el seguimiento de clips con mallas STL del G1 sin GPU.
- Evaluación comparativa de métodos de seguimiento: las métricas publicadas sobre BONES-SEED y LAFAN1-862 (95,13 % Pass y 65,89 % Strict) sirven de línea base para comparar otros métodos de motion tracking.
- Preparación de un despliegue real supervisado: el bundle lleva `params/deploy.yaml`, `deploy_meta.yaml` y los documentos `docs/DEPLOYMENT_G1.md` e `integracion unitree_rl_lab`, que orientan el reentrenamiento con `configs/g1_real.yaml` y las comprobaciones con eslinga de seguridad.
- Auditoría de seguridad en software: la opción de reexportar con límites de articulación y protección de par (`88 Nm` en cadera pitch, `35 Nm` en tobillo y cintura) permite validar restricciones antes de la puesta en marcha.

## Benchmarks y rendimiento

| Suite | Metrica | Valor | Notas |
|---|---|---|---|
| Entrenamiento | Hardware y tiempo | 1 × H200, 1,50 h (5400,26 s) | `configs/g1_default.yaml`, semilla 42, 222 878 actualizaciones, 93,67 GiB VRAM pico, 126 786,7 FPS |
| BONES-SEED (129 430) | Uni / Strict | 99,992 % / 95,201 % | 129 419/129 430 Uni; 123 219/129 430 Strict |
| BONES-SEED (129 430) | L / Drift | 8,38 mm / 57,2 mm | Error de keypoints locales de pelvis (14 cuerpos) |
| LAFAN1-862 | SM (Pass) / Strict | 95,13 % / 65,89 % | 820/862 SM; 568/862 Strict |
| LAFAN1-862 | L / Drift | 14,76 mm / 210,2 mm | Evaluación determinista, semilla 7 |
| Acrobacias dinámicas | Flips / Backflips | 50/58 · 28/28 | `flip42`: 42/42 |
| Gate 1 | Error máximo ONNX vs PyTorch | 1,043e-6 | 128 muestras, tolerancia < 1e-5, PASS |
| Gate 1 | Error con decodificador (acciones/físicas/objetivo) | 1,043e-6 / 4,292e-6 / 1,907e-6 | PASS |
| Gate 3 | Suite de 8 clips (raw) | 8/8 PASS | Sim2Sim en MuJoCo CPU |
| Gate 3 | Suite de 8 clips (orientación configurada) | 8/8 PASS | clamp=false, torque=false, ori=1,0 rad |
| Gate 3 | Invariancia a guiñada +73° | 500/500 PASS | qRMSE=0,0482 rad |
| Gate 3 | Empujes en 3 direcciones | 3/3 PASS | 0,50 m/s en +X, -X y +Y |
| Gate 4 | Latencia CPU ONNX Runtime | 0,331 ms media / 0,396 ms p99 | Host Apple Silicon, un hilo, 50,57× de margen frente a 20 ms |

## Requisitos de hardware

- Inferencia en CPU: el paquete está verificado con ONNX Runtime de un solo hilo en Apple Silicon, con 0,331 ms de media y 0,396 ms p99, lo que permite ejecutar Sim2Sim sin GPU.
- VRAM de entrenamiento reportada: 93,67 GiB de pico en una NVIDIA H200 durante 222 878 actualizaciones.
- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño total del repositorio es de 0,1 GB.
- GPU recomendadas: la model card solo documenta la H200 para entrenamiento; no indica GPUs recomendadas para inferencia.
- Compatibilidad con GPU de consumo: no confirmada; la única evidencia de inferencia es en CPU con ONNX Runtime, por lo que no se puede afirmar compatibilidad con RTX 4090 u otras tarjetas de consumo.
- Opciones de despliegue: `flashmimic-sim2sim` para simulación a simulación en MuJoCo; ONNX Runtime para la política exportada; visor interactivo Viser en CPU con los extras `mjwarp` y `viewer`; integración con `deploy/unitree_rl_lab/INTEGRATION.md` para el flujo de robótica.
- Latencia y rendimiento: 0,331 ms por llamada y 50,57× de margen respecto a un presupuesto de 20 ms; el throughput de entrenamiento fue de 126 786,7 FPS.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto o entrada | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FlashMimic (este checkpoint) | RL sin modelo para Unitree G1 29-DoF | no disponible | 1749 dimensiones de observación, 29 acciones | 99,992 % Uni y 95,201 % Strict en BONES-SEED; 95,13 % SM en LAFAN1-862; 0,331 ms en CPU | Apache-2.0 | Hugging Face, código en GitHub y página del proyecto |
| Otros checkpoints de flashmimic | RL para seguimiento de movimiento humanoide | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos de motion tracking humanoide alternativos (por ejemplo, métodos de seguimiento general citados en la literatura) | RL o imitación para humanoides | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay en la información proporcionada datos de otros checkpoints ni de modelos comparables equivalentes, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Es un checkpoint de simulación y Sim2Sim entrenado con PD/DR estándar (`configs/g1_default.yaml`); la model card advierte explícitamente de que no debe desplegarse directamente en un Unitree G1 físico sin reentrenar con el preset de hardware `configs/g1_real.yaml`, verificar el modo de par de los actuadores y completar las comprobaciones de seguridad de `docs/DEPLOYMENT_G1.md` y `deploy/unitree_rl_lab/INTEGRATION.md` con una eslinga de seguridad.
- La configuración `params/deploy.yaml` usa `enable_joint_limit_clamp: false` y `enable_torque_guard: false`, con `bad_orientation_limit_rad: 1.0`; para activar los límites software conservadores (88 Nm en cadera pitch, 35 Nm en tobillo y cintura) hay que reexportar desde `actor_ema.pt` con `--enable-joint-limit-clamp --enable-torque-guard`.
- El rendimiento cae sensiblemente al pasar de la métrica Uni a Strict en BONES-SEED (99,992 % a 95,201 %) y en LAFAN1-862 (95,13 % Pass a 65,89 % Strict), y la deriva aumenta en LAFAN1-862 hasta 210,2 mm.
- En acrobacias dinámicas se registran 8 volteretas fallidas de 58 (50/58), por lo que no hay garantía de éxito en todas las maniobras.
- No hay información sobre sesgos, riesgos de alucinación ni capacidades lingüísticas porque el modelo no es un modelo de lenguaje.
- La licencia es Apache-2.0, pero existen atribuciones de terceros que deben respetarse según `THIRD_PARTY_LICENSES.md`.
- La información sobre cuantización y parámetros totales no está disponible, lo que limita la estimación de requisitos de memoria en GPU.
- El modelo tiene 0 descargas y 0 me gusta en el momento de la consulta y el identificador de arXiv del artículo figuraba como pendiente de asignación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/caozx1110/FlashMimic
- Página del proyecto: https://flashmimic.github.io
- Repositorio de código: https://github.com/caozx1110/FlashMimic
- Artículo (preprint, identificador arXiv pendiente de asignación): arXiv:2605.30313 según las etiquetas de la ficha de Hugging Face
- Licencia Apache-2.0: archivo `LICENSE` en el repositorio del modelo y en el código
- Atribuciones de terceros: archivo `THIRD_PARTY_LICENSES.md`
- Documentación de preparación de datos: `docs/DATA_PREPARATION.md` en el repositorio
- Documentación de despliegue en G1: `docs/DEPLOYMENT_G1.md` en el repositorio
- Integración con unitree_rl_lab: `deploy/unitree_rl_lab/INTEGRATION.md` en el repositorio
