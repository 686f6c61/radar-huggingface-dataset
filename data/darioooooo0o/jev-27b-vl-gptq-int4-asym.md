# darioooooo0o/JEV-27B-VL-GPTQ-Int4-asym

## Resumen

JEV-27B-VL-GPTQ-Int4-asym es una cuantización en GPTQ de 4 bits asimétrica del modelo multimodal autotrust/JEV-27B-VL, publicada por el usuario darioooooo0o. El modelo base es un Qwen3.8-27B (según el autor, con pesos idénticos byte a byte a Qwen/Qwen3.8-27B) al que se le añade un LoRA de rango 32, una cabeza de decisión y un fichero de calibración. El resultado es un modelo orientado a tomar decisiones con probabilidades calibradas (clasificación, elección entre opciones, escalas de valoración y respuestas sí/no), además de generación de texto y comprensión de imágenes.

La relevancia de esta publicación es práctica: el modelo original requiere GPUs de 80 GB o más, mientras que esta versión int4 cabe en una única tarjeta Intel Arc Pro B70 de 32 GB, e incluso se documenta su funcionamiento en tarjetas de 24 GB con contexto completo de 131K. La cuantización usa GPTQ asimétrico con grupo de 128 y búsqueda de clip por MSE, y el autor reporta aproximadamente la mitad de divergencia KL respecto a BF16 que un GPTQ simétrico del mismo tamaño.

La arquitectura es un transformer multimodal con atención lineal en la mayoría de capas (solo 16 de 64 mantienen caché KV), pensado para ejecutarse con vLLM sobre Intel XPU. El LoRA se aplica en tiempo de ejecución, no se fusiona, de modo que el mismo servidor puede servir el modelo base (modo "System 2", con razonamiento) y el adaptado (modo "System 1", de decisión rápida).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención lineal en la mayoría de capas (Qwen3.8-27B como backbone) + LoRA rango 32 + cabeza de decisión |
| Parametros totales | 27.781.427.952 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (131K) |
| Tipos de cuantizacion | GPTQ int4 asimétrico, grupo de 128, búsqueda de clip por MSE (pesos del backbone); LoRA y cabeza en precisión original |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (vLLM); repo de 20,0 GB |

## Arquitectura y entrenamiento

El backbone es un transformer de 27B parámetros con hibridación de atención: solo 16 de las 64 capas mantienen caché KV, mientras que el resto emplea atención lineal, lo que reduce drásticamente el coste de memoria en contextos largos. Incluye una torre de visión (3,2 GiB) que permanece en RAM de host y se lee por PCIe, y dispone de decodificación especulativa mediante MTP (multi-token prediction) con k=4 y una aceptación media de ~3,3 tokens. El adaptador JEV (LoRA más cabeza de decisión) se aplica en tiempo de ejecución sobre el backbone cuantizado.

No se detallan en la información disponible el volumen de tokens de entrenamiento ni la composición del dataset del modelo base. El autor sí documenta el proceso de cuantización: GPTQ int4 asimétrico con grupo de 128 y búsqueda de clip por MSE, con una divergencia KL de aproximadamente 0,020 respecto a los objetivos de validación (frente al ≈0,017 que reporta la model card de JEV, aunque sobre un subconjunto no definido). El adaptador procede del modelo base sin modificaciones; el autor verificó que sus 802 tensores son idénticos byte a byte a los del adaptador del modelo de texto JEV-27B.

## Capacidades

- Generación de texto conversacional en inglés.
- Comprensión de imágenes (pipeline image-text-to-text), aunque el autor indica que las entradas de imagen no fueron probadas en esta cuantización.
- Toma de decisiones con probabilidades calibradas: elección entre opciones, respuestas sí/no, valoraciones en escala 0-5.
- Modo "System 1": decisiones rápidas con el adaptador activado (unas 11 decisiones/s con 8 peticiones concurrentes).
- Modo "System 2": razonamiento con el modelo base, con modo de pensamiento activable (`thinking: "on"` o `"auto"`), a 76 tok/s en un solo flujo.
- Decodificación especulativa con MTP para acelerar la generación.
- No se documenta soporte de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Clasificación y enrutamiento de tickets de soporte: el modelo puede asignar una consulta a facturación, envíos o soporte técnico con probabilidades calibradas; la model card muestra el ejemplo con 0,9954 / 0,0000 / 0,0046 de confianza.
- Preguntas biomédicas de tipo sí/no: evaluado sobre PubMedQA con 78,4% de acierto, adecuado para tareas de verificación de hipótesis sobre abstracts.
- Valoración automática en escalas ordinales (0-5): útil para puntuar reseñas o respuestas con una MAE de 0,107 en la evaluación del autor.
- Elección entre múltiples opciones en pipelines de decisión: con un 94,6% de concordancia top-1 en filas claras sobre 9.199 casos, sirve para seleccionar la mejor opción entre candidatos generados por otro modelo.
- Asistencia multimodal en el borde: al caber en una Arc Pro B70 de 32 GB o en una tarjeta de 24 GB, permite desplegar visión y lenguaje en estaciones de trabajo sin GPUs de datacenter.
- Servicio dual en un solo endpoint: al no fusionarse el LoRA, un mismo servidor vLLM puede alternar entre el modo de decisión rápida y el modo de razonamiento, útil para sistemas de dos etapas (filtro rápido y análisis profundo).
- Procesamiento por lotes de documentos largos: con 131K de contexto y una caché KV de ~308K tokens en fp8, admite análisis de documentos extensos en una sola pasada.

## Benchmarks y rendimiento

| Prueba | int4 en B70 | Referencia | Regla | Resultado |
|---|---|---|---|---|
| Ejemplo de la card (facturación / envíos / soporte técnico) | 0,9954 / 0,0000 / 0,0046 | 0,9969 / 0,0000 / 0,0031 | – | Coincide |
| PubMedQA, 500 preguntas, exactitud | 78,4% | 77,8% (BF16 de JEV) | ±2 puntos | Pasa |
| PubMedQA, misma respuesta que BF16 | 97,6% | – | – | – |
| PubMedQA, respuestas volteadas con BF16 ≥ 80% de seguridad | 0 de 333 | – | ≤ 1% | Pasa |
| Sí/no retenido (500 filas), AUROC en filas no cercanas a 50/50 | 1,000 | 0,995 (card) | ≥ 0,985 | Pasa |
| Valoraciones 0-5 retenidas (500 filas), MAE | 0,107 | 0,098 (card) | ≤ 0,15 | Pasa |
| Elección retenida, 9.199 filas, concordancia top-1 en filas claras | 94,6% (7.305/7.723) | 95,8% (card) | ≥ 93% | Pasa |

Rendimiento medido en una Arc Pro B70: unas 11 decisiones/s con 8 peticiones concurrentes en modo System 1; 76 tok/s en un flujo (código) y 69 tok/s en prosa con XPU graphs y MTP; en modo pensamiento, mediana de 469 tokens de razonamiento y 17,7 s por pregunta con 8 concurrentes. El modo eager sin MTP cae a 8 tok/s.

## Requisitos de hardware

- Pesos en GPU: 14,8 GiB en int4; embeddings y torre de visión (3,2 GiB) en RAM de host leídos por PCIe, con unos 12 GB de RAM de host libres recomendados.
- Caché KV: 10,1 GiB (≈308K tokens en fp8) con `GPU_UTIL=0.90` y contexto máximo de 131K en una tarjeta de 32 GB.
- Tarjetas de 24 GB: con `GPU_UTIL=0.72` vLLM ocupa 21,8 GiB y deja 4,6 GiB de caché KV (≈138K tokens), suficiente para el contexto completo de 131K; verificado en B70 bajo ese límite, no en una tarjeta real de 24 GB.
- GPU recomendadas: Intel Arc Pro B70 (32 GB) u otra Battlemage de 32 GB; el autor no documenta soporte para GPUs NVIDIA en esta publicación.
- Requiere Docker con acceso a `/dev/dri` y vLLM con backend XPU.
- No se dispone de datos de latencia o throughput para GPUs de consumo convencionales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JEV-27B-VL-GPTQ-Int4-asym (este) | 27,8B | 131K | GPTQ int4 asimétrico | Apache 2.0 | Hugging Face, vLLM/XPU |
| autotrust/JEV-27B-VL (base BF16) | 27B | 131K | BF16 | Apache 2.0 | Hugging Face, requiere GPU ≥ 80 GB |
| autotrust/JEV-27B (texto) | 27B | No disponible | BF16 | Apache 2.0 | Hugging Face |
| darioooooo0o/Qwen3.8-27B-GPTQ-Int4-asym | 27B | No disponible | GPTQ int4 asimétrico | No disponible | Hugging Face |

Los tres primeros comparten backbone y adaptador; las diferencias están en la cuantización y en la presencia o no de torre de visión. No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés según la model card; el rendimiento en otros idiomas no está documentado.
- Las entradas de imagen no fueron probadas en esta cuantización, pese a ser un modelo multimodal.
- No se probó la exactitud del modo pensamiento (`thinking: "on"` / `"auto"`), solo su velocidad, ni contextos superiores a 131K.
- Riesgo de alucinación inherente a los modelos generativos; las probabilidades calibradas ayudan a filtrar, pero no eliminan el error.
- Trampa documentada: usar el adaptador del modelo de texto JEV-27B en este backbone hace que vLLM aplique solo la parte lm_head sin dar error, degradando el modo System 1 (PubMedQA 74,4% con 16 respuestas seguras volteadas). Debe usarse el `adapter_vllm/` incluido en este repo.
- La comparación de PubMedQA mezcla error de cuantización con la diferencia entre el modelo de visión y el de texto, por lo que no aísla el efecto del int4.
- El umbral de "fila clara" (opción top ≥ 50%) no coincide necesariamente con la definición de la card original, lo que impide separar la brecha de 1,2 puntos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los componentes de terceros.
- El despliegue está orientado a Intel XPU; no hay garantía de funcionamiento en otros backends.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darioooooo0o/JEV-27B-VL-GPTQ-Int4-asym
- Modelo base multimodal: https://huggingface.co/autotrust/JEV-27B-VL
- Modelo base de texto: https://huggingface.co/autotrust/JEV-27B
- Cuantización GPTQ del backbone: https://huggingface.co/darioooooo0o/Qwen3.8-27B-GPTQ-Int4-asym
- Perfil del autor en X: https://x.com/imdariotoo
