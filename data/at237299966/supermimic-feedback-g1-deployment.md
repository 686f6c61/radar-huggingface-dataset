# at237299966/supermimic-feedback-g1-deployment

## Resumen
SuperMimic feedback G1 deployment es un archivo de checkpoints y paquetes de despliegue para el control de locomocion y equilibrio del robot humanoide Unitree G1, desarrollado por el usuario at237299966. No es un modelo generativo de lenguaje, sino un conjunto de politicas de control entrenadas en simulacion con arquitecturas de actor residual y world model de retroalimentacion, orientadas a resistencia a perturbaciones externas. El repositorio (123,6 GB) agrupa multiples estudios fechados entre noviembre y diciembre de 2026: pesos PyTorch, exportaciones ONNX para despliegue a 50 Hz y manifiestos con hashes. La relevancia radica en que documenta de forma trazable experimentos de robustez (baseline, fuerza externa, perturbaciones multiples, feedback rapido/lento) para un humanoide comercial, aunque toda la evaluacion es exclusivamente en simulacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de politica (actor residual `residual_v1`) con world model de feedback; no es un transformer |
| Parametros totales | No disponible (tamano de checkpoint: 68,5 MiB para los baseline B/F/M y 247,6 MiB para RF/RM/S/SC) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de historia de 10 frames y referencia futura de 10 frames a 50 Hz |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | zh, en (documentacion de la model card) |
| Licencia | No disponible |
| Formato de pesos | PyTorch checkpoint (`.pt`) y exportaciones ONNX para despliegue |

Dimensiones relevantes de la interfaz de control: observacion de 99 dimensiones, historial de 10 frames, goal de 730 dimensiones (referencia futura de 10 frames), entrada de feedback de 140 dimensiones (`[slow_c / sigma, previous_innovation / sigma]`), periodo de control de 0,02 s (50 Hz), robot de 29 articulaciones.

## Arquitectura y entrenamiento
Las politicas emplean un actor residual: la accion ejecutada es la suma de la salida de una base congelada y una salida de residual (`delta.*`). Los modelos con feedback (RF, RM, S, SC) incorporan un world model (`wm`) y estadisticas propias dentro del mismo checkpoint; la inferencia debe usar de forma emparejada el actor, el world model y las estadisticas del mismo archivo. El feedback de 140 dimensiones combina una componente lenta con ganancia de observador de 0,1 y la innovacion previa normalizada; la innovacion se actualiza tras ejecutar la accion y obtener el siguiente estado.

El entrenamiento se realiza en simulacion. Los datos de "fuerza externa" y "multiples mecanismos" provienen de un simulador, no de captura real. Las referencias de movimiento se derivan del conjunto LAFAN1 Retargeting Dataset, reconstruido localmente a 50 Hz mediante `restore_motion_assets.py`, que verifica los SHA256 de 40 CSV fuente. Se documentan tambien variantes como UniFP (estimacion de fuerza externa con 32 "拍" de historia) y su ablacion sin feedback, con la misma receta de entrenamiento que D_s1. No se detalla la composicion completa del dataset ni el uso de RLHF/DPO (no aplica a este tipo de modelo).

## Capacidades
- Control de equilibrio y locomocion del Unitree G1 en simulacion: paquetes `stand20`, `walk28` y `walk39`.
- Resistencia a perturbaciones externas y a cambios de dinamica simulados (mismatch de motor, multiples mecanismos).
- Feedback con world model en linea (modelos RF, RM, S, SC) y variante rapido + lento (SC, S, RF, RM) con ganancia rapida configurable.
- Operacion a 50 Hz con observacion de 99 dimensiones y referencia futura de 730 dimensiones.
- Paquetes ONNX listos para despliegue y checkpoints PyTorch para adaptacion.
- Sin capacidades de texto, vision, audio ni tool calling; la etiqueta "world-model" se refiere al modelo de dinamica del robot, no a un modelo generativo multimodal.

## Casos de uso
- Control de postura estatica del G1: los paquetes `stand20` permiten mantener equilibrio en bipedestacion ante empujes, empleando los checkpoints con feedback para corregir desviaciones.
- Locomocion con referencia de movimiento: los paquetes `walk28` y `walk39` ejecutan trayectorias de marcha derivadas de LAFAN1 a 50 Hz.
- Banco de pruebas de algoritmos de robustez: el repositorio incluye baseline (B/F/M), feedback (RF/RM) y comparativas (MoMo, F, UniFP, ablacion), util para reproducir experimentos de control.
- Integracion con SDK del robot: los contratos en `assets/robot_contract.json` (orden de 29 articulaciones, angulos por defecto, constantes PD) sirven de base para adaptar las politicas a hardware real.
- Investigacion sobre world models de dinamica en robots humanoides: los checkpoints permiten estudiar la contribucion del feedback comparando con la ablacion sin feedback.
- Validacion de pipelines de despliegue ONNX: los scripts de verificacion (`verify_bundle.py`) comprueban SHA256, dimensiones y forward en CPU, adecuados para integrar en CI antes de pruebas en simulador.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks cuantitativos en la informacion disponible. La model card menciona comparaciones en simulacion (por ejemplo, que `D_s1_u2000` cae menos en simulacion y que `MAD_s4_u4000` rinde mejor ante fuerzas no vistas), pero no incluye cifras.

## Requisitos de hardware
- Inferencia: los checkpoints individuales pesan 68,5 MiB (B/F/M) o 247,6 MiB (RF/RM/S/SC); la carga y el forward en CPU estan verificados por `verify_bundle.py`. La VRAM real no esta especificada.
- GPU recomendadas: no disponibles de forma explicita; las exportaciones ONNX y los paquetes de despliegue estan pensados para ejecucion en el propio controlador del robot o en una maquina de desarrollo.
- No se indica si cabe en GPU consumer; por tamano de pesos, los modelos individuales son pequeños frente a GPU consumer, pero no hay datos oficiales.
- Opciones de despliegue: ONNX Runtime con los paquetes de `releases/` y PyTorch para evaluacion; vLLM, llama.cpp, Ollama y TGI no aplican.
- Latencia y throughput: periodo de control fijado en 0,02 s (50 Hz); no se publican latencias medidas.

## Comparativa con modelos similares

| Modelo | Metodo | Tamano checkpoint | Feedback | Licencia | Fuente |
|---|---|---|---|---|---|
| B | Arena base | 68,5 MiB | No | No disponible | Este repo |
| F | Baseline con fuerza simulada | 68,5 MiB | No | No disponible | Este repo |
| M | Baseline con perturbacion multiple | 68,5 MiB | No | No disponible | Este repo |
| RF | Fuerza + feedback de world model | 247,6 MiB | Si | No disponible | Este repo |
| RM | Perturbacion multiple + feedback | 247,6 MiB | Si | No disponible | Este repo |
| S | Sintetico, `plain` | 247,6 MiB | Si | No disponible | Este repo |
| SC | Sintetico + restriccion de compensacion | 247,6 MiB | Si | No disponible | Este repo |
| UniFP (g1_20261228_unifp) | Estimacion de fuerza externa con 32 "拍" de historial | No disponible | Feedback implicito | No disponible | Este repo |
| MoMo | Feedback de momento (comparativa) | No disponible | Si | No disponible | Este repo |

Otras alternativas externas de politicas para G1: no disponible en la informacion proporcionada.

## Limitaciones y advertencias
- Evaluacion exclusivamente en simulacion: la model card indica que no existe verificacion en hardware real y que el repositorio no es un SDK, controlador TorchScript ni interfaz de control directo.
- Los checkpoints ONNX de `g1_20261217_b1` estan marcados `REVIEW_ONLY` y no han completado validacion de toma de control en robot.
- La licencia no esta especificada; no puede asumirse uso comercial.
- Las referencias de movimiento provienen de LAFAN1 Retargeting Dataset, con licencia CC BY-NC-ND 4.0 indicada por la fuente; el repositorio no redistribuye los CSV y el usuario debe reconstruirlos con `restore_motion_assets.py` respetando esos terminos.
- El feedback debe actualizarse en el orden correcto (ejecutar accion, obtener estado, actualizar innovacion) y el feedback rapido necesita suavizado (`G1_FAST_GAIN=0.1`).
- En inferencia no deben actualizarse los pesos del world model (`freeze_wm: false` / `wm_update: true` solo aplican al entrenamiento).
- La escala de acciones no debe tomarse de `training_action_std_not_control_scale.json`; la conversion correcta esta en `assets/robot_contract.json`.
- Sin soporte de texto, vision ni idiomas adicionales; las etiquetas `zh`/`en` corresponden a la documentacion.
- Riesgo de alucinacion no aplicable; el riesgo principal es la diferencia entre simulacion y hardware real.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/at237299966/supermimic-feedback-g1-deployment
- Documentacion del CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- LAFAN1 Retargeting Dataset: https://huggingface.co/datasets/lvhaidong/LAFAN1_Retargeting_Dataset
- Manifiestos incluidos en el repositorio: `releases/<fecha>/manifest.json`, `releases/<fecha>/SHA256SUMS`, `model_manifest.json`, `provenance/` (rutas dentro del propio repo)
- Scripts de verificacion y reconstruccion: `verify_bundle.py`, `restore_motion_assets.py` (incluidos en el repositorio)
