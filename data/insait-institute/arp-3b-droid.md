# INSAIT-Institute/ARP-3B-DROID

## Resumen

ARP-3B-DROID es una política visión-lenguaje-acción (VLA) desarrollada por INSAIT-Institute para manipulación robótica. Su rasgo distintivo es una arquitectura asíncrona: un experto semántico grande (PaliGemma-3B) procesa la instrucción y las imágenes y exporta su caché KV comprimida como "memoria", mientras un experto visión-acción pequeño (tipo Gemma-300M) consume esa memoria junto con imágenes frescas y propiocepción para emitir trozos de acción. El modelo grande puede seguir "pensando" mientras el pequeño ya está actuando sobre los fotogramas más recientes.

La innovación clave es el etiquetado temporal de la memoria: las claves del caché se rotan con un RoPE temporal (16 pares de frecuencias, longitudes de onda de 4 a 256 pasos de control) y el modelo se entrena con memorias deliberadamente retrasadas (edades de 0 a 30 pasos), de modo que aprende a razonar sobre cuán obsoleta es su propia inferencia. Esto resuelve el cuello de botella de latencia típico de los VLA monolíticos grandes en control a 15 Hz.

El checkpoint corresponde a la política ARP usada en todos los resultados ARP y ARP-Agent del artículo "Asynchronous Reasoning and Control for Efficient Robot Manipulation". Está entrenado sobre DROID, se distribuye en formato Orbax (OCDBT) en bf16 y su carga requiere el código de entrenamiento y servicio del equipo, todavía no publicado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA asíncrona de dos expertos: PaliGemma-3B (experto semántico) + experto visión-acción flow-matching tipo Gemma-300M con encoder DINOv3-B/16 |
| Parámetros totales | aproximadamente 3,3 mil millones (3B semántico + 300M acción) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (memoria = caché KV comprimida de 8 capas del VLM; edad de memoria de 0 a 30 pasos de control) |
| Tipos de cuantización | no disponible (checkpoint publicado en bf16) |
| Idiomas soportados | no disponible |
| Licencia | gemma-and-dinov3 (sujeta a Gemma Terms of Use y DINOv3 License) |
| Formato de pesos | Orbax (OCDBT), bf16 |

## Arquitectura y entrenamiento

ARP separa el razonamiento semántico del control motor en dos módulos que se ejecutan a ritmos distintos. El experto semántico parte de `google/paligemma-3b-pt-224` (Gemma-2B como modelo de lenguaje) y se afina; de 8 capas seleccionadas del VLM se extrae y comprime el caché KV, que constituye la "memoria". El experto visión-acción es un modelo flow-matching de unos 300M parámetros entrenado desde cero, con su propio encoder DINOv3-B/16 entrenable que produce 196 tokens por cámara. La memoria se marca temporalmente mediante RoPE aplicado a sus claves, con 16 pares de frecuencias y longitudes de onda entre 4 y 256 pasos de control.

El entrenamiento se realizó sobre el dataset DROID durante 40.000 pasos, con batch de 2048 y K=4 objetivos, en TPU v5e-256. El modelo se entrena explícitamente con edades de memoria de 0 a 30 pasos de control, lo que le permite operar tanto en modo síncrono (edad 0) como asíncrono (edad real entre 0 y 30). Las acciones se emiten en trozos de 16 pasos a 15 Hz, de 7 dimensiones cada uno (deltas de posición en el marco base, deltas de rotación como ángulos de Euler XYZ en el marco de la herramienta y comando absoluto de pinza), ejecutándose 8 pasos por trozo.

## Capacidades

- Manipulación robótica guiada por instrucciones en lenguaje natural sobre un robot Franka (DROID).
- Política visión-lenguaje-acción con dos vistas de cámara (externa y de muñeca, 224x224 RGB).
- Inferencia asíncrona: el experto de acción opera con imágenes frescas mientras el VLM sigue procesando.
- Razonamiento consciente de la edad de la memoria mediante RoPE temporal (0 a 30 pasos de control).
- Modo síncrono (edad de memoria 0) y modo asíncrono (envío de fotogramas obsoletos y su edad).
- Entrada de estado propioceptivo de 10 dimensiones (posición del efector final, rot6d y pinza).
- Salida de trozos de acción de 16 pasos a 15 Hz con 7 dimensiones por paso.
- Integración con un planificador externo (ARP-Agent usa Qwen3-VL-32B, SAM 3 y primitivas geométricas scriptadas).
- No se documentan capacidades de tool calling, agentes de texto, multilingüismo ni visión general fuera del dominio robótico.

## Casos de uso

- Manipulación robótica de propósito general sobre Franka: el modelo ejecuta instrucciones como "pon las verduras en el cuenco" traduciendo lenguaje e imágenes a trozos de acción a 15 Hz, aprovechando el entrenamiento sobre DROID.
- Control de robots con latencia de razonamiento alta: en despliegues donde el VLM tarda varios pasos de control en producir memoria, el experto de acción sigue actuando con fotogramas frescos y edades de memoria reales, evitando paradas.
- Investigación en políticas VLA asíncronas: sirve como referencia reproducible para estudiar el efecto de la obsolescencia de la memoria (edades 0 a 30) en el éxito de la tarea.
- Evaluación en RoboLab (simulador Isaac Sim): el checkpoint permite reproducir los resultados ARP y ARP-Agent del artículo en las tareas RoboLab-120 y RoboLab-Long.
- Base para sistemas agénticos de manipulación: combinado con un planificador tipo Qwen3-VL-32B y percepción SAM 3, se usa como capa de control de bajo nivel en ARP-Agent.
- Prototipado de pipelines de robot learning: al estar entrenado sobre DROID con estadísticas de normalización incluidas (`assets/droid/norm_stats.json`), facilita experimentos de ajuste o evaluación sobre ese conjunto.
- Estudio de arquitecturas de dos ritmos: útil para comparar el coste y el rendimiento de separar razonamiento semántico y control motor frente a VLA monolíticos.

## Benchmarks y rendimiento

Resultados publicados en el artículo (porcentaje de éxito):

| Benchmark | ARP | ARP-Agent, asíncrono | ARP-Agent, bloqueante |
|---|---|---|---|
| RoboLab-120 | 25,2% | 43,9% | 47,2% |
| RoboLab-Long | 16,8% | 28,4% | 36,1% |

- En experimentos con Franka en la tarea "pon las verduras en el cuenco", ARP alcanza aproximadamente 2,4 veces el progreso medio de π0.5-DROID (10 ensayos por política, 90 s cada uno). π0.5-DROID obtiene mejores resultados en apilar vasos.
- Advertencia del autor: los resultados de RoboLab usan un port propio a Isaac Sim 6, no la versión de NVIDIA (π0.5-DROID obtiene 40,3% en su port frente al 28,0% del leaderboard público). Las puntuaciones publicadas en el leaderboard son contexto, no una comparación controlada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con pesos bf16 (repo de 12,8 GB) se requiere al menos un acelerador con capacidad para el checkpoint completo más activaciones del VLM y del experto de acción.
- GPU recomendadas: no disponibles; el entrenamiento se realizó en TPU v5e-256, y no se documentan requisitos de GPU para servicio.
- ¿Cabe en GPU de consumo? No confirmado; el tamaño del checkpoint (12,8 GB en bf16) sugiere que una GPU de consumo de 24 GB podría alojarlo, pero la carga requiere el código de ARP no publicado, por lo que no puede verificarse.
- Opciones de despliegue: solo mediante el código de entrenamiento y servicio de ARP, aún no liberado; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI (son herramientas de LLM, no de políticas VLA).
- Latencia y throughput: no disponibles; el diseño asíncrono está pensado para que el control mantenga 15 Hz aunque el VLM tarde varios pasos, pero no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / memoria | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ARP-3B-DROID | ~3,3B (3B + 300M) | memoria KV de 8 capas, edad 0-30 pasos | RoboLab-120 25,2%; RoboLab-Long 16,8% | gemma-and-dinov3 | Pesos en HF; código pendiente |
| π0.5-DROID | no disponible | no disponible | RoboLab-120 40,3% en port propio del autor; 28,0% en leaderboard público | no disponible | no disponible |
| ARP-Agent (asíncrono) | ARP + Qwen3-VL-32B + SAM 3 | no disponible | RoboLab-120 43,9%; RoboLab-Long 28,4% | no disponible (sin pesos propios) | no disponible |

La comparación con π0.5-DROID no es controlada según el propio autor, ya que los resultados de RoboLab provienen de ports distintos del simulador.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el modelo se entrena solo con DROID, por lo que hereda los sesgos de ese dataset (escenas, objetos y tareas de laboratorio).
- Riesgo de alucinación: no evaluado en el ámbito lingüístico; en robótica, el fallo se manifiesta como acciones incorrectas o incompletas, no como texto inventado.
- Limitaciones de contexto e idioma: no se documentan idiomas soportados; la instrucción es texto y el comportamiento multilingüe es desconocido.
- Restricciones de licencia: los pesos derivan de PaliGemma (Gemma Terms of Use) y DINOv3 (DINOv3 License); el uso, incluido el comercial, está sujeto a ambas licencias, que deben revisarse antes de producción.
- Dependencia de código no publicado: la carga requiere el código de entrenamiento y servicio de ARP, aún no liberado, lo que impide su uso directo hoy.
- Formato propietario: el checkpoint está en Orbax (OCDBT), no en safetensors ni GGUF, lo que complica la integración con herramientas estándar.
- Caveat de simulación: los resultados de RoboLab usan un port propio a Isaac Sim 6 y no son directamente comparables con el leaderboard público.
- Dominio acotado: es una política para Franka/DROID con dos vistas de cámara y estado de 10 dimensiones; no es un modelo de propósito general.
- ARP-Agent no tiene pesos propios: depende de un planificador Qwen3-VL-32B, SAM 3, profundidad del simulador y primitivas geométricas scriptadas.

## Enlaces

- Hugging Face: https://huggingface.co/INSAIT-Institute/ARP-3B-DROID
- Artículo (arXiv): https://arxiv.org/abs/2611.05155
- Página del proyecto: https://arp.insait.ai
- Colección ARP: https://huggingface.co/collections/INSAIT-Institute/arp-asynchronous-reasoning-and-control-6b13dd721608b0905bcad663
- Licencia Gemma: https://ai.google.dev/gemma/terms
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license
- Modelo base PaliGemma: https://huggingface.co/google/paligemma-3b-pt-224
- Modelo base DINOv3: https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m
