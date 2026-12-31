# ANONTOKYOInc/UniFlow-IAD

## Resumen

UniFlow-IAD es un adaptador LoRA de PEFT publicado por ANONTOKYOInc sobre el modelo multimodal SenseNova/SenseNova-U1.5-8B-MoT (pesos internos de 17,64B en arquitectura Mixture-of-Transformers). El adaptador tiene rango 128 y alpha 256, con 814.743.552 parámetros repartidos en 1.176 matrices (el 4,62% de los pesos del modelo base), y se distribuye en un repositorio de 1,6 GB.

El modelo unifica cuatro tareas de inspección visual industrial en un único checkpoint: detección y segmentación de anomalías (mediante velocidades rectified-flow contrastadas, CGF), síntesis de defectos sin imágenes objetivo, grounding visual con QA diagnóstico y edición interactiva multi-turno con reparación selectiva. Se entrenó en dos etapas de épocas enteras sobre 184 categorías públicas de Real-IAD y Real-IAD_Variety, sin imágenes del dominio objetivo.

Su relevancia radica en que sustituye cadenas modulares de varios modelos (detector + generador + VLM) por un solo adaptador, con latencia de 1,94 s frente a 87,0 s de AnomalyAny en síntesis de defectos, y sin necesidad de codificadores visuales externos en el modo nativo. La licencia es Apache 2.0 y el pipeline declarado es image-to-text, con idioma inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (modelo base SenseNova-U1.5-8B-MoT) con adaptador LoRA PEFT; flujo rectificado (rectified flow) para generacion y edicion |
| Parametros totales | 814.743.552 en el adaptador LoRA (1.176 matrices, 4,62% de los 17,64B del modelo base) |
| Parametros activos | No disponible (el modelo base es MoT, pero la model card no detalla parametros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en BF16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, adapter_model.safetensors) + adapter_config.json |

## Arquitectura y entrenamiento

UniFlow-IAD es un adaptador LoRA (r=128, alpha=256, dropout=0,05) permanentemente fusionado sobre SenseNova-U1.5-8B-MoT. El entrenamiento se realizó en dos etapas de épocas enteras sobre 184 categorías públicas procedentes de Real-IAD y Real-IAD_Variety, con cero imágenes del dominio objetivo (enfoque target-free). No se indica el número total de tokens ni detalles de RLHF/DPO.

Las innovaciones técnicas declaradas incluyen: (a) CGF (Contrasted Generative Flow), que contrasta velocidades de reparación y preservación bajo ruido idéntico contra referencias normales para convertir el generador nativo en un sensor de anomalías a nivel de píxel (G_cal), combinado con log-odds de comprensión (U); (b) edición localizada mediante ODE de flujo Euler en 20 pasos con proyección exterior de coseno elevado de 4 px; y (c) edición interactiva multi-turno con enrutado de acciones (INJECT/REPAIR/NONE) y reparación selectiva. El repositorio incluye además un calibrador CGF (cgf_calibrator/calibrat…, truncado en la model card).

## Capacidades

- Detección de anomalías industriales y segmentación a nivel de píxel (I-AUROC, P-AUROC, PRO@30, P-AP, P-F1max).
- Modo nativo sin codificadores visuales externos (G+U) y modo opcional con fusión de DINOv2-L.
- Síntesis de defectos target-free mediante edición con ODE de flujo Euler en 20 pasos.
- Grounding visual con cajas delimitadoras (MMAD-BBox: 99,82% parse rate, 33,13% Union mIoU, 32,96% ACC@0.5).
- QA visual diagnóstico de opción múltiple (MMAD-MCQ 4K: 77,12%).
- Edición interactiva multi-turno con enrutado de acciones (94,33% en IAD-InteractBench-600), reparación selectiva y edición con INJECT.
- Generación/edición de imagen condicionada (pipeline image-to-text declarado, con capacidades generativas por flujo rectificado).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés.
- Modo thinking: no disponible.

## Casos de uso

- Inspección automatizada en línea de producción: el modelo detecta y segmenta defectos sobre imágenes de cámaras industriales usando el modo nativo G+U o la fusión con DINOv2-L, alcanzando 79,48% I-AUROC sin encoders externos y 82,28% con fusión, lo que permite desplegar un único checkpoint en lugar de un pipeline de detección + segmentación.
- Aumento de datos para entrenar detectores: la síntesis target-free de defectos (68,75% P-AUC en MVTec U-13) genera imágenes defectuosas realistas en 1,94 s por muestra, útil para aumentar datasets de categorías con pocas muestras anómalas.
- Asistente de diagnóstico visual para operarios: el modelo responde preguntas de opción múltiple sobre imágenes (77,12% en MMAD-MCQ 4K) y localiza defectos con cajas (32,96% ACC@0.5), sirviendo como copiloto de inspección en inglés.
- Edición interactiva de imágenes de defectos: en un flujo multi-turno, el modelo decide si inyectar, reparar o no editar (94,33% de enrutado correcto, 0/224 ediciones falsas), lo que permite corregir imágenes de catálogo o generar variantes controladas de defectos.
- Reparación selectiva de imágenes: con 170/188 de recall de reparación y 35,26 dB de Out-PSNR, el modelo puede eliminar defectos concretos sin alterar el resto de la imagen (97,25% de retención de no objetivo), aplicable a restauración de imágenes industriales.
- Validación de calidad en pipelines de datos: usar el modelo como filtro de anomalías en datasets de imágenes industriales antes de entrenar otros modelos, aprovechando su capacidad de grounding y QA para etiquetar y priorizar muestras.
- Investigación en modelos unificados: el adaptador sirve como referencia reproducible para estudiar cómo un modelo de flujo rectificado puede hacer detección, generación y edición con un solo conjunto de pesos.

## Benchmarks y rendimiento

Detección y segmentación (4 suites, 38 categorías objetivo, 8.442 imágenes de test, 4-shot, 3 semillas):

| Método | I-AUROC (%) | P-AUROC (%) | PRO@30 (%) | P-AP (%) | P-F1max (%) |
|---|---|---|---|---|---|
| DINOv2-L (congelado) | 80,30 | 90,32 | 80,97 | 34,93 | 39,29 |
| UniFlow-IAD (CGF puro, 0 ext.) | 71,56 | 79,13 | 63,99 | 20,63 | 25,49 |
| UniFlow-IAD (G+U nativo, 0 ext.) | 79,48 | 79,13 | 63,99 | 20,63 | 25,49 |
| UniFlow-IAD (+DINOv2-L + CGF) | 81,18 | 90,39 | 81,50 | 36,20 | 39,97 |
| UniFlow-IAD (+DINOv2-L + CGF + Und, gated) | 82,28 | 90,40 | 81,49 | 36,03 | 39,86 |

Síntesis de defectos target-free (MVTec U-13, 519 IDs de test, 5 semillas):

| Método | Latencia (bottle) | PSNR (dB) | P-AUC (%) | P-AP (%) | PRO@30 (%) | I-AUC (%) |
|---|---|---|---|---|---|---|
| Base SenseNova-U1.5 | 1,93 s | 38,02 | 59,48 ± 5,69 | 20,15 ± 2,86 | 43,39 ± 6,99 | 79,26 ± 1,44 |
| AnomalyAny | 87,0 s | 51,54 | 61,01 ± 3,58 | 17,36 ± 0,81 | 43,04 ± 3,95 | 71,31 ± 3,11 |
| UniFlow-IAD (K=1, post-hoc) | 1,93 s | 38,38 | 61,60 ± 3,69 | 23,17 ± 2,40 | 49,15 ± 5,40 | 83,06 ± 1,36 |
| UniFlow-IAD (K=1, in-ODE) | 1,94 s | 43,12 | 68,75 ± 2,92 | 25,36 ± 0,97 | 53,38 ± 2,00 | 83,37 ± 1,75 |

Grounding, QA y edición interactiva:

| Modelo | MMAD Union mIoU | MMAD ACC@0.5 | MMAD ACC@0.3 | MMAD-MCQ 4K | IB-600 Routing | IB-600 False Edits | IB-600 REPAIR | IB-600 Out-PSNR |
|---|---|---|---|---|---|---|---|---|
| Base SenseNova-U1.5 | 26,63 | 23,11 | 39,03 | 77,02 | 37,33 | 0/224 | 0/188 | — |
| Qwen3.5-9B + FLUX.2 | 20,46 | 14,70 | 29,94 | 77,72 | 94,33 | 14/224 | 176/188 | 31,82 dB |
| AD-Copilot + FLUX.2 | 33,19 | 32,45 | 46,65 | 79,05 | 85,33 | 56/224 | 158/188 | 32,30 dB |
| UniFlow-IAD (Stage 1) | 25,09 | 25,97 | 36,72 | 76,48 | 89,50 | 1/224 | 171/188 | 35,26 dB |
| UniFlow-IAD (Stage 2, liberado) | 33,13 | 32,96 | 47,99 | 77,12 | 94,33 | 0/224 | 170/188 | 35,26 dB |

## Requisitos de hardware

- El adaptador LoRA son aproximadamente 1,52 GiB en BF16; el requisito real de VRAM lo marca el modelo base SenseNova-U1.5-8B-MoT (17,64B parámetros internos). No se proporcionan cifras de VRAM en la model card.
- Como estimación razonable basada en el tamaño del modelo base (no confirmada por el autor): en BF16, el modelo base de 17,64B ocuparía del orden de 35 GB más activaciones, lo que situaría el despliegue cómodo en GPU de 80 GB (A100, H100). No hay datos verificados para tarjetas de consumo (RTX 4090, 24 GB) porque no se documenta cuantización.
- Opciones de despliegue: la librería declarada es PEFT, por lo que se puede cargar con transformers + peft sobre el modelo base. No se mencionan vLLM, llama.cpp, Ollama, TGI ni GGUF.
- Latencia medida: 1,93-1,94 s por muestra en síntesis de defectos (configuración bottle), según la tabla de benchmarks. Throughput y latencia en otras tareas no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | I-AUROC / Detección | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| UniFlow-IAD | Adaptador LoRA sobre MoT 17,64B | 814,7M adaptador | No disponible | 79,48% nativo; 82,28% con DINOv2-L | Apache 2.0 | Hugging Face (ANONTOKYOInc/UniFlow-IAD) |
| DINOv2-L (congelado) | Encoder visual | No disponible en la ficha | No disponible | 80,30% I-AUROC (ruler) | No disponible | Ampliamente disponible |
| AnomalyAny | Pipeline target-free de síntesis | No disponible | No disponible | 71,31% I-AUC en MVTec U-13 | No disponible | Comparado en la model card |
| Qwen3.5-9B + FLUX.2 | Cadena modular VLM+generador | 9B + FLUX.2 | No disponible | 94,33% routing, 14/224 ediciones falsas | No disponible | Comparado en la model card |

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes y fue creado el 31 de diciembre de 2026; es un lanzamiento reciente sin validación comunitaria independiente.
- No se documentan sesgos conocidos ni tasa de alucinación fuera de las métricas de QA (77,12% en MMAD-MCQ 4K).
- Solo soporta inglés, lo que limita su uso en entornos hispanohablantes sin adaptación.
- El contexto máximo no está documentado; no es posible planificar conversaciones largas ni batches de imágenes grandes.
- No se especifican requisitos de VRAM ni opciones de cuantización; desplegar el modelo base de 17,64B en BF16 exige hardware de datacenter salvo que se cuantice por cuenta del usuario.
- La licencia Apache 2.0 cubre el adaptador, pero conviene verificar la licencia del modelo base SenseNova-U1.5-8B-MoT antes de uso comercial.
- Los benchmarks provienen únicamente del autor; no hay replicación independiente.
- La model card está truncada en la sección de estructura del repositorio (cgf_calibrator/calibrat…), por lo que faltan detalles del calibrador CGF.
- El modo de fusión con DINOv2-L mejora los resultados, pero introduce una dependencia de un codificador externo, contradiciendo parcialmente la propuesta de modelo único.

## Enlaces

- Hugging Face: https://huggingface.co/ANONTOKYOInc/UniFlow-IAD
- Modelo base: SenseNova/SenseNova-U1.5-8B-MoT (referenciado en la model card, sin URL explícita)
- Repositorio GitHub: https://github.com/Chihaya-Anon-chan/UniFlow-IAD
- Página del proyecto: https://chihaya-anon-chan.github.io/UniFlow-IAD/
- Dataset: https://huggingface.co/datasets/ANONTOKYOInc/UniFlow-IAD-Data
