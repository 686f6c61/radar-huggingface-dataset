# happyalex12/OpenSkydive-2B-Grounding-v3-Q4_K-GGUF

## Resumen

OpenSkydive-2B-Grounding-v3 (Q4_K GGUF) es una versión cuantizada de un modelo vision-language compacto de 2.2B parámetros, derivado mediante fine-tuning con LoRA de Qwen/Qwen3.5-2B y publicado por el usuario happyalex12. Su propósito es resolver una tarea concreta de automatización de escritorio: el GUI grounding o localización de elementos de interfaz a partir de una captura de pantalla y un objetivo en lenguaje natural, emitiendo además acciones de ratón compatibles con el protocolo OpenSkydive.

El modelo combina un codificador de visión en BF16 (671.4 MB) con un decodificador lingüístico cuantizado Q4_K_S (1,071.4 MB, 1.881.825.088 parámetros de pesos completos según los metadatos del Hub), lo que da un total de aproximadamente 1.8 GB en el repositorio. Parte de la familia Qwen3.5, que emplea 18 de sus 24 capas con GatedDeltaNet (SSM lineal), y hereda de ella el formato de instrucción con `[IMAGE]` previo al texto y coordenadas normalizadas en el rango [0, 1000].

La relevancia de esta release reside en el compromiso tamaño-rendimiento: según la model card, es 3,4 veces más pequeña que OpenSkydive-9B-v0.2-Q4_K (5.97 GB) y más de 10 veces más rápida en CPU, manteniendo una tasa de acierto exacto de caja de interfaz del 73,3% al 76,7% sobre 30 capturas de ScreenSpot_v2 no vistas. Está pensada para agentes de computer use que necesitan inferencia local en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con 18/24 capas GatedDeltaNet (SSM lineal) y codificador de visión (ViT) con merger; fine-tuning LoRA sobre Qwen/Qwen3.5-2B |
| Parametros totales | 1.881.825.088 (pesos completos según metadatos del Hub); ~2.2B nominales según la model card |
| Parametros activos | No disponible (no es un MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_S (4,508 BPW) para el LLM; BF16 para el proyector de visión (mmproj) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) y safetensors para el adaptador LoRA standalone |

Tamaños de fichero: `OpenSkydive-2B-Grounding-v3-Q4_K.gguf` (1.071,4 MB), `mmproj-OpenSkydive-2B-Grounding-v3-BF16.gguf` (671,4 MB) y `adapter/distill-2b-v3-adapter.safetensors` (76,4 MB, LoRA r=16, alpha=32, 212 capas, más 222 filas de acción/CoT enlazadas).

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-2B, cuyo decodificador híbrido integra capas GatedDeltaNet (SSM lineal) en 18 de sus 24 capas. El proceso de adaptación consistió en un fine-tuning LoRA que fusiona un adaptador en el LLM y aplica LoRA sobre los 6 bloques superiores del ViT (capas 18..23) y el merger del codificador de visión. La model card indica que se mantuvieron 222 filas de acción/CoT enlazadas entre pesos para mantener la coherencia del formato de salida.

Los datos de entrenamiento declarados en los metadatos son HongxinLi/ScreenSpot_v2, agentsea/wave-ui-25k y showlab/ShowUI-desktop, conjuntos orientados a grounding de interfaces de escritorio y web. El entrenamiento se realizó en una Tesla T4 de Colab (el repositorio incluye el script completo) y se exportó a GGUF mediante un proceso reproducible solo con CPU. La prompt de inferencia es compacta (unos 45 tokens tras la imagen), muy distinta de los 1.029 tokens de system prompt previos a la imagen de OpenSkydive-9B, para preservar el grounding espacial nativo del modelo base y evitar la degradación de instrucciones propia del SSM.

La salida sigue el formato OpenSkydive: etiquetas think con las coordenadas del objetivo T [x, y] y del cursor C [x, y] en [0, 1000], seguidas de etiquetas action con un vector `dx dy wheel` en espacio motor 1280x720 y 6 grupos de teclas separados por el token action_sep. Según la model card, el error mediano de T es de 7,4 px y el de C de 1,6 px; el error aritmético medio del LLM al calcular el delta es de 36,9 px, por lo que el wrapper incluido deriva el delta exacto `(tx - cx) * 1.28, (ty - cy) * 0.72`.

## Capacidades

- Localización de elementos de interfaz (GUI grounding) en capturas de escritorio y web, devolviendo el centro del objetivo y la posición del cursor en coordenadas normalizadas 0-1000.
- Emisión de acciones motoras en espacio 1280x720: movimiento del puntero, clic izquierdo (LB) y espera/mantener (vector `0 0 0`).
- Razonamiento en modo think antes de la acción, con coordenadas explícitas del objetivo y del cursor.
- Cumplimiento estricto del protocolo OpenSkydive: 100% de sintaxis válida en las 30 capturas de evaluación según la model card.
- Distinción entre intención de clic y de solo movimiento (30/30 en la evaluación reportada).
- Capacidad multimodal de entrada imagen más instrucción de texto.
- Soporte de inferencia mediante `llama-mtmd-cli` de llama.cpp con proyector mmproj.
- No cubre: clic derecho (RB), doble clic, arrastre, rueda de desplazamiento, escritura por teclado ni atajos, según advierte explícitamente la model card para esta versión v3.

## Casos de uso

- Automatización de escritorio local para agentes de computer use: el modelo recibe una captura y un objetivo en lenguaje natural, y devuelve coordenadas y acción de ratón en 1280x720 consumibles por un driver de entrada. Su tamaño de 1,8 GB permite ejecutarlo en equipos sin GPU dedicada.
- Asistentes de accesibilidad y navegación por voz o texto: convertir instrucciones como "pulsa Guardar" en un movimiento de cursor y clic sobre el botón correspondiente, con la ventaja de que el modelo localiza tanto el objetivo como el cursor visible.
- Pruebas E2E ligeras de aplicaciones: integrar el modelo en scripts de QA que localicen controles en capturas de pantalla y validen su posición, reduciendo el mantenimiento de selectores frágiles.
- Enrutado de acciones en pipelines de RPA: un orquestador descompone una tarea en objetivos atómicos y delega en este modelo la localización de cada control; su latencia en CPU (más de 10 veces menor que la variante de 9B según la model card) lo hace apto para bucles de decisión frecuentes.
- Investigación en grounding de UI: el adaptador LoRA standalone (r=16, alpha=32) y los scripts de entrenamiento en Colab permiten reproducir y extender el fine-tuning sobre el conjunto de datos ScreenSpot_v2 y afines.
- Despliegue en dispositivos de borde: al requerir solo ~1,8 GB en formato GGUF con proyector BF16, cabe en placas con poca memoria y sin acelerador gráfico, útil para demos de agentes en entornos aislados.

## Benchmarks y rendimiento

Evaluación sobre 30 capturas de ScreenSpot_v2 de escritorio y web, no vistas y disjuntas a nivel de fichero, con posiciones iniciales de cursor idénticas (distancia inicial media de 543,7 px en espacio 1280x720):

| Metrica | Baseline Qwen3.5-2B | v1 (160 muestras) | v2 (1.344 muestras) | v3 accion bruta | v3 delta exacto T-C |
|---|---:|---:|---:|---:|---:|
| Sintaxis OpenSkydive valida | 0/30 (0%) | 30/30 (100%) | 30/30 (100%) | 30/30 (100%) | 30/30 (100%) |
| Coincidencia de intencion clic vs solo movimiento | 0/30 (0%) | 30/30 (100%) | 30/30 (100%) | 30/30 (100%) | 30/30 (100%) |
| Movimiento hacia el objetivo (closer) | 0/30 (0%) | 17/30 (56,7%) | 12/30 (40,0%) | 30/30 (100%) | 30/30 (100%) |
| Acierto exacto de caja (bbox hit) | No disponible | No disponible | No disponible | 73,3% | 76,7% |
| Error medio (px) | No disponible | No disponible | No disponible | 75,8 | 40,8 |

Datos adicionales de la model card: error mediano de 7,4 px para T y 1,6 px para C; error aritmético medio del LLM de 36,9 px; la fila "Within 100 px de la acción objetivo" aparece truncada en la información disponible y no puede completarse. El fichero `results/distill-2b-v3-metrics.json` contiene el historial completo de entrenamiento e inferencia. No se han publicado resultados de MMLU, HumanEval ni GSM8K, que no aplican al propósito de grounding.

## Requisitos de hardware

- VRAM estimada: el LLM Q4_K_S ocupa 1.071,4 MB y el proyector BF16 671,4 MB, por lo que la inferencia completa requiere del orden de 2 GB de memoria más la caché KV; en CPU pura funciona con RAM convencional.
- GPU recomendadas: no hay recomendaciones específicas en la información; por tamaño, el modelo cabe holgadamente en GPUs consumer como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090, así como en A100/H100 para despliegues multipetición.
- Cabe en GPU consumer, incluido hardware de 6-8 GB de VRAM al ser el peso total inferior a 2 GB; la versión de referencia fue entrenada y evaluada en una Tesla T4.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli` con `--mmproj`), scripts `scripts/run_2b_v3_gguf.py` como wrapper con parser estricto; los tags indican `endpoints_compatible` y soporte de conversación en el Hub.
- Latencia y throughput: la model card afirma más de 10 veces más rápido en CPU que OpenSkydive-9B-v0.2-Q4_K; no se publican valores absolutos de tokens por segundo ni latencia por captura. Ejemplo de parámetros de ejecución: `--image-max-tokens 400`, `--temp 0`, `-n 48`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento grounding | Licencia | Despliegue |
|---|---|---|---|---|---|
| OpenSkydive-2B-Grounding-v3-Q4_K (este) | ~2,2B nominales (1,88 mil millones de pesos) | No disponible | 73,3%-76,7% bbox hit en 30 capturas ScreenSpot_v2 | apache-2.0 | GGUF llama.cpp, ~1,8 GB |
| OpenSkydive-9B-v0.2-Q4_K-GGUF | No disponible (5,97 GB en GGUF) | No disponible | No disponible en la información | No disponible | GGUF llama.cpp |
| Qwen/Qwen3.5-2B (base) | ~2B | No disponible | 0/30 en sintaxis y en movimiento hacia el objetivo | No disponible | Formatos de la familia Qwen3.5 |

No se dispone de datos de otros modelos de grounding comparables en la información proporcionada.

## Limitaciones y advertencias

- Cobertura de acciones limitada en v3: solo movimiento de puntero, clic izquierdo (LB) y espera/mantener. Clic derecho, doble clic, arrastre, rueda y entrada de teclado o atajos no están soportados.
- Formato de prompt incompatible con OpenSkydive-9B: requiere una instrucción compacta de ~45 tokens posterior a la imagen; el system prompt de 1.029 tokens previo a la imagen de la versión 9B degrada SSM y no debe usarse.
- Solo emite JSON de acciones: los scripts de inferencia no capturan pantallas ni controlan ratón o teclado; el usuario debe implementar el driver de entrada y el bucle de captura.
- Riesgo de alucinación en aritmética de coordenadas: la model card reporta un error aritmético medio de 36,9 px al calcular el delta mentalmente, mitigado hasta 40,8 px de error medio con el extractor delta exacto T-C.
- Idiomas soportados no disponibles en los metadatos; no hay información sobre sesgos ni evaluación multilingüe.
- Benchmark pequeño: la evaluación se limita a 30 capturas, lo que no permite extraer conclusiones estadísticas firmes sobre rendimiento en producción ni sobre distribuciones de interfaz distintas a ScreenSpot_v2.
- Licencia Apache 2.0: permite uso comercial, pero el modelo es un derivado de Qwen/Qwen3.5-2B y conviene verificar las condiciones de la licencia del modelo base.
- Repositorio con 0 descargas y 1 like en el momento de la consulta, con creación y actualización el 2026-12-31: es una release preliminar (la propia model card la califica de preview) sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/happyalex12/OpenSkydive-2B-Grounding-v3-Q4_K-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- OpenSkydive-9B-preview: https://huggingface.co/approximatelabs/OpenSkydive-9B-preview
- OpenSkydive-9B-v0.2-Q4_K-GGUF: https://huggingface.co/happyalex12/OpenSkydive-9B-v0.2-Q4_K-GGUF
- Dataset ScreenSpot_v2: https://huggingface.co/datasets/HongxinLi/ScreenSpot_v2
- Dataset wave-ui-25k: https://huggingface.co/datasets/agentsea/wave-ui-25k
- Dataset ShowUI-desktop: https://huggingface.co/datasets/showlab/ShowUI-desktop
