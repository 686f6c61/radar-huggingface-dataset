# Dexverse-CSI/DexVerse_single_XL-VLA_smolvla_full

## Resumen

DexVerse_single_XL-VLA_smolvla_full es una política de visión-lenguaje-acción (VLA) para manipulación robótica diestra, desarrollada por Dexverse-CSI y publicada en el Hub el 22 de diciembre de 2026. Se trata de la variante XL-VLA del banco de pruebas Cross-Dex, ajustada mediante fine-tuning completo sobre SmolVLA y entrenada sobre las 60 celdas de un solo brazo de DexVerse (10 tareas x 6 manos derechas).

El modelo aborda el problema del cross-embodiment: una misma política debe operar sobre morfologías de mano distintas sin recibir el nombre de la mano en la instrucción. Para ello, el autor emplea un codificador y decodificador por mano alineados mediante una pérdida de pinza, con un espacio latente compartido de dimensión 32, una cabeza de acciones básica y observaciones de cámara de muñeca duplicadas del simulador.

Es relevante ahora porque demuestra una línea base reproducible y comparativa (XL-VLA sobre SmolVLA) dentro de Cross-Dex, con resultados por celda publicados y un espacio de acciones normalizado compartido entre manos. El repo pesa 0,9 GB y contiene 450.067.785 parámetros según los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política VLA basada en SmolVLA, con codificador/decodificador por mano y espacio latente compartido de dimensión 32 |
| Parametros totales | 450.067.785 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (instrucciones en lenguaje natural sin especificar idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint con formato de `pretrained_model` de LeRobot) |

## Arquitectura y entrenamiento

La política sigue el esquema VLA de SmolVLA, ajustada por completo (full fine-tuning) sobre las 60 celdas de DexVerse de un solo brazo. La cabeza de acciones es una "basic action head" y el espacio de acciones se define mediante un codificador y un decodificador por mano, alineados con una pérdida de pinza y un espacio latente compartido de dimensión 32 entrenado sobre esas 60 celdas. Las observaciones incluyen dos vistas de cámara de muñeca simuladas.

El entrenamiento se realizó con 20k pasos, batch global de 128 y semilla 42. El nombre de la mano no se incluye en la instrucción, de modo que el modelo debe generalizar entre morfologías usando únicamente la información sensorial. La evaluación se lleva a cabo con disposiciones iniciales nuevas (distintas de las demostraciones de entrenamiento), idénticas para todas las políticas evaluadas; RotateKnob se simula con física en CPU y el resto de tareas con física en GPU, con límites de pasos por tarea definidos en `eval/metrics.json`. No se documenta el número de tokens de entrenamiento ni la composición del dataset, ni si hubo RLHF/DPO.

## Capacidades

- Generación de acciones motrices para manipulación diestra en robótica: el modelo mapea instrucción en lenguaje natural más observaciones visuales a acciones de control.
- Control en espacio de acciones compartido entre manos: actúa en el espacio `DexVerse_XL-VLA_space_single_right_full`, con un latente compartido de dimensión 32.
- Generalización entre morfologías (cross-embodiment): la misma política cubre 6 manos derechas distintas sin recibir el nombre de la mano en la instrucción.
- Ejecución de 10 tareas de manipulación de un solo brazo (incluida RotateKnob, simulada en CPU).
- Soporte de instrucciones en lenguaje natural (aunque no se concretan los idiomas).
- Capacidad visual mediante dos vistas de cámara de muñeca simuladas.
- Integración con el ecosistema LeRobot (`pretrained_model`), con ficheros de normalización de tareas, escala de muñeca y estadísticas latentes del conjunto de entrenamiento.
- No se documentan capacidades de razonamiento multi-paso, tool calling ni agentes.

## Casos de uso

- Evaluación comparativa de políticas VLA en manipulación diestra: el checkpoint sirve como línea base XL-VLA sobre SmolVLA dentro del banco Cross-Dex, con resultados por celda en `eval/metrics.json` para reproducir la tabla principal (2057/3000 éxitos, 68,6 %).
- Transferencia entre manos diestras: desplegar una única política para 6 manos derechas distintas reduce el coste de mantener un modelo por morfología, siempre que se disponga del codificador/decodificador de mano correspondiente y del latente compartido.
- Recolección de datos y fine-tuning en simulación con LeRobot: al ser un `pretrained_model` de LeRobot y aportar estadísticas de normalización, puede usarse como punto de partida para ajustes con nuevas demostraciones.
- Replicación de experimentos académicos: los ficheros `settings.json`, `CONVENTION.md` y `eval/metrics.json` documentan la convención de espacio, los ajustes y los resultados por celda, lo que permite reproducir y auditar las cifras publicadas.
- Desarrollo de pipelines de simulación a robot real (sim-to-real) una vez validada la política en el simulador, aunque el repo no aporta evidencias de despliegue físico.
- Análisis de robustez ante cambios de disposición inicial: la evaluación usa disposiciones nuevas distintas de las demostraciones, por lo que el modelo es adecuado para medir generalización frente a variaciones de escena.
- Investigación en espacios latentes compartidos de acciones: el latente de dimensión 32 alineado por pérdida de pinza sirve como componente reutilizable para otros trabajos de cross-embodiment.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| DexVerse single, 60 celdas (50 episodios por celda, una ronda) | 2057/3000 (68,6 %) |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K) en la información disponible, ni comparativas numéricas frente a otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 450.067.785 parámetros (unos 0,45 mil millones, ~0,9 GB en fp32 por peso en safetensors de 16 bits), la inferencia cabe holgadamente en GPU de consumo; el entorno de evaluación requiere simulación física (CPU para RotateKnob, GPU para el resto de tareas).
- GPU recomendadas: no disponible. Por tamaño, una GPU de consumo reciente sería suficiente para el modelo; la evaluación conjunta del simulador depende de la carga de la escena.
- Cabe en consumer GPU: probable por el tamaño (0,45B parámetros), aunque no se documentan requisitos oficiales.
- Opciones de despliegue: LeRobot (`pretrained_model`), junto con los ficheros de normalización incluidos. No se documentan soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexVerse_single_XL-VLA_smolvla_full | 450.067.785 | no disponible | 68,6 % de éxito en 60 celdas (2057/3000) | no disponible | Hugging Face (46 descargas) |
| SmolVLA (base) | no disponible en la información | no disponible | no disponible | no disponible | no disponible en la información |
| Otras políticas Cross-Dex | no disponible | no disponible | no disponible | no disponible | no disponible en la información |

No se dispone en la información proporcionada de datos de modelos comparables de la misma categoría (VLA de manipulación diestra); la única referencia es SmolVLA como base de partida.

## Limitaciones y advertencias

- Licencia no especificada: no hay información sobre permisos de uso comercial, modificación o redistribución; conviene contactar con el autor antes de cualquier despliegue productivo.
- Idiomas no documentados: no se especifica qué lenguas aceptan las instrucciones en lenguaje natural.
- Evaluación única ronda y 50 episodios por celda: la tasa del 68,6 % tiene una base experimental limitada; no se reportan intervalos de confianza ni varianza entre rondas.
- Entrenamiento y evaluación en simulador: RotateKnob sobre física en CPU y el resto sobre física en GPU; no hay evidencia de transferencia a robot real.
- Restricción a un solo brazo derecho y a las 6 manos del conjunto: no cubre bracos izquierdos ni morfologías fuera del banco.
- Dependencia del espacio de acciones normalizado: el modelo solo es válido en `DexVerse_XL-VLA_space_single_right_full`; cambiar de convención invalida la política.
- Riesgo de alucinación en lenguaje: no aplica a la salida principal (acciones), pero las instrucciones abiertas fuera de las 10 tareas evaluadas pueden producir comportamientos no verificados.
- Sin sesgos cuantificados: no hay información sobre sesgos del modelo.
- Uso de las estadísticas de normalización del conjunto de entrenamiento: emplearlas fuera de la distribución prevista puede degradar el rendimiento.
- Disponibilidad limitada: 46 descargas y 0 likes en el momento de la consulta; documentación mínima.

## Enlaces

- [DexVerse_single_XL-VLA_smolvla_full en Hugging Face](https://huggingface.co/Dexverse-CSI/DexVerse_single_XL-VLA_smolvla_full)
- [Espacio de acciones DexVerse_XL-VLA_space_single_right_full](https://huggingface.co/Dexverse-CSI/DexVerse_XL-VLA_space_single_right_full)
