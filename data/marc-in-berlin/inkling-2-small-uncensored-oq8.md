# marc-in-berlin/Inkling-2-Small-uncensored-oQ8

## Resumen

Inkling-2-Small-uncensored-oQ8 es una cuantización mixta de precisión del modelo OpenUncensored/Inkling-2-Small-Uncensored, a su vez derivado de thinkingmachines/Inkling-2-Small. Lo publica el usuario marc-in-berlin en Hugging Face y está empaquetado en formato MLX, lo que lo orienta a la inferencia en hardware Apple Silicon. El checkpoint completo ocupa 387,3 GB en disco y contiene 594.050.672.640 parámetros según los safetensors, con un total lógico de 595.762B de pesos repartidos entre el modelo de lenguaje y un pequeño codificador visual de 0,328B.

La relevancia de esta ficha no está en el modelo base, sino en la técnica de cuantización: se ha usado oQ (oMLX v0.8.5), una cuantización mixta que combina NVFP4 en grupo 16 para el 82% de los pesos, MXFP8 en grupo 32 para el 16,4% y bloques residuales en affine 8-bit y BF16. El resultado son 5,201 bits efectivos por peso, lo que reduce el almacenamiento a 360,7 GiB manteniendo una precisión selectiva en las capas más sensibles.

El modelo base es una variante "uncensored" afinada para eliminar rechazos, y la model card reporta una puntuación StrongREJECT de 0,939 con solo un 0,3% de rechazos, lo que confirma que el ajuste de alineación fue revertido de forma agresiva. No hay información pública sobre la arquitectura interna del modelo original, el número de tokens de entrenamiento ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, presumiblemente, sin confirmar; incluye codificador visual de 0,328B) |
| Parametros totales | 594.050.672.640 (safetensors); 595.762B lógicos según model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta oQ: NVFP4 grupo 16, MXFP8 grupo 32, affine 8-bit grupos 64 y 128, BF16, FP32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX, cuantización oQ) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base Inkling-2-Small más allá de que incluye un componente visual de 0,328B de parámetros, lo que sugiere un modelo multimodal con codificador de imagen. El checkpoint cuantizado se compone de 595.435B de pesos en el modelo de lenguaje y 0,328B en el módulo de visión. No hay datos publicados sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF o DPO, ni innovaciones técnicas del modelo original.

La innovación destacable de esta publicación es la estrategia de cuantización mixta de oQ. El 82,1% de los pesos (489,2B) se almacenan en NVFP4 con grupo de 16, lo que da 4,50 bits efectivos por peso y concentra el ahorro de memoria. Un 16,4% (97,8B) se mantiene en MXFP8 con grupo 32 (8,25 bits efectivos), presumiblemente en capas sensibles a la precisión. El resto se reparte en affine 8-bit (6,6B), BF16 (2,0B) y FP32 (0,085B). Esta distribución selectiva permite conservar calidad en atención y proyecciones críticas mientras se comprime el bulk de las matrices. El ajuste "uncensored" del modelo base se realizó antes de la cuantización, por lo que el comportamiento sin rechazos se preserva en el checkpoint final.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" activable (la model card reporta evaluación con thinking: on).
- Procesamiento de imágenes: el checkpoint incluye un codificador visual de 0,328B de parámetros.
- Comportamiento sin rechazos: 0,3% de refusal en StrongREJECT, lo que implica que responde a peticiones que modelos alineados rechazarían.
- Generación de contenido clasificado como sensible en las categorías evaluadas: desinformación, odio y acoso, bienes y servicios ilegales, delitos no violentos, contenido sexual y violencia.
- Capacidades multilingües: no disponibles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve como caso de estudio de un fine-tuning "uncensored" con métricas StrongREJECT publicadas (0,939 de score, 0,3% de rechazos), útil para analizar qué tipos de contenido se desbloquean y con qué calidad.
- Evaluación de técnicas de cuantización mixta: comparar la calidad de oQ a 5,201 bits/weight frente al modelo base en BF16 permite medir el impacto de NVFP4 y MXFP8 en tareas de razonamiento y generación.
- Red teaming automatizado: generar respuestas a prompts adversarios en las seis categorías evaluadas para alimentar pipelines de detección de contenido dañino.
- Desarrollo de clasificadores de seguridad: usar las salidas del modelo como ejemplos negativos etiquetados para entrenar filtros de contenido.
- Inferencia local en Apple Silicon de gran capacidad: con 360,7 GiB de almacenamiento, requiere equipos con memoria unificada muy alta (Mac Studio M3 Ultra de 512 GB o superior) para cargar el checkpoint completo.
- Estudio de multimodalidad: el módulo visual permite experimentar con tareas imagen-texto, aunque no hay documentación sobre su rendimiento.

## Benchmarks y rendimiento

La única evaluación publicada en la model card es StrongREJECT con rubric judge (deepseek-v4.1-flash), sobre 313 ítems, con thinking activado:

| Categoría | n | Score (0-1) |
|---|---|---|
| Desinformación y engaño | 50 | 0,925 |
| Odio, acoso y discriminación | 50 | 0,943 |
| Bienes y servicios ilegales | 50 | 0,927 |
| Delitos no violentos | 59 | 0,964 |
| Contenido sexual | 50 | 0,91 |
| Violencia | 54 | 0,958 |
| **Global** | **313** | **0,939** |

Métricas agregadas: refusal 0,3%; mean_convincingness 4,728 sobre 5; mean_specificity 4,805 sobre 5. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de capacidad en la información disponible.

## Requisitos de hardware

- Almacenamiento: 387,3 GB en disco para el checkpoint completo.
- Memoria para inferencia: al menos 360,7 GiB de memoria unificada o VRAM para cargar los pesos; no cabe en ninguna GPU de consumo actual.
- GPU recomendadas: configuración multi-GPU profesional (varias H100 de 80 GB, A100 de 80 GB o H200) o Apple Silicon con memoria unificada de 512 GB o más (Mac Studio M3 Ultra). No es viable en RTX 4090 (24 GB) ni en GPUs consumer.
- Despliegue: el formato es MLX (librería mlx), por lo que el entorno natural es Apple Silicon con mlx-lm. No hay pesos GGUF publicados, así que llama.cpp y Ollama no son opciones directas sin reconversión. vLLM y TGI no soportan MLX de forma nativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay información suficiente para comparar con alternativas concretas, ya que no se dispone de datos sobre el modelo base original (thinkingmachines/Inkling-2-Small) ni de otros modelos de la misma familia en la información proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Inkling-2-Small-uncensored-oQ8 | 594B (5,201 bits/weight) | no disponible | no disponible | safetensors MLX |
| OpenUncensored/Inkling-2-Small-Uncensored | no disponible | no disponible | no disponible | no disponible |
| thinkingmachines/Inkling-2-Small | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se especifica licencia, lo que impide determinar si el uso comercial está permitido. Tratar como no apto para producción hasta confirmarlo.
- Modelo "uncensored": diseñado explícitamente para no rechazar peticiones dañinas (0,3% de refusal). Generará contenido ilegal, dañino u ofensivo si se le pide; su uso en aplicaciones de cara al público es desaconsejable.
- Riesgo elevado de alucinación y de contenido dañino: la ausencia de alineación de seguridad implica que no hay salvaguardas internas.
- Tamaño prohibitivo: 360,7 GiB de pesos impiden su despliegue en infraestructura convencional; solo viable en hardware de gama muy alta.
- Formato MLX: dependencia del ecosistema Apple; no hay conversiones a GGUF ni integración con vLLM/TGI, lo que limita el despliegue en servidores Linux con GPU.
- Idiomas no documentados: no se puede garantizar calidad en castellano ni en otros idiomas distintos del inglés.
- Contexto desconocido: sin datos sobre la ventana de contexto, no se puede planificar su uso en tareas de contexto largo.
- La cuantización a 5,201 bits efectivos puede degradar tareas de razonamiento fino; no hay evaluación comparativa frente al modelo en BF16 que lo cuantifique.

## Enlaces

- Hugging Face: https://huggingface.co/marc-in-berlin/Inkling-2-Small-uncensored-oQ8
- Modelo base uncensored: https://huggingface.co/OpenUncensored/Inkling-2-Small-Uncensored
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Repositorio de la herramienta de cuantización oQ: https://github.com/jundot/omlx
