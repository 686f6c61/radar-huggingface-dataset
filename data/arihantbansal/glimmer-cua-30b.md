# arihantbansal/Glimmer-CUA-30B

## Resumen

Glimmer-CUA-30B es un modelo vision-lenguaje especializado en GUI grounding y computer use, desarrollado por arihantbansal como fine-tuning de Meta Muse-Glimmer-30B para la competición White Circle Halo (categoría `ft-meta`). Su tarea es concreta y acotada: dado un screenshot, una instrucción en lenguaje natural y un tipo de acción (`click` o `drag`), genera una única línea de texto con las coordenadas del objetivo en formato `click(x, y)`, `drag(x1, y1, x2, y2)` o `not_found()`, con coordenadas normalizadas de 0 a 1000 por eje y origen en la esquina superior izquierda.

El modelo parte de una base de 30B parámetros (según el identificador y el recuento sin verificar del repositorio) y se ajusta mediante 1.272 pasos de LoRA supervisado seguidos de 371 pasos de GRPO offline con el framework Halo. Los pesos publicados son una interpolación que combina un 35% del checkpoint base con un 65% del checkpoint resultante del entrenamiento, lo que suaviza el ajuste y preserva parte de las capacidades originales del modelo de Meta.

Su relevancia radica en que aborda uno de los cuellos de botella prácticos de los agentes de computer use: la localización precisa de elementos en pantalla, especialmente en arrastres (drag) y en interfaces densas como hojas de cálculo o aplicaciones profesionales. El modelo mejora de forma sustancial la base en benchmarks como DragOn (+28,41 puntos) y ScreenSpot-Pro (+11,39 puntos), aunque con una advertencia explícita del autor: en pruebas en vivo el modelo sigue emitiendo acciones válidas cuando el objetivo no existe, por lo que cualquier sistema que lo integre debe verificar el objetivo antes de ejecutar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje transformer (base Muse-Glimmer-30B); detalles internos no disponibles |
| Parametros totales | 30B (según identificador; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (referencia de evaluación); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con USAGE_POLICY.md de Meta incluido) |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Tarea | GUI grounding (click / drag / not_found) |
| Coordenadas | Normalizadas 0-1000 por eje, origen arriba-izquierda |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del checkpoint meta-models/Muse-Glimmer-30B (commit 1297fd7), una base vision-lenguaje de Meta. No se detalla en la información disponible la arquitectura interna de la base (tipo de atención, número de capas, composición del dataset original), por lo que esos datos se marcan como no disponibles. La adaptación se realizó con el framework Halo, que ejecutó 1.272 pasos de LoRA supervisado seguidos de 371 pasos de GRPO offline. Los pesos liberados no son el checkpoint final puro, sino una combinación ponderada: 35% del checkpoint base más 65% del checkpoint entrenado.

La innovación técnica destacable es el uso de GRPO offline sobre una tarea de salida estructurada y verificable (coordenadas dentro de cajas objetivo), lo que permite optimizar directamente la métrica de acierto estricto. El pipeline de evaluación es igualmente específico: el evaluador carga pesos BF16 en GPU, aplica la plantilla de chat y un prefijo de respuesta, exige exactamente un token de inicio de secuencia y tokeniza con `add_special_tokens=False`. La selección del checkpoint se hizo con el conjunto Gate-360, excluyendo ítems con par `(benchmark, id)` o screenshot RGB idéntico, lo que deja 4.655 ítems sobre 3.383 pantallas.

## Capacidades

- Predicción de clics: genera `click(x, y)` con coordenadas normalizadas sobre el elemento indicado en la instrucción.
- Predicción de arrastres: genera `drag(x1, y1, x2, y2)`, incluyendo el orden cuando la instrucción lo especifica (por ejemplo, seleccionar B4:E7 en una hoja de cálculo).
- Abstención controlada: puede emitir `not_found()` cuando no localiza el objetivo, aunque con fiabilidad limitada (ver limitaciones).
- Comprensión de instrucciones en lenguaje natural sobre screenshots: interpreta referencias a celdas, controles de interfaz y elementos visuales.
- Salida estricta de una línea: formato parseable y validable, adecuado para pipelines automatizados.
- Tipos de acción soportados: `click` y `drag` (el tipo se pasa como parámetro junto con la instrucción).
- Capacidades multilingües: no disponible.
- Tool calling, agentes multi-paso, thinking mode, audio: no disponibles o fuera del alcance del fine-tuning.

## Casos de uso

- Automatización de hojas de cálculo: seleccionar rangos de celdas mediante arrastre (por ejemplo, B4:E7) para operaciones de formato o copia; el modelo está entrenado específicamente para drags con orden, un caso donde la base falla sistemáticamente.
- Agentes de computer use en aplicaciones de escritorio y web: integrado como módulo de grounding que traduce una instrucción de alto nivel en una acción concreta antes de que el ejecutor la despache.
- Testing automatizado de interfaces: generar acciones de clic sobre elementos de una UI para validar flujos end-to-end en pipelines de CI, con validación estricta del formato de salida.
- RPA de precisión en pantallas densas: localizar controles pequeños en paneles de herramientas profesionales (IDE, suites de diseño, ERPs) donde ScreenSpot-Pro es representativo.
- Asistencia a usuarios con discapacidad motriz: convertir instrucciones verbales en acciones de puntero sobre la pantalla capturada.
- Extracción de datos de aplicaciones legacy: clics guiados sobre formularios y tablas para automatizar la captura de información sin API disponible.
- Supervisión y corrección de agentes: usar `not_found()` como señal de escalado a revisión humana, siempre acompañada de verificación externa del objetivo.

## Benchmarks y rendimiento

Resultados de un único run greedy archivado por modelo (semilla 42), con acierto estricto (formato correcto y coordenadas dentro de la caja objetivo):

| Benchmark | Items | Muse-Glimmer-30B | Glimmer-CUA-30B (v2) | Ganancia (pp, IC 95%) |
|---|---:|---:|---:|---:|
| DragOn | 880 | 5,11% | 33,52% | +28,41 [25,11; 31,48] |
| ScreenSpot-Pro | 1.458 | 49,04% | 60,43% | +11,39 [9,23; 13,52] |
| WebClick | 1.045 | 84,59% | 91,96% | +7,37 [4,59; 10,14] |
| ScreenSpot-v2 | 1.272 | 89,62% | 95,99% | +6,37 [4,76; 7,99] |
| Media | 4.655 | 57,09% | 70,48% | +13,38 [12,20; 14,49] |

En DragOn el modelo pasa de 45 a 295 aciertos sobre 880 intentos, pero sigue fallando 585 arrastres. Los intervalos de confianza se calcularon con 1.000 muestras bootstrap pareadas por screenshot completo y miden incertidumbre entre pantallas, no entre runs de entrenamiento o semillas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable; el tamaño del repositorio (60 GB) sugiere pesos en BF16 de aproximadamente 30B parámetros, lo que implicaría del orden de 60 GB solo para pesos, más memoria para activaciones y el codificador visual.
- GPU de referencia: el autor evaluó con una NVIDIA H200 en BF16 (el evaluador carga los pesos en la GPU 0).
- GPU recomendadas: H200, H100, A100 80 GB para BF16 sin cuantizar.
- GPU de consumo: no confirmado; probablemente requiere cuantización agresiva o descarga a CPU, no verificado en la información disponible.
- Despliegue: el flujo documentado usa `transformers` con el evaluador de la competición (`competition.glimmer_cua`), cargando el checkpoint local. Soporte de vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | DragOn | ScreenSpot-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Glimmer-CUA-30B | 30B (sin verificar) | no disponible | 33,52% | 60,43% | Apache 2.0 | Hugging Face |
| Muse-Glimmer-30B (base) | 30B | no disponible | 5,11% | 49,04% | según Meta (USAGE_POLICY) | Hugging Face |
| Otros modelos de GUI grounding | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa solo es posible contra el modelo base, del que este fine-tuning mejora en todos los benchmarks reportados. No se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Falsos positivos en acciones: en 140 pruebas en vivo con Chromium, el modelo acertó 56 de 80 tareas con objetivo visible, pero cuando el objetivo se eliminó siguió emitiendo clic o arrastre en 57 de 60 pruebas. Una cadena de acción válida no garantiza que el objetivo exista; es obligatorio verificar antes de ejecutar.
- `not_found()` no es fiable como mecanismo de seguridad: no debe usarse como única barrera contra acciones erróneas.
- Rendimiento limitado en drags: 33,52% en DragOn, con 585 fallos sobre 880 intentos; no apto para arrastres críticos sin supervisión.
- Riesgo de sobreajuste a la suite de evaluación: el desarrollo examinó el conjunto completo antes de la comparación, por lo que los resultados no establecen rendimiento en datos no vistos.
- Variabilidad no medida: los intervalos reflejan incertidumbre entre pantallas, no entre semillas o runs de entrenamiento.
- Idiomas y contexto: no disponibles; no se puede asumir soporte multilingüe ni ventanas largas.
- Licencia: Apache 2.0 para los pesos, pero el repositorio incluye el `USAGE_POLICY.md` de Meta, que puede imponer restricciones adicionales al uso comercial; revisar ambos documentos y los términos de los datasets de entrenamiento y evaluación.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arihantbansal/Glimmer-CUA-30B
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B/tree/1297fd7dfeac4598948a5d15886968435c81c2b7
- Framework Halo: https://github.com/whitecircle/halo
- Dataset de entrenamiento: https://huggingface.co/datasets/arihantbansal/glimmer-cua-train
- Dataset de evaluación: https://huggingface.co/datasets/arihantbansal/glimmer-cua-eval
