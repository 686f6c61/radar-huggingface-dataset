# MOHDMUBASHIR/ULTRON-27B-S

## Resumen

ULTRON-27B-S es un conjunto de adaptadores LoRA publicados por MOHDMUBASHIR (proyecto ULTRON, curso CS541 de WPI, otoño de 2026) sobre el modelo base Qwen/Qwen3.8-27B. Se trata del brazo "S" de un estudio registrado de autoentrenamiento verificado (*verified self-training*), en el que el estudiante se entrena con entropía cruzada sobre sus propias soluciones consideradas correctas, sin término de profesor (teacher). El repositorio contiene tres adaptadores finales, uno por par de semillas (pair-0, pair-1 y pair-2), todos en el paso 295.

El modelo no es un modelo completo, sino adaptadores PEFT (LoRA con r=16, alpha=32, dropout=0 y todas las capas lineales) que deben cargarse sobre Qwen/Qwen3.8-27B en una revisión concreta. El entrenamiento se realizó en 4 bits NF4 con doble cuantización y cómputo en BF16, con un pico de learning rate de 1e-5, decaimiento coseno, AdamW, una época y micro-batch 1. El conjunto de datos son soluciones verificadas a problemas de programación públicos.

Su relevancia es limitada y de carácter académico: es un artefacto de investigación sin ajuste de seguridad, con 0 descargas y 0 likes en el momento de la consulta, y el propio autor indica que el análisis confirmatorio del estudio (K=2) no se completó. No se publican resultados de benchmarks ni métricas de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre transformer Qwen/Qwen3.8-27B |
| Parametros totales | No disponible (adaptadores LoRA r=16, alpha=32 sobre todas las capas lineales; el modelo base no se incluye) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base entrenada en 4 bits NF4 con doble cuantizacion; los adaptadores se distribuyen en safetensors |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0-with-qwen-community-1.0-notice (partes derivadas del estudiante bajo Apache-2.0; condiciones de la licencia comunitaria Qwen 1.0 aplicables a derivados del profesor) |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json + KD_IDENTITY.json |

## Arquitectura y entrenamiento

Los adaptadores se aplican sobre Qwen/Qwen3.8-27B (revisión `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`), un modelo de la familia Qwen3.8. La configuración LoRA es r=16, alpha=32, dropout=0 y se aplica a todas las capas lineales. El entrenamiento se llevó a cabo con el modelo base cuantizado en 4 bits NF4 con doble cuantización y cómputo en BF16, en modo determinista, con AdamW, un pico de learning rate de 1e-5 con decaimiento coseno a lo largo de 295 actualizaciones, sin warm-up, una época, micro-batch 1 y recorte de gradiente de 1.0.

El método del brazo "S" es autoentrenamiento verificado: entropía cruzada únicamente sobre las soluciones del propio estudiante que resultaron correctas, sin término de destilación desde un profesor. Los datos de entrenamiento son soluciones verificadas a problemas de programación públicos, sin usar ningún elemento del conjunto de test reservado. El repositorio incluye tres adaptadores finales (pair-0, pair-1 y pair-2) en el paso 295, con un archivo MANIFEST.tsv que lista todos los ficheros con sus sha256 y tamaños, y KD_IDENTITY.json con los digests de ejecución y manifiesto. No se incluyen checkpoints del optimizador, adaptadores intermedios ni registros.

## Capacidades

- Generación de texto y razonamiento sobre el modelo base Qwen/Qwen3.8-27B.
- Resolución de problemas de programación: los adaptadores se entrenaron específicamente con soluciones verificadas a problemas de programación públicos.
- La carga se realiza con `AutoModelForImageTextToText` y `PeftModel`, lo que sugiere que el modelo base soporta entrada de texto e imagen, aunque no se detallan capacidades multimodales concretas en la model card.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento (etiquetas think) específicas de estos adaptadores.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en autoentrenamiento verificado: reproducción del estudio registrado K=2 del proyecto ULTRON, cargando los adaptadores pair-0 y pair-1 sobre Qwen/Qwen3.8-27B en la revisión indicada para replicar el protocolo de entrenamiento y evaluar la metodología.
- Experimentos de destilación sin profesor: comparar el brazo "S" (sin término de profesor) con el brazo "D2" del mismo proyecto (ULTRON-27B-D2) para estudiar el efecto de la destilación desde un profesor frente al autoentrenamiento puro.
- Generación asistida de soluciones de programación: el adaptador se entrenó con soluciones verificadas a problemas públicos, por lo que puede emplearse como punto de partida para tareas de síntesis de código en entornos de investigación, siempre con verificación posterior.
- Evaluación de adaptadores LoRA de bajo rango: el repositorio sirve como caso de estudio de cómo adaptadores r=16 entrenados en 4 bits NF4 se comportan sobre un modelo de 27B en tareas de razonamiento y código.
- Reproducibilidad de artefactos: el MANIFEST.tsv con sha256 y KD_IDENTITY.json permiten auditar la integridad de los adaptadores y reproducir la identidad de ejecución en un clúster de entrenamiento.
- Docencia y formación: material para cursos de machine learning (CS541) que ilustran el flujo completo de entrenamiento LoRA, cuantización NF4 y publicación de artefactos con trazabilidad de licencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el análisis confirmatorio del estudio (K=2) no se completó y que no existe ningún número K=2; no se reporta ningún resultado de comparación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El modelo base Qwen/Qwen3.8-27B cargado en 4 bits NF4 con doble cuantización (configuración usada en el ejemplo de carga de la model card) requiere aproximadamente 14-16 GB de VRAM solo para los pesos, más overhead de activaciones y contexto; los adaptadores LoRA añaden una cantidad pequeña de memoria.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del modelo base en 4 bits, serían necesarias GPU con al menos 24 GB de VRAM (por ejemplo, RTX 4090, A6000) para inferencia cómoda; A100/H100 para mayor throughput.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas de 24 GB o más con cuantización 4 bits, aunque no está confirmado por el autor.
- Opciones de despliegue: la model card muestra carga con `transformers` + `peft` + `bitsandbytes` (4 bits NF4). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ULTRON-27B-S (este) | Adaptadores LoRA sobre Qwen3.8-27B | No disponible | Sin benchmarks publicados | apache-2.0-with-qwen-community-1.0-notice | Hugging Face, 0 descargas |
| ULTRON-27B-D2 (mismo proyecto) | Adaptadores LoRA sobre Qwen3.8-27B | No disponible | Sin benchmarks publicados | No disponible en la información | Hugging Face (relacionado) |
| Qwen/Qwen3.8-27B (modelo base) | 27B (según nombre) | No disponible | No disponible en la información | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.8-Flash-Next-FP8 (profesor) | No disponible | No disponible | No disponible en la información | Qwen community licence 1.0 | Hugging Face |

No se dispone de datos de rendimiento de ninguno de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a aspectos de licencia y disponibilidad.

## Limitaciones y advertencias

- Artefacto de investigación sin ajuste de seguridad: no debe usarse en producción sin evaluación y mitigaciones adicionales.
- El análisis confirmatorio del estudio registrado (K=2) no se completó; no existe ningún número K=2 y la model card no reporta resultados de comparación.
- El adaptador pair-2 se publica como artefacto entrenado pero no forma parte del análisis registrado (que usa los pares de semillas 0 y 1).
- Los adaptadores no incluyen los pesos del modelo base: es obligatorio descargar Qwen/Qwen3.8-27B en la revisión `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0` y pasar el modelo base explícitamente, porque cada `adapter_config.json` es idéntico byte a byte al original y su `base_model_name_or_path` es una ruta de clúster.
- Licencia: las partes derivadas del estudiante siguen Apache-2.0, pero el repositorio porta el aviso de la licencia comunitaria Qwen 1.0 del profesor. Esa licencia impone condiciones a derivados del profesor: (1) el uso comercial a gran escala (más de 100 millones de usuarios activos mensuales o más de 20 millones de dólares de ingresos mensuales) debe mostrar el nombre del modelo de forma destacada en la interfaz; (2) los negocios de Model-as-a-Service o AI Work Assistant deben obtener una licencia separada de Qwen antes de cualquier uso comercial. Los pesos del profesor no se incluyen.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni limitaciones de contexto o idioma más allá de las del modelo base.
- Idiomas soportados: no disponibles.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que refleja su carácter incipiente y su falta de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/MOHDMUBASHIR/ULTRON-27B-S
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Profesor: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Repositorio de equipo (CS541): https://github.com/machackgo/CS541-ULTRON-Team-Research
- Guía de entrenamiento 27B: https://github.com/machackgo/CS541-ULTRON-Team-Research/blob/main/mubashir_27b/TRAINING_27B.md
- Código del método: https://github.com/machackgo/ULTRON-VERLX
- Colección ULTRON / VERL-X: https://huggingface.co/collections/MOHDMUBASHIR/ultron-verl-x-termination-aware-distillation
- Release relacionada D2-pilot: https://huggingface.co/MOHDMUBASHIR/ULTRON-27B-D2
- Release relacionada pilot runs: https://huggingface.co/MOHDMUBASHIR/ULTRON-Pilot-Models
