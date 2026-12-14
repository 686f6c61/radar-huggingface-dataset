# hw-arm-towel/pi05-encos-fold-towel-93

## Resumen

π0.5 · Encos es un modelo de visión-lenguaje-acción (VLA) derivado de `pi05_base` de Physical Intelligence, especializado en la tarea de doblar toallas con un brazo robótico dual. El autor, `hw-arm-towel`, ha realizado un ajuste fino supervisado de todos los parámetros sobre 92 episodios de demostración (361.507 fotogramas a 30 FPS) capturados con el robot Encos, con tres cámaras RGB (cabeza, muñeca izquierda y muñeca derecha) y una interfaz de 16 dimensiones de estado/acción. El repositorio contiene múltiples checkpoints de inferencia en formato JAX/Orbax, cada uno con sus estadísticas de normalización y código de inferencia independiente.

El modelo resuelve un problema muy concreto: la manipulación bimanual de tejidos deformables, una tarea notoriamente difícil por la variabilidad de la geometría de la tela y la necesidad de coordinar ambos brazos. Sigue la arquitectura π0.5, que combina un backbone de visión-lenguaje con un cabezal de acciones entrenado mediante flow matching, y acepta una instrucción fija en lenguaje natural ("fold a towel with both arms") junto con las tres imágenes y el estado articular actual para predecir una secuencia de 50 acciones futuras (unos 1,67 segundos).

Es relevante ahora porque ejemplifica el patrón de adaptación de modelos VLA fundacionales a tareas específicas de robot real: el autor publica checkpoints con métricas de validación abierta (MAE articular y precisión de pinza), documenta la ruta de entrenamiento con FSDP sobre 2×H200 y deja claro qué está validado y qué no. La licencia combina Apache 2.0 con los términos de Gemma, lo que condiciona su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (π0.5) con flow matching; backbone VLM + cabezal de acciones |
| Parámetros totales | no disponible (el repo pesa 112 GB, pero incluye múltiples checkpoints; cada checkpoint de inferencia ~12,44 GB) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la entrada es de 3 imágenes 224×224 + estado 16D + instrucción fija) |
| Tipos de cuantización | no disponible (se distribuyen pesos JAX/Orbax sin cuantizar) |
| Idiomas soportados | zh, en (la instrucción de tarea está fijada en inglés) |
| Licencia | apache-2.0-and-gemma-terms (ver NOTICE) |
| Formato de pesos | JAX/Orbax (no compatible con `AutoModel.from_pretrained` ni con las clases de política PyTorch de LeRobot) |

## Arquitectura y entrenamiento

El modelo parte de `pi05_base` y se ajusta con supervisión completa (no LoRA) sobre el dataset `hw-arm-towel/fold-towel-93` (revisión fijada `90b2600...`), compuesto por 92 episodios, 361.507 fotogramas a 30 FPS y tres flujos RGB. Cada muestra incluye tres imágenes redimensionadas con preservación de aspecto y relleno a 224×224, un estado de 16 dimensiones y la instrucción fija "fold a towel with both arms". El estado y las acciones se normalizan por cuantiles q01/q99 del propio dataset, y π0.5 discretiza el estado normalizado para incorporarlo a la entrada de lenguaje.

El objetivo de supervisión es una secuencia de 50 fotogramas futuros (~1,67 s) de acciones absolutas de articulación y pinza en 16 dimensiones; internamente se rellena a 32 dimensiones y se recorta a 16 a la salida. El entrenamiento usa flow matching: se añade ruido gaussiano mezclado con un coeficiente temporal a las acciones reales y el modelo predice el campo de flujo de desruido, que en inferencia se integra desde ruido en 10 pasos. No se activan las variantes GP prior, GPR, OT coupling ni DSRL noise de SANE.

La configuración formal fue de 2×H200 con FSDP=2, batch global de 16, 20.000 actualizaciones de optimización, AdamW con warmup de 1.000 pasos hasta 5e-5 y decaimiento coseno hasta 5e-6, EMA=0,99 y semilla 42, con una duración aproximada de 3 h 8 min. Posteriormente se publicó una extensión de 50.000 actualizaciones (checkpoint `step-49999`) que reanuda desde el estado de 20k con AdamW y EMA y añade 30.000 pasos en una sola H200 (unas 6 horas), manteniendo el batch global de 16 y la tasa de 5e-6 tras el paso 20k. El código se basa en el fork `Linux-2023/SANE` (commit `c9d724a`) sobre el upstream `Physical-Intelligence/openpi`.

## Capacidades

- Predicción de acciones motoras bimanuales: genera secuencias de 50 acciones absolutas de 16 dimensiones (articulaciones y pinza) a partir de observaciones visuales y de estado.
- Condicionamiento por lenguaje: acepta una instrucción textual de tarea, aunque en este ajuste está fijada a "fold a towel with both arms".
- Percepción multimodal: procesa simultáneamente tres vistas RGB (cabeza, muñeca izquierda y muñeca derecha) a 224×224.
- Razonamiento visomotor implícito: el backbone VLM aporta comprensión semántica de la escena y de la tela, y el cabezal de flow matching traduce esa representación en trayectorias articulares.
- Ejecución de tareas de manipulación deformable: doblado de toallas con coordinación de ambos brazos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible en el sentido de agentes software; la planificación es de horizonte corto (50 pasos, ~1,67 s).
- Capacidades multilingües: la model card declara zh y en, pero la instrucción de tarea está fijada en inglés.
- Capacidades especiales: checkpoints de inferencia con pesos EMA y estadísticas de normalización incluidas; no incluye estados de optimizador ni vídeos de entrenamiento originales.

## Casos de uso

- Doblado automatizado de toallas en entornos domésticos o de lavandería industrial: el modelo ejecuta la política completa de plegado bimanual a partir de tres cámaras y una instrucción fija, adecuado para prototipos de robot de servicio que ya dispongan de la pinza y la cinemática del Encos.
- Investigación en manipulación deformable: sirve como línea base reproducible para comparar estrategias de flow matching, horizontes de acción o normalización de estados en tareas con tela, gracias a los checkpoints publicados con métricas de validación abierta.
- Evaluación de adaptación de VLA fundacionales: permite estudiar cuánto rendimiento se obtiene al ajustar `pi05_base` con ~92 episodios y 20k-50k pasos, y comparar rutas de datos (321 episodios completos, 159 mixtos, 45/7/7 de nueva data plana).
- Generación de datos sintéticos de trayectorias: las predicciones de 50 pasos pueden usarse como propuestas para filtrado o aumento de datos antes de un despliegue real.
- Despliegue en laboratorio con GPU de 24 GB o superior: al ser un checkpoint JAX de ~12,44 GB, puede cargarse en una GPU de gama alta de consumo o profesional para experimentación offline, siempre que se instale el runtime `openpi` y el tokenizador incluidos.
- Pruebas de robustez ante variaciones de iluminación y posición de la tela: el modelo puede evaluarse con las tres vistas y el estado actual para medir la degradación de la precisión de pinza en condiciones no vistas.
- Integración en pipelines de verificación offline: el script `inference.py` permite pasar un `.npz` de observación y obtener un `.npy` de acciones, útil para validación automatizada antes de pruebas en robot real.

## Benchmarks y rendimiento

Los datos publicados corresponden a métricas de validación abierta (no a benchmarks estándar como MMLU o HumanEval, que no aplican a un modelo VLA). La tabla siguiente recoge la comparación de checkpoints sobre el conjunto de validación de 33 episodios de la ruta de 321 episodios completos:

| Checkpoint | Actualizaciones | MAE articular (rad) | RMSE articular (rad) | Precisión de pinza |
|---|---:|---:|---:|---:|
| step-14000 | 14.001 | 0,039622 | 0,074253 | 94,84 % |
| step-16000 | 16.001 | 0,035169 | 0,066734 | 95,39 % |
| step-18000 | 18.001 | 0,033020 | 0,062909 | 95,63 % |
| step-19999 | 20.000 | 0,030427 | 0,058445 | 96,19 % |

Otras métricas publicadas en la model card:

| Ruta / checkpoint | MAE articular (rad) | Precisión de pinza | Conjunto |
|---|---:|---:|---|
| full321003-resume10k-to50k-step-50000 | 0,08952054 | 87,1916 % | Validación de 33 episodios |
| flat-towel-B-from-pi05-base-step-50000 | 0,06111723 | 90,20 % | Validación 45/7/7 |

Advertencias del autor: la tabla de 14k-19.999 se calculó sobre datos que participaron en el entrenamiento (ajuste abierto en train), por lo que no mide generalización ni éxito en bucle cerrado. El checkpoint de 50k no se ha sometido al mismo protocolo de reproducción ni a pruebas en robot real. No hay resultados de tasa de éxito en hardware físico.

## Requisitos de hardware

- VRAM estimada para inferencia: cada checkpoint de inferencia pesa ~12,44 GB; el autor sugiere preparar una GPU de nivel 24 GB, aunque no se ha medido el mínimo real.
- GPU recomendadas: H200 (única verificada en la validación), A100/H100 como alternativas razonables por memoria; el autor no ha probado otros modelos.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) o RTX 3090 (24 GB), pero no está verificado; por debajo de 24 GB no hay datos.
- Opciones de despliegue: runtime `openpi` con JAX/Orbax; scripts `inference.py` e `inference_flat_towel.py`; no compatible con `AutoModel.from_pretrained`, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La inferencia usa integración de flow matching en 10 pasos con semilla fija, pero no se publican tiempos por paso ni FPS en robot.
- Dependencias: Ubuntu, Python 3.11, CUDA, `huggingface_hub==0.32.3`; el repositorio incluye `runtime/`, `tokenizer/` y `requirements-inference.txt`.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π0.5 · Encos (este modelo) | VLA ajustado para doblar toallas | no disponible | 50 acciones (~1,67 s) | apache-2.0-and-gemma-terms | Hugging Face, JAX/Orbax |
| `pi05_base` (Physical Intelligence) | VLA fundacional | no disponible | no disponible | no disponible | Repositorio openpi de Physical Intelligence |
| Modelos VLA de propósito general (p. ej. OpenVLA, RT-2) | VLA generalistas | no disponible en esta ficha | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables entre estos modelos en la información proporcionada; la comparación directa de rendimiento no es posible.

## Limitaciones y advertencias

- Especialización extrema: el modelo está entrenado exclusivamente para doblar toallas con el robot Encos y una instrucción fija; no generaliza a otras tareas ni a otras morfologías sin reentrenamiento.
- Sin validación en robot real: el autor indica explícitamente que no hay resultados de tasa de éxito en hardware físico; las métricas son de validación abierta.
- Riesgo de sobreajuste: la tabla de checkpoints 14k-19.999 se midió sobre datos de entrenamiento, por lo que no refleja generalización.
- El checkpoint de 50k no ha pasado el mismo protocolo de reproducción ni pruebas en robot; la bajada de loss de 0,00696 a 0,00424 no implica mejores acciones.
- Dependencia de la morfología Encos: la interfaz de 16 dimensiones y las estadísticas de normalización están ligadas a ese robot; no se usa la adaptación de 14 dimensiones de Piper.
- Restricciones de licencia: la licencia combina Apache 2.0 con los términos de Gemma, lo que puede imponer condiciones adicionales al uso comercial; es necesario revisar el archivo NOTICE.
- Idiomas: aunque se declaran zh y en, la instrucción de tarea está fijada en inglés; no hay evidencia de funcionamiento con instrucciones en otros idiomas.
- Formato no estándar: los pesos JAX/Orbax no se cargan con las herramientas habituales de PyTorch o LeRobot, lo que añade fricción de integración.
- Estado de publicación: algunos directorios solo son utilizables cuando aparece `READY.json`; sin ese marcador los archivos pueden estar incompletos.
- Sin datos de sesgos, alucinación o robustez ante condiciones de iluminación adversas más allá de lo indicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hw-arm-towel/pi05-encos-fold-towel-93
- Aviso de licencia (NOTICE): https://huggingface.co/hw-arm-towel/pi05-encos-fold-towel-93/blob/main/NOTICE
- Dataset de entrenamiento: https://huggingface.co/hw-arm-towel/fold-towel-93
- Dataset de nueva data plana: https://huggingface.co/hw-arm-towel/fold-flat-towel
- Repositorio base openpi (Physical Intelligence): https://github.com/Physical-Intelligence/openpi
- Fork de entrenamiento SANE: https://github.com/Linux-2023/SANE
