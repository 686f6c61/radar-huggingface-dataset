# Alfaxad/Vector-LFM2.5-VL-450M

## Resumen

Vector-LFM2.5-VL-450M es un modelo vision-language de 450 millones de parametros, derivado de LiquidAI/LFM2.5-VL-450M mediante ajuste fino supervisado con LoRA (rango 16, alpha 32, dropout 0.05) y posterior fusion en un modelo completo. Lo desarrolla el usuario Alfaxad y esta especializado en tareas de epidemiologia geoespacial y salud publica sobre imagenes de teledeteccion (Sentinel-2, Mapbox) y capas ambientales alineadas. Emplea la arquitectura del backbone LFM2.5 con codificador visual basado en SigLIP2 y la plantilla de chat multimodal heredada del modelo base.

El modelo se entrena sobre Alfaxad/vector-100k, un dataset multimodal de 100.000 ejemplos (72.000 de entrenamiento, 14.000 de validacion, 14.000 de test) que combina paquetes de imagenes geoespaciales, capas ambientales, etiquetas debiles de vectores/enfermedades y prompts de tarea. El objetivo es generar resumenes de riesgo ambiental a nivel poblacional, salidas JSON estructuradas, trazabilidad de fuentes, auditorias de incertidumbre y briefings operativos de campo a partir de teselas geoespaciales.

Es relevante ahora porque demuestra un patron de especializacion de bajo coste (fine-tuning LoRA sobre un VLM pequeno de 450M) para un dominio vertical de salud publica, con salidas estructuradas auditables y limites explicitos: no es un modelo diagnostico y no confirma presencia de enfermedad ni asigna riesgo individual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language multimodal: backbone LFM2.5 (liquid) + codificador visual SigLIP2; ajuste fino LoRA fusionado |
| Parametros totales | 450M (segun nombre del modelo; recuento no verificado) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 3.584 tokens en entrenamiento; 4.096 tokens en reevaluacion; generacion maxima 1.600 tokens nuevos; maximo 256 tokens de imagen |
| Tipos de cuantizacion | No disponible (pesos en safetensors, probablemente bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | mitnc-1.0-with-upstream-terms (licencia "other" con terminos del modelo base) |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 0,9 GB |
| Modelo base | LiquidAI/LFM2.5-VL-450M |
| Dataset de ajuste | Alfaxad/vector-100k |
| Metodo de ajuste | SFT con LoRA (rank 16, alpha 32, dropout 0.05), fusionado |
| Hardware de entrenamiento | NVIDIA H100 80GB HBM3 en Modal |
| Tiempo de entrenamiento | 9.698,18 segundos |
| Perdida final de entrenamiento | 0,12335 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura general vision-language de LFM2.5-VL-450M: un backbone de lenguaje LFM2.5 (familia liquid) acoplado a un codificador visual SigLIP2, con plantilla de chat multimodal y soporte de generacion image-text-to-text via Hugging Face Transformers. Sobre esta base se aplico un ajuste fino supervisado con LoRA (rank 16, alpha 32, dropout 0.05) que posteriormente se fusiono en el modelo completo, adaptandolo a la distribucion de tareas de VectorOS (teledeteccion geoespacial para salud publica).

El entrenamiento uso 72.000 ejemplos de Alfaxad/vector-100k, con 14.000 de validacion y 14.000 de test, limite de longitud de 3.584 tokens durante el entrenamiento y reevaluacion fija a 4.096 tokens con hasta 1.600 tokens nuevos generados y un maximo de 256 tokens de imagen. El proceso se ejecuto en una NVIDIA H100 80GB HBM3 en Modal durante 9.698,18 segundos, con perdida final de entrenamiento de 0,12335. No se informa de RLHF ni DPO; el ajuste es puramente supervisado sobre tareas de salida estructurada.

## Capacidades

- Generacion image-text-to-text: analiza paquetes de imagenes geoespaciales (Sentinel-2, Mapbox) y metadatos alineados.
- Razonamiento sobre senales ambientales: lluvia, agua superficial, cobertura del suelo, exposicion poblacional, proximidad a instalaciones sanitarias (OSM y centros de salud).
- Salidas JSON estructuradas para familias de tarea especificas: `risk_tile_json`, `source_provenance_json`, `evidence_cards_json`, `exposure_summary_json`, `uncertainty_audit_json`.
- Explicaciones en lenguaje natural: `officer_explanation`, `field_task_brief`, `copilot_why_here`, `habitat_patch_summary`, `hard_negative_assessment`.
- Trazabilidad de fuentes y auditoria de incertidumbre: enumera fuentes de evidencia y caveats, y marca revisiones necesarias.
- Evaluacion de falsos positivos plausibles (`hard_negative_assessment`) sobre teselas negativas en etiqueta.
- Soporte de plantilla de chat multimodal (system/user/assistant) con token de imagen `<image>`.
- Capacidades multilingues: solo ingles.
- No dispone de tool calling, function calling ni modo de razonamiento extendido documentados.

## Casos de uso

- Priorizacion de teselas geoespaciales para vigilancia: el modelo recibe un paquete de imagen (Sentinel-2/Mapbox) y metadatos y devuelve `risk_tile_json` con clase de riesgo, puntuacion, confianza y factores impulsores, permitiendo ordenar areas candidatas a revision por equipos de epidemiologia.
- Generacion de briefings operativos de campo: con `field_task_brief` el modelo produce resumenes listos para equipos de revision, utiles cuando el personal necesita contexto accionable sin procesar capas GIS manualmente.
- Auditoria de incertidumbre y trazabilidad: `uncertainty_audit_json` y `source_provenance_json` permiten documentar que evidencia sustenta cada evaluacion y que caveats aplican, requisito habitual en flujos de salud publica con supervision humana.
- Evaluacion de exposicion poblacional e infraestructura: `exposure_summary_json` resume exposicion de poblacion y proximidad a instalaciones sanitarias a partir de OSM y capas de centros de salud, apoyando la planificacion de recursos.
- Filtrado de falsos positivos en pipelines de teledeteccion: `hard_negative_assessment` evalua teselas plausibles pero negativas en etiqueta, reduciendo ruido antes de escalar candidatos a revision humana.
- Asistente conversacional de vigilancia ("copilot_why_here"): explica por que una tesela fue priorizada, lo que facilita la revision por analistas y la comunicacion con autoridades sanitarias.
- Analisis de habitat y ecologia vectorial: `habitat_patch_summary` resume condiciones ecologicas de un parche, util para estudios de vectores con enfoque poblacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio pesa 0,9 GB en safetensors, lo que sugiere que la inferencia en bfloat16 cabe en GPUs consumer con margen amplio (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponibles en la informacion; el entrenamiento se realizo en NVIDIA H100 80GB HBM3, pero la inferencia de un modelo de 450M no requiere ese hardware.
- Cabe en GPU consumer: previsiblemente si (gama RTX con suficiente VRAM para un modelo de 0,9 GB en pesos), aunque el autor no lo documenta.
- Opciones de despliegue: Hugging Face Transformers con `AutoModelForImageTextToText` y `AutoProcessor` (se requiere `transformers>=5.1.0`, `pillow`, `accelerate`, `safetensors`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vector-LFM2.5-VL-450M | 450M | 4.096 tokens (reevaluacion) | Epidemiologia geoespacial / teledeteccion | mitnc-1.0-with-upstream-terms | Hugging Face (20 descargas, 0 likes) |
| LiquidAI/LFM2.5-VL-450M | 450M | No disponible en esta ficha | Vision-language general | Licencia del modelo base (no detallada aqui) | Hugging Face, modelo base oficial |
| Otros VLM pequenos de teledeteccion | No disponible | No disponible | Teledeteccion general | No disponible | No disponible |

El modelo se posiciona como una especializacion vertical del LFM2.5-VL-450M oficial: misma arquitectura y tamano, pero ajustado a tareas VectorOS con salidas JSON estructuradas. Frente al modelo base, gana especificidad de dominio a costa de generalidad y de soporte idiomatico (solo ingles).

## Limitaciones y advertencias

- No es un modelo diagnostico: no confirma presencia de enfermedad, no asigna riesgo individual y no sustituye la epidemiologia de campo, el juicio clinico ni la revision de autoridades de salud publica.
- Sesgos conocidos: no documentados por el autor; al entrenarse sobre un dataset propio (vector-100k) y solo en ingles, el comportamiento fuera de esa distribucion es incierto.
- Riesgo de alulcinacion: presente como en cualquier VLM; el modelo esta instruido a usar solo evidencia visible en el paquete de imagen y metadatos, pero no hay garantia formal.
- Limitaciones de contexto: ventana efectiva de 4.096 tokens en reevaluacion, maximo 256 tokens de imagen y 1.600 tokens nuevos de generacion; paquetes de imagen o prompts mas largos pueden truncarse.
- Idioma: solo ingles; no hay soporte documentado de castellano ni de otros idiomas.
- Restricciones de licencia: `mitnc-1.0-with-upstream-terms` (categoria "other"); incluye terminos heredados del modelo base LiquidAI, por lo que el uso comercial debe revisarse contra esa licencia upstream antes de produccion.
- Caveat de produccion: el recuento de parametros no esta verificado y no se han publicado benchmarks; conviene validar el modelo en el dominio objetivo antes de desplegarlo.
- Adopcion muy baja (20 descargas, 0 likes) y fecha de creacion reciente; no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Alfaxad/Vector-LFM2.5-VL-450M
- Dataset: https://huggingface.co/datasets/Alfaxad/vector-100k
- Artefactos de ejecucion: https://huggingface.co/Alfaxad/Vector-LFM2.5-VL-450M/tree/main/vectoros_run_artifacts
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-450M
- Paper referenciado (arXiv): https://arxiv.org/abs/2511.23404
