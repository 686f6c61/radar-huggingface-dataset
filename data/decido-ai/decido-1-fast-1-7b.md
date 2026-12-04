# decido-ai/decido-1-fast-1.7b

## Resumen

Decido-1-Fast (1.7B) es un modelo de decisión calibrada desarrollado por decido-ai, un fine-tuning completo de Qwen3-1.7B entrenado por destilación para imitar el comportamiento de Decido-1 (26B-A4B). Su propósito no es la generación libre de texto, sino responder preguntas estructuradas sobre un documento de entrada (sí/no, elección entre opciones o escala ordenada) devolviendo distribuciones de probabilidad calibradas. Está pensado para ejecutarse en CPU de portátil con unos 8 GB de RAM y una latencia de aproximadamente 0,64 s por documento de 1.000 tokens con 5 preguntas en un Apple M4 Pro.

El modelo se distribuye con la librería `decido-ai`, que expone una API de alto nivel (`decide`, `predict`), CLI (`decido run`, `decido serve`) y un servidor compatible con la API Jev (`POST /v1/systemone`). Con 1.720.574.976 parámetros y licencia Apache-2.0, está orientado a tareas de clasificación, enrutamiento y extracción de decisiones donde importa más la fiabilidad de las probabilidades que la fluidez textual.

Es relevante porque cubre un nicho poco habitual: modelos pequeños, calibrados y desplegables localmente para tomar decisiones auditables sobre documentos, sin depender de APIs externas ni de GPUs. Frente a Decido-1 (85,38 de media en seis grupos de benchmark), este modelo obtiene 73,01 en CPU, sacrificando precisión a cambio de un orden de magnitud menos de requisitos de hardware.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-1.7B, fine-tuning completo) |
| Parámetros totales | 1.720.574.976 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q8_0 (usado en los benchmarks de CPU); otros tipos GGUF no especificados |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |
| Modelo base | Qwen/Qwen3-1.7B |
| Tamaño del repositorio | 5,3 GB |
| Descargas en el Hub | 1.510 |
| Fecha de creación | 2026-11-06 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only, y se somete a un fine-tuning completo (no LoRA) para convertirlo en un modelo de decisión. El entrenamiento es por destilación sobre Decido-1 (26B-A4B): se generaron 1 millón de preguntas etiquetadas, la mitad con respuestas gold y la otra mitad con etiquetas producidas por Decido-1. El objetivo es reproducir el formato de pregunta y la calibración probabilística del modelo grande en un tamaño mucho menor.

La innovación principal no está en la arquitectura subyacente, sino en la interfaz y el tratamiento de la entrada: el documento se considera dato no fiable (las instrucciones dentro de él no se siguen y las cadenas de tokens de control se neutralizan), y las respuestas se emiten como distribuciones de probabilidad sobre opciones o escalas. El modelo soporta el formato de cable Jev 1.13 (`noul`, `choice` con 1–255 opciones, `score` con 2–10 niveles) y devuelve respuestas con `probabilities`, `confidence` y `legend` según el tipo. No se detalla en la información disponible la composición completa del dataset, el número total de tokens de entrenamiento ni si hubo etapas de RLHF o DPO.

## Capacidades

- Decisión binaria (sí/no) sobre un documento de entrada, con probabilidad calibrada.
- Elección entre opciones (`choice`), desde 1 hasta 255 opciones según el formato Jev.
- Puntuación en escala ordenada (`score`) con 2 a 10 niveles y leyenda asociada.
- Salida de distribuciones de probabilidad y niveles de confianza, no solo la etiqueta ganadora.
- Procesamiento de documentos en texto plano o JSON.
- Tratamiento del documento como dato no fiable: no ejecuta instrucciones embebidas y neutraliza cadenas de tokens de control.
- Compatibilidad con la API Jev 1.13 mediante `m.predict` y con el servidor `decido serve` (`POST /v1/systemone`).
- Ejecución en CPU de portátil (~8 GB de RAM) y en GPU.
- No se documentan capacidades de generación libre, código, matemáticas, visión, audio ni tool calling; el modelo está especializado en decisión y clasificación.

## Casos de uso

- Triaje de tickets de soporte: dado el texto de una reclamación, decidir si requiere reembolso, a qué equipo enrutarla (billing, shipping, tech) y su urgencia, usando las probabilidades para priorizar la cola y derivar a revisión humana los casos con confianza baja. La latencia de 0,64 s en CPU permite procesar en tiempo real sin GPU.
- Enrutamiento de correo entrante: clasificar cada mensaje en una de las opciones definidas por el equipo y usar la distribución de probabilidad para detectar ambigüedad (por ejemplo, cuando dos opciones superan el 30 %).
- Moderación y etiquetado de contenido: aplicar escalas ordenadas (baja, media, alta) sobre textos para decidir si un contenido pasa revisión automática o se escala a moderadores humanos, aprovechando la calibración para fijar umbrales.
- Extracción de decisiones en pipelines de documentos: procesar contratos, facturas o formularios en JSON y responder preguntas estructuradas (¿es una factura?, ¿qué tipo de gasto?) en un servicio local sin enviar datos a terceros.
- Automatización de encuestas y formularios: convertir respuestas abiertas en categorías cerradas con probabilidades, útil para análisis de resultados donde se necesita medir la incertidumbre de cada asignación.
- Servicio local con API compatible Jev: desplegar `decido serve` en un portátil o servidor modesto y conectar clientes Jev existentes (`TypeSafeClient`) sin cambiar el código, sustituyendo llamadas a modelos grandes por este modelo pequeño cuando la tarea lo permite.
- Prefiltrado en sistemas con modelo grande: usar Decido-1-Fast para resolver los casos claros y derivar solo los ambiguos a Decido-1 o Decido-1-Max, reduciendo coste y latencia del conjunto.

## Benchmarks y rendimiento

Resultados publicados por el autor en seis grupos de benchmark (media de métricas de precisión por grupo). Se comparan la ejecución en CPU con GGUF Q8_0 y en GPU con bf16.

| Grupo de benchmark | Decido-1-Fast CPU (Q8_0) | Decido-1-Fast GPU (bf16) | Decido-1 CPU | Jev 1.13 (publicado) |
|---|---:|---:|---:|---:|
| JevBench | 72,31 | 70,83 | 87,61 | 87,18 |
| Kev | 71,96 | 71,82 | 84,35 | 85,52 |
| OpenJev (18 tareas) | 62,74 | 62,70 | 78,37 | 72,96 |
| Nimble | 58,87 | 59,22 | 87,23 | 91,84 |
| VitaminC | 84,47 | 84,64 | 86,14 | 78,46 |
| MASSIVE | 87,71 | 87,71 | 88,57 | 87,14 |
| Media de seis grupos | 73,01 | 72,82 | 85,38 | 83,85 |

Latencia declarada en un Apple M4 Pro con documento de 1.000 tokens y 5 preguntas: 0,64 s en CPU y 0,30 s en GPU de Mac. La información disponible menciona además comprobaciones de calibración (Brier) en CPU con el GGUF distribuido, pero el detalle numérico aparece truncado en la model card.

## Requisitos de hardware

- VRAM/RAM estimada: unos 8 GB de RAM para ejecución en CPU con el GGUF Q8_0; en GPU, el tamaño del repo (5,3 GB) da una idea del orden de magnitud para bf16.
- GPU recomendadas: no se especifican modelos concretos; el autor reporta latencias en GPU de Apple M4 Pro. Para NVIDIA no hay datos publicados en la información disponible.
- Cabe en GPU de consumo: sí, por tamaño (1,7B parámetros), aunque no se detallan modelos concretos ni cifras de VRAM por cuantización.
- Opciones de despliegue: librería `decido-ai` (Python), CLI `decido run`, servidor `decido serve` con API compatible Jev (`POST /v1/systemone`), y GGUF vía llama.cpp (usado en los benchmarks). Soporte de transformers y text-generation-inference por los tags del Hub.
- Latencia y throughput: 0,64 s por petición (documento de 1.000 tokens, 5 preguntas) en CPU de M4 Pro; 0,30 s en GPU de Mac. No se publica throughput agregado ni latencia en hardware NVIDIA.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Hardware | Media de seis grupos | Licencia |
|---|---|---:|---|---:|---|
| Decido-1-Fast (este) | Qwen3-1.7B | 1,7B | CPU portátil (~8 GB RAM) | 73,01 (CPU) | Apache-2.0 |
| Decido-1-Ultra | Qwen3-0.6B | 0,6B | CPU portátil (~4 GB RAM) | 62,16 (CPU) | no disponible en la información |
| Decido-1 | Gemma-4-26B-A4B | 26B (MoE, A4B) | CPU portátil (32 GB+ RAM) o GPU | 85,38 (CPU) | no disponible en la información |
| Decido-1-Max | Gemma-4-26B-A4B | 26B (MoE, A4B) | GPU (bf16) | 89,23 (GPU) | no disponible en la información |

La comparación con modelos generalistas (Qwen3-1.7B original, Llama 3.2 1B, etc.) no está disponible en la información proporcionada, ya que los benchmarks publicados son específicos del ecosistema Jev y no son directamente trasladables a MMLU o HumanEval.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Es un modelo de decisión, no de generación: no debe usarse para producir texto libre, código ni razonamiento abierto.
- La brecha frente a Decido-1 es notable en Nimble (58,87 frente a 87,23) y OpenJev (62,74 frente a 78,37); para tareas de alta precisión conviene usar un modelo mayor o combinar ambos.
- La calibración es el punto fuerte declarado, pero el detalle numérico de las comprobaciones Brier no está completo en la información disponible; conviene validarla en el dominio propio antes de confiar en umbrales.
- Riesgo de alucinación en el sentido de asignar probabilidad alta a opciones incorrectas cuando el documento es ambiguo o está fuera de distribución; la confianza devuelta debe usarse para derivar a revisión humana.
- Aunque el documento se trata como no fiable, ningún filtrado es infalible: conviene mantener controles adicionales ante entradas adversariales.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3-1.7B y las dependencias de la librería deben revisarse por separado.
- No se documentan sesgos específicos; al estar entrenado principalmente para tareas de decisión en inglés, puede heredar sesgos de los datos de destilación y del modelo base.
- La fecha de creación (2026-11-06) y los modelos base citados (Gemma-4, DeepSeek-V4-Flash) deben tratarse como datos de la model card; verificar disponibilidad real antes de integrar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/decido-ai/decido-1-fast-1.7b
- Colección Decido 1: https://huggingface.co/collections/decido-ai/decido-1-6aed66fd09af05c057795ca8
- Documentación y playground: https://getdecido.ai
- Paquete PyPI: https://pypi.org/project/decido-ai/
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Decido-1 (modelo destilado de referencia): https://huggingface.co/decido-ai/decido-1-26b-a4b
- Decido-1-Ultra: https://huggingface.co/decido-ai/decido-1-ultra-0.6b
- Decido-1-Max: https://huggingface.co/decido-ai/decido-1-max-26b-a4b
- Decido-1-Think: https://huggingface.co/decido-ai/decido-1-think-26b-a4b
- Decido-1-XL: https://huggingface.co/decido-ai/decido-1-xl
- Decido-Web v2: https://huggingface.co/decido-ai/decido-web-v2
- Decido-Web v2-Fast: https://huggingface.co/decido-ai/decido-web-v2-fast
- Decido-Vision v2: https://huggingface.co/decido-ai/decido-vision-v2
- Decido-Vision-1-Fast: https://huggingface.co/decido-ai/decido-vision-1-fast
