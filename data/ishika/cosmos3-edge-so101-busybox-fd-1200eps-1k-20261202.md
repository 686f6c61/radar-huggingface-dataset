# ishika/Cosmos3-Edge-SO101-Busybox-FD-1200eps-1k-20261202

## Resumen

Cosmos3-Edge-SO101-Busybox-FD es un modelo de dinámica directa (forward dynamics) para robótica, obtenido mediante post-entrenamiento del generador Cosmos3-Edge de NVIDIA (4B parámetros) por el usuario ishika. El modelo predice los siguientes 16 fotogramas de vídeo (a 20 Hz) de un brazo robótico SO101 dado un primer fotograma multivista y una secuencia de 16 acciones de control articular de 6 dimensiones. Resuelve el problema de modelar la transición estado-acción en un dominio concreto de manipulación (pulsar un botón verde sobre una caja BusyBox), lo que lo hace útil para planificación basada en modelo, aumento de datos y evaluación de políticas.

Se trata de un ajuste fino en modo 100% forward-dynamics durante exactamente 1.000 iteraciones de optimización, con 1.200 episodios de entrenamiento y validación sobre 100 episodios retenidos. El modelo base es `nvidia/Cosmos3-Edge` (revisión `6afc1256...`), un generador de vídeo de la familia Cosmos3 con arquitectura `cosmos3_omni` y 3.369.657.024 parámetros totales según los safetensors del repositorio. El repositorio ocupa 10,6 GB e incluye un wrapper de inferencia, un VAE de vídeo heredado de `Wan-AI/Wan2.2-TI2V-5B` y ejemplos reproducibles.

Es relevante ahora porque demuestra el patrón de especialización de modelos fundacionales de mundo en dominios robóticos concretos con presupuestos de cómputo modestos (dos nodos de cuatro GB200), y porque publica métricas de validación de flujo (flow-matching) y de calidad de vídeo (PSNR, SSIM) junto con rollouts reproducibles, lo que facilita su evaluación por terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | cosmos3_omni (generador de vídeo de la familia Cosmos3, ajustado en modo forward-dynamics) |
| Parametros totales | 3.369.657.024 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de predicción de 16 fotogramas a 20 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo orientado a vídeo y control robótico; el prompt de texto es "Push the green button.") |
| Licencia | openmdw1.1-license (enlace: https://openmdw.ai/license/1-1/); el VAE heredado de Wan2.2-TI2V-5B conserva sus términos upstream |
| Formato de pesos | safetensors (repo de 10,6 GB; incluye wrapper de inferencia y assets locales) |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/Cosmos3-Edge`, un generador de vídeo de 3,37B parámetros de la familia Cosmos3 con arquitectura etiquetada como `cosmos3_omni`. El ajuste fino se realiza en modo 100% forward-dynamics: dado un primer fotograma (grid de 832x480 con cuatro celdas de 416x240: cámara superior, frontal, muñeca y una celda negra) y un chunk de 16 acciones de 6 dimensiones normalizadas (divididas por 100 exactamente una vez), el modelo predice los siguientes 16 fotogramas de vídeo a 20 Hz. El VAE de vídeo incluido proviene de `Wan-AI/Wan2.2-TI2V-5B` (revisión `921dbaf3...`).

El entrenamiento usó 1.200 episodios del dataset `AutoRLBench/so101_busybox_push_green_button_rollouts_20261123` (revisión `d774b61a...`), con validación sobre 100 episodios equiespaciados (IDs 25, 75, ..., 4975) disjuntos de todos los subconjuntos de entrenamiento. Los subconjuntos son anidados (semilla 42) y el mayor contiene 4.900 episodios de los 5.000 totales. Batch por GPU de 250, batch global de 2000, 2.000.000 de ventanas observadas y 4,529109 épocas de datos efectivas (ventanas consumidas / ventanas válidas de 17 fotogramas). Se ejecutó en dos nodos con cuatro GB200 por nodo con planificación P2, durante exactamente 1.000 iteraciones de optimización, y se exportaron los pesos EMA. La pérdida de validación de flow-matching (rectified flow escalado) en la iteración 1.000 fue de 0,51258252 sobre 800 ventanas fijas con semillas de ruido fijas.

## Capacidades

- Predicción de dinámica directa: genera los 16 fotogramas siguientes de vídeo multivista a partir de un primer fotograma y un chunk de 16 acciones de 6 dimensiones.
- Modelado de transiciones estado-acción en el dominio SO101 (brazo de 6 articulaciones: shoulder_pan, shoulder_lift, elbow_flex, wrist_flex, wrist_roll, gripper).
- Condicionamiento por prompt de texto (en los ejemplos, "Push the green button.") con formato JSON.
- Rollouts recursivos de episodio completo: el último fotograma generado y el siguiente chunk de acciones grabadas se realimentan para recorrer un episodio entero.
- Evaluación de calidad de vídeo generado con métricas PSNR, dynamic PSNR y SSIM.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento, código, matemáticas, visión general, audio ni multilingüismo.

## Casos de uso

- Planificación basada en modelo para el SO101: usar el modelo como simulador aprendido para evaluar candidatos de acción antes de ejecutarlos en el robot real, aprovechando la predicción de 16 fotogramas a 20 Hz.
- Aumento de datos sintéticos: generar rollouts plausibles de la tarea de pulsar el botón verde para ampliar datasets de entrenamiento de políticas, dado que el modelo parte de un generador de vídeo preentrenado.
- Evaluación de políticas offline: comparar las trayectorias predichas por una política candidata con las generadas por el modelo de dinámica para estimar su plausibilidad sin coste de hardware.
- Depuración de controladores: inspeccionar rollouts recursivos de episodio completo para detectar divergencias entre la acción grabada y la dinámica esperada.
- Investigación en world models robóticos: servir como punto de partida para ajustes finos en otros dominios SO101 o tareas de manipulación, con un presupuesto de cómputo acotado (1.000 iteraciones, dos nodos GB200).
- Reproducibilidad y benchmarking: usar los 800 ventanas fijas y las métricas publicadas (PSNR 24,816279 dB, dynamic PSNR 20,005052 dB, SSIM 0,843766) como referencia para comparar variantes.
- Docencia y prototipado: el wrapper incluido y el ejemplo `request.json` permiten ejecutar inferencia con un solo comando sobre inputs propios en formato 832x480.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Pérdida de validación flow-matching (iteración 1.000, EMA, 800 ventanas fijas) | 0,51258252 (menor es mejor) |
| PSNR | 24,816279 dB |
| Dynamic PSNR | 20,005052 dB |
| SSIM | 0,843766 |
| PSNR de repetir el primer fotograma (baseline) | 23,776523 dB |
| Ganancia de PSNR del modelo sobre el baseline | 1,039756 dB |

Las métricas de vídeo se calculan sobre los 16 fotogramas futuros, excluyendo el fotograma de condicionamiento y la celda negra del grid, promediando las tres vistas reales y luego las ventanas. Dynamic PSNR usa una máscara de movimiento GT nativa por encima del percentil 80 por cámara, con fallback a PSNR en casos estáticos. Semillas 20261202 + ID de ventana, 30 pasos de denoising y guidance 1,0. No se han publicado tasas de éxito de tarea robótica ni resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 3,37B parámetros en safetensors de precisión completa el repo ocupa 10,6 GB, por lo que se requiere al menos ese orden de magnitud más el VAE y los buffers de vídeo.
- GPU recomendadas: el entrenamiento se realizó en GB200 (dos nodos de cuatro GPU); para inferencia se recomienda una GPU de centro de datos con memoria suficiente (A100, H100 o superior).
- Cabe en GPU de consumo: no confirmado; no se documentan requisitos ni configuraciones para RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: el repositorio incluye un wrapper propio sobre `NVIDIA/cosmos-framework` (commit probado `ef8a399c...`), con comando `python model/infer.py --model ./model --input model/example/request.json --output outputs/so101-fd`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la generación usa 30 pasos de denoising y guidance 1,0, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cosmos3-Edge-SO101-Busybox-FD (este) | 3,37B | 16 fotogramas a 20 Hz | openmdw1.1-license | Hugging Face, 0 descargas, 0 likes |
| nvidia/Cosmos3-Edge (base) | 3,37B (según este repo) | no disponible | no disponible en la información | Hugging Face |
| Wan-AI/Wan2.2-TI2V-5B (VAE incluido) | 5B (VAE upstream) | no disponible | términos upstream de Wan | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada; la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Dominio muy estrecho: entrenado exclusivamente para la tarea de pulsar el botón verde sobre la caja BusyBox con el brazo SO101; no generaliza a otras tareas ni morfologías sin reajuste.
- La pérdida de validación de flow-matching (0,51258252) no es una tasa de éxito de tarea; no se publican métricas de éxito robótico.
- La ganancia de PSNR sobre el baseline de repetir el primer fotograma es modesta (1,039756 dB), lo que sugiere que la predicción de movimiento es limitada.
- El modelo no tiene descargas ni likes y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni validación externa.
- Licencia openmdw1.1: deben revisarse los términos para uso comercial; el VAE heredado de Wan2.2-TI2V-5B conserva sus propios términos upstream.
- El prompt de texto es fijo en los ejemplos ("Push the green button."); no se documenta robustez ante otros prompts ni capacidades multilingües.
- Riesgo de alucinación visual: al ser un generador de vídeo, puede producir fotogramas plausibles pero físicamente incorrectos, especialmente en rollouts recursivos largos.
- Requiere seguir estrictamente el formato de entrada (grid 832x480, acciones 16x6 divididas por 100 una sola vez, orden de articulaciones concreto); errores de normalización degradan la salida.
- No se documentan sesgos, cuantizaciones soportadas ni requisitos de hardware para GPU de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/ishika/Cosmos3-Edge-SO101-Busybox-FD-1200eps-1k-20261202
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge
- Dataset: https://huggingface.co/datasets/AutoRLBench/so101_busybox_push_green_button_rollouts_20261123
- Framework de inferencia y entrenamiento: https://github.com/NVIDIA/cosmos-framework
- Licencia: https://openmdw.ai/license/1-1/
- VAE upstream: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
