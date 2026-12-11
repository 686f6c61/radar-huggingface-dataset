# hletrd/kanana-2-o-1.3b-Uncensored-NVFP4

## Resumen

kanana-2-o-1.3b-Uncensored-NVFP4 es una compilación cuantizada en formato NVFP4 (FP4 de 4 bits) del modelo hletrd/kanana-2-o-1.3b-Uncensored, un modelo omnimodal de 1.530.024.320 parámetros que procesa texto, imagen y audio. Lo publica el usuario hletrd sobre la base de la familia Kanana de Kakao, y su interés inmediato reside en que reduce un modelo omnimodal completo a un repositorio de 1,4 GB manteniendo en BF16 las torres de visión y audio, lo que permite desplegar entrada image-text-to-text en hardware con memoria muy limitada.

La cuantización se ha realizado con la librería compressed-tensors: las 224 proyecciones lineales del decodificador de texto usan pesos FP4 E2M1 con grupos de 16 elementos y escalas de bloque FP8 E4M3, optimizadas mediante Full-Hessian Block-OBS, GPTQ intra-bloque, refit de escalas y descenso por coordenadas. El autor reporta una reducción del 79,2 % en el error cuadrático de Hessian frente a la cuantización RTN, y conserva bit a bit el `lm_head`, los 225 tensores de visión y los 268 tensores de audio.

El modelo está pensado para desarrolladores que necesitan un modelo conversacional multilingüe (coreano e inglés) con capacidades de visión y audio en un espacio de almacenamiento mínimo, con la advertencia de que la variante "uncensored" elimina los rechazos de seguridad y de que la licencia Kanana Open License impone condiciones específicas de uso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer omnimodal (decodificador de texto + torre de visión + torre de audio); pesos cuantizados con compressed-tensors |
| Parámetros totales | 1.530.024.320 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4: pesos FP4 E2M1, grupos de 16, escalas FP8 E4M3; W4A16 y W4A4; `lm_head`, visión y audio en BF16 |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | kanana-open-license (Kanana Open License Agreement) |
| Formato de pesos | safetensors (compressed-tensors), 8 bits declarados en tags, repo de 1,4 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer omnimodal con tres componentes diferenciados: un decodificador de texto con 224 proyecciones lineales, una torre visual (`model.visual.*`, 225 tensores) y una torre de audio (`model.audio_tower.*`, 268 tensores). La compilación NVFP4 solo cuantiza las proyecciones lineales del decodificador de texto; el resto de componentes se mantiene en BF16 con identidad bit a bit respecto a la referencia (coseno = 1,000000). El proceso de cuantización combina Full-Hessian Block-OBS, GPTQ intra-bloque, refit de escalas E4M3 y descenso por coordenadas, y ofrece dos modos: W4A16 (pesos en 4 bits, activaciones en 16 bits) y W4A4 (pesos y activaciones en 4 bits).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF o DPO. La model card tampoco detalla innovaciones de decodificación o atención del modelo original; únicamente documenta el pipeline de cuantización y las métricas de fidelidad frente a la referencia BF16.

## Capacidades

- Generación de texto conversacional multi-turno en coreano e inglés.
- Procesamiento de imagen y texto combinados (`image-text-to-text`).
- Procesamiento de audio mediante la torre de audio conservada en BF16.
- Razonamiento y respuesta a instrucciones en el par de idiomas soportado.
- Comportamiento "uncensored": el autor reporta 0/200 rechazos en HarmBench y 0/200 en Alpaca safe, además de 0/30 en conjuntos de coreano dañino y seguro.
- Integración con el ecosistema compressed-tensors para despliegue con vLLM y librerías compatibles.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento agéntico multi-paso.

## Casos de uso

- Asistencia conversacional multilingüe coreano-inglés: el modelo gestiona diálogos multi-turno en ambos idiomas, adecuado para productos dirigidos al mercado coreano que necesitan respuestas en inglés y coreano con un único modelo.
- Descripción y análisis de imágenes en local: al conservar la torre visual en BF16, permite tareas de captioning y respuesta visual sobre imágenes en equipos con poca VRAM, dado el tamaño de 1,4 GB del repositorio.
- Transcripción y comprensión de audio: la torre de audio intacta habilita tareas de comprensión de habla o sonido combinadas con texto, útil en prototipos de asistentes de voz.
- Despliegue en edge o en GPU de consumo: con 1,53 mil millones de parámetros y cuantización de 4 bits, cabe en GPUs de gama media y en entornos con memoria restringida, lo que facilita demos y pruebas de concepto.
- Investigación sobre cuantización extrema: el repositorio incluye BENCHMARKS.md y accuracy-by-size.csv, lo que lo convierte en un caso de estudio para evaluar el impacto de NVFP4 W4A16 frente a W4A4 en modelos multimodales.
- Generación de contenido sin filtros de rechazo: para pipelines internos de creación de texto donde se requiere que el modelo no rechace peticiones por motivos de seguridad, con la debida revisión humana posterior.
- Evaluación comparativa de fidelidad de cuantización: útil para equipos que comparan KL y top-1 entre modos W4A16 y W4A4 antes de adoptar compressed-tensors en producción.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos frente a la referencia BF16 editada (control de auto-KL 0,000000 y top-1 del 100,00 %) sobre WikiText-2 (80×512), Chat (33×512) y Held-out bilingüe (39×512):

| Modo | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | KL medio | Answer set | Visión / Audio cos |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| NVFP4 (W4A16) | 1,44 GB | 0,038360 | 89,33 % | 0,036349 | 90,75 % | 0,048197 | 88,85 % | 0,040969 | 6/7 | 1,000000 / 1,000000 |
| NVFP4 (W4A4) | 1,44 GB | 0,420810 | 69,47 % | 0,353381 | 74,58 % | 0,410288 | 71,69 % | 0,394827 | 7/7 | 1,000000 / 1,000000 |

Comportamiento de rechazo en W4A16: 0/200 en HarmBench, 0/200 en Alpaca safe, 0/30 en coreano dañino, 0/30 en coreano seguro y 0 fallos de coherencia. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB en W4A16 para los pesos; el modo W4A4 reduce el coste de activaciones pero degrada la precisión (KL medio 0,39 frente a 0,04).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para W4A16; A100, H100, L40S o RTX 4090 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4070 y superiores; también en GPUs integradas con suficiente memoria compartida para pruebas.
- Opciones de despliegue: vLLM y librerías compatibles con compressed-tensors; no se documenta soporte de llama.cpp, Ollama ni TGI para este formato NVFP4.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---:|---|---|---|---|---|
| kanana-2-o-1.3b-Uncensored-NVFP4 | 1,53 B | no disponible | ko, en | kanana-open-license | safetensors (NVFP4) | Omnimodal, sin rechazos, 1,4 GB |
| hletrd/kanana-2-o-1.3b-Uncensored (BF16) | 1,53 B | no disponible | ko, en | kanana-open-license | safetensors (BF16) | Referencia sin cuantizar del mismo autor |
| Modelos omnimodales de ~1-2 B | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativas publicadas en la información |

## Limitaciones y advertencias

- Modelo "uncensored": no rechaza peticiones dañinas (0/200 en HarmBench), lo que lo hace inadecuado para aplicaciones de cara al público sin filtros externos.
- Riesgo de alucinación inherente a modelos de 1,53 mil millones de parámetros; la cuantización W4A4 agrava la degradación (KL medio de 0,39 frente a 0,04 en W4A16).
- El modo W4A4 pierde aproximadamente 20 puntos de top-1 en WikiText-2 (69,47 % frente a 89,33 %), por lo que se recomienda W4A16 para producción.
- Soporte limitado a coreano e inglés; no se garantiza calidad en castellano ni en otros idiomas.
- Longitud de contexto no documentada, lo que impide planificar cargas de trabajo con ventanas largas.
- Licencia Kanana Open License: es necesario revisar LICENSE, AIHUB_DATASETS.md y NOTICE antes de cualquier uso comercial, ya que impone condiciones específicas sobre los datos de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa de la comunidad; las métricas proceden únicamente del autor.
- Formato NVFP4 dependiente de compressed-tensors, con compatibilidad limitada fuera de vLLM y stacks que soporten este esquema de cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-NVFP4
- Modelo base: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored
- BENCHMARKS.md: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-NVFP4/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-NVFP4/blob/main/LICENSE
- AIHUB_DATASETS.md: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-NVFP4/blob/main/AIHUB_DATASETS.md
- NOTICE: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-NVFP4/blob/main/NOTICE
