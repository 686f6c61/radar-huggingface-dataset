# humanoid-benchmark/act

## Resumen

ACT (Action Chunking Transformer) es una política de imitación para robótica humanoide publicada bajo el identificador `humanoid-benchmark/act`. El repositorio agrupa checkpoints entrenados sobre las tareas del Humanoid Benchmark, todas ellas con 100 demostraciones por tarea, para robots Unitree G1 (manos Inspire) y H2 (manos Sharpa). Cada checkpoint corresponde a una ejecución de entrenamiento concreta e incluye pesos, configuración, estadísticas de normalización, `protocol.json` y el código adaptador de entrenamiento e inferencia.

El modelo resuelve el problema de control robótico de extremo a extremo a partir de observaciones visuales y propioceptivas: recibe imágenes RGB de dos cámaras y el vector de estado articular y emite secuencias de acciones a futuro (chunking). La arquitectura es un transformer con backbone visual ResNet18 inicializado con pesos ImageNet y formulación CVAE, entrenado con aumentado online de datos específico del benchmark (15 efectos fotométricos, geométricos, de sensor e iluminación) y perturbaciones de bias y ruido sobre la propiocepción.

Su relevancia actual radica en que sirve como línea base reproducible y reproducible a nivel de checkpoint para evaluar políticas de manipulación humanoide: los ficheros incluyen el protocolo de entrada/salida, las versiones exactas de paquetes y commits upstream (`code/VERSIONS.json`), y las sumas SHA-256. El repositorio ocupa 28,0 GB y la descarga registrada es de 0, lo que indica un artefacto de benchmark reciente (creado en noviembre de 2026, actualizado en diciembre de 2026) más orientado a reproducibilidad que a uso generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Action Chunking Transformer (transformer con backbone visual ResNet18 preentrenado en ImageNet y componente CVAE) |
| Parametros totales | no disponible (el tamaño del repo es 28,0 GB, no el de un checkpoint) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; la observación es por paso (2 cámaras RGB a 168 x 224 + vector de estado) y la salida es un chunk de 16 acciones |
| Tipos de cuantizacion | no disponible (pesos en `model.pt` en bf16/precisión de entrenamiento; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no aplica (modelo de robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model.pt`, formato `hb_baselines/1` en las releases de noviembre de 2026; formato Psi0 ACT en las releases `epoch-XXX`), más `config.json`, `protocol.json` y `SHA256SUMS` |

Dimensiones de entrada y salida documentadas:

| Magnitud | G1 (manos Inspire) | H2 (manos Sharpa) |
|---|---|---|
| Estado propioceptivo | 44-D (29 ángulos + 6 + 6 valores medidos de mano + 3 gravedad proyectada) | 78-D (75 ángulos + 3 gravedad proyectada) |
| Cámaras de entrada | ego_view + chest | head + chest (A14: head + chest + wrist) |
| Resolución de imagen | 168 x 224 | 168 x 224 |
| Salida por chunk | 16 acciones x 76 dimensiones (64 tokens de movimiento SONIC + 6 valores medidos por mano) | no disponible en detalle |

## Arquitectura y entrenamiento

ACT es una política de imitación basada en transformer que predice un chunk de acciones (técnica de *action chunking*) condicionado en observaciones visuales y propioceptivas. El backbone visual es una ResNet18 inicializada con pesos ImageNet y ajustada de forma fina; el modelo incluye un componente CVAE, lo que introduce una variable latente durante el entrenamiento para modelar la multimodalidad de las demostraciones. Las dos cámaras se tratan como entradas de imagen separadas (excepto en Delta Flow y DiT4DiT, que las concatenan en un único fotograma). No se usan velocidades articulares como entrada. La cámara en tercera persona que aparece en los datasets es solo para revisión de datos y nunca se pasa al modelo.

El entrenamiento usa 100 demostraciones por tarea (por ejemplo, 54.433 fotogramas en A20 pre-reach trim v2 y 65.127 fotogramas en B6 batch 512) con el aumentado online del Humanoid Benchmark v2: 15 efectos de tipo fotométrico, geométrico, sensor y de iluminación, elevando uno de ellos a 1,5x por muestra, con el aumentado de imagen propio del modelo desactivado y con bias y ruido sobre los ángulos articulares (la receta anterior además aplicaba retardos a la propiocepción y eliminaba filas del historial de acciones). Las releases de noviembre de 2026 emplean batch size 512, 4.000 pasos de optimizador (aproximadamente 31,4 épocas en B6), AdamW con lr 1e-4, calentamiento lineal de 200 pasos seguido de decaimiento coseno, semilla 0, autocast bf16 y pesos EMA con decaída 0,9999. Las releases anteriores usaban batch global de 696 y la receta previa de aumentado. No se documenta RLHF, DPO ni aprendizaje por refuerzo; el paradigma es imitación supervisada pura desde demostraciones expertas.

## Capacidades

- Control de manipulación robótica de extremo a extremo para robots humanoides Unitree G1 y H2, con predicción de chunks de 16 acciones.
- Tareas documentadas: B6 (coger un barril de chips, pisar el cubo de pedal y soltarlo dentro), A3 (abrir la puerta de la nevera), A7 (cerrar la puerta de un armario), A10 (empujar un carrito), A20 (transferir una cesta), B7 (quitar una prenda negra de la percha y echarla al cesto de ropa sucia), A18 (verter agua de una jarra a un vaso) y A17 (desenroscar el tapón de una botella).
- Fusión multimodal de dos vistas RGB (ego/head + chest, y wrist en A14) con estado propioceptivo de 44 o 78 dimensiones.
- Ejecución en CPU para reproducción: el cargador `BaselinePolicy` admite `device='cpu'` y verificación SHA-256 estricta.
- Aumento robusto a perturbaciones de propiocepción (bias y ruido, y retardo/drop en la receta previa) como parte de la receta de entrenamiento.
- No hay capacidades de lenguaje, generación de texto, tool calling, razonamiento multi-paso simbólico ni agentes: el modelo es una política visuomotora.
- No se documentan capacidades de audio ni de visión general fuera del bucle de control robótico.

## Casos de uso

- Evaluación comparativa de políticas humanoides: usar `act` como línea base fija en el Humanoid Benchmark para comparar frente a GR00T, Psi0, Delta Flow o DiT4DiT en las mismas tareas, aprovechando que cada checkpoint incluye `protocol.json` con dimensiones de entrada/salida, cámaras, batch y pasos.
- Reproducción de resultados: descargar el checkpoint, instalar las dependencias del snapshot `code/hb_baselines_v1/requirements`, cargar con `BaselinePolicy` y verificar SHA-256 antes de ejecutar, lo que permite auditar experimentos sin estado de optimizador.
- Aprendizaje por imitación con pocas demostraciones: servers como plantilla de receta (100 demos, batch 512, 4.000 pasos, EMA 0,9999) para entrenar políticas en tareas propias de laboratorio o competición.
- Control en bucle real sobre Unitree G1 o H2: desplegar el checkpoint de la tarea correspondiente con las dos cámaras configuradas y el vector de estado exigido, sabiendo que la política emite chunks de 16 acciones (76 dimensiones por acción en G1 con manos Inspire).
- Investigación en aumentado de datos para robótica: comparar la receta v2 (15 efectos, 1,5x por muestra) frente a la receta anterior (con retardo y drop de propiocepción) usando los checkpoints `epoch-010`/`epoch-020` y `b512/step-004000` del mismo repositorio.
- Manipulación de objetos deformables o alimentos: las tareas B6 (barril de chips) y B7 (prenda de ropa) ofrecen puntos de partida para replicar agarres con manos de varios dedos (Inspire, Sharpa) y probar transferencias a objetos similares.
- Vertido y desenroscado de precisión: A18 y A17 son referencia para tareas de contacto estrecho con manos Sharpa en H2, útiles para calibrar posicionamiento fino y coordinación bimanual.
- Benchmarking interno de hardware de inferencia: el cargador permite medir latencia en CPU frente a GPU con el mismo pipeline, ya que los pesos se distribuyen con `protocol.json` y tamaño/SHA-256 documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Las métricas que aparecen en `config.json` (como indica la model card) se calculan sobre fotogramas de entrenamiento y no son tasas de éxito en validación ni en bucle cerrado, por lo que no sirven como benchmark comparativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El checkpoint de A20 se distribuye como `model.pt` en el formato `hb_baselines/1`, entrenado con autocast bf16; el tamaño del repo completo es de 28,0 GB, pero corresponde al conjunto de los ocho directorios de tareas y sus múltiples checkpoints.
- GPU recomendadas: no disponibles en la información proporcionada. La carga se ha verificado en CPU estricta (`device='cpu'`) y el loader admite selección de dispositivo.
- Despliegue en GPU de consumo: no hay datos publicados sobre si cabe o no en tarjetas como RTX 4090; la política incluye una ResNet18 como backbone visual, lo que reduce el coste frente a backbones ViT grandes, pero no se da cifra de memoria.
- Opciones de despliegue: no se documenta vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo). El método soportado es el cargador propio `BaselinePolicy` de `code/hb_baselines_v1` o el cargador Psi0 ACT para las releases `epoch-XXX`.
- Latencia y throughput: no disponibles. El chunking de 16 acciones amortiza el coste de una pasada por varios pasos de control, pero no se publican medidas.

## Comparativa con modelos similares

La model card menciona otras políticas evaluadas en el mismo benchmark (GR00T, Psi0, Delta Flow, DiT4DiT) y checkpoints homónimos en otros repositorios, pero no aporta sus parámetros, contexto ni resultados. Con la información disponible solo se puede comparar a nivel de formato y receta dentro del propio repositorio:

| Modelo / variante | Tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACT `a20-basket-transfer/b512-trimv2/step-004000` | no disponible | chunk de 16 acciones | no disponible (métricas de entrenamiento) | no disponible | HF, formato `hb_baselines/1` |
| ACT `b6-pedal-bin/b512/step-004000` | no disponible | chunk de 16 acciones | no disponible | no disponible | HF, formato `hb_baselines/1` |
| ACT `epoch-XXX` (receta previa, batch 696) | no disponible | chunk de 16 acciones | no disponible | no disponible | HF, formato Psi0 ACT |
| GR00T `b6-pedal-bin/b256` | no disponible | no disponible | no disponible | no disponible | citado en la model card |
| Psi0 `b6-pedal-bin/b512` | no disponible | no disponible | no disponible | no disponible | citado en la model card |

## Limitaciones y advertencias

- No hay licencia declarada: no se puede asumir uso comercial sin contactar con el autor. Verifica los términos antes de integrar en producción.
- Los checkpoints están especializados por tarea: cada directorio cubre una única tarea (A3, A7, A10, A17, A18, A20, B6, B7) y no hay evidencia de generalización a tareas no vistas.
- Las métricas incluidas en `config.json` proceden de fotogramas de entrenamiento; no son tasas de éxito en bucle cerrado, por lo que pueden sobreestimar el rendimiento real.
- La política asume hardware exacto: robot Unitree G1 con manos Inspire (estado 44-D) o H2 con manos Sharpa (estado 78-D), sin velocidades articulares y con la disposición de cámaras documentada. Cualquier cambio de cámaras o de espacio de estado invalida el checkpoint.
- Exposición a sesgos de los datos de demostración: las 100 demos expertas por tarea fijan trayectorias, objetos y condiciones de iluminación; el modelo no se ha validado con perturbaciones fuera de las incluidas en el aumentado v2.
- Riesgo de error acumulativo: aunque el chunking de 16 acciones reduce la frecuencia de decisión, errores en la cámara o en la propiocepción pueden propagarse a lo largo del chunk.
- No se incluye estado de optimizador, scheduler, RNG ni DeepSpeed para reanudar entrenamientos; solo registros simples y configuraciones.
- Dos formatos de carga incompatibles conviven en el repositorio (`hb_baselines/1` y Psi0 ACT); cargar las releases antiguas con el loader nuevo o al revés fallará.
- No aplica soporte multilingüe ni de texto: cualquier expectativa de entrada en lenguaje natural es improcedente.

## Enlaces

- Hugging Face: https://huggingface.co/humanoid-benchmark/act
- Checkpoint A20 pre-reach trim v2, batch 512, step 4000: https://huggingface.co/humanoid-benchmark/act/tree/main/a20-basket-transfer/b512-trimv2/step-004000
- Checkpoint B6 batch 512, step 4000: https://huggingface.co/humanoid-benchmark/act/tree/main/b6-pedal-bin/b512/step-004000
- Código adaptador de entrenamiento e inferencia: https://huggingface.co/humanoid-benchmark/act/tree/main/code
- Dataset A20 pre-reach trim expert v2 citado: https://huggingface.co/datasets/humanoid-benchmark/a20-basket-transfer-pre-reach-trim-expert-v2
- Commit upstream de Humanoid_benchmark referenciado (4385573e): no disponible como URL en la información proporcionada
- Paper, blog, repositorio GitHub o demo: no disponibles en la información proporcionada
