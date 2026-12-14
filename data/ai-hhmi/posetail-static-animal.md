# ai-hhmi/posetail-static-animal

## Resumen

Tracktail static-animal es un checkpoint de inferencia para el seguimiento de puntos 3D en animales a partir de vídeo multi-vista calibrado, desarrollado por el grupo AI-HHMI. A diferencia de los modelos de lenguaje, se trata de un modelo de visión por computador especializado en estimación de pose y tracking de puntos sobre secuencias de vídeo, sin necesidad de entrada de profundidad. El modelo se construye sobre la clase `TrackerEncoder` del paquete Python Tracktail (anteriormente `posetail`) y se distribuye como pesos PyTorch en un artefacto `model.pth` de 2,8 GB.

La relevancia del modelo radica en su enfoque: resolver el tracking 3D multi-vista sin mapas de profundidad, lo que simplifica el hardware de captura y amplía su aplicabilidad en estudios de comportamiento animal. El checkpoint publicado corresponde a la iteración 4270083 de un entrenamiento con schedule-free averaging, con release fechado el 12 de octubre de 2026 (versión anterior del 24 de agosto de 2026).

La información pública disponible es limitada: no se detallan parámetros totales, longitud de contexto (en el sentido de ventana temporal), composición del dataset ni resultados de benchmarks. Esta ficha recoge únicamente lo verificable en la model card y los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrackerEncoder (modelo de tracking de puntos multi-vista; detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana temporal de vídeo no especificada) |
| Tipos de cuantizacion | no disponible (pesos en `model.pth`, sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | no aplica (modelo de visión, no lingüístico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch (`model.pth`), pesos promediados schedule-free para inferencia |

## Arquitectura y entrenamiento

El modelo se implementa mediante la clase `TrackerEncoder` del paquete Tracktail, orientada al tracking de puntos 3D en vídeo multi-vista calibrado sin entrada de profundidad. El checkpoint empaquetado contiene únicamente los pesos de inferencia promediados con schedule-free averaging y la configuración completa de la sección `[model]` necesaria para instanciar `TrackerEncoder`; el estado del optimizador y la configuración exclusiva de entrenamiento se han omitido deliberadamente.

No se dispone de información pública sobre el número de tokens o fotogramas de entrenamiento, la composición del dataset, el uso de RLHF/DPO (no aplicable en este dominio) ni innovaciones técnicas concretas más allá del enfoque general de tracking multi-vista sin profundidad descrito en el paper. La fuente del checkpoint es la ejecución de W&B `run-20260925_065656-tu1eob6k`, iteración 4270083.

## Capacidades

- Tracking de puntos 3D sobre vídeo multi-vista calibrado.
- Estimación de pose animal a partir de secuencias de vídeo.
- Funcionamiento sin entrada de mapa de profundidad.
- Integración con el ecosistema Tracktail mediante `TrackerEncoder.from_pretrained(...)`.
- Fijación de revisión por fecha (`revision="2026-10-12"`) para reproducibilidad.
- No se documentan capacidades de generación de texto, tool calling, agentes ni multilingüismo, al no ser un modelo de lenguaje.

## Casos de uso

- Estudio de comportamiento animal en laboratorio: el modelo permite reconstruir trayectorias 3D de puntos anatómicos a partir de grabaciones multi-cámara calibradas, facilitando el análisis cinemático sin necesidad de escáneres de profundidad.
- Análisis de marcha y locomoción: el tracking de puntos a lo largo del tiempo permite medir ángulos articulares y patrones de movimiento en roedores u otros animales de experimentación.
- Monitorización de animales en entornos controlados: con un sistema multi-vista calibrado, se pueden seguir puntos de interés para detectar cambios posturales o cojeras.
- Reproducción de experimentos de neurociencia: al fijar la revisión `2026-10-12` y usar los pesos promediados, se garantiza la reproducibilidad de los resultados de tracking en estudios publicados.
- Etiquetado automatizado de datasets de pose: el modelo puede pre-anotar secuencias de vídeo para su posterior revisión manual, reduciendo el coste de anotación.
- Integración en pipelines de análisis de vídeo científico: mediante el paquete `tracktail` y sus utilidades de inferencia, se puede incorporar el tracking en flujos de procesamiento por lotes sobre vídeos calibrados.
- Desarrollo de herramientas de fenotipado: combinado con análisis posteriores, sirve para extraer métricas cuantitativas de movimiento en estudios de genética o farmacología.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el artefacto `model.pth` ocupa 2,8 GB, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos, más el overhead del runtime.
- GPU recomendadas: no especificadas en la información disponible.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del checkpoint (2,8 GB) sugiere que podría caber en GPUs de consumo con suficiente VRAM, pero no hay datos oficiales.
- Opciones de despliegue: paquete Python `tracktail` (instalable con `pip install tracktail`) y sus utilidades de inferencia; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este dominio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de tracking multi-vista sin profundidad ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Requiere vídeo multi-vista calibrado; no está pensado para imágenes únicas ni para vídeo mono-cámara sin calibración.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso en el sentido de los LLM.
- No se documentan sesgos específicos, pero al ser un modelo entrenado con datos de animales, su generalización a especies no representadas en el entrenamiento es incierta.
- Riesgo de alucinación no aplicable en el sentido lingüístico; sin embargo, el tracking puede producir puntos erróneos en oclusiones o movimientos rápidos, sin que se hayan publicado métricas de error.
- La licencia BSD-3-Clause permite uso comercial con atribución, pero se recomienda revisar los términos del paper y del repositorio de código para obligaciones adicionales.
- El repositorio cambió de nombre (`posetail-static-animal` → `tracktail-static-animal`); las referencias antiguas redirigen, pero conviene actualizar las rutas en producción.
- No se especifican requisitos de versión del paquete `tracktail` ni de PyTorch, lo que puede provocar incompatibilidades en entornos no controlados.

## Enlaces

- [Hugging Face: ai-hhmi/posetail-static-animal](https://huggingface.co/ai-hhmi/posetail-static-animal)
- [Paper en arXiv](https://arxiv.org/abs/2611.26779)
- [HF Paper](https://huggingface.co/papers/2611.26779)
- [Página del proyecto](https://ai-hhmi.github.io/tracktail/)
- [Código en GitHub](https://github.com/AI-HHMI/tracktail)
- [Colección de datos en Hugging Face](https://huggingface.co/collections/ai-hhmi/tracktail-6b05c0eb57a787697c103faf)
