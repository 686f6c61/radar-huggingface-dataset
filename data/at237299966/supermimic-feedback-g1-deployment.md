# at237299966/supermimic-feedback-g1-deployment

## Resumen

SuperMimic G1 feedback deployment es un archivo de checkpoints de políticas de control para el robot humanoide Unitree G1, desarrollado por el usuario at237299966. El repositorio agrupa los modelos entrenados en un proyecto de imitación de movimiento con realimentación de un world model: 398 políticas y 899 paquetes de despliegue en formato ONNX, además de 565 pesos en PyTorch. El objetivo es servir como banco de pruebas reproducible para investigar control robusto frente a perturbaciones externas y cambios de dinámica en el robot.

La arquitectura combina un actor residual (`residual_v1`) que actúa sobre una base congelada más un world model que aporta realimentación en línea. El contexto de inferencia es espacio-tiempo continuo: observación de 99 dimensiones con 10 fotogramas de historial y 10 fotogramas futuros de referencia (730 dimensiones de *goal*), a 50 Hz. El paquete ONNX es el formato de despliegue principal, aunque el propio autor advierte que **no es un SDK de control de robot ni un controlador TorchScript listo para hardware**.

Su relevancia ahora es que empuja la investigación abierta hacia control de humanoides con realimentación de modelos aprendidos, cubriendo 29 articulaciones y tolerancia a perturbaciones. Sin embargo, todos los resultados son de simulación y no existe validación en máquina real, por lo que debe evaluarse como material de investigación y no de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor residual (`residual_v1`) sobre base congelada + world model de realimentación |
| Parametros totales | No disponible (los checkpoints pesan 68,5 MiB en baseline B/F/M y 247,6 MiB en RF/RM/S/SC) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 99 dimensiones por observación, 10 fotogramas de historial, 730 dimensiones de goal futuro (10 fotogramas), 140 dimensiones de entrada de feedback |
| Tipos de cuantizacion | No disponible; la distribución es en punto flotante (ONNX y PyTorch) |
| Idiomas soportados | zh, en (tags); la política de control no es un modelo de lenguaje |
| Licencia | No disponible; el autor indica que "el archivo no especifica licencia adicional para los pesos" |
| Formato de pesos | ONNX (paquetes de despliegue) y PyTorch (`ckpt_*.pt`) |
| Tamaño del repositorio | 122,9 GB |
| Frecuencia de control | 50 Hz (periodo de 0,02 s) |
| Entradas del feedback | 140 dimensiones `[slow_c / sigma, previous_innovation / sigma]`, ganancia del observador lento 0,1 |
| Fecha de creación | 2026-11-30 |
| Última actualización | 2026-12-24 |

## Arquitectura y entrenamiento

Los modelos se estructuran como un actor base congelado (`base.*`) más una firma residual (`delta.*`), cuyas salidas se suman para producir la acción de control. Los modelos con realimentación (RF, RM, S, SC) incluyen además un world model (`wm`) en el mismo checkpoint: el actor consume un vector de 140 dimensiones formado por el estado lento normalizado y la innovación previa normalizada, que debe actualizarse tras ejecutar cada acción y obtener el siguiente estado. Las operaciones de entrenamiento incluyen un actor, un world model y un crítico, pero en despliegue solo se usa el actor y el world model congelado (`eval()` y sin gradiente).

El entrenamiento se realiza por completo en simulador, no con datos de robot real. Las variantes cubren tres mecanismos: datos de fuerza externa simulada, datos de perturbación multi-mecanismo (R`, `M`), y perturbaciones sintéticas con compensación ligera (`SC`). B y F/M/S/SC se entrenaron con 12.000 o 18.000 iteraciones y seed 0. Las configuraciones de referencia de movimiento se basan en el dataset LAFAN1 (CC BY-NC-ND 4.0) reconstruido en descarga mediante `restore_motion_assets.py`. No hay RLHF ni DPO porque no se trata de un modelo de lenguaje.

## Capacidades

- Generación de acciones de control articular para el robot humanoide Unitree G1 con 29 articulaciones a 50 Hz.
- Control de locomoción: paquetes de despliegue específicos para `stand20`, `walk28` y `walk39` (correspondientes a tareas de pie y marcha con distintos objetivos de cadencia/velocidad).
- Realimentación en línea con un world model que estima innovación y un observador lento para resistencia a perturbaciones externas.
- Robustez investigada frente a fuerza externa y cambios de dinámica (mecanismos forzados y multi-mecanismo en simulación).
- Inferencia directa en CPU para carga y paso hacia delante, según el script `verify_bundle.py`.
- Convenciones de observación: 99 dimensiones por fotograma, historial de 10, goal futuro de 10 y reset que debe reinicializar *slow/fast feedback* y la acción previa.
- Conversión de acciones a objetivos articulares según `assets/robot_contract.json` (orden de 29 articulaciones, ángulos por defecto, constantes PD y escalas).
- No es un modelo de lenguaje ni soporta tool calling, visión, audio ni generación de texto general.

## Casos de uso

- Investigación de control robusto: usar los paquetes ONNX de `stand20`, `walk28` y `walk39` en un simulador compatible para comparar el método B frente a F, RF, S y SC bajo fuerza externa simulada.
- Evaluación de exposición a perturbaciones: emplear `general_fb_v1/MAD_s4_u4000` (fuerza no vista, motor desajustado) como candidato principal en pruebas de empuje para medir estabilidad.
- Selección de política con menor caída: usar `general_fb_v1/D_s1_u2000` (con menor número de caídas en simulación) como línea base en escenarios con fuerza externa.
- Integración en un pipeline de simulación de locomoción: consumir la salida del actor a 50 Hz y comparar la referencia LAFAN1 reconstruida con el estado del robot para el cálculo de seguimiento.
- Benchmark de cadenas de realimentación: implementar el bloque de actualización de innovación posterior a cada acción y medir el efecto del observador lento (ganancia 0,1) sobre la desviación de seguimiento.
- Verificación de integridad de réplica: ejecutar `verify_bundle.py` en CPU para validar SHA256, dimensiones y errores de escala del feedback antes de lanzar experimentos en GPU.
- Comparativa de métodos de entrenamiento: usar `push_hold_v2/ELN_ctrl_s22_u4000` y `push_hold_v2/EL_hp_s10_u2500` como primer test en la tanda `g1_20261220_all`.
- Reconstrucción reproducible del dataset de referencia: ejecutar `restore_motion_assets.py` con los CSV originales de LAFAN1 para verificar SHA256 de 40 archivos y regenerar los assets a 50 Hz sin dependencia de GPU.
- Prueba de reset independiente: usar la ventana de 57-65 s de `sprint1_subject4` (ID 27) como escenario de prueba para validar la inicialización de feedback al resetear el episodio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo menciona de forma cualitativa que, en simulación, `general_fb_v1/MAD_s4_u4000` obtiene el mejor rendimiento frente a fuerza externa no vista y que `general_fb_v1/D_s1_u2000` sufre menos caídas. No hay cifras de recompensa, error de seguimiento ni tasa de caídas publicadas.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Los checkpoints individuales pesan entre 68,5 MiB y 247,6 MiB, pero el repositorio completo ocupa 122,9 GB, por lo que el almacenamiento en disco es el requisito dominante.
- GPU recomendadas: no disponibles. El propio script de verificación `verify_bundle.py` ejecuta la carga estricta y la pasada hacia delante en CPU, lo que sugiere que la inferencia por política es asequible en hardware modesto.
- Cabía en GPU de consumo: no hay requisitos declarados. Por tamaño de checkpoint (decenas o cientos de MiB), la inferencia de una política individual es previsiblemente viable en GPU de consumo y en CPU, pero no hay medida publicada.
- Opciones de despliegue: paquetes ONNX (formato principal de despliegue) y pesos PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI. El archivo incluye `code/` y `reference_source/` como referencia para adaptación, no como motores listos.
- Latencia y throughput: no disponibles. La frecuencia objetivo del lazo de control es 50 Hz (20 ms de periodo), pero no hay medición de latencia del actor ni del world model.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos de control de humanoides con los que comparar parámetros, contexto, rendimiento, licencia y disponibilidad. Dentro del propio repositorio, la comparación útil es entre variantes: B (base normal, 12.000 iteraciones), F (fuerza externa), M (multi-mecanismo), RF (forzada con feedback del WM), RM (multi-mecanismo con feedback del WM), S (sintética *plain*) y SC (sintética con restricción de compensación ligera).

| Variante | Método | Tamaño aproximado | Iteraciones |
|---|---|---:|---:|
| B | Base normal | 68,5 MiB | 12.000 |
| F | Fuerza externa sim | 68,5 MiB | 18.000 |
| M | Multi-mecanismo sim | 68,5 MiB | 18.000 |
| RF | Fuerza + WM feedback | 247,6 MiB | 18.000 |
| RM | Multi-mecanismo + WM feedback | 247,6 MiB | 18.000 |
| S | Sintética *plain* | 247,6 MiB | 18.000 |
| SC | Sintética + `comp_low` | 247,6 MiB | 18.000 |

## Limitaciones y advertencias

- Sin licencia de pesos declarada: la licencia de los pesos no está disponible; las licencias Apache-2.0 y MIT del código upstream no cubren los pesos ni los datos de movimiento de terceros.
- Dependencia de LAFAN1 con CC BY-NC-ND 4.0: los datos de movimiento originales tienen licencia no comercial y sin derivadas; el repositorio no los rediste y el usuario debe descargarlos y reconstruirlos bajo sus propios términos.
- Sin validación en máquina real: el autor afirma explícitamente que la verificación se limita a integridad de ficheros y carga/pasada hacia delante en CPU. No es un SDK, ni un ONNX controlable, ni un TorchScript listo para hardware.
- El paquete `g1_20261217_b1` está marcado como **REVIEW_ONLY** para revisión de postura de pie y no tiene validación de control en robot real.
- Falta de interfaces de hardware: el repositorio no implementa estimación de estado, mapeo de articulaciones, sincronización temporal, envío PD ni lógica de terminación; el adaptador es responsabilidad del usuario.
- Requisito de pairing estricto: actor, world model y estadísticas deben usarse del mismo checkpoint. Cargar RF/RM/S/SC sin la combinación correcta rompe la inferencia. No hace falta cargar B para RF/RM/S/SC, ya que B es un control independiente.
- Escalado de acciones ambiguo: `provenance/training_action_std_not_control_scale.json` es una estadística de pérdida de entrenamiento y no debe usarse como escala de control; el contrato de acción correcto es `assets/robot_contract.json`.
- Riesgo de alucinación del world model: no hay métricas publicadas de error del world model ni de degradación a largo plazo; el feedback depende de un observador lento cuya ganancia (0,1) no aparece calibrada con datos reales.
- Precisión numérica: la reconstrucción CPU de los assets cinemáticos puede diferir ligeramente de los tensores GPU originales; hay que verificarlo con los manifiestos generados.
- Idiomas y propósito: los tags zh/en no implican capacidades de lenguaje; el artefacto es exclusivamente de control robótico.
- Contenido del repositorio: 122,9 GB con archivos redundantes (los ONNX de despliegue además de los pesos PyTorch) y numerosas variantes no evaluadas que el autor descarta explícitamente del archivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/at237299966/supermimic-feedback-g1-deployment
- Dataset de retargeting LAFAN1: https://huggingface.co/datasets/lvhaidong/LAFAN1_Retargeting_Dataset
- Documentación de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Lanzamientos internos enumerados en el repositorio anterior: `releases/g1_20261221_general/README.md`, `releases/g1_20261220_all/README.md`, `releases/g1_20261217_b1/README.md`, todos ellos presentes en el mismo repositorio.
- Paper, blog y demo: no disponibles en la información proporcionada.
