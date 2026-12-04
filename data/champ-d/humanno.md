# CHAMP-D/humanno

## Resumen

CHAMP-D/humanno es un conjunto de ocho políticas de control para robótica humanoide, publicadas por el autor CHAMP-D bajo el paraguas del proyecto CHAMP. Cada política corresponde a una suite de tareas del benchmark HUMANO (basic, advanced, spatial, long, goal, condition, object y movement) y se ha obtenido mediante fine-tuning de 20.000 actualizaciones de optimizador sobre un modelo base denominado Stage2 E7 Top-2, manteniendo congelado el VLM preentrenado en movimiento.

El modelo sigue el paradigma vision-language-action (VLA): recibe RGB, instrucción en lenguaje natural, poses de muñeca relativas a cámara y una pose de pelvis relativa a la raíz de 0,2 segundos previos, y emite chunks de acción de 40 frames × 78 dimensiones a 50 Hz. La interfaz de estado medida es de 43 dimensiones y excluye la gravedad proyectada; el autor indica explícitamente que esta release es la versión 43D evaluada y no el experimento separado de 46D.

La relevancia de esta publicación es doble: por un lado, distribuye pesos de acción afinados por suite junto con código de inferencia, hook de observación y normalización; por otro, incluye los resultados completos de evaluación en el simulador HUMANO con 100 identidades de tarea por condición y 25 episodios por identidad, lo que permite reproducir y auditar las métricas. El repositorio ocupa 0,1 GB y no incluye estados de optimizador, datasets de entrenamiento ni activos del simulador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA): VLM Qwen3-VL preentrenado en movimiento + proyección E7 Top-2 + action expert de seis bloques |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se describe como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible (el autor indica que no se asigna una licencia global nueva y que Qwen, ψ₀, HUMANO y SONIC conservan sus términos upstream) |
| Formato de pesos | safetensors (action_expert.safetensors por suite; linear_h40.safetensors de inicialización) |

Especificaciones adicionales relevantes:

| Parametro | Valor |
|---|---|
| Estado medido | 43D (excluye gravedad proyectada) |
| Acciones | chunks de 40 frames × 78D a 50 Hz |
| Entradas del VLM | RGB, instrucción, poses de muñeca relativas a cámara, pose de pelvis relativa a raíz de 0,2 s |
| Capas del VLM usadas en la proyección | 4, 12, 20 y 28 (tras la normalización final de Qwen); se seleccionan dos capas y dos expertos afines por capa y token |
| Checkpoint VLM | Qwen3-VL checkpoint-250000 preentrenado en movimiento, compartido por las ocho políticas |
| Actualizaciones de fine-tuning | 20.000 por política |
| Suites | basic, advanced, spatial, long, goal, condition, object, movement |
| Protocolo de servidor | HTTP oficial de HUMANO, un suite por instancia, stream de simulación secuencial |
| Commit de simulador requerido | HUMANO 90be0783453cf17c38b86cab6d4e1cfcb587683f + humano_isaacsim.patch |

## Arquitectura y entrenamiento

La arquitectura es un VLA compuesto por tres piezas. El backbone es un Qwen3-VL preentrenado específicamente en movimiento (checkpoint-250000), compartido por las ocho políticas. Sobre él se aplica una proyección E7 Top-2 que, tras la normalización final de Qwen, toma las capas 4, 12, 20 y 28 y selecciona dos capas y dos expertos afines por capa para cada token. La cabeza de acción es un action expert de seis bloques que consume el estado medido de 43 dimensiones y produce chunks de 40 frames × 78D a 50 Hz.

El entrenamiento consiste en fine-tuning de 20.000 actualizaciones de optimizador por suite, con el VLM congelado y únicamente los pesos del lado de acción actualizados. No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal. El autor sí documenta que la normalización de imágenes y el preprocesado se entregan con el código de inferencia y las configuraciones de suite, y que los estados de optimizador, datasets, activos de simulador y pesos del controlador SONIC no se incluyen en el repositorio.

## Capacidades

- Control robótico de cuerpo completo en humanoide: genera acciones de 78 dimensiones a 50 Hz a partir de observación visual y estado propioceptivo.
- Seguimiento de instrucciones en lenguaje natural: el prompt del VLM incorpora la instrucción junto con RGB y poses.
- Percepción visual: consume imágenes RGB como entrada del VLM.
- Condicionamiento espacial: utiliza poses de muñeca relativas a cámara y pose de pelvis relativa a raíz de 0,2 s previos.
- Ocho políticas especializadas por suite de tarea (basic, advanced, spatial, long, goal, condition, object, movement), una por instancia de servidor.
- Interfaz HTTP oficial de HUMANO con petición de reset entre episodios y stream de simulación secuencial.
- Salida determinista verificada: el servidor portátil reproduce exactamente la salida 40 × 78 del adaptador de evaluación original con la misma semilla (prueba de equivalencia de adaptador, no evaluación cerrada adicional).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, audio ni modo thinking.

## Casos de uso

- Evaluación reproducible de políticas VLA en simulación: el repositorio incluye `reproduction/sim_eval.py`, el hook de observación y las normalizaciones por suite, de modo que un investigador puede lanzar las 100 identidades de tarea × 25 episodios por condición y recomputar las métricas con `results/recompute_scores.py`.
- Investigación en manipulación y locomoción de humanoides: las ocho políticas cubren tareas de alcance, objeto, meta, movimiento y condicionamiento, lo que permite estudiar transferencia entre suites con un mismo VLM congelado.
- Análisis de robustez ante dominio: las condiciones de evaluación (background, camera, distractor, language, lighting, robot initial, sensor noise) permiten medir la degradación de la política bajo cambios controlados de observación.
- Desarrollo de adaptadores de simulador: el parche `humano_isaacsim.patch` y el hook de observación sirven como referencia para integrar el modelo en checkouts de HUMANO con correcciones de tipos de transformación USD.
- Estudio de arquitecturas de proyección VLM-a-acción: la proyección E7 Top-2 con selección de capas y expertos afines por token es un objeto de estudio concreto para comparar frente a proyecciones lineales simples.
- Benchmarking de controladores de cuerpo completo: la integración con el controlador SONIC y el tipo de mano dex3 permite comparar políticas entrenadas frente a controladores analíticos en las mismas tareas.
- Validación de pipelines de inferencia: la prueba de equivalencia de adaptador (`server_validation.json`) es útil como test de regresión al portar el servidor a otros entornos CUDA/PyTorch.

## Benchmarks y rendimiento

Resultados de éxito publicados por el autor. Cada condición contiene 100 identidades de tarea evaluadas con 25 episodios cada una; las puntuaciones promedian esas 100 tareas, no las ocho suites. La media OOD es el promedio equitativo de las siete condiciones OOD.

| Condición | Tasa de éxito |
|---|---:|
| HUMANO ID | 33,36 % |
| Background | 31,56 % |
| Camera | 1,16 % |
| Distractor | 27,80 % |
| Language | 23,84 % |
| Lighting | 26,28 % |
| Robot initial | 22,16 % |
| Sensor noise | 2,28 % |
| Media OOD | 19,30 % |

Notas del autor sobre la evaluación: se trata de la evaluación con el presupuesto de código original, con límites de episodios por tarea fijados por el código oficial; no es el protocolo separado de 3.000 pasos (7.000 para Long). Se activó el renderizado rápido oficial. Los episodios duplicados usan el primer intento válido registrado, no el mejor de varias repeticiones, y se incluyen todos los intentos y la auditoría de selección. `results/HUMANO.csv` sigue la plantilla del organizador con tres filas explicativas antes de la cabecera (usar `skiprows=3` con pandas).

No se han publicado en la información disponible resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 0,1 GB, pero no se detalla el tamaño del VLM Qwen3-VL ni del action expert, por lo que no puede estimarse la VRAM con rigor.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no disponible.
- Despliegue: servidor HTTP propio (`server.py`) con soporte de FlashAttention; requiere una build de FlashAttention compatible con la versión de CUDA y PyTorch del entorno. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Dependencias de ejecución: `pip install -r reproduction/code/requirements.txt`, descarga vía `hf download CHAMP-D/humanno --local-dir CHAMP-HUMANO`.
- Simulador: HUMANO en el commit indicado, con el parche `humano_isaacsim.patch` aplicado y el controlador SONIC instalado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de parámetros, contexto, rendimiento ni licencia de modelos comparables de la misma categoría (VLA para humanoides), por lo que la comparación cuantitativa no está disponible. Como referencia cualitativa, el propio autor sitúa este modelo dentro de la familia CHAMP (Stage2 E7 Top-2) y lo construye sobre Qwen3-VL y el ecosistema HUMANO/SONIC, pero no ofrece cifras frente a alternativas.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CHAMP-D/humanno | no disponible | no disponible | éxito ID 33,36 %, OOD 19,30 % | no disponible | Hugging Face, repo 0,1 GB |
| Alternativas VLA para humanoides | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento bajo en términos absolutos: 33,36 % de éxito en dominio ID y 19,30 % de media OOD; no es un sistema listo para producción.
- Degradación severa en condiciones específicas: 1,16 % con perturbación de cámara y 2,28 % con ruido de sensor, lo que indica alta sensibilidad a la calibración y a la calidad de la observación.
- Idioma: solo inglés para las instrucciones.
- Interfaz de estado fija de 43D que excluye gravedad proyectada; no es compatible con la variante de 46D.
- Una instancia de servidor sirve una sola suite y un stream de simulación secuencial; requiere petición de reset oficial entre episodios.
- Dependencia estricta de un commit concreto de HUMANO y de un parche de compatibilidad USD; cambios en el simulador pueden romper la reproducibilidad.
- El repositorio no incluye estados de optimizador, datasets, activos de simulador ni pesos del controlador SONIC, lo que limita la reproducción completa del entrenamiento.
- Licencia no declarada: el autor indica que no se asigna una licencia global nueva y que Qwen, ψ₀, HUMANO y SONIC conservan sus términos upstream; el uso comercial queda sujeto a verificar cada componente por separado.
- La validación del servidor es una prueba de equivalencia de adaptador con una observación Basic, no una evaluación cerrada adicional.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un modelo de acción, el riesgo relevante es de fallo de política más que de generación textual.
- No se han publicado resultados de benchmarks estándar de lenguaje ni comparativas con modelos alternativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CHAMP-D/humanno
- Simulador HUMANO: https://github.com/Symbiosis-Robotics/HUMANO (commit 90be0783453cf17c38b86cab6d4e1cfcb587683f)
- Parche de compatibilidad Isaac Sim: `humano_isaacsim.patch` incluido en el repositorio
- Manifiesto de release: `release_manifest.json` incluido en el repositorio
- Avisos de terceros y licencias: `reproduction/code/NOTICE.md` y `reproduction/code/licenses/` incluidos en el repositorio
- Resultados y recomputación: `results/HUMANO.csv`, `results/per_episode.csv`, `results/recompute_scores.py`
- Validación del servidor: `server_validation.json` incluido en el repositorio
