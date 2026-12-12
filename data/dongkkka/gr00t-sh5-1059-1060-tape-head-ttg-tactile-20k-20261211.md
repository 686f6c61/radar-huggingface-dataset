# Dongkkka/GR00T-SH5-1059-1060-Tape-Head-TTG-Tactile-20k-20261211

## Resumen

GR00T-SH5-1059-1060-Tape-Head-TTG-Tactile-20k-20261211 es un ajuste fino (fine-tune) del modelo fundacional de robótica GR00T-N1.7-3B de NVIDIA, publicado por el usuario Dongkkka en Hugging Face. Se trata de un modelo de política visomotora orientada a una tarea concreta de manipulación con robot: un cabezal de cinta (tape head) sobre una plataforma SH5, con 54 objetivos de articulación absolutos, un horizonte de predicción de 40 fotogramas y un cabezal auxiliar TTG (probablemente *touch-to-goal* o similar) para señales táctiles. El modelo parte de la arquitectura GR00T N1.7 de 3.000 millones de parámetros y congela el codificador visual-lingüístico (VLM) MaskKL durante el ajuste.

El interés de esta ficha es doble. Por un lado, documenta un caso real de especialización de un modelo fundacional de robótica sobre hardware y tarea concretos, algo cada vez más habitual en el ecosistema open source. Por otro lado, permite entender cómo se estructura un *action expert* de GR00T: un VLM congelado que interpreta observaciones e instrucciones, y un módulo de acción entrenado que produce trayectorias de articulaciones. La información pública disponible es escasa (la model card es muy breve y no hay benchmarks ni datos de licencia), por lo que esta ficha marca explícitamente qué datos están disponibles y cuáles no.

El modelo tiene 0 descargas y 0 *likes* en el momento de la consulta, se publicó el 12 de diciembre de 2026 y ocupa 20,2 GB en el repositorio. Es, por tanto, un artefacto de investigación de nicho, no un modelo de uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (VLM congelado MaskKL + action expert tipo diffusion/flow) |
| Parametros totales | 3B (heredados del modelo base nvidia/GR00T-N1.7-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el horizonte de acción es de 40 fotogramas) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, probablemente fp16/bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 20,2 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GR00T N1.7: un modelo fundacional de robótica compuesto por un VLM que procesa observaciones visuales e instrucciones en lenguaje natural, y un *action expert* que genera secuencias de acciones (posiciones articulares) condicionadas por esa representación. En este fine-tune concreto, el VLM MaskKL está congelado y solo se entrena el experto de acción, junto con un módulo de características táctiles basado en MLP por dedo (bilateral finger-MLP) y un cabezal auxiliar TTG. La salida son 54 objetivos de articulación absolutos con un horizonte de 40 fotogramas.

El entrenamiento se realizó con batch de 128, 20.000 actualizaciones y tasa de aprendizaje 2e-5. El repositorio incluye un `checkpoint_index.json` que identifica el checkpoint con menor pérdida compuesta en validación y el paso final, y cada checkpoint incorpora su procesador y las estadísticas del split de entrenamiento. No se especifican en la model card el número de tokens, la composición del dataset, ni si hubo RLHF/DPO; al tratarse de un modelo de robótica, el entrenamiento es de imitación supervisada sobre demostraciones, no de alineamiento lingüístico.

## Capacidades

- Generación de trayectorias de acción robótica: produce 54 objetivos de articulación absolutos con horizonte de 40 pasos.
- Control visomotor: procesa observaciones de cámara (incluida la cámara del cabezal de cinta) para generar acciones.
- Percepción táctil: incorpora características táctiles bilaterales mediante MLP por dedo.
- Cabezal auxiliar TTG: señal auxiliar de entrenamiento (objetivo táctil o de contacto) que complementa la pérdida principal.
- Seguimiento de instrucciones en lenguaje natural: heredado del VLM del modelo base GR00T N1.7.
- No se documentan capacidades de tool calling, agentes multi-paso ni generación de texto general; es un modelo específico de robótica.

## Casos de uso

- Manipulación con cabezal de cinta en plataforma SH5: el modelo está entrenado específicamente para esta tarea, por lo que su uso principal es reproducir la política de manipulación sobre el mismo hardware y configuración de sensores.
- Investigación en aprendizaje por imitación: sirve como punto de partida para estudiar cómo el ajuste fino de un *action expert* sobre un VLM congelado afecta a la generalización en tareas de contacto.
- Integración de percepción táctil en políticas visomotoras: el módulo finger-MLP bilateral permite evaluar el impacto de señales táctiles en tareas que requieren control de fuerza y contacto.
- Reproducción de experimentos: el `checkpoint_index.json` y las estadísticas de split permiten reproducir el proceso de selección de checkpoint y comparar curvas de pérdida.
- Base para nuevos fine-tunes: al compartir arquitectura con GR00T-N1.7-3B, puede servir como inicialización para tareas similares con el mismo esquema de 54 articulaciones y horizonte de 40.
- Evaluación de cabezales auxiliares: el cabezal TTG permite estudiar el efecto de objetivos auxiliares en la estabilidad del entrenamiento de políticas de contacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 3B parámetros en safetensors (probablemente bf16), se estiman en torno a 6-8 GB de VRAM para los pesos, más memoria para el procesador visual y el estado de inferencia; no hay datos oficiales.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría en GPUs de consumo con 12-16 GB o más (RTX 4080/4090) y en GPUs de datacenter (A100, H100) para entrenamiento o despliegue a mayor throughput.
- Cabe en GPU de consumo: probablemente sí, en modelos con al menos 12 GB de VRAM, aunque no está confirmado.
- Opciones de despliegue: no se documentan en la model card; al ser un modelo de robótica con action expert, el despliegue típico sería mediante el stack de GR00T/Isaac de NVIDIA, no mediante vLLM o llama.cpp.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GR00T-SH5-1059-1060-Tape-Head-TTG-Tactile-20k | 3B | no disponible | Manipulación SH5 con tacto | no disponible | Hugging Face (0 descargas) |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | Modelo fundacional de robótica | no disponible en esta ficha | Hugging Face (modelo base) |
| Otros fine-tunes de GR00T N1.7 | 3B | no disponible | Tareas específicas | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: el modelo está ajustado para una tarea, hardware y configuración de sensores concretos (SH5, cabezal de cinta, 54 articulaciones); no es un modelo de propósito general.
- Sin licencia declarada: la ausencia de licencia impide determinar si el uso comercial está permitido; debe contactarse con el autor o con NVIDIA (titular del modelo base) antes de cualquier uso productivo.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento ni de generalización fuera del split de validación.
- Riesgo de sobreajuste: 20.000 actualizaciones con batch 128 sobre una tarea concreta pueden producir sobreajuste al entorno de entrenamiento.
- Dependencia del VLM congelado: al no ajustarse el VLM, la comprensión de instrucciones y escenas queda limitada a la del modelo base GR00T-N1.7-3B.
- Idiomas no documentados: no se especifica qué lenguas soporta el seguimiento de instrucciones.
- Sin datos de sesgos ni de alucinación: al ser un modelo de acción, el riesgo relevante es la ejecución de trayectorias incorrectas o inseguras, no la generación de texto.
- Repositorio de 20,2 GB: requiere espacio de almacenamiento considerable y posiblemente varios checkpoints.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dongkkka/GR00T-SH5-1059-1060-Tape-Head-TTG-Tactile-20k-20261211
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
