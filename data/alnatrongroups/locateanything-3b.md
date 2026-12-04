# alnatrongroups/LocateAnything-3B

## Resumen

LocateAnything-3B es un modelo vision-lenguaje (VLM) especializado en grounding visual, desarrollado por NVIDIA como parte de la familia Eagle VLM. Su proposito es resolver la localizacion precisa de objetos en imagenes a partir de instrucciones en lenguaje natural, cubriendo deteccion de objetos de conjunto abierto, grounding de expresiones referenciales, localizacion de elementos de interfaz grafica (GUI) y localizacion de texto en documentos. Se construye sobre el modelo de lenguaje Qwen2.5-3B-Instruct y un codificador visual MoonViT-SO-400M, sumando 3.830.665.968 parametros totales.

La innovacion central es Parallel Box Decoding (PBD), un mecanismo que predice las coordenadas completas de una caja delimitadora en un unico paso paralelo en lugar de decodificar token a token de forma autorregresiva. Segun la model card, esto permite hasta 2,5 veces mas throughput que aproximaciones previas manteniendo la consistencia geometrica. El modelo se entrena sobre un dataset multidominio de 12 millones de imagenes, mas de 138 millones de consultas y 785 millones de cajas delimitadoras, abarcando escenas naturales, robotica, conduccion, interaccion GUI y comprension de documentos.

Es relevante ahora porque NVIDIA lo ha integrado en modelos de produccion como Nemotron 3 Nano Omni para funciones de Computer Use y Visual Grounding, y porque se libera como base para percepcion multimodal generalista. La licencia es NVIDIA License, restringida a uso academico y sin animo de lucro, lo que limita su adopcion comercial directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (VLM) con codificador visual MoonViT-SO-400M y LLM Qwen2.5-3B-Instruct; decodificacion paralela de cajas (Parallel Box Decoding) |
| Parametros totales | 3.830.665.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | NVIDIA License (nvidia-license), solo uso academico y sin animo de lucro |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

LocateAnything-3B combina un codificador visual MoonViT-SO-400M (licencia MIT) con el modelo de lenguaje Qwen2.5-3B-Instruct (Qwen Research License). La innovacion arquitectonica es Parallel Box Decoding (PBD), que sustituye la decodificacion autorregresiva de coordenadas por una prediccion paralela del conjunto completo de coordenadas de la caja en un solo paso, lo que reduce la latencia y preserva la coherencia geometrica. El modelo se presenta como parte de la familia Eagle VLM de NVIDIA.

El entrenamiento emplea un dataset multidominio a gran escala de 12 millones de imagenes, mas de 138 millones de consultas y 785 millones de cajas delimitadoras, con cobertura de escenas naturales, robotica, conduccion, GUI y documentos. La model card no detalla el numero exacto de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO. El modelo se integra en Nemotron 3 Nano Omni y en Cosmos como componente de Computer Use y Visual Grounding.

## Capacidades

- Grounding visual de expresiones referenciales: localiza objetos descritos en lenguaje natural mediante cajas delimitadoras.
- Deteccion de objetos de conjunto abierto, comunes y de cola larga.
- Deteccion densa de multiples objetos en escenas complejas y desordenadas.
- Grounding de elementos de GUI para sistemas interactivos y agenticos.
- Localizacion de texto y comprension de layout en documentos (OCR con localizacion).
- Localizacion basada en puntos y razonamiento espacial de grano fino.
- Generacion de texto e interaccion conversacional (hereda capacidades de Qwen2.5-3B-Instruct).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita, aunque se orienta a sistemas agenticos por el grounding de GUI.
- Capacidades multilingues: solo ingles segun la model card.

## Casos de uso

- Etiquetado y anotacion automatica de datasets: el modelo genera cajas delimitadoras y puntos a partir de descripciones textuales, lo que acelera la creacion de datasets de deteccion y grounding sin anotacion manual.
- Grounding de elementos de GUI para agentes: permite a un agente identificar botones, campos y menus en capturas de pantalla mediante instrucciones en lenguaje natural, habilitando automatizacion de tareas de Computer Use.
- Percepcion en robotica: localiza objetos relevantes en el entorno a partir de comandos verbales, util para manipulacion y navegacion asistida.
- Percepcion en conduccion autonoma: deteccion de objetos y localizacion en escenas de trafico dentro del dominio cubierto por el entrenamiento.
- Comprension de documentos y OCR con localizacion: identifica y ubica campos, tablas y texto en documentos escaneados para pipelines de extraccion de datos.
- Inspeccion industrial y vigilancia: deteccion de defectos u objetos de interes en imagenes de camaras o sensores, incluyendo escenas desordenadas.
- Teledeteccion: localizacion de elementos en imagenes aereas o satelitales dentro de las categorias soportadas.
- Deteccion densa en escenas complejas: recuento y localizacion simultanea de muchos objetos, aprovechando la decodificacion paralela para reducir latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente afirma una mejora de hasta 2,5 veces en throughput frente a aproximaciones previas gracias a Parallel Box Decoding, sin cifras de MMLU, HumanEval, GSM8K ni metricas de deteccion (mAP, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 3.830.665.968 parametros en precision completa (fp16/bf16) se requieren aproximadamente 7,7 GB solo para pesos, mas memoria para el codificador visual y el cache de activaciones; en cuantizacion de 8 bits rondaria los 4 GB y en 4 bits unos 2 GB, aunque estas cifras son estimaciones y no estan confirmadas por el autor.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabria en GPUs de consumo con suficiente VRAM.
- Cabe en GPU de consumo: probable por el tamano (3,8B parametros), pero no confirmado oficialmente.
- Opciones de despliegue: transformers (libreria declarada), con codigo personalizado (custom_code). Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput estimados: la model card indica hasta 2,5 veces mas throughput que aproximaciones previas con Parallel Box Decoding, sin valores absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LocateAnything-3B | 3,83B | no disponible | Grounding visual con Parallel Box Decoding | NVIDIA License (solo investigacion) | Hugging Face, GitHub, demo |
| Qwen2.5-VL (familia) | variable (3B, 7B, etc.) | no disponible en esta ficha | VLM generalista | Apache 2.0 en la mayoria de tamanos | Hugging Face |
| Kimi-VL | no disponible | no disponible | VLM generalista con grounding | MIT (segun reporte tecnico) | Hugging Face |

La comparativa detallada de rendimiento no esta disponible en la informacion proporcionada. LocateAnything-3B se distingue por su especializacion en grounding y su decodificacion paralela de cajas, frente al caracter generalista de Qwen2.5-VL o Kimi-VL.

## Limitaciones y advertencias

- Licencia restrictiva: NVIDIA License permite solo uso academico y sin animo de lucro; el uso comercial esta prohibido salvo para NVIDIA y sus afiliados.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Riesgo de alucinacion: como VLM generativo, puede producir cajas o descripciones incorrectas, especialmente en escenas fuera de la distribucion de entrenamiento.
- No se documentan sesgos conocidos ni evaluaciones de robustez o seguridad.
- Longitud de contexto no publicada, lo que dificulta planificar aplicaciones con imagenes o dialogos largos.
- No se detallan opciones de cuantizacion ni compatibilidad con frameworks de inferencia de alto rendimiento.
- El modelo se libera "tal cual", sin garantia de ningun tipo; el usuario asume todos los riesgos.
- Depende de componentes de terceros con sus propias licencias (Qwen Research License para el LLM, MIT para el codificador visual), cuyas condiciones deben respetarse en redistribuciones.
- Orientado a investigacion y desarrollo; no validado para produccion comercial.

## Enlaces

- Hugging Face: https://huggingface.co/alnatrongroups/LocateAnything-3B
- Hugging Face (original NVIDIA): https://huggingface.co/nvidia/LocateAnything-3B
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/nvidia/LocateAnything
- GitHub (NVlabs/Eagle, carpeta Embodied): https://github.com/NVlabs/Eagle/tree/main/Embodied
- GitHub (familia Eagle VLM): https://github.com/NVlabs/EAGLE
- Paper / Tech Report: https://arxiv.org/abs/2605.27365
- Tech Report PDF: https://research.nvidia.com/labs/lpr/locate-anything/LocateAnything.pdf
- Webpage del proyecto: https://research.nvidia.com/labs/lpr/locate-anything/
- Licencia NVIDIA: https://huggingface.co/nvidia/LocateAnything-3B/blob/main/LICENSE
- Modelo base LLM: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Codificador visual: https://huggingface.co/moonshotai/MoonViT-SO-400M
- Kimi-VL Technical Report: https://arxiv.org/abs/2504.07491
- Pix2Seq: https://arxiv.org/abs/2109.10852
- Detect Anything via Next Point Prediction: https://arxiv.org/abs/2510.12798
- Nemotron: https://www.nvidia.com/en-us/ai-data-science/foundation-models/nemotron/
- Cosmos: https://www.nvidia.com/en-us/ai/cosmos/
