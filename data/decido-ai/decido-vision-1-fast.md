# decido-ai/decido-vision-1-fast

## Resumen

Decido-Vision-1-Fast es un modelo multimodal de 4B parámetros desarrollado por decido-ai, obtenido mediante un fine-tune de Qwen/Qwen3.5-4B orientado a un uso muy concreto: responder preguntas de tipo sí/no, elección única o escala ordinal sobre imágenes, devolviendo una probabilidad calibrada para cada respuesta. En lugar de generar texto libre, el modelo realiza un único forward pass por pregunta, lo que reduce la latencia y permite integrar las salidas en sistemas de decisión automatizados.

El modelo está pensado para fotografías, documentos escaneados, recibos, gráficos, capturas de pantalla y fotogramas de vídeo. Admite hasta 16 imágenes por petición, cada una identificada con un nombre que debe aparecer en el enunciado o en la pregunta. Las preguntas sin imagen se derivan a un modelo de texto independiente (Decido-1), que se descarga aparte en el primer uso.

Su relevancia radica en el enfoque de "modelo de decisión" con calibración explícita: reporta Brier 0.1317 y ECE 0.029 en el conjunto DVB-test, lo que lo hace apto para pipelines donde la probabilidad importa tanto como la etiqueta. La licencia Apache-2.0 y su tamaño contenido (8,8 GB de pesos fusionados) facilitan el despliegue en una sola GPU NVIDIA de 16 GB o más.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (fine-tune de Qwen3.5-4B, tag `qwen3_5`, pipeline image-text-to-text) |
| Parámetros totales | 4.659.865.088 (4,66B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors, 8,8 GB) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal de la familia Qwen3.5, sobre el que se ha aplicado un fine-tune específico de decido-ai. La model card indica que los pesos del fine-tune están fusionados con la base, dando un checkpoint de 8,8 GB. El pipeline declarado es `image-text-to-text` y la librería de referencia es transformers, aunque la inferencia recomendada se realiza a través del paquete `decido-ai` con backend vLLM.

La innovación principal no está en la arquitectura base sino en la formulación de la tarea: el modelo no genera texto, sino que produce una distribución de probabilidad sobre un conjunto cerrado de respuestas (sí/no, opciones o escala ordenada) en un solo forward pass. La model card reporta métricas de calibración (Brier y ECE) sobre 5.947 preguntas del conjunto DVB-test, lo que sugiere un entrenamiento orientado explícitamente a la calibración de probabilidades. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Respuesta a preguntas cerradas sobre imágenes: sí/no, elección entre opciones y escalas ordinales, con probabilidad por respuesta.
- Procesamiento de fotografías, documentos escaneados, recibos, gráficos, capturas de pantalla y fotogramas de vídeo.
- Soporte de hasta 16 imágenes por petición, referenciadas por nombre en el enunciado o la pregunta.
- Procesamiento de vídeo mediante envío de fotogramas sueltos (la model card menciona 8 fotogramas equiespaciados como referencia).
- Verificación de afirmaciones visuales (claim checks) y comprobaciones de listados o defectos.
- Conteo y razonamiento ordinal sobre imágenes.
- Evaluación de calidad de imagen (rating).
- Interacción con pantallas e interfaces (ScreenSpot-Pro, VisualWebBench, Mind2Web).
- Desvío automático de preguntas sin imagen a un modelo de texto (Decido-1) configurable.
- Servidor HTTP compatible con API Jev, con imágenes en base64.
- No se menciona soporte de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Verificación de siniestros de automóvil: el modelo responde a preguntas como si hay daño visible, qué parte del vehículo aparece o qué gravedad tiene, devolviendo probabilidades que permiten umbralizar la decisión y derivar casos dudosos a revisión humana. Encaja por su calibración (ECE 0.029) y su rendimiento en el grupo de "everyday decisions" (87,08 en DVB-test).
- Procesamiento de recibos y documentos: el grupo de documentos obtiene 97,68 en DVB-test, por lo que es adecuado para extraer decisiones cerradas sobre tickets, facturas o formularios escaneados sin necesidad de generación de texto libre.
- Moderación de listados de segunda mano: comprobar si una foto muestra un defecto, si el producto coincide con la descripción o si la imagen es de calidad suficiente, con una latencia mediana de 0,11 s por petición en A100.
- Análisis de capturas de pantalla y flujos de interfaz: validar si un elemento aparece en pantalla o si una acción se ha completado, apoyándose en su rendimiento en el grupo "screens" (89,72).
- Inspección de calidad de imagen en pipelines de datos: puntuar fotogramas o imágenes según criterios ordinales antes de alimentar otros modelos, aprovechando su punto fuerte en el subconjunto de rating de calidad (koniq).
- Análisis de vídeo por fotogramas: enviar 8 fotogramas equiespaciados y plantear preguntas cerradas sobre la escena, útil en monitorización o revisión de clips, aunque con rendimiento más limitado (68,20 en el grupo de vídeo).
- Automatización de decisiones en atención al cliente con imágenes adjuntas: clasificar si una foto adjunta cumple un criterio (por ejemplo, si el producto está dañado) y devolver una probabilidad que alimente reglas de negocio.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre DVB (Decido Vision Bench) y DVB-fresh:

| Métrica | Decido-Vision-1-Fast | decido-vision-v2 | Jev 1.14 |
|---|---:|---:|---:|
| DVB-test (media de 7 grupos) | 81,75 | 85,17 | 84,40 |
| DVB-fresh, aciertos (1.388 ítems) | 89,45 | 90,35 | 86,71 |
| DVB-fresh sin koniq | 91,00 | 91,86 | 90,81 |
| DVB-fresh (media de 7 grupos) | 85,15 | 84,45 | 85,38 |

Desglose por grupo en DVB-test:

| Grupo | Decido-Vision-1-Fast | Jev 1.14 |
|---|---:|---:|
| Percepción (BLINK, MMStar, MMMU, SEED, AI2D, …) | 70,15 | 79,81 |
| Documentos (DocVQA, ChartQA, OCRBench, …) | 97,68 | 97,72 |
| Verificación (POPE, HallusionBench, claim checks) | 83,20 | 84,75 |
| Ordinal / conteo (CountBench, TallyQA, KonIQ) | 76,24 | 72,70 |
| Pantallas (ScreenSpot-Pro, VisualWebBench, Mind2Web) | 89,72 | 93,69 |
| Vídeo multifotograma (MVBench, NExT-QA, Video-MME, …) | 68,20 | 74,70 |
| Decisiones cotidianas (siniestros, recibos, listados, defectos) | 87,08 | 87,45 |

Calibración en DVB-test (5.947 preguntas, menor es mejor): Brier 0,1317 frente a 0,1116 de Jev 1.14; ECE 0,029 frente a 0,012.

Detección de caídas en vídeos domésticos (GMDCSA-24): AUROC 0,93 frente a 0,96 de Jev 1.14.

Velocidad en 1× A100 80 GB con `decido-ai` 1.4.0 y vLLM: 0,11 s de mediana por petición, 0,18 s en p95; 1.388 ítems de DVB-fresh en 148 s en lote (9,4 por segundo). La carga inicial tarda unos 2 minutos.

## Requisitos de hardware

- VRAM estimada: una GPU NVIDIA con 16 GB o más para los pesos fusionados de 8,8 GB; la model card especifica "NVIDIA GPU only".
- GPU recomendadas: A100 80 GB (configuración usada en los benchmarks); se espera funcionamiento en GPUs consumer de gama alta con 16 GB o más, aunque no se detallan modelos concretos.
- No se menciona soporte para CPU ni para GPUs de otros fabricantes.
- Despliegue: paquete `decido-ai` con extra `[vllm]` (versión ≥1,4,1); servidor HTTP con `decido serve` y endpoint `POST /v1/systemone`.
- Latencia y throughput: 0,11 s de mediana y 0,18 s p95 por petición en A100 80 GB; 9,4 peticiones por segundo en lote.
- El modelo de texto auxiliar para preguntas sin imagen (Decido-1) requiere descarga adicional de 27 GB y puede ejecutarse en GPU o CPU según memoria disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | DVB-test | DVB-fresh | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Decido-Vision-1-Fast | 4,66B | no disponible | 81,75 | 89,45 | Apache-2.0 | Hugging Face, 1 GPU de 16 GB |
| decido-vision-v2 | no disponible | no disponible | 85,17 | 90,35 | no disponible | Hugging Face, 2× 80 GB |
| Jev 1.14 (TypeSafe) | no disponible | no disponible | 84,40 | 86,71 | propietaria (API) | API |

Decido-Vision-1-Fast se posiciona como la variante ligera de la familia Decido: pierde frente a decido-vision-v2 y Jev 1.14 en el test principal (DVB-test −2,65 con intervalo [−3,63, −1,63]), pero queda a la par en ítems nuevos cuando se excluye koniq (+0,18). Su ventaja es el coste de despliegue: una sola GPU de 16 GB frente a las 2× 80 GB de decido-vision-v2.

## Limitaciones y advertencias

- Solo admite inglés; no se declaran otros idiomas.
- Solo funciona en GPU NVIDIA; no hay soporte documentado para CPU, AMD ni Apple Silicon.
- Solo responde preguntas cerradas (sí/no, elección, escala); no genera texto libre.
- Cada imagen debe estar referenciada por nombre en el enunciado o la pregunta; las imágenes no referenciadas se rechazan con el error `asset_unreferenced`.
- Límite de 16 imágenes por petición.
- Rendimiento más débil que Jev 1.14 en percepción (70,15 frente a 79,81), pantallas (89,72 frente a 93,69), vídeo (68,20 frente a 74,70) y detección de caídas (AUROC 0,93 frente a 0,96).
- Calibración inferior a Jev 1.14: Brier 0,1317 frente a 0,1116 y ECE 0,029 frente a 0,012.
- La ventaja en DVB-fresh se atribuye a koniq, donde se entrenó con datos del mismo tipo; sin koniq la diferencia es un empate.
- La inferencia por lotes en GPU puede alterar ligeramente las probabilidades entre ejecuciones (variación de precisión de 0,1–0,2).
- Riesgo de alucinación no cuantificado en la información disponible; al tratarse de un modelo de clasificación cerrada, el riesgo se traslada a la confianza de las probabilidades.
- No se documentan sesgos conocidos ni restricciones adicionales de uso comercial más allá de la licencia Apache-2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/decido-ai/decido-vision-1-fast
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante de mayor precisión: https://huggingface.co/decido-ai/decido-vision-v2
- Modelo de texto para preguntas sin imagen: https://huggingface.co/decido-ai/decido-1-26b-a4b
- Colección Decido 1: https://huggingface.co/collections/decido-ai/decido-1-6aed66fd09af05c057795ca8
- Paquete Python: https://pypi.org/project/decido-ai/
- Documentación y playground: https://getdecido.ai
