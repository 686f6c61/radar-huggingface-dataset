# morel-ai/morel-flash-0.3b

## Resumen

MoreL Flash 0.3B es un modelo de lenguaje de 290,7 millones de parámetros desarrollado por MoreL AI (墨理AI) que sustituye la autoatención completa por una memoria lineal recurrente de regla delta con decaimiento ("decayaf"), intercalada con atención de ventana deslizante. El resultado es un coste de decodificación constante respecto a la longitud de la secuencia (estado recurrente de tamaño fijo) y tiempo lineal en la longitud de la secuencia, algo relevante para despliegues con presupuesto de memoria muy ajustado.

El modelo está preentrenado con 4,55B tokens (FineWeb-Edu en inglés y Ultra-FineWeb en chino, proporción aproximada 80/20 EN/ZH) y posteriormente ajustado con SFT multi-etapa (diálogo, conocimiento, código y aritmética con descomposición). Su contexto entrenado es de 2048 tokens. Es un modelo de investigación en fase de vista previa, con arquitectura propia (`morel_flash`) que no carga en `transformers` estándar ni en llama.cpp, y con licencia MoreL Open License v1 (no MIT).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido lineal: 20 capas (10 de regla delta + 10 de atención de ventana deslizante), hidden size 1024, 16 cabezas, FFN SwiGLU de 2816 |
| Parametros totales | 290.743.296 (~290,7M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (entrenado); el estado delta es de tamaño constante por diseño |
| Tipos de cuantizacion | fp16 (safetensors) e int4 (formato propietario `.mfqi` para MoreLFlow) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | MoreL Open License v1 (MOL); el framework MoreLFlow es MIT, los pesos son MOL |
| Formato de pesos | `safetensors` (fp16, 202 tensores, embeddings atados) y `.mfqi` (int4, 157 MB) |

## Arquitectura y entrenamiento

La arquitectura, denominada internamente `delta2-hybrid2-decayaf`, combina 10 capas de memoria asociativa lineal con regla delta y decaimiento (suelo de alpha 0.9) con 10 capas de atención de ventana deslizante. Las capas delta usan posicionamiento absoluto de estilo NoPE. El vocabulario es de 32.768 tokens con el tokenizador SporePiece v1. La innovación principal es que el estado recurrente `S` de las capas delta tiene tamaño fijo, de modo que el coste de decodificación no crece con la longitud de contexto. En recall sintético controlado, delta2 alcanza un 92,9% de aciertos "all-correct" a T128 (8 semillas), con un error de respuesta ausente de ~3,6%.

El preentrenamiento vio 4,55B tokens (~95,7% de un plan de 2 épocas sobre 4,76B tokens), con secuencia de 2048 y LR coseno; el checkpoint base es `morel-flash-03b-1220-base` (paso 17333). El SFT se iteró en cuatro generaciones (gen2 → gen3 → gen4) usando SporeChat Simple/Logic, un paquete de conocimiento, datos públicos permisivos (UltraChat MIT, OASST1/Aya Apache-2.0, GSM8K MIT, CommonsenseQA MIT, smol-smoltalk Apache-2.0) y datos sintéticos de identidad, aritmética y código. La versión subida es gen4c. El entrenamiento reporta ~18k tok/s en una única W7900D con PyTorch compile.

## Capacidades

- Generación de texto en inglés y chino, orientada a preguntas y respuestas directas.
- Diálogo breve y saludos; la identidad se estabiliza con un system prompt corto.
- Aritmética descompuesta de dos cifras (10/10 en la evaluación propia con descomposición; ~10/12 en un conjunto fijo de 12 prompts).
- Generación de código corto.
- Razonamiento de conocimiento básico procedente del paquete de conocimiento del SFT.
- Recuerdo a largo plazo en pruebas sintéticas controladas gracias a la memoria delta de tamaño constante.
- No se documenta soporte de tool calling, function calling, modo thinking ni capacidades multimodales (visión o audio).

## Casos de uso

- Asistente de Q&A bilingüe de baja latencia en CPU: el archivo int4 (157 MB) con MoreLFlow ocupa ~177 MB de memoria de motor y decodifica a ~36 tok/s en una VM compartida de 4 núcleos, adecuado para responder preguntas cortas en inglés o chino en entornos sin GPU.
- Servidor local compatible con OpenAI: MoreLFlow expone `POST /v1/chat/completions` en `127.0.0.1:8080`, lo que permite sustituir un endpoint de chat en prototipos y herramientas internas sin reescribir el cliente.
- Investigación sobre arquitecturas lineales: el checkpoint y el código de entrenamiento (morel-ai-lab/morel-flash) permiten reproducir experimentos de regla delta con decaimiento y comparar pérdida frente a transformers de especificaciones equivalentes.
- Evaluación de memoria asociativa: los datos de recall sintético (92,9% all-correct a T128) sirven para validar implementaciones propias de la capa delta antes de escalar a modelos mayores.
- Educación y demostraciones: el tamaño de 0,3B y la licencia MOL permiten distribuirlo en charlas o talleres sobre alternativas a la autoatención completa, siempre que se respeten los términos de la licencia.
- Prototipado de asistentes de identidad fija: con el system prompt recomendado ("You are MoreL Flash 0.3B, developed by MoreL AI...") el modelo mantiene saludos e identidad de forma estable en conversaciones cortas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los únicos datos cuantitativos reportados por el autor son:

| Metrica | Valor | Contexto |
|---|---|---|
| Recall sintético all-correct (T128) | 92,9% | 8 semillas, prueba controlada |
| Error de respuesta ausente | ~3,6% | misma prueba |
| Aritmética de dos cifras con descomposición | 10/10 | evaluación propia gen4c |
| Conjunto fijo de 12 prompts | ~10/12 | evaluación propia gen4c |
| Pérdida de validación seq4096 (texto real) | 6,4046 | frente a 6,4029 de un Transformer de especificaciones equivalentes |
| Throughput de entrenamiento | ~18k tok/s | W7900D única, PyTorch compile |
| Throughput de decodificación (int4) | ~36 tok/s | VM compartida de 4 núcleos |
| Memoria del motor (int4) | ~177 MB | MoreLFlow |

## Requisitos de hardware

- VRAM/RAM para inferencia: ~177 MB de memoria de motor con el archivo int4 `.mfqi` en MoreLFlow; el safetensors fp16 ocupa 555 MB en disco y requiere cargar los 202 tensores en memoria (del orden de 0,6 GB en fp16).
- GPU recomendadas: no se especifican; el autor reporta entrenamiento en una AMD Radeon W7900D. Para inferencia no se documentan requisitos de GPU porque el camino recomendado (MoreLFlow int4) es de CPU.
- Cabe en cualquier GPU de consumo y en CPU: el modelo de 0,3B en int4 es viable en equipos sin GPU dedicada.
- Opciones de despliegue: MoreLFlow (Rust, MIT) con servidor compatible con OpenAI; no hay soporte de llama.cpp, GGUF, vLLM, TGI ni Ollama, ya que la arquitectura es personalizada (ver `GGUF.md` en el repo).
- Latencia y throughput: ~36 tok/s en decodificación sobre una VM compartida de 4 núcleos; se espera mayor rendimiento en hardware dedicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoreL Flash 0.3B | 290,7M | 2048 | Híbrido delta-rule + sliding-window | MoreL Open License v1 | Hugging Face, MoreLFlow |
| Transformer de especificaciones equivalentes (referencia del autor) | ~290M | 4096 en validación | Autoatención completa | No disponible | No disponible |
| Alternativas de 0,3B de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

El autor compara explícitamente contra un Transformer de especificaciones equivalentes en pérdida de validación (6,4046 frente a 6,4029, un empate). No se dispone de comparativas con otros modelos open source de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de investigación de 0,3B en fase de vista previa; el propio autor indica que no es un asistente de producción.
- La pérdida en texto real está empatada, no superada, frente a un Transformer de especificaciones equivalentes.
- Riesgo de alucinación no resuelto: las respuestas largas pueden desviarse o fabricar contenido.
- La memoria multi-turno en inglés es débil.
- Contexto entrenado limitado a 2048 tokens.
- Solo inglés y chino; no hay soporte documentado de otros idiomas.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia MoreL Open License v1 (no MIT): es necesario revisar el texto completo antes de cualquier uso comercial; el framework MoreLFlow sí es MIT, pero los pesos no.
- Arquitectura personalizada: no carga en `transformers` estándar ni en llama.cpp, lo que limita las herramientas de despliegue disponibles.
- El formato int4 `.mfqi` es propietario y solo se ejecuta con MoreLFlow.

## Enlaces

- Hugging Face: https://huggingface.co/morel-ai/morel-flash-0.3b
- Web del autor: https://morel.run
- Demo online: https://chat.morel.run
- Repositorio del modelo y entrenamiento: https://github.com/morel-ai-lab/morel-flash
- Framework de inferencia MoreLFlow: https://github.com/morel-ai-lab/morelflow
- Licencia: https://github.com/morel-ai-lab/morel-flash/blob/main/LICENSE
