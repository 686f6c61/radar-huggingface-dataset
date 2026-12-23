# Dexverse-CSI/DexJoCo-X_single_OPFA-DP3_dp3_full

## Resumen

DexJoCo-X_single_OPFA-DP3_dp3_full es un checkpoint de política robótica entrenado por Dexverse-CSI para manipulación diestra con una sola mano en el entorno de simulación DexJoCo-X. Se trata de una política de difusión DP3 (3D Diffusion Policy) que actúa en un espacio latente de 1024 dimensiones denominado OPFA, generado por un autoencoder entrenado específicamente para el conjunto de manos del benchmark. El modelo forma parte de la tabla comparativa "Cross-Dex main table" del proyecto, donde actúa como fila de referencia (política original, sin unificación de backbone).

El entrenamiento cubre las 21 celdas del benchmark DexJoCo-X single-arm (7 manos distintas multiplicadas por 3 tareas), lo que lo convierte en una política multi-tarea y multi-efector dentro de esa familia de manos. El checkpoint se distribuye en formato safetensors con 266.578.330 parámetros y un tamaño de repositorio de 1,1 GB, e incluye artefactos auxiliares como normalización de tareas, estadísticas latentes y métricas de evaluación por celda.

Su relevancia radica en que documenta un resultado reproducible de referencia (tasa de éxito del 50,6 % sobre 1050 episodios) para políticas de manipulación diestra cross-embodiment, un área donde la comparabilidad entre arquitecturas y espacios de acción es un problema abierto. No es un modelo de lenguaje: es un modelo de robótica con pipeline `robotics` y no dispone de licencia ni idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de difusión DP3 (3D Diffusion Policy) sobre espacio latente OPFA de 1024 dimensiones |
| Parametros totales | 266.578.330 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de robótica, no de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Pipeline | robotics |
| Tamaño del repositorio | 1,1 GB |
| Espacio de acción | Latente OPFA de 1024-D (`opfa_autoencoder/last.pt`), sin PCA |
| Pasos de entrenamiento | 60.000 |
| Tamaño de batch | 512 |
| Semilla | 42 |
| Celdas de entrenamiento | 21 (7 manos x 3 tareas) |

## Arquitectura y entrenamiento

La política sigue el paradigma DP3 (3D Diffusion Policy): un modelo de difusión que genera trayectorias de acción condicionadas en observaciones, en lugar de predecir la acción de forma determinista. En esta variante, la salida no es directamente el espacio articular o de efector final, sino el espacio latente OPFA de 1024 dimensiones definido por el autoencoder `opfa_autoencoder/last.pt` del repositorio DexJoCo-X_OPFA_space_single_right_full. La model card indica explícitamente que no se aplica PCA (`pca.npz` no se utiliza), de modo que la política opera sobre el latente completo.

El entrenamiento se realizó con pérdida de grupo (group loss) sobre las 21 celdas del benchmark, con 60.000 pasos, batch de 512 y semilla 42. La observación incluye "sim wrist x2", es decir, dos vistas de muñeca simuladas. El modelo se presenta como la fila de referencia de la tabla principal Cross-Dex, con la anotación de que no es una política de backbone unificado, lo que implica que su comparación con las variantes unificadas del mismo proyecto debe interpretarse como línea base. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO, algo esperable en un modelo de robótica y no de lenguaje.

## Capacidades

- Generación de acciones de manipulación diestra para una sola mano en el entorno simulado DexJoCo-X.
- Política multi-tarea: cubre 3 tareas distintas dentro de las 21 celdas del benchmark.
- Política multi-efector: entrenada sobre 7 manos diferentes, actuando en el espacio latente OPFA compartido de 1024 dimensiones.
- Condicionamiento en observaciones con dos vistas de muñeca simuladas.
- Generación estocástica de trayectorias mediante difusión, lo que permite muestrear múltiples acciones por observación.
- No dispone de capacidades de generación de texto, razonamiento simbólico, código, matemáticas, visión general, tool calling, agentes o multilingüismo, al no ser un modelo de lenguaje.

## Casos de uso

- Evaluación de referencia en benchmarks de manipulación diestra: el checkpoint sirve como línea base reproducible (60.000 pasos, batch 512, semilla 42) contra la que medir políticas con backbone unificado o espacios de acción alternativos en las 21 celdas de DexJoCo-X.
- Investigación en espacios latentes de acción: al operar en el latente OPFA de 1024-D sin PCA, permite estudiar si la compresión latente preserva suficiente información para tareas de destreza fina frente a espacios articulares explícitos.
- Transferencia cross-embodiment entre manos: al estar entrenada sobre 7 manos distintas, se puede emplear para analizar la degradación o generalización de la política al cambiar el efector dentro de la familia cubierta.
- Desarrollo de políticas de difusión en robótica: el repositorio incluye `settings.json`, `CONVENTION.md` y el directorio `normalization/` con normalización de tareas, escala de muñeca y estadísticas latentes, lo que facilita reproducir el pipeline de entrenamiento e inferencia en LeRobot (`pretrained_model`).
- Análisis de sensibilidad al número de vistas: al condicionar en dos vistas de muñeca, el modelo permite comparar el efecto de reducir o aumentar cámaras en la tasa de éxito por celda usando `eval/metrics.json`.
- Prototipado de control en simulación antes de trasladar políticas a hardware: el checkpoint se puede integrar en bucles de evaluación en simulación para filtrar configuraciones de mano y tarea antes de invertir en experimentos reales.
- Estudio de la pérdida de grupo en entrenamiento multi-tarea: la configuración con group loss sobre 21 celdas sirve para analizar el equilibrio entre tareas y manos durante el entrenamiento conjunto.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| DexJoCo-X single, 21 celdas | Tasa de éxito (50 episodios por celda, una ronda) | 531/1050 (50,6 %) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al tratarse de un modelo de robótica. Tampoco se proporcionan métricas desglosadas por celda en la model card, aunque el repositorio incluye `eval/metrics.json` con resultados por celda.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 266.578.330 parámetros en safetensors, una carga en fp32 requeriría aproximadamente 1,07 GB solo de pesos, más el estado del autoencoder OPFA y los búferes de difusión; en fp16/bf16 el peso de los parámetros bajaría a unos 0,53 GB.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño de parámetros, el checkpoint es compatible con GPUs consumer de gama media y alta (por ejemplo, RTX 3090 o RTX 4090) y con GPUs de datacenter (A100, H100), pero no hay datos publicados que lo confirmen.
- Cabe en GPU consumer: previsiblemente sí por volumen de parámetros, aunque no se especifica VRAM mínima ni requisitos del entorno de simulación DexJoCo-X.
- Opciones de despliegue: el checkpoint se distribuye como `pretrained_model` de LeRobot, por lo que el despliegue previsto es mediante LeRobot. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexJoCo-X_single_OPFA-DP3_dp3_full | 266.578.330 | No aplica | 50,6 % SR en 21 celdas | No disponible | Hugging Face (17 descargas, 1 like) |
| Resto de filas Cross-Dex (variantes unificadas del mismo proyecto) | No disponible | No aplica | No disponible en la información proporcionada | No disponible | No disponible |
| Otras políticas DP3 de manipulación diestra | No disponible | No aplica | No disponible | No disponible | No disponible |

La model card sitúa este checkpoint como fila de referencia frente a variantes de backbone unificado del mismo proyecto Cross-Dex, pero no se incluyen en la información proporcionada los números de esas variantes ni de políticas externas comparables. No se dispone, por tanto, de una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Licencia no disponible: no se declara licencia en el repositorio, lo que impide determinar si el uso comercial está permitido. Es un riesgo relevante para cualquier integración en producción.
- Modelo de robótica, no de lenguaje: no soporta texto, código, visión general ni multilingüismo; cualquier expectativa de uso como LLM es inadecuada.
- Entrenado exclusivamente en simulación (DexJoCo-X): no hay evidencia en la información disponible de transferencia a hardware real ni de robustez ante dominios distintos del simulado.
- Ámbito restringido a una sola mano y a 7 manos concretas: no cubre bimanual ni efectores fuera de la familia entrenada.
- Dependencia del autoencoder OPFA: la política solo es interpretable y ejecutable junto con `opfa_autoencoder/last.pt` del repositorio DexJoCo-X_OPFA_space_single_right_full; sin él, el latente de 1024-D carece de significado.
- Tasa de éxito del 50,6 %: implica que aproximadamente la mitad de los episodios fallan en el benchmark, por lo que no es adecuada como política de producción sin un mecanismo de recuperación o supervisión.
- Evaluación limitada: 50 episodios por celda en una sola ronda, sin intervalos de confianza ni múltiples semillas reportadas en la model card.
- No es una política de backbone unificado: la propia model card la etiqueta como referencia no unificada, lo que limita la comparación directa con variantes unificadas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de acciones fuera de distribución en estados no vistos durante el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexJoCo-X_single_OPFA-DP3_dp3_full
- Autoencoder OPFA referenciado: https://huggingface.co/Dexverse-CSI/DexJoCo-X_OPFA_space_single_right_full
- Perfil del autor: https://huggingface.co/Dexverse-CSI
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios de código o demos.
