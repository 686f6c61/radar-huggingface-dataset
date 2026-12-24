# hw-arm-towel/pi05-encos-fold-towel-93

## Resumen

π0.5 Encos fold-towel-93 es un modelo de vision-language-action (VLA) para robótica, desarrollado por el usuario `hw-arm-towel`, obtenido mediante ajuste fino supervisado de todos los parámetros de `pi05_base` de Physical Intelligence. El modelo resuelve la tarea concreta de plegar toallas con dos brazos (Encos), traduciendo observaciones visuales y de estado articular en secuencias de acciones de control. Es relevante porque publica checkpoints completos de robótica en JAX/Orbax con pesos EMA, estadísticas de normalización y código de inferencia independiente, algo poco habitual en modelos VLA abiertos.

La arquitectura subyacente es π0.5, un modelo VLA que combina un backbone de visión-lenguaje con un generador de flujo de acciones (flow matching). Las entradas son tres imágenes RGB (cabeza y muñecas izquierda y derecha) redimensionadas a 224×224, un vector de estado de 16 dimensiones y una instrucción textual fija ("fold a towel with both arms"). La salida es un chunk de 50 frames de acciones absolutas de 16 dimensiones (14 articulaciones más pinzas).

El repositorio ocupa 112 GB e incluye varias rutas de entrenamiento: la ruta original de 92 episodios, versiones con datos ampliados (321 episodios), datos de plegado plano y una continuación hasta 50.000 actualizaciones. Cada checkpoint pesa aproximadamente 12,44 GB. No se han publicado resultados de éxito en robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (π0.5): backbone VLM + flow matching para acciones |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (secuencia de acciones de 50 frames) |
| Tipos de cuantizacion | no disponible (pesos JAX/Orbax en precisión de entrenamiento) |
| Idiomas soportados | zh, en (la instrucción de la tarea es en inglés) |
| Licencia | apache-2.0-and-gemma-terms (con NOTICE adicional) |
| Formato de pesos | JAX Orbax (checkpoint JAX), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de `pi05_base` y aplica ajuste fino supervisado de todos los parámetros (no LoRA). La entrada son tres cámaras RGB, un estado de 16 dimensiones y una instrucción fija; el estado se cuantiza mediante normalización por cuantiles q01/q99 y se integra en la entrada de lenguaje. El objetivo de supervisión es un chunk de 50 frames (aproximadamente 1,67 s) de objetivos absolutos de articulación y pinza, rellenados internamente de 16 a 32 dimensiones y recortados de vuelta al inferir.

El entrenamiento emplea flow matching: se añade ruido gaussiano a las acciones reales con coeficientes temporales y el modelo predice el campo de flujo que las denoisa. No se activaron el GP prior de SANE, GPR, OT coupling ni DSRL noise. La ruta principal se entrenó con 2× H200, FSDP=2, batch global 16, AdamW con warmup de 1000 pasos hasta 5e-5 y descenso coseno a 5e-6, EMA=0,99, semilla 42 y 20.000 actualizaciones (unas 3 h 8 min). La continuación a 50k añade 30.000 actualizaciones en una sola H200 (unas 6 h), manteniendo batch global 16, EMA 0,99 y LR 5e-6.

El dataset base es `hw-arm-towel/fold-towel-93` (LeRobot v3, revisión `90b2600692475ca6f9cea3a40dd60206697b13a6`): 92 episodios, 361.507 frames a 30 FPS, con tres cámaras RGB. Otras rutas usan 321 episodios con divisiones 255/33/33 o 45/7/7 y datos `hw-arm-towel/fold-flat-towel`. El código deriva de Linux-2023/SANE (commit `c9d724a`) y del upstream Physical-Intelligence/openpi.

## Capacidades

- Generación de acciones motrices de doble brazo para plegado de toallas a partir de observaciones multimodales.
- Procesamiento de visión múltiple: tres cámaras RGB sincronizadas (cabeza y ambas muñecas).
- Condicionamiento por instrucción en lenguaje natural, con vocabulario en chino e inglés.
- Predicción de chunks de acción de 50 frames (16 dimensiones: 14 articulaciones y 2 pinzas).
- Inferencia de flujo mediante flow matching con integración en 10 pasos.
- Variantes entrenadas sobre distintos conjuntos de datos (original, datos ampliados, plegado plano, mezcla 159).
- Exportación de checkpoints con pesos EMA y estadísticas de normalización incluidas para reproducción.
- No se documentan tool calling, razonamiento multi-paso ni capacidades de audio en la información disponible.

## Casos de uso

- Plegado robotizado de toallas en un entorno de laboratorio: el modelo genera directamente las acciones de las dos pinzas a partir de las tres cámaras, siendo adecuado porque la salida está en espacio articular absoluto y las estadísticas de normalización van incluidas en el checkpoint.
- Investigación en modelos VLA: sirve como base reproducible para compara arquitecturas o protocolos de entrenamiento, dado que el repositorio publica configuraciones, commits y scripts de inferencia.
- Evaluación de políticas por imitación: se pueden ejecutar inferencias offline sobre observaciones `.npz` con `inference.py` o `load_policy().infer(obs)` para estudiar el error de apertura sobre episodios grabados.
- Desarrollo de pipelines de datos robóticos: los scripts y la normalización específica (`encos_full321005_train255`, `encos_full321_train255`) sirven de plantilla para adaptar otros conjuntos LeRobot v3.
- Integración en entorno simulado: el formato de observaciones y acciones permite alimentar un simulador de robótica que replique las 14 articulaciones y pinzas Encos.
- Prototipado de control con fine-tuning: con las variantes hasta 50k y el código de recuperación de estado de entrenamiento, se puede continuar el ajuste con datos propios sobre el backbone π0.5.
- Demostración de inferencia en JAX con aceleración GPU: la liberación en Orbax permite ejecutar en un solo H200 y validar formatos de checkpoint y carga de pesos EMA.

## Benchmarks y rendimiento

Los resultados publicados corresponden a comparaciones de validación sobre datos que participaron en entrenamiento (evaluación de ajuste abierto), no a generalización en robot real. Para los checkpoints originales de 20k/18k (datos de las grabaciones 0, 45 y 91, 343 orígenes de predicción, 17.041 frames futuros válidos):

| checkpoint (paso de directorio) | actualizaciones reales | MAE articular / rad | RMSE articular / rad | precisión pinza |
|---|---:|---:|---:|---:|
| 14000 | 14001 | 0,039622 | 0,074253 | 94,84 % |
| 16000 | 16001 | 0,035169 | 0,066734 | 95,39 % |
| 18000 | 18001 | 0,033020 | 0,062909 | 95,63 % |
| 19999 | 20000 | 0,030427 | 0,058445 | 96,19 % |

Resultados de validación de otras rutas publicadas:

| variante | métrica | valor |
|---|---|---|
| full321003-resume10k-to50k-step-50000 | MAE articular (33 validación) | 0,08952054 rad |
| full321003-resume10k-to50k-step-50000 | precisión pinza | 87,1916 % |
| flat-towel-B-from-pi05-base-step-50000 | MAE articular | 0,06111723 rad |
| flat-towel-B-from-pi05-base-step-50000 | precisión pinza | 90,20 % |

Para la continuación a 50k se reporta loss medio de log de 0,00424 en las últimas 1000 actualizaciones frente a 0,00696 del 20k, pero no se ha ejecutado la misma evaluación offline ni pruebas en robot real. No hay resultados MMLU, HumanEval, GSM8K ni otros benchmarks generales publicados.

## Requisitos de hardware

- Tamaño de checkpoint: aproximadamente 12,44 GB por carpeta, solo pesos EMA y estadísticas de normalización; el estado del optimizador (AdamW) no se distribuye.
- GPU recomendada: H200 (validación realizada en una sola H200); entrenamiento principal en 2× H200 con FSDP=2.
- GPU consumer: no se especifica compatibilidad; al ser checkpoints JAX/Orbax en precisión de entrenamiento, no se documenta despliegue en RTX 4090 ni en GPUs de menor capacidad.
- Despliegue: inferencia mediante `openpi`/JAX con `inference.py`, `inference_flat_towel.py`, `inference_full321.py`, `inference_full321005.py` e `inference_mix159.py`. No se soporta `AutoModel.from_pretrained` ni las clases PyTorch de LeRobot ni, presumiblemente, llama.cpp, vLLM, Ollama o TGI.
- Entorno: Ubuntu, Python 3.11 y CUDA NVIDIA; dependencias en `requirements-inference.txt`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado resultados de benchmarks ni especificaciones de modelos comparables en la información disponible. Como referencia contextual, el modelo deriva de π0.5 de Physical Intelligence (`pi05_base`), pero no se facilitan sus métricas ni parámetros para establecer una comparación cuantitativa. Tampoco se conocen alternativas del mismo dominio (plegado de toallas con robots Encos) en la información recibida.

## Limitaciones y advertencias

- No existfen resultados de éxito en robot real ni de generalización: las métricas publicadas son de ajuste abierto sobre datos que participaron o se solapan con el entrenamiento.
- La evaluación del checkpoint 20k/18k se realizó sobre las mismas grabaciones usadas en entrenamiento (0, 45 y 91), por lo que las cifras no deben interpretarse como generalización.
- La continuación a 50k no ha sido evaluada con el mismo protocolo ni en robot real; la bajada de loss no garantiza mejores acciones.
- Instrucción fija de la tarea; no se documenta flexibilidad de comandos en lenguaje natural más allá de "fold a towel with both arms".
- El modelo está especializado en una tarea y un conjunto de robots Encos (14 articulaciones y pinzas); no se documenta transferencia a otras morfologías.
- Los checkpoints son JAX/Orbax; no se cargan con PyTorch ni LeRobot directamente, lo que limita su integración en stacks habituales.
- Dependencias de software específicas (SANE/openpi, versiones de JAX y commits concretos) pueden provocar diferencias numéricas entre configuraciones de una y varias GPU.
- La licencia combina Apache 2.0 y términos Gemma; es necesario revisar el NOTICE para uso comercial y de redistribución.
- El dataset base `fold-towel-93` tiene acceso independiente del repositorio del modelo, por lo que su uso requiere permisos adicionales.
- El repositorio pesa 112 GB y cada checkpoint 12,44 GB; hay que descargar selectivamente con `allow_patterns`.
- Sesgos y riesgos de alucinación: no disponibles en la información proporcionada; al tratarse de un modelo de acción robótica, la inferencia incorrecta puede derivar en movimientos inseguros.

## Enlaces

- Hugging Face: https://huggingface.co/hw-arm-towel/pi05-encos-fold-towel-93
- Licencia (NOTICE): https://huggingface.co/hw-arm-towel/pi05-encos-fold-towel-93/blob/main/NOTICE
- Informe de entrenamiento towel-fold-edited-301-50k: https://huggingface.co/hw-arm-towel/pi05-encos-fold-towel-93/blob/main/training-reports/towel-fold-edited-301-50k/README.md
- Material de aceptación (ZIP 301-50k): https://huggingface.co/hw-arm-towel/pi05-encos-fold-towel-93/resolve/main/training-reports/towel-fold-edited-301-50k/pi05-towel-edited-301-50k-training.zip?download=true
- Checkpoints towel-fold-edited-301: https://huggingface.co/hw-arm-towel/pi05-encos-fold-towel-93/tree/main/towel-fold-edited-301-from-pi05-base-step-50000
- Repositorio Linux-2023/SANE: https://github.com/Linux-2023/SANE
- Repositorio Physical-Intelligence/openpi: https://github.com/Physical-Intelligence/openpi
