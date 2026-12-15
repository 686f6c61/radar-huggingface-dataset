# decido-ai/decido-1-fast-1.7b

## Resumen

Decido-1-Fast (1.7B) es un modelo de decisión calibrada desarrollado por decido-ai, obtenido mediante fine-tuning completo de Qwen3-1.7B para imitar el comportamiento de Decido-1 (26B-A4B). Resuelve un problema concreto: dada una pregunta o documento, devolver decisiones estructuradas con probabilidades calibradas (preguntas sí/no, elección entre opciones o escalas ordenadas), en lugar de texto libre. Esto lo hace apto para pipelines de clasificación, enrutamiento y extracción de decisiones donde la incertidumbre debe ser cuantificable.

El modelo se distribuye con cuantización GGUF Q8_0 y está pensado para ejecutarse en CPU de portátil con unos 8 GB de RAM, con una latencia declarada de 0,64 s en CPU (Apple M4 Pro) y 0,30 s en GPU de Mac para un documento de 1.000 tokens y 5 preguntas. Su relevancia actual radica en que ofrece una alternativa ligera y local a modelos de razonamiento mucho mayores para tareas de decisión, manteniendo una API común con el resto de la familia Decido 1 y una licencia Apache-2.0 permisiva.

La información disponible está en inglés y procede de la model card del autor; no se han publicado detalles sobre la longitud de contexto, el proceso de entrenamiento completo ni la composición del dataset más allá de la destilación declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (fine-tuning completo de Qwen/Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 (~1,7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 (distribuido); bf16 en GPU; otras cuantizaciones GGUF no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only denso, y se ha sometido a un fine-tuning completo para imitar a Decido-1 (26B-A4B). Según la model card, la destilación se realizó sobre 1 millón de preguntas etiquetadas: la mitad con respuestas gold y la otra mitad con respuestas generadas por Decido-1. No se especifican el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación principal no está en la arquitectura sino en la formulación de la tarea: el modelo no genera texto libre, sino distribuciones de probabilidad sobre opciones predefinidas (sí/no, elección única o escala ordenada), con calibración explícita medida mediante Brier score y ECE. La model card indica además que el documento de entrada se trata como dato no confiable: las instrucciones contenidas en él no se siguen y las cadenas de tokens de control se neutralizan.

## Capacidades

- Generación de decisiones estructuradas con probabilidades calibradas: preguntas sí/no, elección entre opciones (1-255 opciones en formato Jev) y escalas ordenadas (2-10 niveles).
- Formato de pregunta flexible: texto plano para sí/no, diccionario con `options` (lista o mapa clave-descripción) o `scale` ordenada.
- Interfaz compatible con el formato de cable Jev 1.13 mediante `m.predict({"state": ..., "questions": ...})`, devolviendo respuestas estilo Jev (`noul`, `choice` con probabilidades y confianza, `score` con leyenda).
- Tratamiento de documentos en texto o JSON como datos no confiables, con neutralización de tokens de control.
- Ejecución local en CPU y GPU de Mac; también en GPU NVIDIA mediante llama.cpp CUDA.
- Servidor HTTP compatible con Jev (`POST /v1/systemone`) y CLI (`decido run`, `decido serve`).
- No se declaran capacidades de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket y devuelve la probabilidad de que sea una solicitud de reembolso, el equipo destinatario (billing, shipping, tech) y la urgencia en escala ordenada. Es adecuado porque la salida calibrada permite fijar umbrales de derivación automática y medir la confianza por decisión.
- Clasificación documental en pipelines de back office: con documentos de hasta 1.000 tokens y 5 preguntas, la latencia de 0,64 s en CPU permite procesar lotes en servidores sin GPU, integrándose en colas de trabajo o cron jobs.
- Verificación de solicitudes en atención al cliente: preguntas sí/no con probabilidad asociada (por ejemplo, "¿el cliente pide un reembolso?") permiten automatizar la primera capa de triaje y escalar solo los casos con confianza baja.
- Extracción de decisiones en formularios o contratos en JSON: el modelo acepta el documento como JSON y responde preguntas de elección o escala, útil para normalizar campos estructurados sin generar texto libre.
- Servicio local de decisiones para aplicaciones de escritorio: mediante `decido serve` y el cliente Jev, una aplicación puede consultar decisiones en `http://127.0.0.1:8080` sin depender de la nube, con unos 8 GB de RAM.
- Evaluación de calidad y calibración en entornos de investigación: al exponer probabilidades y confianza, el modelo sirve como línea base ligera para comparar métodos de calibración (Brier, ECE) frente a Jev 1.13 y Decido-1.
- Moderación o filtrado previo en CPU: preguntas sí/no sobre contenido de entrada permiten descartar o marcar casos antes de enviarlos a modelos mayores, reduciendo coste y latencia.

## Benchmarks y rendimiento

La model card publica resultados en seis grupos de benchmark de la comunidad de reproducción de Jev (JevBench, Kev, OpenJev con 18 tareas, Nimble, VitaminC y MASSIVE-en), con el mismo harness para todos los modelos. La puntuación es la métrica de tipo accuracy por grupo y después la media.

| Grupo de benchmark | Decido-1-Fast (1.7B), CPU (GGUF Q8_0) | Decido-1-Fast (1.7B), GPU (bf16) | Decido-1, CPU | Jev 1.13 (publicado) |
|---|---:|---:|---:|---:|
| JevBench | 72,31 | 70,83 | 87,61 | 87,18 |
| Kev | 71,96 | 71,82 | 84,35 | 85,52 |
| OpenJev (18 tareas) | 62,74 | 62,70 | 78,37 | 72,96 |
| Nimble | 58,87 | 59,22 | 87,23 | 91,84 |
| VitaminC | 84,47 | 84,64 | 86,14 | 78,46 |
| MASSIVE | 87,71 | 87,71 | 88,57 | 87,14 |
| **Media de los seis grupos** | **73,01** | **72,82** | **85,38** | **83,85** |

Nota de la model card: CPU corresponde a cinco grupos en CPU y OpenJev sobre el mismo GGUF mediante llama.cpp CUDA; una muestra de 300 por tarea en CPU-only coincide.

La model card menciona además una tabla de calibración (Brier score y ECE frente a Jev 1.13) para el check de JevBench en CPU con el GGUF distribuido, pero los valores numéricos de esa tabla no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada: unos 8 GB de RAM en CPU para el GGUF Q8_0; en GPU con bf16, el peso de 1,7B parámetros requiere aproximadamente 3,5-4 GB de VRAM más overhead de contexto.
- GPU recomendadas: no se especifican modelos concretos; la model card cita GPU de Mac (M4 Pro) y llama.cpp CUDA para NVIDIA. Por tamaño, cabe en RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, en cualquier GPU con 8 GB o más de VRAM en bf16; en cuantización Q8_0 GGUF puede ejecutarse en CPU sin GPU.
- Opciones de despliegue: paquete `decido-ai` (Python), CLI `decido run` y `decido serve` (API compatible con Jev en `POST /v1/systemone`), llama.cpp con GGUF, transformers con safetensors. La model card marca `inference: false` en metadatos, pero el uso previsto es mediante el paquete decido-ai.
- Latencia y throughput: 0,64 s en CPU y 0,30 s en GPU de Mac (M4 Pro) para un documento de 1.000 tokens y 5 preguntas. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | Puntuación seis grupos | Licencia | Ejecución |
|---|---|---|---|---|---|---|
| Decido-1-Fast (1.7B) | Qwen3-1.7B | 1,7B | No disponible | 73,01 (CPU) | Apache-2.0 | CPU (~8 GB RAM) · GPU |
| Decido-1 | Gemma-4-26B-A4B | 26B (A4B) | No disponible | 85,38 (CPU) | No disponible en la información | CPU (32 GB+ RAM) · GPU |
| Decido-1-Ultra | Qwen3-0.6B | 0,6B | No disponible | 62,16 (CPU) | No disponible en la información | CPU (~4 GB RAM) |
| Decido-1-Max | Gemma-4-26B-A4B | 26B (A4B) | No disponible | 89,23 (GPU) | No disponible en la información | Laptop (lento) · GPU bf16 |
| Jev 1.13 (referencia publicada) | No disponible | No disponible | No disponible | 83,85 | No disponible | No disponible |

Decido-1-Fast se sitúa entre Decido-1-Ultra (0,6B, 62,16) y Decido-1 (26B-A4B, 85,38), con una latencia de 0,64 s frente a 4,1 s de Decido-1 en CPU para el mismo escenario. La comparativa con modelos de propósito general de tamaño similar (por ejemplo, Qwen3-1.7B sin fine-tuning) no está disponible en la información proporcionada, ya que las métricas publicadas corresponden a tareas de decisión y no a benchmarks generales como MMLU o HumanEval.

## Limitaciones y advertencias

- El modelo está especializado en decisiones estructuradas; no está pensado para generación de texto libre, código, matemáticas ni razonamiento abierto, y no se han publicado resultados en benchmarks generales.
- Solo soporta inglés (en); el rendimiento en otros idiomas no está documentado.
- La longitud de contexto no está especificada; los ejemplos de latencia usan documentos de 1.000 tokens, por lo que no hay garantía de comportamiento con contextos mucho mayores.
- Riesgo de alucinación en el sentido de decisiones mal calibradas: aunque se publican métricas de calibración, los valores numéricos de Brier y ECE no están disponibles en la información, y la puntuación media en Nimble (58,87) es notablemente inferior a la de Decido-1 (87,23) y Jev 1.13 (91,84).
- Sesgos conocidos: no se documentan sesgos específicos; al ser un fine-tuning de Qwen3-1.7B sobre datos etiquetados por gold y por Decido-1, puede heredar sesgos de ambos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen3-1.7B tiene su propia licencia que conviene verificar antes de producción.
- Caveat de producción: la model card marca `inference: false` en los metadatos de Hugging Face; el uso previsto es a través del paquete `decido-ai` o llama.cpp, no mediante `transformers` estándar.
- El servidor HTTP requiere instalar `decido-ai[server]` para las peticiones comprimidas del SDK de Jev.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/decido-ai/decido-1-fast-1.7b
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Decido-1 (26B-A4B): https://huggingface.co/decido-ai/decido-1-26b-a4b
- Decido-1-Ultra (0.6B): https://huggingface.co/decido-ai/decido-1-ultra-0.6b
- Decido-1-Max: https://huggingface.co/decido-ai/decido-1-max-26b-a4b
- Decido-1-Think: https://huggingface.co/decido-ai/decido-1-think-26b-a4b
- Decido-1-XL: https://huggingface.co/decido-ai/decido-1-xl
- Decido-Web 3: https://huggingface.co/decido-ai/decido-web-3
- Decido-Web 3 Fast: https://huggingface.co/decido-ai/decido-web-3-fast
- Decido-Vision v2: https://huggingface.co/decido-ai/decido-vision-v2
- Decido-Vision-1-Fast: https://huggingface.co/decido-ai/decido-vision-1-fast
- Colección Decido 1: https://huggingface.co/collections/decido-ai/decido-1-6aed66fd09af05c057795ca8
- Documentación y playground: https://getdecido.ai
- Paquete PyPI: https://pypi.org/project/decido-ai/
