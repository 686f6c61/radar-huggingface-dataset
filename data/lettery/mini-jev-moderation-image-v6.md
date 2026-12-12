# lettery/mini-jev-moderation-image-v6

## Resumen

Mini-Jev 图片内容审核 v6 es un sistema de clasificación de imágenes para moderación de contenido, desarrollado por el usuario lettery. Se construye mediante un ajuste fino con LoRA sobre el modelo base multimodal Qwen3-VL-2B-Instruct y añade cuatro cabezas de clasificación específicas para detectar contenido sexual/R18 y gore en imágenes estáticas. No es un modelo de lenguaje general, sino un pipeline de moderación compuesto por el adaptador LoRA entrenado, las cabezas de decisión, código de inferencia y configuración de política.

El modelo aborda un problema operativo concreto: la necesidad de un filtro local, ligero y desplegable en hardware modesto para la revisión previa de imágenes antes de su publicación o almacenamiento. Frente a soluciones propietarias de moderación, ofrece un paquete auditable con pesos verificables mediante SHA-256, aunque con un alcance de validación muy limitado y explícitamente restringido a modo de solo revisión.

Es relevante por su enfoque de diseño: separa el backbone visual (Qwen3-VL-2B) del clasificador entrenado, lo que permite reutilizar el modelo base y mantener el paquete de moderación en aproximadamente 1 GB. Sin embargo, su evidencia empírica es escasa (47 imágenes retrospectivas) y su licencia es mixta, lo que limita seriamente su uso en producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL-2B-Instruct) con adaptador LoRA y cuatro cabezas de clasificación enrutadas |
| Parametros totales | no disponible (base Qwen3-VL-2B-Instruct; el paquete de moderación ocupa ~1.0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en precisión original del adaptador; el base se descarga aparte, ~4.25 GB) |
| Idiomas soportados | zh, en (etiquetas de la model card; la salida es clasificación numérica, no texto generativo) |
| Licencia | mixed-source-research (otra; ver ATTRIBUTION.md) |
| Formato de pesos | LoRA (PEFT), cabezas en `.pt` (PyTorch), paquete ZIP dividido en 11 volúmenes con verificación SHA-256 |

## Arquitectura y entrenamiento

El sistema se compone de tres capas: el backbone Qwen3-VL-2B-Instruct (modelo visión-lenguaje de 2B parámetros, descargado por separado), un adaptador LoRA entrenado sobre dicho backbone y cuatro cabezas de clasificación enrutadas que emiten puntuaciones yes/no para las categorías sexual y gore. El paquete de distribución contiene el LoRA, las cabezas (`heads/text_*.pt`), el código de inferencia (`predict.py`) y la política de decisión. La inferencia requiere PyTorch 2.9.1, Transformers 5.20.0, PEFT 0.21.0, NumPy 2.5.4 y Pillow 13.0.0.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. La model card menciona que el proyecto deriva de AstitwaAgarwal/multimodal-jev y que el código de inferencia es auditable en un repositorio público de GitHub. La validación reportada se limita a un conjunto retrospectivo de 47 imágenes etiquetadas por el usuario para la categoría sexual, y a 48 imágenes con etiqueta gore todas negativas, por lo que no existe recall humano verificado para gore. Los scores no están calibrados como probabilidad real de infracción.

## Capacidades

- Clasificación binaria (yes/no) de contenido sexual/R18 y gore en imágenes estáticas.
- Emisión de puntuaciones por categoría (`scores.sexual`, `scores.gore`) y una acción sugerida por reglas (`suggested_action`).
- Modo de operación forzado a `review_only`: la decisión siempre es `review`, nunca bloqueo automático.
- Soporte de ejecución en GPU CUDA o CPU (más lento en CPU).
- Idiomas de la model card: chino (zh) e inglés (en); la salida es numérica, no textual.
- No cubre texto dentro de imágenes, vídeo, audio ni entrada de texto en esta versión.
- No incluye tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo generativo de propósito general).

## Casos de uso

- Revisión previa de subidas de imágenes en plataformas UGC: el sistema puntúa cada imagen y marca para revisión humana aquellas con scores elevados, actuando como primer filtro antes de la cola de moderación.
- Triaje en pipelines de almacenamiento de imágenes: integrado como paso previo al almacenamiento definitivo, reduce el volumen que llega a moderadores humanos, siempre con decisión final humana.
- Filtrado en foros y comunidades pequeñas: al requerir solo una GPU de consumo o CPU, permite desplegar moderación local sin depender de APIs externas.
- Investigación académica sobre moderación multimodal: el paquete es auditable (SHA-256 por archivo, código de inferencia público) y sirve como base reproducible para estudiar clasificadores ligeros sobre Qwen3-VL.
- Evaluación comparativa de cabezas de clasificación: al separar LoRA y cabezas, permite experimentar con distintas políticas de umbral sin reentrenar el backbone.
- Prototipado de sistemas de confianza y seguridad: útil para construir flujos de revisión con trazabilidad de versiones (v6, actualizaciones fechadas) antes de invertir en soluciones comerciales.
- Detección de gore en contextos de investigación: con la advertencia explícita de que el recall de gore no está validado y sus resultados deben tratarse como señal débil.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Metrica | Resultado | Notas |
|---|---|---|---|
| 47 imagenes retrospectivas etiquetadas por el usuario (sexual, umbral 0.5) | Acierto | 42/47 = 89.4% | 4 falsos negativos, 1 falso positivo; muestra pequena y no independiente |
| 48 imagenes etiquetadas por el usuario (gore) | Recall | no disponible | Todas las etiquetas gore fueron negativas; sin positivos humanos |
| 98 imagenes de prueba previas | no disponible | no disponible | Etiquetas principalmente de pre-revision por IA; no valido como aceptacion humana |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es generativo de propósito general.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el backbone Qwen3-VL-2B-Instruct ocupa ~4.25 GB en descarga y el paquete de moderación ~1.0 GB, por lo que se estima un consumo de inferencia en torno a 6-8 GB en FP16 (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas; el entorno de validación fue Windows con CUDA. Cualquier GPU con suficiente VRAM para el backbone de 2B es candidata.
- GPU de consumo: probablemente cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090; no confirmado por el autor.
- Opciones de despliegue: script `predict.py` con PyTorch + Transformers + PEFT; no se mencionan vLLM, llama.cpp, Ollama ni TGI (el modelo no es un LLM generativo estándar y su formato es LoRA + cabezas `.pt`).
- Latencia y throughput: no disponibles. La ejecución en CPU es posible pero más lenta; el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mini-Jev moderation image v6 | Base 2B + LoRA | no disponible | Clasificacion sexual/gore sobre Qwen3-VL | mixed-source-research | Hugging Face (paquete ZIP en 11 volumenes) |
| Falconsai/nsfw_image_detection | no disponible | no aplica | Clasificador de imagenes NSFW | no disponible | Hugging Face |
| AstitwaAgarwal/multimodal-jev | no disponible | no disponible | Proyecto base multimodal de moderacion | no disponible | Hugging Face |
| Qwen3-VL-2B-Instruct (base) | 2B | no disponible | VLM generativo | no disponible | Hugging Face |

La comparativa es limitada: la informacion disponible no proporciona metricas comparables de Falconsai ni de multimodal-jev, por lo que no es posible establecer una comparacion cuantitativa rigurosa.

## Limitaciones y advertencias

- Validacion muy limitada: el 89.4% de acierto sexual proviene de 47 imagenes retrospectivas ya usadas por el proyecto, no de una estimacion independiente de precision en despliegue.
- Recall de gore desconocido: el subconjunto etiquetado por humanos no contiene positivos de gore.
- Scores no calibrados: no representan probabilidad real de infraccion; no deben usarse como umbrales de negocio sin recalibracion.
- Modo forzado `review_only`: la decision siempre es `review`; no apto para bloqueo automatico de cuentas, borrado de archivos ni sanciones a usuarios.
- Fuera de alcance: texto dentro de imagenes, video, audio y entrada de texto no estan validados en esta version.
- Imagenes corruptas, animadas o multipagina requieren revision manual.
- Licencia mixta: `mixed-source-research`; los pesos de actualizacion THVL son solo para investigacion no comercial y no heredan la clausula Apache del paquete original. Verificar `ATTRIBUTION.md` y `LICENSE` antes de cualquier uso comercial.
- Sesgos: no documentados por el autor; al entrenarse sobre etiquetas de usuario y de IA, puede heredar sesgos de anotacion y de dominio (plataforma, idioma, tipo de contenido).
- Riesgo de alucinacion: bajo en sentido generativo (no genera texto libre), pero existe riesgo de falsos negativos y falsos positivos en la clasificacion.
- Dependencia de versiones exactas de librerias (PyTorch 2.9.1, Transformers 5.20.0, PEFT 0.21.0) para reproducir el comportamiento validado.
- El paquete se distribuye en 11 volumenes ZIP con verificacion SHA-256; un error de reensamblado invalida el resultado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lettery/mini-jev-moderation-image-v6
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Proyecto base de moderacion: https://huggingface.co/AstitwaAgarwal/multimodal-jev
- Repositorio GitHub del proyecto: https://github.com/cnYanqing/mini-jev-moderation
- Atribucion y licencia: https://huggingface.co/lettery/mini-jev-moderation-image-v6/blob/main/ATTRIBUTION.md
- Resultados de actualizacion (2026-11-15): https://huggingface.co/lettery/mini-jev-moderation-image-v6/blob/main/RESULTS-20261115.md
- Modelo experimental de comparacion: https://huggingface.co/lettery/vision-moderation-heads-experimental-v1
