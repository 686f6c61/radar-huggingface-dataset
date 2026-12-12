# nace-ai/drex-v2.0

## Resumen

Drex v2.0 es un modelo de decisión desarrollado por Nace.AI que responde preguntas tipadas sobre un contexto dado. A diferencia de un modelo generativo convencional, no produce texto: recibe un `state` (el contexto) junto con una o varias preguntas con nombre y devuelve, en un único forward pass, una probabilidad calibrada para cada opción. Está construido sobre el backbone `Qwen3.6-35B-A3B`, un transformer de mezcla de expertos con 35.107.181.936 parámetros totales y unos 3B activos por token, al que se le añade una cabeza de puntero (Kev) que convierte las representaciones internas en probabilidades.

El modelo se posiciona como el buque insignia de Nace en el llamado "Decision Index", con una puntuación pública de 61,25 en la versión 0.3.1, 3,3 puntos por delante de Jev 1.13.0 y 3,2 por delante de su predecesor Drex v1.5. La propuesta es relevante porque cubre un nicho poco atendido: la clasificación y decisión zero-shot con probabilidades calibradas, tool calling implícito y evaluación en benchmarks específicos (JevBench, DecideBench, Email classification, Game arena), en lugar de la generación abierta de texto.

Se distribuye con pesos en safetensors (unos 70 GB en bf16) y una cuantización Q8_0 GGUF de aproximadamente 37 GB, y puede ejecutarse con Python, llama.cpp u Ollama mediante forks específicos del proyecto. La licencia es Nace.AI Open RAIL-M, con restricciones de uso que conviene revisar antes de un despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (Qwen3_5MoeForConditionalGeneration), 40 capas, 256 expertos, 8 activos por token; se descarta la torre de visión al cargar |
| Parametros totales | 35.107.181.936 |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 16.384 tokens por petición por defecto, ampliable a 131.072 |
| Tipos de cuantizacion | bf16 (pesos originales) y Q8_0 GGUF; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | Nace.AI Open RAIL-M (license: other) |
| Formato de pesos | safetensors; GGUF Q8_0 disponible en repositorio aparte; cabeza de puntero en `head.pt` |

## Arquitectura y entrenamiento

El backbone es un `Qwen3_5MoeForConditionalGeneration` de 40 capas con 256 expertos y 8 activos por token, lo que da 35B parámetros totales y unos 3B activos por token. Solo se utiliza la parte de lenguaje del modelo base Qwen3.6-35B-A3B; la torre de visión se elimina en la carga. Sobre esa representación se añade una cabeza de puntero Kev (`head.pt`) que transforma la salida del modelo en una distribución de probabilidad sobre las opciones de cada pregunta. El modelo no genera tokens: cada pregunta se puntúa en un único forward pass sobre el estado más la pregunta, de modo que los parámetros de muestreo de `generation_config.json` no aplican.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El modelo se presenta como un "decision model" de tipo system-one, orientado a decisiones tipadas y con probabilidades calibradas, y se apoya en el paper "Towards Foundation Decision Models: Drex" (arXiv:2611.07854). La innovación principal es el enfoque de decisión tipada con cabeza de puntero y evaluación en un índice específico (Decision Index 0.3.1), en lugar de la generación autoregresiva.

## Capacidades

- Respuesta a preguntas tipadas sobre un contexto (`state`) con una o varias preguntas con nombre.
- Devolución de probabilidades calibradas por opción en un único forward pass, sin generación de texto.
- Clasificación zero-shot y few-shot (se documenta su uso en DecideBench con ambos protocolos).
- Clasificación de correo electrónico con AUC de 0,984 y recall del 89,4% a una tasa de falsos positivos del 5%.
- Toma de decisiones en juegos de OpenSpiel (ajedrez, cuatro en raya, reversi, damas, clobber, lines of action, dots and boxes, nine men's morris).
- Soporte de tool calling implícito, según la dimensión "Tools" del Decision Index (76,5).
- Capacidades multilingües: no disponibles en la información proporcionada.
- No dispone de modo de razonamiento extendido ni de etiquetas think; no genera texto libre.

## Casos de uso

- Clasificación de correo electrónico en producción: el modelo devuelve una probabilidad calibrada por categoría con un AUC de 0,984 y un 89,4% de recall a un 5% de falsos positivos, lo que permite fijar umbrales operativos con garantías estadísticas.
- Enrutamiento de tickets de soporte: dado el texto del ticket como `state`, se formulan preguntas tipadas (categoría, urgencia, equipo destino) y se obtiene una distribución de probabilidad que alimenta un sistema de asignación automática.
- Moderación de contenido: clasificación zero-shot de textos frente a políticas definidas como opciones, con probabilidades calibradas que permiten revisión humana solo en la franja de incertidumbre.
- Decisión en agentes y pipelines: integración como componente de decisión dentro de un agente mayor, usando la ventana de 16.384 tokens (ampliable a 131.072) para incluir contexto largo de conversación o documentos.
- Evaluación de riesgo y scoring documental: clasificación de contratos o expedientes en niveles ordinales, aprovechando el soporte de preguntas ordinales documentado en JevBench.
- Investigación en modelos de decisión: reproducción de los benchmarks del paper (Decision Index, DecideBench, JevBench) con el kit oficial y comparación frente a Jev 1.13.0, Drex v1.5 y otros modelos publicados.
- Decisión en entornos de juego: uso como política de decisión en juegos de OpenSpiel, con un 60,9% de puntuación frente a Jev en la arena de ocho juegos.

## Benchmarks y rendimiento

Decision Index 0.3.1 (solo benchmarks públicos):

| Modelo | Índice público | Raw | Knowledge & Reasoning | Language | Retrieval | Tools | Arts |
|---|---|---|---|---|---|---|---|
| Drex v2.0 (35B) | 61,25 | 70,55 | 47,9 | 65,3 | 63,0 | 76,5 | 53,9 |
| Drex v1.5 (9B) | 58,08 | 68,08 | 44,6 | 60,4 | 61,7 | 75,0 | 48,8 |
| Jev 1.13.0 | 57,96 | 68,55 | 53,9 | 59,2 | 55,4 | 75,1 | 39,1 |
| Bespoke Nimble 9B v3 | 57,19 | 68,38 | 41,0 | 60,7 | 55,5 | 84,2 | 44,0 |
| Cloudflare clef-flash | 56,15 | 66,53 | 53,0 | 47,2 | 52,2 | 81,9 | 48,4 |
| ezjev 4B s2 | 50,82 | 63,16 | 31,0 | 60,5 | 56,3 | 69,9 | 31,1 |

JevBench (231 ítems públicos):

| Modelo | Precisión | Fácil | Estándar | Difícil |
|---|---|---|---|---|
| Jev 1.13.0 | 86,6% (200/231) | 100,0% | 98,6% | 73,0% |
| Drex v2.0 | 85,7% (198/231) | 100,0% | 95,8% | 73,0% |

DecideBench v1.1 (400 decisiones contrastivas, solo modelos de decisión publicados):

| Entrada | Precisión | Precisión por pares |
|---|---|---|
| Jev (AI Space) | 98,0% | 96,0% |
| Drex v2.0 (few-shot) | 96,5% | 93,5% |
| Drex v2.0 (zero-shot) | 96,3% | 92,5% |
| imajev-4b | 95,0% | 90,5% |
| Clef 27B | 94,8% | 89,5% |
| yev0-4b | 94,3% | 88,5% |
| Bespoke-Nimble-9B | 94,0% | 88,0% |
| TEV | 92,8% | 86,0% |
| Drex v1.5 | 90,0% | 80,5% |
| JevK5 v0.3 | 88,8% | 78,5% |

Clasificación de correo electrónico (direcciones reservadas; AUC y recall a 5% de FP):

| Métrica | Drex v2.0 | Jev 1.13.0 | Drex v1.5 |
|---|---|---|---|
| AUC | 0,984 | 0,981 | 0,972 |
| Recall @ 5% FP | 89,4% | 86,4% | 80,3% |

Arena de juegos contra Jev (ocho juegos OpenSpiel, 32 partidas cada uno):

| Enfrentamiento | V – E – D | Puntuación |
|---|---|---|
| Drex v2.0 vs Jev | 132 – 48 – 76 | 60,9% |
| Drex v1.5 vs Jev | 122 – 47 – 87 | 56,8% |

Por juego (Drex v2.0 vs Jev): ajedrez 70,3%, cuatro en raya 34,4%, reversi 53,1%, damas 70,3%, clobber 62,5%, lines of action 82,8%, dots and boxes 46,9%, nine men's morris 67,2%.

## Requisitos de hardware

- VRAM estimada: los pesos bf16 ocupan unos 70 GB; la cuantización Q8_0 GGUF ocupa unos 37 GB. El consumo crece con la longitud del documento.
- GPU recomendadas: para bf16, GPU de 80 GB o superiores (A100 80 GB, H100 80 GB) o configuraciones multi-GPU. Para Q8_0, una GPU de 48 GB o un conjunto de dos de 24 GB.
- GPU de consumo: no cabe en una RTX 4090 de 24 GB con Q8_0 completo; sería necesaria una cuantización más agresiva, no publicada, o descarga parcial a CPU.
- Despliegue: Python (inferencia y servidor HTTP con `POST /v1/systemone`), llama.cpp (fork `drex-v2.0`) y Ollama (fork `drex-v2.0`). No se documenta soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Índice público | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Drex v2.0 | 35B (≈3B activos) | 16.384, ampliable a 131.072 | 61,25 | Nace.AI Open RAIL-M | Hugging Face, safetensors y GGUF Q8_0 |
| Jev 1.13.0 | No disponible | No disponible | 57,96 | No disponible | No disponible |
| Drex v1.5 | 9B | No disponible | 58,08 | No disponible | Hugging Face |
| Bespoke Nimble 9B v3 | 9B | No disponible | 57,19 | No disponible | No disponible |

Frente a Jev 1.13.0, Drex v2.0 gana en el índice global y en la arena de juegos, pero pierde en JevBench (85,7% frente a 86,6%) y en DecideBench (96,5% frente a 98,0%). Frente a Drex v1.5, mejora en índice global, clasificación de correo y arena de juegos, con un coste de parámetros notablemente mayor (35B frente a 9B).

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre y no debe usarse como chatbot ni para generación de código.
- El consumo de memoria crece con la longitud del documento; contextos largos pueden agotar la VRAM disponible.
- Los benchmarks del Decision Index y de la arena de juegos proceden en parte de ejecuciones del propio autor; conviene tratarlos con cautela hasta su replicación independiente.
- La licencia Nace.AI Open RAIL-M impone restricciones de uso; es necesario revisar el archivo LICENSE antes de un despliegue comercial.
- No se documentan los idiomas soportados, los sesgos conocidos ni las tasas de alucinación en la información disponible.
- El modelo base Qwen3.6-35B-A3B puede arrastrar sesgos de sus datos de entrenamiento, no detallados en la model card.
- El soporte de llama.cpp y Ollama requiere forks específicos del proyecto, no las versiones upstream.
- No se publican datos de latencia ni throughput, lo que dificulta dimensionar un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nace-ai/drex-v2.0
- Paper: https://huggingface.co/papers/2611.07854
- Repositorio Drex: https://github.com/nace-ai/drex-decision-models
- Documentación del formato de petición: https://github.com/nace-ai/drex-decision-models/blob/main/docs/request-format.md
- Documentación de longitud de contexto: https://github.com/nace-ai/drex-decision-models/blob/main/docs/context-length.md
- GGUF Q8_0: https://huggingface.co/nace-ai/drex-v2.0-Q8_0
- Drex v1.5: https://huggingface.co/nace-ai/drex-v1.5
- Fork de llama.cpp (rama `drex-v2.0`): https://github.com/nace-ai/llama.cpp
- Fork de Ollama (rama `drex-v2.0`): https://github.com/nace-ai/ollama
- Modelo base Qwen3.6-35B-A3B: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Kev: https://github.com/jaredpalmer/kev
- Leaderboard del Decision Index: https://huggingface.co/spaces/multimodalart/jev-decision-index
- Sitio de Nace.AI: https://www.nace.ai/
