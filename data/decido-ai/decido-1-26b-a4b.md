# decido-ai/decido-1-26b-a4b

## Resumen

Decido-1 (26B-A4B) es un modelo de decisión calibrada desarrollado por decido-ai, obtenido mediante un ajuste fino con LoRA fusionado sobre google/gemma-4-26B-A4B-it. Su propósito no es generar texto libre, sino responder preguntas estructuradas sobre un documento (sí/no, elección única u ordenación en escala) devolviendo una distribución de probabilidad por cada opción. Es relevante porque traslada la tarea de clasificación y enrutamiento a un formato reproducible y determinista, ejecutable en la CPU de un portátil.

El modelo combina arquitectura Mixture-of-Experts (26B parámetros totales, aproximadamente 4B activos por token) con una capa de calibración específica de la tarea. En los seis grupos de benchmark usados por la comunidad que reproduce Jev 1.13, el archivo GGUF de 8 bits para CPU obtiene 85,38 frente a los 83,85 publicados por Jev 1.13, con resultados bit a bit deterministas.

La ficha cubre el modelo base, sus variantes de la familia Decido 1 y el despliegue mediante la librería `decido-ai`, la CLI y un servidor HTTP compatible con la API de Jev.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre Gemma-4-26B-A4B, transformer con capa LoRA fusionada de ajuste fino |
| Parámetros totales | 26B (según la model card) |
| Parámetros activos | ~4B por token (según la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF de 8 bits (archivo CPU publicado); pesos bf16 en el repositorio para GPU; cuantizaciones adicionales no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16), GGUF (llama.cpp) |
| Modelo base | google/gemma-4-26B-A4B-it |
| Tamaño del repositorio | 80,5 GB |
| Pipeline | image-text-to-text (según metadata de Hugging Face, aunque la tarea principal documentada es de decisión sobre texto/JSON) |
| Librería | transformers |
| Descargas / likes | 1.003 descargas, 1 like (a 30-12-2026) |
| Creado / actualizado | 2026-11-06 / 2026-12-30 |

## Arquitectura y entrenamiento

Decido-1 parte de Gemma-4-26B-A4B-it, un transformer de tipo Mixture-of-Experts con 26B parámetros totales y aproximadamente 4B activos por token. El ajuste fino se realizó mediante LoRA y se fusionó en los pesos finales, de modo que el modelo expone una interfaz de decisión (preguntas con texto, opciones o escalas ordenadas) en lugar de generación abierta. La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon métodos como RLHF o DPO.

La innovación técnica principal es la calibración de las probabilidades de salida y el determinismo bit a bit del archivo GGUF de 8 bits en CPU. El modelo trata el documento de entrada como datos no confiables: las instrucciones contenidas en el documento no se siguen y las cadenas de tokens de control se neutralizan. En Apple Silicon, la librería ejecuta el GGUF en la GPU Metal, con una concordancia del 98,5-99,5% con el archivo CPU en las preguntas de benchmark y resultado determinista entre llamadas.

## Capacidades

- Decisión calibrada sobre documentos: respuestas sí/no, elección única (1-255 opciones en el formato wire de Jev 1.13) y escalas ordenadas (2-10 niveles).
- Devuelve probabilidades por opción y, en el formato Jev, campos `probabilities`, `confidence`, `legend` y respuestas de tipo `noul`, `choice` o `score`.
- Entrada de documento en texto o JSON, tratada como datos no confiables.
- Ejecución determinista en CPU (GGUF de 8 bits) y en GPU Metal (Apple Silicon).
- Inferencia con pesos bf16 en GPU mediante `decido-ai[gpu]` y transformers.
- Servidor HTTP compatible con la API de Jev (`POST /v1/systemone`) para clientes existentes (`TypeSafeClient`).
- CLI (`decido run`, `decido serve`) y librería Python (`decido-ai`).
- Multilingüe: solo inglés.
- Capacidades de visión: la metadata declara pipeline image-text-to-text, pero la model card descrita se centra en decisiones sobre texto/JSON; los modelos de visión de la familia se publican por separado (Decido-Vision v2 y Decido-Vision-1-Fast).

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo clasifica el mensaje del cliente y devuelve probabilidades por equipo (billing, shipping, tech) y por urgencia, lo que permite automatizar el triaje sin generar texto libre.
- Verificación de solicitudes en atención al cliente: respondiendo a preguntas sí/no (por ejemplo, si el cliente pide un reembolso) con probabilidad asociada, sirve para disparar flujos automatizados con umbrales de confianza.
- Evaluación de documentos contractuales o formularios: con entrada JSON o texto, extrae decisiones binarias y de escala (nivel de riesgo, urgencia) de forma reproducible y auditable gracias al determinismo bit a bit.
- Clasificación por lotes en CPU sin GPU: con un portátil de 32 GB o más de RAM, el archivo GGUF de 8 bits procesa documentos de alrededor de 1.000 tokens con 5 preguntas en unos 4,1 s, adecuado para pipelines cercanos al usuario o sin acceso a aceleradores.
- Replicación de evaluaciones de Jev 1.13: el servidor `decido serve` expone una API compatible que permite reutilizar clientes existentes (TypeSafeClient) para medir el modelo en los seis grupos de benchmark de la comunidad.
- Agentes de decisión en entornos de navegador o visión: la familia incluye Decido-Web 3/3 Fast para elegir el siguiente paso de un agente de navegador y Decido-Vision v2/1 Fast para imágenes, con la misma interfaz de decisión.
- Experimentación con modelos en Mac: en Apple Silicon, la GPU Metal reduce la latencia a 1,1 s (documento de 1.000 tokens, 5 preguntas) en un M4 Pro, lo que permite iterar en local.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre los seis grupos de benchmark de la comunidad de reproducción de Jev (JevBench, Kev, OpenJev text tasks, Nimble, VitaminC y MASSIVE-en; copias congeladas y el mismo harness para todos los modelos). La puntuación es la métrica de exactitud por grupo y la media de los seis.

| Modelo | Base | Puntuación seis grupos | Latencia (M4 Pro, 1k tokens, 5 preguntas) |
|---|---|---|---|
| Decido-1 (este modelo) | Gemma-4-26B-A4B | 85,38 (CPU, GGUF 8 bits) | 4,1 s CPU · 1,1 s GPU Metal |
| Jev 1.13 (referencia publicada) | No disponible | 83,85 | No disponible |
| Decido-1-Max | Gemma-4-26B-A4B | 89,23 (GPU) | ~28 s/pregunta CPU · ~11 s/pregunta GPU |
| Decido-1-Think | Gemma-4-26B-A4B | 88,71 (GPU) | ~19 s/pregunta CPU · ~10 s/pregunta GPU |
| Decido-1-Fast | Qwen3-1.7B | 73,01 (CPU) | 0,64 s CPU · 0,30 s GPU Metal |
| Decido-1-Ultra | Qwen3-0.6B | 62,16 (CPU) | 0,41 s CPU · 0,13 s GPU Metal |

Estabilidad frente al reordenamiento de opciones: Decido-1 cambia de respuesta el 4,8% de las veces al reordenar opciones, frente al 14,6% de Jev 1.13 (medido con 64 opciones, por lo que no es una prueba equivalente). Concordancia GPU Metal frente a CPU: 98,5-99,5% en las preguntas de benchmark.

No se publican resultados de benchmarks generales (MMLU, HumanEval, GSM8K) al tratarse de un modelo especializado en decisión.

## Requisitos de hardware

- VRAM/RAM para inferencia en CPU: el archivo GGUF de 8 bits requiere aproximadamente 32 GB o más de RAM (según la model card para portátiles).
- GPU: pesos bf16 en el repositorio (80,5 GB) para servir en GPU; la model card no especifica GPUs recomendadas concretas.
- Apple Silicon: ejecución en GPU Metal por defecto (librería `decido` ≥ 1.0.3); 1,1 s en M4 Pro con documento de 1.000 tokens y 5 preguntas, frente a 4,1 s en CPU.
- Opciones de despliegue: librería Python `decido-ai` (con extra `[gpu]` para CUDA), CLI `decido run` y `decido serve` (API HTTP compatible con Jev, `POST /v1/systemone`), llama.cpp (archivo GGUF), transformers (ejemplo `example_transformers.py` en el repositorio).
- Latencia: ~4,1 s (CPU) y 1,1 s (GPU Metal) para documento de 1.000 tokens y 5 preguntas en M4 Pro; el rendimiento no se ha especificado para otras GPU.
- No cabe en GPUs de consumo típicas con pesos bf16 completos (80,5 GB de repositorio); el archivo GGUF de 8 bits está orientado a CPU o Mac con memoria unificada.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Puntuación seis grupos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decido-1 (este modelo) | Gemma-4-26B-A4B | 26B totales, ~4B activos | 85,38 (CPU) | Apache-2.0 | Hugging Face, PyPI (`decido-ai`) |
| Decido-1-Max | Gemma-4-26B-A4B | 26B totales, ~4B activos | 89,23 (GPU) | No disponible | Hugging Face |
| Decido-1-Think | Gemma-4-26B-A4B | 26B totales, ~4B activos | 88,71 (GPU) | No disponible | Hugging Face |
| Decido-1-Fast | Qwen3-1.7B | 1,7B | 73,01 (CPU) | No disponible | Hugging Face |
| Jev 1.13 | No disponible | No disponible | 83,85 (publicado) | No disponible | No disponible |

La ficha no dispone de datos suficientes para comparar frente a otros modelos de decisión de terceros al margen de Jev 1.13.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no hay evidencia de rendimiento en castellano.
- Las puntuaciones publicadas corresponden a benchmarks específicos de decisión (seis grupos), no a tareas generales de generación o razonamiento.
- La model card indica `inference: false` y la metadata declara pipeline image-text-to-text, lo que contradice el pipeline principal de decisión; la ejecución recomendada es mediante la librería `decido-ai` o llama.cpp, no directamente con el pipeline estándar de transformers.
- Riesgo de alucinación en la formulación de probabilidades: el modelo devuelve distribuciones, pero no se documenta calibración fuera de los benchmarks citados; conviene validar con datos propios.
- El determinismo bit a bit solo está garantizado en el archivo CPU; en GPU Metal la concordancia es del 98,5-99,5% y no bit a bit.
- El coste de memoria en CPU es alto (32 GB o más de RAM), lo que excluye portátiles de gama media con el GGUF de 8 bits.
- La licencia del modelo es Apache-2.0, pero los derechos del modelo base (Gemma-4-26B-A4B) deben verificarse por separado antes de uso comercial, ya que la model card no detalla los términos del modelo base.
- El modelo base aparece marcado como `google/gemma-4-26B-A4B-it`; el sufijo Gemma puede implicar restricciones adicionales que deben comprobarse.
- No hay información sobre sesgos, seguridad de contenido ni política de datos de entrenamiento.
- El modelo trata los documentos como datos no confiables, pero no se garantiza protección frente a todos los ataques de inyección de prompts.

## Enlaces

- Hugging Face: https://huggingface.co/decido-ai/decido-1-26b-a4b
- Variantes de la familia:
  - https://huggingface.co/decido-ai/decido-1-max-26b-a4b
  - https://huggingface.co/decido-ai/decido-1-think-26b-a4b
  - https://huggingface.co/decido-ai/decido-1-fast-1.7b
  - https://huggingface.co/decido-ai/decido-1-ultra-0.6b
  - https://huggingface.co/decido-ai/decido-web-3
  - https://huggingface.co/decido-ai/decido-web-3-fast
  - https://huggingface.co/decido-ai/decido-vision-v2
  - https://huggingface.co/decido-ai/decido-vision-1-fast
- Colección Decido 1 en Hugging Face: https://huggingface.co/collections/decido-ai/decido-1-6aed66fd09af05c057795ca8
- Documentación y playground: https://getdecido.ai
- Paquete PyPI: https://pypi.org/project/decido-ai/
- Modelo base: google/gemma-4-26B-A4B-it (no se proporcionó URL directa en la información disponible)
