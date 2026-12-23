# katsukiono/PARC2026-pi05-LIBERO-plus

## Resumen

PARC2026-pi05-LIBERO-plus es un conjunto de pesos de política robótica basados en π₀.₅ (pi05), publicados por el autor individual katsukiono como entrega final para las categorías Track 1 y Track 2 de la ronda 3 de la final del certamen Physical AI Robot Challenge 2026 (PARC2026), organizado por AIRoA y el laboratorio Matsuo-Iwasawa de la Universidad de Tokio en el marco de un proyecto NEDO. El modelo resuelve tareas de manipulación en los entornos simulados LIBERO y LIBERO-plus mediante una arquitectura de visión-lenguaje-acción (VLA) que combina un VLM congelado (PaliGemma-3B) con un módulo experto en acciones entrenado específicamente.

El repositorio contiene dos checkpoints independientes, uno por cada track, en formato nativo de LeRobot, con pesos de aproximadamente 9,1 GB y 9,35 GB respectivamente. Solo se ha ajustado el experto en acciones sobre el modelo base `lerobot/pi05_libero_finetuned_v044`, manteniendo el VLM congelado. Es relevante ahora porque documenta con detalle un flujo completo de generación de demostraciones sintéticas, filtrado por éxito y entrenamiento iterativo en un entorno de competición, además de publicar los resultados de leaderboard obtenidos (0,68367 en Track 1 y 0,72296 en Track 2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion) pi05: VLM PaliGemma-3B congelado mas experto en acciones entrenable |
| Parametros totales | No disponible de forma explicita; el checkpoint pesa 9,12 GB (Track 1) y 9,35 GB (Track 2) en safetensors |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en precision de entrenamiento; el autor indica que los pesos entrenables se mantuvieron en fp32) |
| Idiomas soportados | No disponible (modelo orientado a control robotico, no a texto general) |
| Licencia | Gemma Terms of Use y Gemma Prohibited Use Policy (derivado de PaliGemma/Gemma) |
| Formato de pesos | safetensors (formato de guardado de LeRobot: config.json, model.safetensors, preprocesador y postprocesador) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura π₀.₅ implementada en LeRobot: un VLM PaliGemma-3B congelado que procesa observaciones visuales y la instruccion de tarea, acoplado a un experto en acciones que genera comandos motores. Solo se entrena el experto en acciones (batch de 8, pesos entrenables en fp32), lo que reduce drásticamente el coste de ajuste respecto a un fine-tuning completo.

El entrenamiento se basa en demostraciones exitosas generadas para cada tarea en el estado inicial por defecto de la evaluacion (estado inicial 0, semilla 42), una demostracion por tarea. Las demostraciones provienen de varias fuentes: rollouts exitosos de politicas ajustadas (OpenVLA-OFT y π₀.₅), demostraciones humanas de LIBERO reutilizadas y reproducidas, profesores scriptados con estado privilegiado y reproduccion de secuencias de accion en variantes con apariencia distinta. Track 1 se entreno en cuatro etapas (96.000 pasos iniciales con tasa 2,5e-5, seguidas de tres etapas de 14.000 pasos con tasa 1,25e-5) con sustitucion progresiva de demostraciones suavizadas y con reetiquetado temporal. Track 2 se entreno en tres etapas (200.000 pasos con tasa 2,5e-5 y warmup a cosine, 80.000 pasos con reponderacion 8x de 221 demostraciones nuevas, y 41.000 pasos con pico de tasa 1,03e-5 hasta cero).

En inferencia, el autor aplica re-inferencia en cada paso con un ensemble temporal de las 10 predicciones mas recientes ponderadas por exp(-0,01·i), un suavizado exponencial con coeficiente 0,5 sobre la rotacion, ruido inicial de generacion de acciones fijado, correccion del cableado de camaras y conmutacion ante degradacion de imagen.

## Capacidades

- Generacion de acciones de manipulacion robotica en simulacion LIBERO y LIBERO-plus a partir de observaciones visuales e instrucciones de tarea.
- Control visuomotor de tareas de agarre, colocacion y traslado de objetos.
- Soporte de multiples camaras con correccion de cableado y gestion de degradacion de imagen.
- Ejecucion de politicas con ensemble temporal y suavizado de acciones para mayor estabilidad.
- No dispone de generacion de texto, razonamiento conversacional, codigo, matematicas, vision general ni tool calling: es exclusivamente una politica de control.
- No soporta agentes multi-paso ni capacidades multilingues en el sentido de un LLM.

## Casos de uso

- Evaluacion comparativa en LIBERO: usar los checkpoints como referencia de partida para medir el efecto de tecnicas de generacion sintetica de demostraciones en tareas de manipulacion, dado que el autor documenta el proceso completo y los resultados por etapa.
- Reproduccion de experimentos de competicion: replicar el flujo de entrenamiento por etapas (generacion de demos, filtrado por exito, suavizado y reetiquetado temporal) descrito en el repositorio de codigo del autor.
- Investigacion en aprendizaje por imitacion con pocas demostraciones: el modelo demuestra que una sola demostracion exitosa por tarea en el estado inicial por defecto puede bastar para obtener tasas de exito competitivas en el leaderboard.
- Desarrollo de pipelines de evaluacion robotica: integrar el checkpoint en LeRobot con `PI05Policy` y el servidor de politica del autor para medir tasas de exito en 400 tareas.
- Estudio de tecnicas de inferencia: aplicar el ensemble temporal ponderado exponencialmente y el suavizado de rotacion para analizar su impacto en la estabilidad de la politica.
- Punto de partida para ajuste en tareas nuevas de LIBERO-plus: reutilizar el experto en acciones como inicializacion y entrenar con demostraciones propias del entorno objetivo.

## Benchmarks y rendimiento

| Metrica | Track 1 (r3t1rt_14000) | Track 2 (r3t2m4_41000) |
|---|---|---|
| Leaderboard (LB) | 0,68367 | 0,72296 |
| Evaluacion local 400 tareas | 358 (etapa 3: 361 en la misma maquina) | 316 (etapa 2: 316; colisiones: 62 frente a 64) |
| Base de referencia | No disponible por track | 214 en evaluacion local 400 tareas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que se trata de un modelo de control robotico y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con checkpoints de 9,12 GB y 9,35 GB en safetensors, se requiere al menos esa cantidad de memoria mas el overhead de activaciones del VLM PaliGemma-3B.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, GPUs de 24 GB o superiores (RTX 4090, A100, H100) son las candidatas razonables.
- Encaje en GPU de consumo: no confirmado por el autor; el peso del checkpoint (mas de 9 GB) sugiere que una RTX 4090 de 24 GB podria alojarlo, pero no hay datos publicados de latencia ni de consumo real.
- Opciones de despliegue: LeRobot con `PI05Policy` (requiere LeRobot 0.6.0 o la copia adaptada a Python 3.10 incluida en el repositorio del autor). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de politica.
- Latencia y throughput: no disponibles; el autor indica re-inferencia en cada paso con ensemble de 10 predicciones, lo que implica un coste computacional por paso no cuantificado en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PARC2026-pi05-LIBERO-plus (este) | ~9,1-9,35 GB en safetensors | No disponible | LB 0,68367 (Track 1) y 0,72296 (Track 2) | Gemma Terms of Use | Hugging Face, autor katsukiono |
| PARC2026-OpenVLA-OFT-LoRA | No disponible | No disponible | No disponible en la informacion | No disponible | Hugging Face, mismo autor (rondas 1 y 2) |
| Yubisashi-0.8B | 0,8B (segun nombre) | No disponible | No disponible en la informacion | No disponible | Hugging Face, mismo autor (Track 3, ronda 3) |
| lerobot/pi05_libero_finetuned_v044 | No disponible | No disponible | Base del ajuste | No disponible | Hugging Face (modelo base) |

No se dispone de datos suficientes para comparar con otras politicas VLA de la literatura (por ejemplo, OpenVLA o pi0 originales) mas alla de las referencias del propio autor.

## Limitaciones y advertencias

- El modelo se entreno con una sola demostracion exitosa por tarea en el estado inicial por defecto (estado inicial 0, semilla 42); su rendimiento en otros estados iniciales o en tareas no entrenadas no es el objetivo del checkpoint y probablemente sea pobre.
- Disenado exclusivamente para simulacion LIBERO y LIBERO-plus; no se ha validado en robots reales ni en otros simuladores.
- Las metricas locales varian segun la maquina (el autor reporta 361 y 368 para los mismos pesos en 400 tareas), por lo que las comparaciones deben hacerse con pares medidos en la misma maquina.
- Riesgo de sobreajuste al protocolo de evaluacion: las demostraciones se generaron y filtraron bajo las condiciones exactas de la evaluacion, lo que limita la generalizacion.
- Restricciones de licencia: al derivar de PaliGemma (Gemma), se aplican Gemma Terms of Use y Gemma Prohibited Use Policy; el uso comercial y la redistribucion estan sujetos a esas condiciones.
- El entrenamiento incluye rollouts de OpenVLA-OFT (cuyo modelo de lenguaje base es Llama 2), con las obligaciones de licencia correspondientes documentadas en THIRD_PARTY_LICENSES.md.
- No hay informacion sobre sesgos, tasas de alucinacion (no aplica en sentido conversacional) ni sobre el comportamiento ante instrucciones fuera de distribucion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/katsukiono/PARC2026-pi05-LIBERO-plus
- Articulo del autor sobre el proceso: https://qiita.com/katsuki_ono/items/067641e761c11da76909
- Codigo (generacion de demos, entrenamiento y servidor de entrega): https://github.com/Ono-Katsuki/parc2026-finals
- Modelo OpenVLA-OFT de rondas 1 y 2: https://huggingface.co/katsukiono/PARC2026-OpenVLA-OFT-LoRA
- Modelo final del Track 3 de la ronda 3: https://huggingface.co/katsukiono/Yubisashi-0.8B
- Dataset de demostraciones: https://huggingface.co/datasets/katsukiono/parc2026-libero-data
- Modelo base: https://huggingface.co/lerobot/pi05_libero_finetuned_v044
