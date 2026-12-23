# Dexverse-CSI/DexVerse_single_Joint_smolvla_full

## Resumen

DexVerse_single_Joint_smolvla_full es un checkpoint de política robótica desarrollado por Dexverse-CSI, entrenado mediante ajuste fino completo de SmolVLA sobre las 60 celdas de manipulación diestra de un solo brazo del benchmark DexVerse (10 tareas x 6 manos derechas). El modelo resuelve el problema de control de manipulación diestra cross-embodiment: una única política debe operar con seis morfologías de mano distintas sin recibir el nombre de la mano en la instrucción, actuando en un espacio de acciones conjunto por articulación.

El checkpoint se distribuye en formato safetensors con 450.067.785 parámetros y un tamaño de repositorio de 0,9 GB. Está pensado para su uso con el ecosistema LeRobot (formato `pretrained_model`) e incluye estadísticas de normalización, espacio latente por mano y métricas de evaluación por celda. Su relevancia radica en que demuestra que una política VLA compacta (SmolVLA) puede generalizar entre morfologías de mano sin condicionamiento explícito de embodiment, alcanzando un 73,4 % de tasa de éxito agregada en el benchmark.

La información disponible no incluye datos sobre licencia, idiomas soportados ni detalles del dataset de preentrenamiento de SmolVLA; estos extremos se marcan como no disponibles a lo largo de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action) con ajuste fino completo; cabeza de acción básica sobre acciones conjuntas por articulación |
| Parametros totales | 450.067.785 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (instrucciones en lenguaje natural; idioma no especificado) |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint LeRobot `pretrained_model`) |

## Arquitectura y entrenamiento

El modelo parte de SmolVLA, una arquitectura visión-lenguaje-acción que combina un codificador visual, un modelo de lenguaje y una cabeza de acción que produce comandos motores a partir de observaciones e instrucciones textuales. En este checkpoint se aplica ajuste fino completo (full fine-tuning) de todos los parámetros, con una cabeza de acción básica que emite acciones conjuntas propias de cada mano (cada mano utiliza sus propias articulaciones) y una entrada de muñeca simulada con escala x2.

El entrenamiento se realizó sobre las 60 celdas de DexVerse single-arm (10 tareas x 6 manos derechas), durante 20.000 pasos con batch global de 128 y semilla 42. La instrucción no incluye el nombre de la mano, de modo que la política debe inferir el comportamiento adecuado a partir de la observación y el contexto. El repositorio incluye estadísticas de normalización por tarea, escala de muñeca y estadísticas latentes del conjunto de entrenamiento, así como un espacio latente compartido por mano (`latent_space/<name>/{right,left}/`) en el que opera la política. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Control de manipulación diestra de un solo brazo en 10 tareas del benchmark DexVerse.
- Generalización cross-embodiment: una sola política para 6 morfologías de mano derecha sin condicionamiento explícito del nombre de la mano.
- Emisión de acciones conjuntas por articulación en el espacio de cada mano.
- Operación a partir de instrucciones en lenguaje natural combinadas con observaciones visuales (entrada visión-lenguaje-acción).
- Integración con el ecosistema LeRobot mediante el formato `pretrained_model`.
- Evaluación reproducible con métricas por celda incluidas en `eval/metrics.json`.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Evaluación comparativa de políticas cross-embodiment: el checkpoint sirve como línea base "Joint" para comparar políticas que comparten un único espacio de acciones frente a políticas específicas por mano en las 60 celdas de DexVerse.
- Control de manos robóticas heterogéneas en un mismo pipeline: al no requerir el nombre de la mano en la instrucción, puede desplegarse sobre distintas morfologías de mano derecha sin reentrenamiento específico por embodiment.
- Investigación en manipulación diestra: permite reproducir el resultado de 73,4 % de tasa de éxito con semilla 42 y layouts de inicio nuevos, sirviendo de referencia para estudiar transferencia entre morfologías.
- Prototipado en simulación con física GPU/CPU: las tareas se evalúan en simulador (RotateKnob en física CPU, el resto en física GPU), lo que facilita experimentos de bajo coste antes de transferir a hardware.
- Desarrollo de cabezas de acción alternativas: al incluir estadísticas de normalización y espacio latente, el checkpoint puede reutilizarse para entrenar cabezas de acción más complejas sobre el mismo backbone SmolVLA.
- Integración en flujos LeRobot: el formato `pretrained_model` permite cargar la política directamente en pipelines de entrenamiento y evaluación de LeRobot para tareas de manipulación de un solo brazo.

## Benchmarks y rendimiento

| Benchmark | Tasa de éxito |
|---|---|
| DexVerse single, 60 celdas (50 episodios por celda, una ronda) | 2202/3000 (73,4 %) |

Los layouts de inicio son nuevos (no coinciden con las demostraciones de entrenamiento) e idénticos para todas las políticas evaluadas. RotateKnob se simula con física en CPU y el resto de tareas con física en GPU; los límites de pasos por tarea están en `eval/metrics.json`. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 M de parámetros en safetensors y un repositorio de 0,9 GB, la inferencia en precisión nativa requiere del orden de 1-2 GB de VRAM para los pesos, más memoria para el codificador visual y el búfer de observaciones.
- GPU recomendadas: no disponibles en la documentación; el entrenamiento se realizó con batch global 128 en 20.000 pasos, lo que sugiere GPUs de datacenter (A100/H100) para el ajuste fino.
- Cabe en GPU de consumo: por el tamaño del checkpoint (450 M de parámetros), es plausible en GPUs de consumo con 8 GB o más de VRAM, aunque no se documenta oficialmente.
- Opciones de despliegue: LeRobot (`pretrained_model`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a una política de acción robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexVerse_single_Joint_smolvla_full | 450.067.785 | no disponible | 73,4 % SR en 60 celdas DexVerse | no disponible | Hugging Face (Dexverse-CSI) |
| SmolVLA (base) | no disponible en la información | no disponible | no disponible | no disponible | no disponible |
| Políticas específicas por mano (baselines DexVerse) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas; los modelos comparables de la misma categoría (políticas VLA compactas para manipulación diestra) no están documentados en la ficha.

## Limitaciones y advertencias

- Licencia no disponible: no puede confirmarse el uso comercial ni la redistribución del checkpoint.
- El resultado de 73,4 % corresponde a una única ronda de evaluación con 50 episodios por celda; no se reporta varianza ni intervalos de confianza.
- La política está entrenada y evaluada en simulación (física GPU/CPU); no hay evidencia de transferencia a hardware real.
- El alcance se limita a 10 tareas y 6 manos derechas de un solo brazo; no se documenta generalización a otras tareas, manos izquierdas ni brazos duales.
- No se especifica el idioma de las instrucciones ni la composición del dataset de entrenamiento, lo que dificulta evaluar sesgos y cobertura lingüística.
- Riesgo de alucinación no evaluado en el contexto de políticas de acción; el modelo no es un generador de texto general.
- No se documentan requisitos de hardware, latencia ni throughput, lo que limita la planificación de despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexVerse_single_Joint_smolvla_full
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
