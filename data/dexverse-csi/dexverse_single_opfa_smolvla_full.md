# Dexverse-CSI/DexVerse_single_OPFA_smolvla_full

## Resumen

DexVerse_single_OPFA_smolvla_full es un checkpoint de política robótica (vision-language-action) desarrollado por Dexverse-CSI, consistente en un ajuste fino completo de SmolVLA sobre las 60 celdas de manipulación con un solo brazo del benchmark DexVerse (10 tareas por 6 manos derechas distintas). El modelo resuelve el problema de la manipulación diestra *cross-embodiment*: una única política capaz de controlar seis manos robóticas diferentes sin recibir el nombre de la mano en la instrucción.

Técnicamente se apoya en la representación OPFA (*One-Policy-Fits-All*), un espacio latente compartido de mano de 1024 dimensiones que el checkpoint re-expresa en sus 32 coordenadas principales mediante PCA (que conservan el 99,998 % de la varianza). La política actúa, por tanto, en 32 coordenadas PCA y se decodifica a través del decodificador OPFA. El checkpoint tiene 450.067.785 parámetros y un tamaño de repositorio de 0,9 GB en formato safetensors.

Su relevancia radica en que demuestra que una sola política entrenada con instrucciones agnósticas a la morfología de la mano puede generalizar entre seis manos distintas con una tasa de éxito agregada del 74,0 % en 3000 episodios de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action) con ajuste fino completo; cabeza de acción básica de SmolVLA y espacio latente OPFA en 32 coordenadas PCA |
| Parametros totales | 450.067.785 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucciones de tarea; sin detalle de idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint LeRobot `pretrained_model`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de SmolVLA, una política vision-language-action que combina un codificador visual, un modelo de lenguaje y una cabeza de acción. La innovación principal es el uso del espacio latente OPFA compartido entre morfologías: un latente de 1024 dimensiones del que se toma una PCA calculada sobre los fotogramas de entrenamiento, reteniendo 32 coordenadas principales que explican el 99,998 % de la varianza. La decodificación se realiza mediante el decodificador OPFA aplicado a `mean + c * P`, donde `c` son las 32 coordenadas PCA. La cabeza de acción es la básica de SmolVLA, con dos cámaras de muñeca de simulador.

El entrenamiento se realizó sobre las 60 celdas de DexVerse de un solo brazo (10 tareas x 6 manos derechas) durante 20 000 pasos, con batch global de 128 y semilla 42, sin incluir el nombre de la mano en la instrucción. El autor señala una desviación respecto al artículo original: la política opera en 32 coordenadas PCA en lugar del latente bruto de 1024 dimensiones. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de acciones de manipulación diestra para robótica de un solo brazo en 10 tareas del benchmark DexVerse.
- Control *cross-embodiment* de seis manos derechas distintas con una única política, sin recibir el nombre de la mano en la instrucción.
- Codificación y decodificación en un espacio latente OPFA compartido re-expresado en 32 coordenadas PCA.
- Procesamiento de observaciones visuales (incluidas dos cámaras de muñeca de simulador) junto con instrucciones de tarea en lenguaje natural.
- Ejecución de políticas en la interfaz LeRobot (`pretrained_model`).
- No se documentan en la información disponible capacidades de tool calling, agentes multi-paso, razonamiento simbólico ni otros dominios (texto general, visión general, audio).

## Casos de uso

- Investigación en manipulación diestra *cross-embodiment*: servir como referencia reproducible (semilla 42, 20 000 pasos) para comparar políticas SmolVLA frente a otros métodos en las 60 celdas de DexVerse.
- Evaluación estandarizada de políticas robóticas: el repositorio incluye `eval/metrics.json` con resultados por celda, lo que permite replicar la evaluación con 50 episodios por celda y diseños iniciales nuevos.
- Transferencia entre morfologías de mano: desplegar una sola política sobre seis manos derechas con el mismo checkpoint, evitando entrenar un modelo por mano.
- Prototipado de control con espacio latente reducido: usar las 32 coordenadas PCA como interfaz de control eficiente para integrar la política con decodificadores OPFA propios.
- Estudio de *sim-to-real* y de física de simulación: comparar tareas simuladas en CPU y GPU (RotateKnob en CPU, el resto en GPU) como banco de pruebas de robustez.
- Base para entrenamiento de bajo coste: partir del checkpoint para ajustes adicionales en el framework LeRobot, dado que el formato `pretrained_model` es directamente cargable.

## Benchmarks y rendimiento

| Benchmark | Tasa de exito (SR) |
|---|---|
| DexVerse single, 60 celdas | 2221/3000 (74,0%) |

Evaluación: 50 episodios por celda, una ronda, con diseños iniciales nuevos (distintos de las demostraciones de entrenamiento) e idénticos para todas las políticas. RotateKnob se simula con física en CPU; el resto de tareas con física en GPU. Los límites de pasos por tarea están en `eval/metrics.json`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente. Con 450 millones de parámetros en safetensors, la inferencia en FP32 requiere aproximadamente 1,8 GB de pesos; en BF16/FP16, alrededor de 0,9 GB, a lo que deben sumarse los buffers de observación visual y el estado del decodificador OPFA.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del modelo (0,9 GB de repositorio) es compatible en principio con GPUs de consumo de gama media y alta, pero no se aportan datos de VRAM ni pruebas concretas.
- Opciones de despliegue: checkpoint LeRobot (`pretrained_model`); no se documentan vLLM, llama.cpp, Ollama ni TGI (no son adecuados para esta política robótica).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada; la comparación con otras políticas SmolVLA u otros métodos del benchmark DexVerse (Cross-Dex main table, OPFA) no está disponible.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Idiomas no disponibles: no se documenta qué idiomas aceptan las instrucciones.
- Longitud de contexto no disponible.
- El alcance se limita a manipulación de un solo brazo con mano derecha en las 10 tareas de DexVerse; no hay evidencia de generalización a manos izquierdas ni a brazos duales.
- Solo se reporta una ronda de evaluación con 50 episodios por celda y una única semilla de entrenamiento (42): la varianza estadística del 74,0 % no está caracterizada.
- Los resultados incluyen tareas simuladas con física en CPU y GPU; el comportamiento en hardware real no se documenta.
- Sesgos conocidos, riesgo de alucinación en instrucciones y caveats de producción: no disponible en la información proporcionada.
- Desviación declarada respecto al artículo: la política opera en 32 coordenadas PCA en lugar del latente bruto de 1024 dimensiones, lo que debe tenerse en cuenta al comparar resultados.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexVerse_single_OPFA_smolvla_full
- Espacio de mano OPFA: https://huggingface.co/Dexverse-CSI/DexVerse_OPFA_space_single_right_full
- Paper, blogs, repos y demos adicionales: no disponibles en la información proporcionada.
