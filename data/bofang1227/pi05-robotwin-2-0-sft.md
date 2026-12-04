# bofang1227/Pi05-RoboTwin-2.0-SFT

## Resumen

Pi05 RoboTwin 2.0 SFT es un checkpoint de política robótica (vision-language-action, VLA) resultante de un ajuste fino supervisado completo sobre el modelo base OpenPI `pi05_base`. Lo publica el autor bofang1227 como parte del proyecto LoopEngine, un trabajo de investigación sobre auto-mejora recursiva de políticas robóticas generalistas a partir de rollouts de despliegue. El repositorio contiene dos checkpoints correspondientes al final de cada una de las dos épocas del entrenamiento, no un modelo de lenguaje de propósito general.

El modelo resuelve el problema de control robótico de manipulación: dado un prompt de instrucción en lenguaje natural, las lecturas de tres cámaras (frontal y dos de muñeca) y el estado propioceptivo del robot, predice secuencias de acciones de 50 pasos para un brazo Aloha Agilex con pinza de dos dedos. Está especializado en las 50 tareas del benchmark RoboTwin 2.0, con variantes limpias y aleatorizadas.

Su relevancia es doble: por un lado demuestra el rendimiento alcanzable con ajuste fino completo en JAX sobre hardware de 8 GPU A800, y por otro sirve como evidencia empírica del método LoopEngine, que según el paper permite mejorar políticas generalistas de forma recursiva. El checkpoint de la época 2 alcanza un 83,65 % de éxito global ejecutando 16 acciones por chunk, con un coste de 92 segundos de tiempo de pared por episodio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | π0.5 (transformer VLA) con backbone Gemma 2B y experto de acción Gemma 300M, dtype bfloat16 |
| Parametros totales | no disponible (backbone 2B + action expert 300M según model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | máximo 200 tokens de entrada (estado discreto + prompt de instrucción) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; no se documentan cuantizaciones GGUF/AWQ) |
| Idiomas soportados | no disponible (prompts de instrucción; el paper no detalla cobertura lingüística) |
| Licencia | no disponible |
| Formato de pesos | Orbax (parámetros en `params/` por época) + `norm_stats.json` en `assets/robotwin2/aloha_agilex_c50_r500/` |
| Tamaño del repositorio | 24,9 GB |
| Acciones por chunk | 50 |
| Dimensión de acción (padded) | 32 |
| Entradas | cámara frontal, dos cámaras de muñeca, estado propioceptivo, prompt de instrucción |

## Arquitectura y entrenamiento

La arquitectura es π0.5, un modelo vision-language-action que combina un backbone Gemma 2B con un experto de acción Gemma 300M. El modelo recibe imágenes de tres cámaras junto con el estado propioceptivo discreto y un prompt de instrucción (máximo 200 tokens), y emite chunks de 50 acciones con dimensión rellenada a 32. Las articulaciones del brazo usan deltas y las pinzas usan valores absolutos; se configura `adapt_to_pi=False`.

El entrenamiento consistió en ajuste fino completo (full-parameter fine-tuning) en JAX sobre 8 × NVIDIA A800 80GB SXM4 con FSDP, batch global 256 (32 por GPU) y 16 workers de carga de datos. Se realizaron dos pasadas completas sobre 27.500 episodios y 6.075.103 frames a 50 Hz, correspondientes a 50 tareas de RoboTwin 2.0 (50 demostraciones limpias y 500 aleatorizadas por tarea). El optimizador fue AdamW (β₁ = 0,9, β₂ = 0,95, ε = 1e−8, weight decay 1e−10, clipping de norma 1,0), con 1.000 pasos de warmup hasta 2,5e−5 y decaimiento coseno con suelo 2,5e−6 hasta el paso 50.000; el entrenamiento terminó en el paso 47.462. Se aplicó EMA con decay 0,99 y semilla 42.

Cabe destacar que los checkpoints publicados permiten cargar los pesos de la política, pero no restaurar el estado del optimizador, ya que los ficheros de estado de entrenamiento no están incluidos en las instantáneas.

## Capacidades

- Generación de acciones robóticas de manipulación: predice chunks de 50 acciones para un brazo Aloha Agilex con pinza de dos dedos.
- Condicionamiento multimodal: integra tres cámaras (frontal y dos de muñeca), estado propioceptivo y prompt de instrucción en lenguaje natural.
- Ejecución multi-paso: soporta distintos regímenes de ejecución por chunk (10, 16, 25, 32 y 50 acciones) con distinto equilibrio entre éxito y coste temporal.
- Generalización a variaciones: evaluado tanto en condiciones limpias como aleatorizadas (100 ensayos de cada tipo por tarea).
- Control de articulaciones y pinza: deltas para articulaciones, valores absolutos para pinzas.
- No se documentan capacidades de tool calling, agentes conversacionales, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Manipulación robótica en laboratorio: uso directo del checkpoint para replicar los resultados del benchmark RoboTwin 2.0 en un brazo Aloha Agilex, con la configuración de 16 acciones por chunk como punto de partida recomendado (83,65 % de éxito).
- Investigación en políticas VLA: servir como línea base ajustada para comparar nuevos métodos de ajuste fino o de auto-mejora sobre π0.5.
- Estudio del compromiso éxito-coste: los cinco regímenes de ejecución publicados (10 a 50 acciones por chunk) permiten analizar la relación entre frecuencia de replanificación y tasa de éxito en tareas de manipulación.
- Evaluación de robustez ante aleatorización: los resultados separados de éxito limpio y aleatorizado permiten medir la degradación de la política ante variaciones del entorno.
- Reproducción de experimentos LoopEngine: el checkpoint de la época 2 puede usarse como punto de partida o comparación en estudios de auto-mejora recursiva a partir de rollouts de despliegue.
- Docencia y formación en robótica: ejemplo realista de pipeline completo (datos, entrenamiento distribuido en JAX/FSDP, evaluación por episodios) para cursos avanzados de aprendizaje por imitación.
- Despliegue en entornos simulados: integración en simuladores compatibles con RoboTwin 2.0 para generar datos sintéticos o validar políticas antes de pasar a hardware.

## Benchmarks y rendimiento

Resultados de evaluación sobre 10.000 episodios en 50 tareas (100 ensayos limpios y 100 aleatorizados por tarea):

| Checkpoint | Acciones por chunk | Éxito global | Éxito limpio | Éxito aleatorizado | Decisiones medias por episodio | Tiempo medio por episodio (s) |
|---|---:|---:|---:|---:|---:|---:|
| Época 1 | 50 | 66,13 % | 66,64 % | 65,62 % | 7,3 | 50 |
| Época 2 | 50 | 69,04 % | 68,12 % | 69,96 % | 6,9 | 48 |
| Época 2 | 32 | 75,61 % | 74,68 % | 76,54 % | 9,9 | 60 |
| Época 2 | 25 | 80,41 % | 79,78 % | 81,04 % | 11,6 | 67 |
| Época 2 | 16 | 83,65 % | 82,78 % | 84,52 % | 17,2 | 92 |
| Época 2 | 10 | 84,04 % | 82,78 % | 85,30 % | 27,1 | 139 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K), ya que no es un modelo de lenguaje de propósito general.

## Requisitos de hardware

- Entrenamiento original: 8 × NVIDIA A800 80GB SXM4 con FSDP, batch global 256.
- VRAM para inferencia: no disponible de forma explícita; el tamaño del repositorio (24,9 GB) sugiere que los pesos en bfloat16 requieren del orden de decenas de GB, aunque no se documenta una estimación oficial.
- GPU recomendadas: no disponible; por el tamaño del modelo y el uso de JAX/Orbax, se espera que requiera GPU de datacenter (A100, A800, H100) para ejecución cómoda.
- Viabilidad en GPU de consumo: no confirmada; no se documentan cuantizaciones que permitan reducir la huella.
- Opciones de despliegue: carga de pesos Orbax en JAX; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: la model card reporta tiempo de pared por episodio entre 48 s (50 acciones por chunk) y 139 s (10 acciones por chunk) en la configuración de evaluación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Éxito en RoboTwin 2.0 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pi05 RoboTwin 2.0 SFT (época 2) | Gemma 2B + 300M action expert | 200 tokens | 83,65 % (16 acciones/chunk) | no disponible | Hugging Face (bofang1227) |
| OpenPI `pi05_base` | Gemma 2B + 300M action expert | no disponible | no disponible (es el punto de partida) | no disponible | OpenPI |
| Otros checkpoints LoopEngine | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos con otras políticas VLA (por ejemplo, RT-2, OpenVLA o π0) en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: entrenado exclusivamente en 50 tareas de RoboTwin 2.0 con un brazo Aloha Agilex; no se espera generalización a otros robots, tareas o morfologías sin reentrenamiento.
- Sin licencia declarada: no se especifica licencia, por lo que el uso comercial queda en un limbo legal y requiere contactar con el autor.
- Estado del optimizador no incluido: no es posible reanudar el entrenamiento tal cual; solo se pueden cargar los pesos de la política.
- Contexto muy limitado: 200 tokens de entrada, insuficiente para instrucciones largas o conversación multi-turno.
- Degradación con ejecución larga: aumentar las acciones por chunk mejora el coste temporal pero reduce el éxito; el régimen de 10 acciones por chunk apenas mejora al de 16 (84,04 % frente a 83,65 %) con un 51 % más de tiempo por episodio.
- Riesgo de alucinación de acciones: como toda política aprendida por imitación, puede producir secuencias de acción no válidas fuera de la distribución de entrenamiento.
- Sesgos no evaluados: no se documentan análisis de sesgo, robustez ante cambios de iluminación, oclusión severa o fallos de cámara.
- Idiomas: no se especifica qué lenguajes de instrucción soporta; los prompts de entrenamiento provienen del dataset RoboTwin 2.0.
- Reproducibilidad: la evaluación se realizó con semilla 42 y hardware concreto; los tiempos de pared pueden variar en otros entornos.

## Enlaces

- Hugging Face: https://huggingface.co/bofang1227/Pi05-RoboTwin-2.0-SFT
- Paper (arXiv): https://arxiv.org/abs/2612.06147
- Página del proyecto: https://bofangjia.github.io/LoopEngine/
- Código: https://github.com/BofangJia/LoopEngine
