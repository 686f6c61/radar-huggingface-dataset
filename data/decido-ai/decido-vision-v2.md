# decido-ai/decido-vision-v2

## Resumen

Decido-Vision v2 es un modelo multimodal de decisión desarrollado por decido-ai, construido como un fine-tune de Qwen3.6-35B-A3B (arquitectura Mixture-of-Experts con 35.951.822.704 parámetros totales y aproximadamente 3B activos por token). Su particularidad es que no genera texto libre: responde preguntas cerradas sobre imágenes (sí/no, elección única o escala ordenada) y devuelve una probabilidad calibrada para cada respuesta en un único forward pass. Esto lo diferencia de los VLM conversacionales convencionales y lo orienta a tareas de clasificación y verificación visual.

El modelo está pensado para fotografías, documentos escaneados, recibos, gráficos, capturas de pantalla y fotogramas de vídeo, con capacidad de hasta 16 imágenes nombradas por petición. Su relevancia actual radica en que ofrece probabilidades calibradas (Brier 0.1129, ECE 0.027 en el benchmark propio DVB-test) en lugar de texto generado, lo que facilita su integración en pipelines de decisión automatizada donde se necesita umbralizar y auditar.

La licencia es Apache-2.0, el repo ocupa 71,9 GB y el modelo solo soporta inglés según la model card. Requiere exclusivamente GPUs NVIDIA (2× 80 GB, A100 o H100) para su despliegue completo, aunque el autor ofrece una variante menor (`decido-vision-1-fast`) para una sola GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Qwen3.6-35B-A3B) con fine-tune Decido |
| Parametros totales | 35.951.822.704 |
| Parametros activos | ~3B por token (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en safetensors; el paquete descarga 67 GB) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B parámetros totales y aproximadamente 3B activos por token, sobre el que se aplica un fine-tune específico de Decido. La innovación principal no está en la arquitectura base sino en el paradigma de inferencia: en lugar de decodificación autoregresiva de texto, el modelo realiza un único forward pass por pregunta y emite una distribución de probabilidad sobre las respuestas posibles (sí/no, opciones o escala ordenada). Esto elimina la generación de texto y reduce la latencia.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí menciona que el modelo se evaluó en DVB (Decido Vision Bench), con 31 tareas públicas en 7 grupos y 6.574 ítems de test, además de un conjunto de confirmación DVB-fresh de 1.388 ítems construido después del entrenamiento. El autor reconoce que parte de la ventaja en DVB-fresh proviene del grupo koniq (calidad de imagen), donde se entrenó con datos de la misma naturaleza.

## Capacidades

- Respuesta a preguntas cerradas sobre imágenes: sí/no, elección única entre opciones y escalas ordenadas, devolviendo probabilidad calibrada por respuesta.
- Procesamiento de fotografías, documentos escaneados, recibos, gráficos, capturas de pantalla y fotogramas de vídeo.
- Soporte de hasta 16 imágenes nombradas por petición; para vídeo se recomienda enviar fotogramas espaciados (el autor usó 8 fotogramas equiespaciados).
- Verificación de afirmaciones visuales (por ejemplo, daños en un vehículo, defectos de producto, contenido de un recibo).
- Conteo y razonamiento ordinal sobre imágenes (CountBench, TallyQA, KonIQ).
- Comprensión de pantallas e interfaces (ScreenSpot-Pro, VisualWebBench, Mind2Web).
- Preguntas sin imagen derivadas al modelo de texto Decido-1 (descargado aparte, 27 GB), con opción de configurar un modelo de texto alternativo.
- Servidor HTTP compatible con API Jev (`POST /v1/systemone`) con imágenes en base64.
- No soporta generación de texto libre ni tool calling ni agentes multi-step; su salida es una distribución de probabilidad.

## Casos de uso

- Verificación de siniestros de automóvil: el modelo responde preguntas como si hay daño visible, qué parte del coche aparece o la gravedad del daño, devolviendo probabilidades que permiten umbralizar la decisión y derivar casos dudosos a revisión humana.
- Procesamiento de recibos y documentos: con el grupo documents en 97,41 en DVB-test, es adecuado para extraer respuestas cerradas sobre importes, fechas o presencia de campos en documentos escaneados.
- Control de calidad de imagen: la calificación de calidad (koniq) es uno de sus puntos fuertes, útil para filtrar fotogramas o imágenes de baja calidad en pipelines de datos.
- Moderación y verificación de listados de marketplace: comprobar si una foto muestra el producto anunciado, si hay defectos visibles o si la categoría declarada coincide con la imagen.
- Análisis de vídeo por fotogramas: enviando 8 fotogramas equiespaciados como imágenes nombradas se pueden responder preguntas cerradas sobre acciones o presencia de objetos (grupo multi-frame video en 74,34).
- Automatización de pantallas e interfaces: verificar si un elemento aparece en una captura o qué opción está seleccionada, útil en testing de UI y RPA.
- Conteo de objetos en imágenes: el grupo ordinal/counting obtiene 80,33 frente a 72,70 de Jev 1.14, lo que lo hace competitivo en tareas de recuento.
- Decisión cotidiana asistida: comprobaciones de tipo sí/no sobre fotos domésticas, con probabilidades auditables.

## Benchmarks y rendimiento

Resultados publicados por el autor en DVB (Decido Vision Bench), 6.574 ítems de test y 1.388 ítems de confirmación DVB-fresh:

| Metrica | Decido-Vision v2 | decido-vision-1-fast | Jev 1.14 |
|---|---:|---:|---:|
| DVB-test (media de 7 grupos) | 85,17 | 81,75 | 84,40 |
| DVB-test sin koniq | 85,22 | – | 85,52 |
| DVB-fresh (aciertos, 1.388 ítems) | 90,35 | 89,45 | 86,71 |
| DVB-fresh sin koniq | 91,86 | 91,00 | 90,81 |
| DVB-fresh (media de 7 grupos) | 84,45 | 85,15 | 85,38 |

Desglose por grupo en DVB-test:

| Grupo | Decido-Vision v2 | Jev 1.14 |
|---|---:|---:|
| perception (BLINK, MMStar, MMMU, SEED, AI2D) | 75,86 | 79,81 |
| documents (DocVQA, ChartQA, OCRBench) | 97,41 | 97,72 |
| verification (POPE, HallusionBench, claim checks) | 84,99 | 84,75 |
| ordinal / counting (CountBench, TallyQA, KonIQ) | 80,33 | 72,70 |
| screens (ScreenSpot-Pro, VisualWebBench, Mind2Web) | 93,92 | 93,69 |
| multi-frame video (MVBench, NExT-QA, Video-MME) | 74,34 | 74,70 |
| everyday decisions (daños, recibos, listados, defectos) | 89,34 | 87,45 |

Calibración en DVB-test (5.947 preguntas, menor es mejor): Brier 0,1129 (Jev 0,1116), ECE 0,027 (Jev 0,012). En DVB-fresh: Brier 0,069 (Jev 0,097). El autor indica que las diferencias frente a Jev son dentro del intervalo de confianza del 95 % salvo en DVB-fresh, donde la ventaja de +3,64 [+1,95; +5,31] se debe principalmente a koniq.

## Requisitos de hardware

- VRAM estimada: el despliegue completo requiere 2 GPUs NVIDIA de 80 GB cada una (A100 u H100); la descarga inicial desde el Hub es de 67 GB.
- GPUs recomendadas: 2× A100 80 GB o 2× H100 80 GB con `DECIDO_TP=2` para repartir el modelo entre ambas.
- No cabe en GPU de consumo (RTX 4090, 24 GB) en su configuración completa; el autor remite a `decido-vision-1-fast` para una sola GPU.
- Sistema operativo: Linux, Python 3.10 o superior.
- Opciones de despliegue: paquete `decido-ai[vllm]>=1.4.1` con backend vLLM, y servidor HTTP propio (`decido serve`) con API compatible con Jev.
- Latencia y throughput: la model card menciona una sección de velocidad sobre 2× A100 80 GB, pero el contenido proporcionado está truncado y no incluye las cifras concretas; no disponible.
- El modelo de texto auxiliar Decido-1 (27 GB) se descarga aparte y se ejecuta en una GPU con memoria libre suficiente o en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | DVB-test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decido-Vision v2 | 35,95B (MoE, ~3B activos) | no disponible | 85,17 | Apache-2.0 | Hugging Face, requiere 2× 80 GB |
| decido-vision-1-fast | no disponible | no disponible | 81,75 | no disponible | Hugging Face, una sola GPU |
| Jev 1.14 (TypeSafe) | no disponible | no disponible | 84,40 | no disponible (API propietaria) | API |

La comparación con Jev 1.14 se basa en la ejecución de las mismas peticiones a través de su API. No se dispone de datos de otros VLM de propósito general (por ejemplo, la familia Qwen base) en DVB, por lo que la comparativa fuera de estos tres sistemas es no disponible.

## Limitaciones y advertencias

- Solo responde preguntas cerradas; no genera texto libre, no soporta tool calling ni razonamiento multi-step con agentes.
- Idiomas: únicamente inglés según la model card; no se garantiza rendimiento en castellano ni en otros idiomas.
- Punto débil frente a Jev en acertijos de percepción (BLINK, MMStar: 75,86 frente a 79,81) y en detección de caídas en vídeo doméstico (AUROC 0,90 frente a 0,96).
- Calibración: el ECE en DVB-test (0,027) es peor que el de Jev (0,012), lo que implica menor fiabilidad de las probabilidades en ese conjunto.
- La ventaja en DVB-fresh depende en parte de koniq, donde el autor entrenó con datos de la misma naturaleza; sin koniq la diferencia es un empate estadístico.
- Las imágenes deben nombrarse y mencionarse explícitamente en la pregunta o el documento; una imagen no referenciada se rechaza con `asset_unreferenced`.
- Límite de 16 imágenes por petición.
- Requiere hardware específico (2× 80 GB NVIDIA) y Linux; no es desplegable en GPU de consumo.
- Licencia Apache-2.0 permite uso comercial, pero el autor no documenta sesgos conocidos ni evalúa riesgos de alucinación más allá de la calibración reportada.
- El contenido de la model card proporcionado está truncado en la sección de velocidad; no se han podido verificar latencias ni throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/decido-ai/decido-vision-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Variante para una GPU: https://huggingface.co/decido-ai/decido-vision-1-fast
- Modelo de texto Decido-1: https://huggingface.co/decido-ai/decido-1-26b-a4b
- Colección Decido 1: https://huggingface.co/collections/decido-ai/decido-1-6aed66fd09af05c057795ca8
- Paquete Python: https://pypi.org/project/decido-ai/
- Documentación y playground: https://getdecido.ai
