# AyAI2Team/AyAI_9B_v3

## Resumen

AyAI 9B v3 es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-9B, desarrollado por AyAI2Team y publicado en Hugging Face bajo licencia MIT. Está orientado a razonamiento explícito paso a paso mediante etiquetas think, con un foco declarado en matemáticas y soporte multilingüe en 43 idiomas. Se distribuye exclusivamente en formato GGUF con cuantización Q4_K_M (~5,83 GB), pensado para inferencia local en GPU de consumo.

El modelo se presenta como una alternativa de razonamiento "de clase 70B" ejecutable en una GPU de 8 GB. Según la model card, se entrenó mediante SFT sobre una única NVIDIA T4 de 16 GB durante 3 días, y reporta resultados de 94,95% en GSM8K (flexible-extract) y 87,21% (strict-match) medidos con lm-evaluation-harness en configuración 5-shot y max_length=8192.

Su relevancia actual radica en la combinación de tamaño contenido (9.197 millones de parámetros), licencia permisiva MIT, cadena de razonamiento visible y despliegue local sin dependencia de la nube. No obstante, conviene tratar con cautela las comparativas de benchmarks que ofrece el autor, ya que no se acompañan de artefactos de evaluación reproducibles en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (backbone Qwen 3.5 9B), ajuste orientado a razonamiento |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado con max_length=8192 en lm-eval) |
| Tipos de cuantizacion | GGUF Q4_K_M (~5,83 GB); otras cuantizaciones no disponibles |
| Idiomas soportados | 43 idiomas: en, tr, de, fr, es, it, pt, ru, ar, zh, ja, ko, hi, nl, pl, sv, da, no, fi, cs, el, he, id, ms, th, vi, uk, ro, hu, bg, hr, sr, sk, sl, lt, lv, et, ca, eu, gl, fa, ur, bn |
| Licencia | MIT |
| Formato de pesos | GGUF (librería gguf); safetensors no disponible en el repo |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen/Qwen3.5-9B, un transformer decoder-only de aproximadamente 9.200 millones de parámetros. El ajuste de AyAI2Team se centra en SFT (supervised fine-tuning) para potenciar cadenas de razonamiento visibles mediante etiquetas think, con verificación interna antes de emitir la respuesta final. La model card describe una evolución por fases (v1 beta con cadenas think multilingües, v2 con profundización y v3 con "expansión SFT completa y precisión"). El entrenamiento se realizó, según el autor, en una única NVIDIA T4 de 16 GB durante 3 días.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF o DPO. Tampoco se detalla si se emplearon innovaciones como decodificación especulativa o atención lineal. La evaluación reportada se realizó con lm-evaluation-harness en modo local-chat-completions, 5-shot y max_length=8192.

## Capacidades

- Generación de texto conversacional multi-turno con soporte de razonamiento explícito mediante etiquetas think.
- Razonamiento matemático de varios pasos: el autor reporta 94,95% en GSM8K y 85,68% en MATH (Q4).
- Razonamiento paso a paso en el idioma nativo del usuario en 43 idiomas, incluyendo español, catalán, euskera y gallego.
- Autoverificación antes de la respuesta final (cadena de pensamiento visible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso autónomo: no disponible explícitamente; el razonamiento encadenado está presente, pero no se documenta integración de agentes.
- Capacidades de visión o audio: no disponibles.
- Modo thinking: sí, mediante etiquetas think.

## Casos de uso

- Tutoría matemática local: el modelo puede resolver problemas de aritmética y álgebra paso a paso mostrando el razonamiento, lo que resulta útil en entornos educativos sin conexión y con requisitos de privacidad.
- Asistente de razonamiento en el escritorio: con ~5,8 GB en Q4_K_M cabe en una GPU de 8 GB (por ejemplo, RTX 5060 o GTX 1060 de 6 GB según el autor), permitiendo un asistente local con latencia baja y sin coste de API.
- Atención al cliente multilingüe: al cubrir 43 idiomas, puede gestionar conversaciones en el idioma del usuario manteniendo la cadena de razonamiento, adecuado para despliegues en regiones con varios idiomas oficiales.
- Análisis y verificación de cálculos en pipelines de datos: puede emplearse para comprobar resultados numéricos o explicar pasos intermedios en procesos ETL donde se requiera trazabilidad del razonamiento.
- Generación de explicaciones técnicas: útil para documentar decisiones o resolver dudas técnicas mostrando el proceso de deliberación, aprovechando la cadena think visible.
- Prototipado rápido de aplicaciones de razonamiento: al estar en GGUF y con licencia MIT, se integra fácilmente en llama.cpp u Ollama para validar ideas antes de escalar a modelos mayores.
- Investigación en evaluación de razonamiento multilingüe: sirve como baseline reproducible para estudiar cómo varía la precisión matemática entre idiomas en un modelo de 9B.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor, medidos con lm-evaluation-harness (local-chat-completions, 5-shot, max_length=8192) y en cuantización Q4. No se han verificado de forma independiente.

| Benchmark | AyAI 9B v3 (Q4_K_M) |
|---|---|
| GSM8K (flexible-extract) | 94,95% |
| GSM8K (strict-match) | 87,21% |
| MATH (Q4) | 85,68% |

Comparativas declaradas por el autor (todas en Q4):

| Modelo | Parámetros | GSM8K (Q4) | MATH (Q4) | VRAM |
|---|---|---|---|---|
| AyAI 9B v3 | 9B | 94,95% | 85,68% | ~5,8 GB |
| Llama 3.3 70B Instruct | 70B | 93,00% | ~74,50% | ~40 GB |
| Qwen 2.5 14B Instruct | 14B | 92,80% | ~77,50% | ~9,5 GB |
| Qwen 3.8 27B | 27B | 91,00% | ~81,00% | ~16,5 GB |
| Llama 3.1 8B Instruct | 8B | 82,50% | ~49,00% | ~5,5 GB |
| DeepSeek-R1-Distill-Qwen-7B | 7B | 77,50% | ~82,50% | ~4,8 GB |
| Gemma 2 9B Instruct | 9B | 72,50% | ~34,50% | ~6,2 GB |
| GPT-OSS-120B (MoE) | 120B | ~83,00% | ~76,50% | ~65 GB |
| Llama 3.1 405B Instruct | 405B | no disponible | ~71,50% | ~250 GB |

Advertencia: varias de estas cifras de comparación presentan inconsistencias internas en la propia model card (por ejemplo, la fila de Llama 3.1 405B mezcla columnas), por lo que deben tomarse como afirmaciones del autor y no como resultados verificados.

## Requisitos de hardware

- VRAM estimada: ~5,8 GB para Q4_K_M; ~6 GB según el autor, apto para GTX 1060 de 6 GB y RTX 5060 de 8 GB.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM para Q4_K_M; para cuantizaciones mayores o contexto largo se recomienda 12-16 GB (RTX 4070, RTX 4080, A100 no necesaria).
- Cabe en GPU de consumo: sí, en GTX 1060 6 GB, RTX 3060 12 GB, RTX 4060 Ti, RTX 5060 8 GB, entre otras.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; endpoints compatibles según los tags del repo. vLLM y TGI no están confirmados para este artefacto GGUF.
- Latencia y throughput: no disponibles de forma medida; el autor menciona "velocidad local en tiempo real" sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K (Q4) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AyAI 9B v3 | 9,2B | no disponible | 94,95% | MIT | GGUF en HF |
| Qwen 2.5 14B Instruct | 14B | 32K (según versión) | 92,80% | Apache 2.0 (según versión) | GGUF y safetensors |
| Llama 3.1 8B Instruct | 8B | 128K | 82,50% | Llama 3.1 Community | GGUF y safetensors |
| DeepSeek-R1-Distill-Qwen-7B | 7B | 32K (según versión) | 77,50% | MIT (distill) | GGUF y safetensors |

La ventaja declarada de AyAI 9B v3 es su relación precisión/VRAM en Q4, con licencia MIT y cadena de razonamiento explícita. Como contrapartida, la información sobre contexto y tool calling es escasa frente a alternativas consolidadas.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor y no se han verificado de forma independiente; algunas tablas comparativas contienen inconsistencias internas.
- Riesgo de alucinación inherente a los modelos de 9B, especialmente fuera de dominios matemáticos.
- Longitud de contexto no documentada; la evaluación se realizó con max_length=8192, por lo que no hay garantía de rendimiento más allá de esa ventana.
- El soporte de tool calling y de agentes no está documentado; no debe asumirse en producción.
- Aunque la licencia es MIT, el modelo base Qwen/Qwen3.5-9B puede tener sus propias condiciones que conviene revisar antes de uso comercial.
- El entrenamiento se realizó en una única T4 de 16 GB, lo que sugiere un volumen de datos y cómputo limitado; el rendimiento puede degradarse en tareas fuera de matemáticas y razonamiento.
- Solo se distribuye en GGUF Q4_K_M; no hay safetensors ni otras cuantizaciones en el repo, lo que limita el ajuste fino posterior.
- La model card emplea lenguaje promocional ("masterpiece", "dominance") que no sustituye a una evaluación rigurosa.

## Enlaces

- Hugging Face: https://huggingface.co/AyAI2Team/AyAI_9B_v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
