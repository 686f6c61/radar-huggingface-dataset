# Dexverse-CSI/DexVerse_single_DexFormer_smolvla_full

## Resumen

DexVerse_single_DexFormer_smolvla_full es un checkpoint de política robótica de manipulación diestra (dexterous manipulation) desarrollado por Dexverse-CSI. Se trata de un ajuste fino completo de SmolVLA, un modelo visión-lenguaje-acción (VLA) de tipo transformer, entrenado sobre las 60 celdas de un solo brazo del benchmark DexVerse (10 tareas x 6 manos derechas). El modelo suma 452.717.321 parámetros y el repositorio ocupa 0,9 GB en formato safetensors.

El problema que resuelve es la generalización entre morfologías de mano (cross-embodiment): la política debe operar con seis manos diestras distintas sin recibir el nombre de la mano en la instrucción. Para ello, DexFormer sustituye el token de estado por un codificador de historia agnóstico a la morfología (H=5 pasos de estado, delta de estado y acción previa, mediante un transformer causal) y mapea los dedos a slots canónicos fijos por nombre, sin latente aprendido. El resultado publicado es una tasa de éxito del 71,1 % (2134/3000 episodios) en las 60 celdas.

Es relevante porque documenta una línea base reproducible y de código abierto para políticas VLA cross-embodiment en manipulación diestra, un área donde la mayoría de los checkpoints publicados están restringidos a una sola mano o a un único robot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer VLA (SmolVLA) con codificador de historia causal de 5 pasos (DexFormer) |
| Parametros totales | 452.717.321 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (historia de H=5 pasos de [estado, delta de estado, accion previa]) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones se proporcionan en texto; el entrenamiento no incluye el nombre de la mano) |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint LeRobot `pretrained_model`) |

## Arquitectura y entrenamiento

El modelo parte de SmolVLA, una política visión-lenguaje-acción basada en transformer que consume observaciones visuales, estado del robot e instrucción en lenguaje natural y produce acciones. Sobre esa base, la variante DexFormer introduce dos cambios: (1) un codificador de historia agnóstico a la morfología que reemplaza el token de estado y procesa H=5 pasos de [estado, delta de estado, acción previa] con un transformer causal; y (2) un esquema de slots canónicos de dedos, donde cada dedo se mapea a un slot fijo por nombre, sin latente aprendido, de modo que la política es agnóstica a la mano y actúa en un espacio compartido.

El entrenamiento consistió en un ajuste fino completo de SmolVLA durante 20.000 pasos, con batch global de 128 y semilla 42, sobre las 60 celdas de DexVerse single-arm (10 tareas x 6 manos derechas). Se aplicó un suavizado de acciones con lambda=0,5 sobre los slots de dedo, una cabeza de acción básica y una cámara de muñeca simulada duplicada (x2). La instrucción no incluye el nombre de la mano. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de acciones de manipulación diestra a partir de observaciones visuales, estado del robot e instrucción en lenguaje natural.
- Generalización cross-embodiment: una única política actúa sobre seis morfologías de mano derecha distintas sin conocer explícitamente el nombre de la mano.
- Codificación de historia a corto plazo (H=5 pasos) para capturar dinámica de estado y acciones previas.
- Mapeo canónico de dedos a slots fijos por nombre, lo que permite transferir entre manos con distinto número o disposición de dedos.
- Suavizado de acciones en los slots de dedo (lambda=0,5) para reducir vibración en el control fino.
- Integración con el ecosistema LeRobot mediante el formato de checkpoint `pretrained_model`.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Evaluación reproducible de políticas VLA cross-embodiment: el checkpoint sirve como línea base DexFormer sobre SmolVLA para comparar contra otras arquitecturas en las 60 celdas de DexVerse, usando los mismos layouts de inicio y los límites de pasos de `eval/metrics.json`.
- Manipulación diestra con múltiples manos en un mismo entorno: al no requerir el nombre de la mano en la instrucción, la política puede desplegarse en bancos de pruebas con varias manos derechas sin reentrenar por morfología.
- Investigación en representaciones canónicas de dedos: el diseño de slots fijos por nombre permite aislar el efecto de la representación morfológica frente a latentes aprendidos en experimentos controlados.
- Prototipado de control fino en tareas de destreza: las 10 tareas del benchmark (incluida RotateKnob, simulada con física en CPU) sirven para validar cabezas de acción y esquemas de suavizado antes de escalar a robots reales.
- Integración en pipelines de simulación GPU/CPU: el checkpoint puede ejecutarse en el simulador de DexVerse para generar datos de evaluación o realizar búsquedas de hiperparámetros con física GPU para la mayoría de tareas y CPU para RotateKnob.
- Base para ajuste fino en una mano concreta: al estar entrenado en seis manos, el checkpoint puede adaptarse a una mano nueva con menos datos que entrenar desde cero.
- Análisis de robustez a layouts nuevos: los episodios de evaluación usan layouts de inicio distintos de las demostraciones de entrenamiento, lo que permite medir generalización posicional de forma estandarizada.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| DexVerse single, 60 celdas | Tasa de exito (50 episodios por celda, una ronda) | 2134/3000 (71,1 %) |

Los layouts de inicio son nuevos (no coinciden con las demostraciones de entrenamiento) e idénticos para todas las políticas evaluadas. RotateKnob se simula con física en CPU y el resto de tareas con física en GPU. Los límites de pasos por tarea están en `eval/metrics.json`. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 452,7 M de parámetros en fp16 ocupa aproximadamente 0,9 GB de pesos, a lo que hay que sumar el estado del codificador visual y los búferes de historia; no se documenta la huella real.
- GPU recomendadas: no disponible. El entrenamiento se realizó con batch global de 128, pero no se especifica el hardware.
- Cabe en GPU de consumo: no confirmado en la información disponible; por tamaño de parámetros es plausible en GPUs de consumo con suficiente VRAM, pero no hay datos oficiales.
- Opciones de despliegue: checkpoint en formato LeRobot `pretrained_model`, pensado para el ecosistema LeRobot. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La evaluación usa física GPU para la mayoría de tareas y CPU para RotateKnob, sin cifras de latencia publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / historia | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexVerse_single_DexFormer_smolvla_full | 452,7 M | H=5 pasos de historia | 71,1 % SR en 60 celdas DexVerse | no disponible | Hugging Face (Dexverse-CSI) |
| SmolVLA (base) | no disponible | no disponible | no disponible en esta ficha | no disponible | no disponible |
| Otras políticas DexVerse | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe consultarse al autor antes de cualquier despliegue productivo.
- Sesgos conocidos: el entrenamiento cubre únicamente manos derechas y 10 tareas de DexVerse; el comportamiento en manos izquierdas, otras morfologías o tareas fuera del benchmark no está validado.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero la política puede producir acciones incorrectas o inestables en layouts o estados fuera de la distribución de entrenamiento.
- Limitaciones de contexto: la historia se limita a H=5 pasos; tareas que requieran memoria más larga pueden degradarse.
- Restricciones de evaluación: los resultados provienen de una única ronda de 50 episodios por celda; no hay intervalos de confianza ni evaluaciones en robot real documentadas.
- Caveat de producción: la instrucción no incluye el nombre de la mano, lo que es intencional para la generalización, pero implica que la política no puede condicionarse explícitamente a una mano concreta si se necesita.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se documentan tipos de cuantización ni requisitos de hardware, lo que dificulta planificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexVerse_single_DexFormer_smolvla_full
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
