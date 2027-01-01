# jinzijie-bupt/TRIAD-TimeLens-8B-RL-start

## Resumen
TRIAD-TimeLens-8B-RL-start es un modelo de 8.767 millones de parámetros (8,77 B) para grounding temporal en vídeo, es decir, localizar el intervalo de tiempo en el que ocurre un evento descrito en texto. Lo publica el usuario jinzijie-bupt como parte del proyecto TRIAD y parte de TencentARC/TimeLens-8B, sobre el que se aplicaron 100 pasos de reinforcement learning con una recompensa de IoU. Su propósito es servir de punto de partida reproducible y de línea base para comparar el modelo final TRIAD-TimeLens-8B.

La arquitectura es de tipo qwen3_vl (vision-language transformer con soporte de entrada de imagen, vídeo y texto) y el pipeline declarado es video-text-to-text. El modelo responde con un intervalo en segundos dentro de etiquetas answer, lo que permite recuperación de momentos y detección de highlights en vídeo. Solo declara inglés como idioma y su licencia (timelens-license) restringe el uso a fines académicos y prohíbe el uso dentro de la Unión Europea, lo que condiciona cualquier evaluación o despliegue productivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (familia qwen3_vl, `qwen3_vl`) |
| Parametros totales | 8.767.123.696 (8,77 B) |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, dtype bfloat16 en el ejemplo) |
| Idiomas soportados | en (ingles) |
| Licencia | other / timelens-license (uso solo academico, no permitido en la Union Europea) |
| Formato de pesos | safetensors (libreria transformers) |
| Pipeline | video-text-to-text (image-text-to-text) |
| Tarea | video temporal grounding, moment retrieval, highlight detection |
| Modelo base | TencentARC/TimeLens-8B |
| Tamano del repositorio | 17,5 GB |

## Arquitectura y entrenamiento
El modelo es un derivado directo de TimeLens-8B (TencentARC), que a su vez pertenece a la familia Qwen3-VL de modelos vision-language. Procesa vídeo muestreado a una tasa de fotogramas configurable (el ejemplo usa `fps=2`) junto con una instrucción textual en formato de chat, y genera el intervalo temporal como texto estructurado con etiquetas answer. El repositorio expone la lógica de lectura de probabilidades de intervalos en su código asociado, que devuelve tres respuestas ordenadas.

En cuanto al entrenamiento, TimeLens-8B se sometió a 100 pasos de reinforcement learning con una recompensa basada en IoU del intervalo predicho frente al real. Según la model card, el checkpoint RL-start corresponde a ese estado intermedio y se publica específicamente para que otros equipos puedan entrenar sus propios objetivos o replicar la comparación. Los datos asociados al proyecto se publican en el dataset `jinzijie-bupt/TRIAD-data`. No se detalla en la información disponible el número de tokens de vídeo, la composición del dataset ni si hubo fases previas de RLHF o DPO.

## Capacidades
- Localización temporal de eventos en vídeo: devuelve intervalo inicio-fin en segundos con formato `start to end` dentro de etiquetas answer.
- Recuperación de momentos (moment retrieval) a partir de una consulta textual, con soporte para devolver varios intervalos ordenados.
- Detección de highlights en vídeo, según las métricas HD y HIT@1 reportadas.
- Procesamiento de entrada multimodal: vídeo (frames muestreados a FPS configurable), imagen y texto.
- Modo de generación determinista (`do_sample=False`) en el ejemplo oficial.
- Capacidad de respuesta en inglés únicamente.
- Integración directa con `transformers` (`AutoModelForImageTextToText`, `AutoProcessor`).

## Casos de uso
- Indexado y búsqueda de momentos en archivos de vídeo: el modelo permite consultas como "a whale leaps out of the water" y devuelve el intervalo exacto, lo que sirve para generar índices temporales navegables de catálogos grandes.
- Generación automática de clips destacados para edición: encaja en pipelines de contenido que necesitan identificar los tramos más relevantes de un vídeo antes de cortarlos.
- Revisión de material de archivo en investigación académica: permite localizar episodios concretos en corpus largos con una única consulta en lenguaje natural y sin etiquetado manual.
- Etiquetado asistido de conjuntos de datos: la salida con tres intervalos ordenados sirve para preanotar datos de grounding temporal y acelerar el trabajo de revisores humanos.
- Evaluación y reproducción de experimentos: al ser la línea base oficial del paper TRIAD, se usa para reproducir las comparativas frente a TRIAD-TimeLens-8B.
- Prototipado de búsqueda semántica de vídeo: con el código de lectura de probabilidades de intervalos, se pueden construir búsquedas con ranking de candidatos en aplicaciones de archivo de noticias o mediatecas.
- Investigación en reinforcement learning multimodal: el modelo sirve como estado inicial (RL-start) para entrenar nuevos objetivos de recompensa sobre la tarea de grounding temporal.

## Benchmarks y rendimiento
Resultados publicados en la model card sobre QVHighlights (porcentajes, split val). mAP puntúa la lista ordenada; HD y HIT@1 puntúan los highlights con el umbral "very good".

| Split | Modelo | R@0.5 | R@0.7 | mAP | HD | HIT@1 |
|---|---|---:|---:|---:|---:|---:|
| val | TRIAD-TimeLens-8B-RL-start | 75,94 | 60,52 | 54,55 | 44,08 | 71,03 |
| val | TRIAD-TimeLens-8B | 76,71 | 62,90 | 60,37 | 46,96 | 78,26 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales.

## Requisitos de hardware
- VRAM estimada: con pesos en bfloat16, 8,77 B de parámetros ocupan aproximadamente 17,5 GB, por lo que la inferencia completa requiere alrededor de 18 GB de VRAM más el coste de los frames de vídeo procesados.
- En cuantización de 8 bits se reduciría a unos 9 GB y en 4 bits a unos 5 GB, aunque la model card no publica recetas de cuantización específicas.
- GPU recomendadas: A100 (40 GB) o H100 para ejecución sin cuantización y con lotes de vídeo; RTX A6000/4090 (24 GB) permiten cargar los pesos en bf16 con margen ajustado.
- Compatibilidad con GPU de consumo: cabe en RTX 3090/4090 (24 GB) en bf16; en tarjetas de 16 GB solo probablemente con cuantización, dato no confirmado por la model card.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` (ejemplo oficial) y el repositorio de código del proyecto (`demo.py`). No se mencionan soportes verificados de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (QVHighlights val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TRIAD-TimeLens-8B-RL-start | 8,77 B | no disponible | R@0.5 75,94; mAP 54,55; HD 44,08; HIT@1 71,03 | timelens-license (solo academico, no UE) | Hugging Face, 0 descargas, 0 likes |
| TRIAD-TimeLens-8B | no disponible (misma base de 8 B) | no disponible | R@0.5 76,71; mAP 60,37; HD 46,96; HIT@1 78,26 | timelens-license | Hugging Face (repo del proyecto) |
| TencentARC/TimeLens-8B | 8 B (familia TimeLens) | no disponible | no disponible | timelens-license | Hugging Face (modelo base) |

No se han identificado en la información disponible otros modelos comparables de grounding temporal con los que contrastar parámetros, contexto y licencia.

## Limitaciones y advertencias
- Licencia restrictiva: uso únicamente académico y expresamente no permitido dentro de la Unión Europea, lo que invalida su uso en producción en España y el resto de la UE.
- El modelo solo declara inglés: las consultas en castellano no están soportadas oficialmente y pueden degradar la localización temporal.
- Riesgo de alucinación de intervalos: al formatear la salida como texto (`<answer>start to end</answer>`), puede producir marcas fuera de rango o mal formateadas si no se valida la respuesta.
- Es un checkpoint intermedio (RL-start) y no el modelo final: en QVHighlights obtiene 5,82 puntos menos de mAP y 7,23 menos de HIT@1 que TRIAD-TimeLens-8B, por lo que no debe usarse como referencia final de rendimiento.
- No se documentan el número de tokens de contexto, los datos de entrenamiento ni las cuantizaciones soportadas, lo que dificulta planificar despliegues reproducibles.
- El repositorio registra 0 descargas y 0 likes: no hay validación de la comunidad ni evidencia de uso en producción.
- El procesado de vídeo a `fps=2` consume muchos tokens por frame; vídeos largos pueden superar la ventana de contexto (longitud no publicada).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/TRIAD-TimeLens-8B-RL-start
- Modelo TRIAD-TimeLens-8B: https://huggingface.co/jinzijie-bupt/TRIAD-TimeLens-8B
- Modelo base TimeLens-8B: https://huggingface.co/TencentARC/TimeLens-8B
- Dataset TRIAD-data: https://huggingface.co/datasets/jinzijie-bupt/TRIAD-data
- Código del proyecto: https://github.com/jinzijie-bupt/TRIAD
- Página del proyecto TRIAD: https://jinzijie-bupt.github.io/TRIAD/
- Licencia (en el repositorio del modelo): LICENSE, licencia `timelens-license`
- Referencia del paper (preprint arXiv, 2027): TRIAD: Training and Reading Interval Answer Distributions for Moment Retrieval and Highlight Detection, Jin, Zhao, Tao, Huang
