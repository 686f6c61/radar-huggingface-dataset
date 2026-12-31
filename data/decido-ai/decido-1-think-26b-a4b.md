# decido-ai/decido-1-think-26b-a4b

## Resumen
Decido-1-Think (26B-A4B) es un modelo de decisión de la familia Decido-1, desarrollado por decido-ai y construido como fine-tuning de google/gemma-4-26B-A4B-it. En lugar de un chat generativo convencional, el modelo produce distribuciones de probabilidad calibradas sobre preguntas cerradas: respuestas de sí/no, elección entre opciones y escalas ordenadas. Está entrenado para razonar paso a paso antes de emitir la etiqueta, hasta 1.024 tokens en decodificación greedy, y después responder con la distribución calibrada.

Con una puntuación agregada de 88,71 en las seis grupos de benchmark de la comunidad Jev (IC 95 %: 87,69-89,73), supera a Decido-1 (85,90) y a Jev 1.13 (83,85) en el mismo harness de GPU. Es relevante porque ofrece una alternativa local, con licencia Apache-2.0 y despliegue desde CPU de portátil hasta GPU, para tareas de clasificación y enrutado donde la calibración probabilística importa más que el texto libre.

El modelo se distribuye con pesos safetensors y GGUF, e incluye soporte para transformers, llama.cpp y un servidor HTTP compatible con la API de Jev.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Gemma-4-26B-A4B), fine-tune con razonamiento y cabecera de decisión calibrada |
| Parametros totales | 26B (según nombre del modelo y model card) |
| Parametros activos | 4B (según denominación A4B de la familia Decido 1) |
| Longitud de contexto | No disponible (la model card no especifica ventana; se cita un documento de 1k tokens en las pruebas de latencia) |
| Tipos de cuantizacion | GGUF (disponible en el repo); cuantizaciones concretas no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento
Decido-1-Think parte de google/gemma-4-26B-A4B-it, un modelo MoE con 26B parámetros totales y 4B activos por token. decido-ai lo afina como modelo de decisión: la salida no es texto abierto sino una distribución de probabilidad sobre etiquetas cerradas. La model card indica que el modelo razona en modo think (etiquetas think) hasta 1.024 tokens en decodificación greedy antes de responder con la distribución calibrada.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO o métodos de calibración) no están disponibles en la model card. La familia Decido 1 se evalúa con seis grupos de benchmark congelados de la comunidad de reproducción abierta de Jev (JevBench, Kev, OpenJev text tasks, Nimble, VitaminC, MASSIVE-en), lo que indica entrenamiento orientado a la calibración (Brier score y ECE) y a formatos de pregunta structurados: noul (sí/no), choice (1-255 opciones) y score (2-10 niveles).

## Capacidades
- Clasificación y decisión con salida probabilística calibrada (sí/no, elección única, escala ordenada).
- Razonamiento paso a paso en modo think antes de responder (hasta 1.024 tokens, greedy).
- Formato de pregunta multiplataforma: `"text"`, `{"q", "options"}` (lista u objeto), `{"q", "scale"}` y formato wire Jev (`noul`, `choice`, `score`).
- Tratamiento del documento como datos no confiables: neutraliza instrucciones incrustadas y cadenas de tokens de control.
- Soporte de múltiples preguntas simultáneas sobre el mismo documento (por ejemplo, 5 preguntas sobre un documento de 1k tokens).
- Interfaz de línea de comandos (`decido run`), servidor HTTP (`decido serve`) y cliente compatible con Jev (`TypeSafeClient`).
- Despliegue local con `pip install decido-ai` en macOS (Apple Silicon), Linux y Windows.
- Capacidad image-text-to-text declarada en los metadatos del pipeline.

## Casos de uso
- Enrutado de tickets de atención al cliente: el modelo evalúa un ticket y devuelve simultáneamente si requiere reembolso, qué equipo debe gestionarlo y su urgencia, con probabilidades calibradas que permiten fijar umbrales de derivación automática.
- Moderación y compliance: clasificación de documentos con escalas ordenadas (por ejemplo, nivel de riesgo de 2 a 10 niveles) donde la calibración ECE permite decidir revisiones humanas por bandas de confianza.
- Evaluación de formularios y encuestas: conversión de texto libre en respuestas estructuradas a preguntas cerradas con confianza explícita.
- Agentes de navegación y automatización: selección del siguiente paso de un agente eligiendo entre 1 y 255 opciones con distribución de probabilidad, como alternativa ligera a un LLM generativo en pipelines de agentes.
- Análisis de documentos en lotes: procesamiento de contratos, informes o correos con múltiples preguntas por documento, usando el pipeline y la CLI para ejecución local.
- Sistemas de enrutado con API compatible con Jev: sustitución de Jev 1.13 en clientes existentes cambiando la `base_url` a un servidor propio, con mayor precisión media (88,71 frente a 83,85).
- Investigación sobre calibración: evaluación reproducible con seis benchmarks congelados (JevBench, Kev, OpenJev, Nimble, VitaminC, MASSIVE-en) y métricas Brier/ECE.

## Benchmarks y rendimiento
Tabla de resultados publicados en la model card (GPU, mismo harness, métrica de precisión por grupo y media):

| Grupo de benchmark | Decido-1-Think, GPU | Decido-1, GPU | Jev 1.13 (publicado) |
|---|---:|---:|---:|
| JevBench | 94,33 | 88,17 | 87,18 |
| Kev | 85,63 | 84,46 | 85,52 |
| OpenJev (18 tareas) | 83,63 | 78,39 | 72,96 |
| Nimble | 92,55 | 88,65 | 91,84 |
| VitaminC | 86,98 | 87,15 | 78,46 |
| MASSIVE | 89,14 | 88,57 | 87,14 |
| **Media de los seis grupos** | **88,71** | **85,90** | **83,85** |

Calibración (GPU; ✓ indica igual o mejor que Jev):

| Comprobación (GPU) | Brier (menor mejor) | Jev 1.13 | ECE | Jev 1.13 |
|---|---:|---:|---:|---:|
| JevBench | 0,098 ✓ | 0,181 | 0,031 ✓ | 0,032 |

La model card no publica el resto de las comprobaciones de calibración. No hay otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible en la model card. El repo ocupa 80,5 GB en safetensors; el modelo base es un MoE de 26B totales y 4B activos, por lo que un despliegue en bf16 requiere almacenar los 26B. La model card menciona "bf16 weights for your own GPU serving" para la variante Max de la misma arquitectura.
- GPU recomendadas: no se especifican modelos concretos. La model card indica "laptop (slow) · GPU" para esta variante, y latencia medida en un Apple M4 Pro.
- Consumer GPU: cabe en CPU de portátil con 32 GB o más de RAM (la variante Decido-1 sin razonamiento se describe como "laptop CPU (32 GB+ RAM)") y en GPU de portátil como el Apple M4 Pro. No se confirma compatibilidad con GPUs de consumo NVIDIA concretas.
- Opciones de despliegue: transformers, llama.cpp (GGUF), CLI `decido run`, servidor HTTP `decido serve` (API compatible con Jev, `POST /v1/systemone`) y cliente Python `decido-ai`. Para el servidor con peticiones comprimidas, instalar `decido-ai[server]`.
- Latencia y throughput estimados: en M4 Pro, Decido-1-Think tarda aproximadamente 19 s por pregunta en CPU y 10 s por pregunta en GPU Mac (documento de 1k tokens, 5 preguntas). Decido-1 (sin razonamiento) tarda 4,1 s en CPU y 1,1 s en GPU Mac con el mismo escenario. Decido-1-Max tarda ~28 s / ~11 s por pregunta.

## Comparativa con modelos similares
| Modelo | Base | Tamaño | Puntuación seis grupos | Latencia (M4 Pro, CPU · GPU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Decido-1-Think (este) | Gemma-4-26B-A4B | 26B MoE, 4B activos | 88,71 (GPU) | ~19 s · ~10 s / pregunta | Apache-2.0 | Hugging Face + decido-ai |
| Decido-1 | Gemma-4-26B-A4B | 26B MoE, 4B activos | 85,38 (CPU) | 4,1 s · 1,1 s (5 preguntas) | Apache-2.0 | Hugging Face + decido-ai |
| Decido-1-Max | Gemma-4-26B-A4B | 26B MoE, 4B activos | 89,23 (GPU) | ~28 s · ~11 s / pregunta | Apache-2.0 | Hugging Face + decido-ai |
| Jev 1.13 | No disponible | No disponible | 83,85 (publicado) | No disponible | No disponible | API del producto Jev |
| Decido-1-Fast | Qwen3-1.7B | 1,7B | 73,01 (CPU) | 0,64 s · 0,30 s (5 preguntas) | No disponible | Hugging Face |

Decido-1-Think ocupa el segundo puesto de precisión de la familia, entre Decido-1 y Decido-1-Max, a costa de una latencia notablemente mayor que Decido-1 por el razonamiento previo.

## Limitaciones y advertencias
- El modelo está entrenado y evaluado en inglés (`language: en`); el rendimiento en castellano u otros idiomas no está documentado.
- La latencia es alta en comparación con la familia Decido sin razonamiento (~19 s frente a 4,1 s por pregunta en CPU M4 Pro); no es apto para flujos interactivos de baja latencia en CPU.
- La información sobre sesgos, riesgo de alucinación en el modo de razonamiento y comportamiento fuera de distribución no está disponible en la model card.
- El campo `inference: false` en los metadatos indica que la model card no habilita el widget de inferencia de Hugging Face; el uso requiere la librería `decido-ai`, transformers o llama.cpp, no el pipeline estándar de chat.
- El recuento de parámetros no está verificado por Hugging Face ("Alcance del recuento de parámetros sin verificar"); no debe inferirse VRAM a partir del tamaño de los pesos.
- Licencia Apache-2.0, sin restricciones comerciales aportadas por el autor; dado que el modelo base es Gemma-4, conviene verificar la compatibilidad de licencias de Gemma con casos de uso comerciales concretos.
- El documento de entrada se trata como datos no confiables: si el caso de uso exige seguir instrucciones dentro del texto, el modelo las ignorará por diseño.
- Solo se publican cinco de los seis grupos en la imagen de calibración; el resto no está disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/decido-ai/decido-1-think-26b-a4b
- Colección Decido 1: https://huggingface.co/collections/decido-ai/decido-1-6aed66fd09af05c057795ca8
- Documentación y playground: https://getdecido.ai
- Paquete Python: https://pypi.org/project/decido-ai/
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Decido-1: https://huggingface.co/decido-ai/decido-1-26b-a4b
- Decido-1-Max: https://huggingface.co/decido-ai/decido-1-max-26b-a4b
- Decido-1-Fast: https://huggingface.co/decido-ai/decido-1-fast-1.7b
- Decido-1-Ultra: https://huggingface.co/decido-ai/decido-1-ultra-0.6b
- Decido-Web 3: https://huggingface.co/decido-ai/decido-web-3
- Decido-Web 3 Fast: https://huggingface.co/decido-ai/decido-web-3-fast
- Decido-Vision v2: https://huggingface.co/decido-ai/decido-vision-v2
- Decido-Vision-1-Fast: https://huggingface.co/decido-ai/decido-vision-1-fast
