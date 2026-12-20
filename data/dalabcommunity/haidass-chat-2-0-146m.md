# DALabCommunity/Haidass-Chat-2.0-146M

## Resumen

Haidass-Chat-2.0-146M es un modelo de lenguaje conversacional de 146 millones de parametros (~282 MiB en BF16) desarrollado por DALabCommunity, especializado en conversacion cotidiana en ingles. Deriva de Haidass-2.0-146M-Base, un modelo preentrenado con 264.000 millones de tokens exclusivamente en ingles, y ha sido postentrenado mediante dialogos sinteticos generados por un profesor (69.800 dialogos SFT) y GRPO on-policy iterativo sobre hardware Huawei Atlas 800T A3.

Su propuesta es deliberadamente acotada: no pretende competir en matematicas, programacion, razonamiento STEM ni extraccion estricta de JSON, sino producir respuestas naturales, directas y concisas (media de 31,33 tokens por respuesta, 0% de relleno en listas, 100% de parada EOS limpia). Es relevante ahora porque los modelos sub-1B orientados a conversacion natural siguen sin benchmarks publicos estandarizados, y este proyecto publica su propio conjunto de evaluacion con transcripciones y votos completos, ademas de una demo ZeroGPU y un motor de inferencia propio (Ascend C Engine).

La licencia Apache 2.0 y su tamano lo hacen adecuado para despliegue en dispositivo (on-device), prototipado rapido y estudios de alineacion conversacional en modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Haidass 2.0; detalles internos no disponibles) |
| Parametros totales | 146.420.938 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16, ~282 MiB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (custom_code) |
| Tamano del repositorio | 0,3 GB |
| Modelo base | DALabCommunity/Haidass-2.0-146M-Base |
| Pipeline | text-generation |
| Fecha de creacion | 2026-12-17 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 146M de parametros, sucesor de la familia Haidass 2.0. El preentrenamiento del modelo base consumio 264.000 millones de tokens en ingles. El postentrenamiento de la version Chat se realizo en dos fases: primero una fase SFT con 69.800 dialogos sinteticos generados por un profesor (dataset DALabCommunity/Haidass-Chat-2.0-146M-Data), y despues GRPO (Group Relative Policy Optimization) on-policy iterativo ejecutado sobre Huawei Atlas 800T A3.

El objetivo declarado del postentrenamiento es el estilo conversacional: respuestas breves, naturales y sin "conferencias" genericas ni listas no solicitadas. La model card reporta metricas de estilo concretas sobre el snapshot publico BF16: 31,33 tokens de media por respuesta, 0% de relleno en listas y 100% de parada EOS limpia. No se han publicado detalles sobre la arquitectura interna (atencion, posiciones, normalizacion) ni sobre el proceso de filtrado del dataset SFT.

## Capacidades

- Generacion de texto conversacional en ingles con estilo conciso y directo.
- Humor seco, sarcasmo y manejo de subtexto en conversaciones casuales.
- Empatia conversacional en intercambios cotidianos.
- Triage practico de tareas sencillas del dia a dia (planes rapidos, priorizacion).
- Respuestas breves con parada EOS limpia (sin colas de texto ni relleno).
- Capacidad multilingue: no disponible (solo ingles).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; la model card indica explicitamente que no esta disenado para razonamiento STEM multi-paso.
- Capacidades especiales: no disponibles (sin vision, audio ni modo de razonamiento extendido).

## Casos de uso

- Chatbot de compania en dispositivo: con 146M de parametros y ~282 MiB en BF16, el modelo cabe en moviles, Raspberry Pi o navegadores, y puede gestionar conversaciones casuales en ingles sin conexion a la nube.
- Prototipado de interfaces conversacionales: util para iterar rapido en UX de chat con respuestas cortas y naturales antes de escalar a modelos mayores.
- Evaluacion de tecnicas de alineacion: el pipeline SFT + GRPO sobre un modelo base pequeno y el material de reproducibilidad (transcripciones, votos, verificador offline) sirven como referencia para investigar alineacion conversacional en modelos sub-1B.
- Asistente de triage cotidiano: la model card incluye ejemplos de planes rapidos ("tengo 20 minutos antes de que lleguen amigos y el salon esta hecho un desastre"), escenario donde respuestas breves y accionables son preferibles a listas largas.
- Generacion de respuestas en juegos o agentes sociales: su tono natural y su manejo de sarcasmo y humor seco encajan en personajes conversacionales ligeros.
- Baseline en investigacion de modelos pequenos: como punto de comparacion en estudios sobre calidad conversacional de modelos entre 135M y 600M parametros, dado que el autor publica los datos crudos de su arena ciega.
- Despliegue en hardware Ascend: el proyecto ofrece un motor propio (Haidass2.0-Ascend) para ejecutar el modelo en aceleradores Huawei, util en entornos con esa infraestructura.

## Benchmarks y rendimiento

El autor publica tres familias de evaluacion: una arena ciega propia de 100 dialogos (10 escenarios x 10 dialogos, 217 turnos, limite de 512 tokens por turno), una suite zero-shot de sentido comun de terceros (HellaSwag, ARC-Easy, ARC-Challenge, PIQA) y MT-Bench de terceros (80 preguntas de dos turnos, 8 categorias). En la informacion disponible solo aparecen los resultados completos de la arena propia.

### Arena ciega propia (comparativa directa, limite 512 tokens por turno)

| Oponente | Parametros | Juez denso 27B (V/E/D) | Juez MoE 35B (V/E/D) | Media 2 jueces | EOS / Tokens medios oponente |
|---|---:|---:|---:|---:|---:|
| LiquidAI/LFM2.5-350M | 350M | 83,00% (80/6/14) | 78,00% (70/16/14) | 80,50% | 94,93% / 185,1 |
| taobao-mnn/MNN-Pocket-0.3B | 300M | 85,50% (82/7/11) | 81,00% (75/12/13) | 83,25% | 80,18% / 276,6 |
| unsloth/gemma-3-270m-it | 270M | 88,00% (83/10/7) | 81,50% (73/17/10) | 84,75% | 96,77% / 113,5 |
| Qwen/Qwen3-0.6B (non-thinking) | 600M | 85,00% (81/8/11) | 84,50% (77/15/8) | 84,75% | 98,16% / 128,4 |
| HuggingFaceTB/SmolLM2-360M-Instruct | 360M | 88,00% (85/6/9) | 86,50% (80/13/7) | 87,25% | 98,62% / 120,6 |

(V = victorias, E = empates, D = derrotas; empates a medio credito; pares con posiciones intercambiadas; 200 valoraciones por juez y oponente). El total agregado reportado es de 1.693 victorias, 179 empates y 128 derrotas (89,13% de media ponderada igual) frente a los 10 oponentes evaluados. La tabla aparece truncada en la informacion disponible tras Qwen2.5-0.5B-Instruct, por lo que no se incluyen el resto de oponentes ni los resultados de la suite de sentido comun ni de MT-Bench. La model card menciona que MT-Bench muestra la frontera honesta del modelo en matematicas, programacion y STEM, pero los numeros concretos no estan disponibles.

## Requisitos de hardware

- VRAM estimada: ~282 MiB en BF16; en cuantizacion de 8 bits rondaria ~150 MiB y en 4 bits ~75 MiB (estimacion a partir del numero de parametros; el autor no publica cuantizaciones oficiales).
- GPU recomendadas: cualquier GPU consumer con 1 GB o mas de VRAM es suficiente; el modelo se ejecuta en la ZeroGPU A10G de la demo oficial.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, integradas con suficiente memoria compartida) y en CPU.
- Opciones de despliegue: transformers (pesos safetensors con custom_code), motor propio Haidass2.0-Ascend para hardware Huawei Ascend; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card reporta 31,33 tokens de media por respuesta, lo que reduce el coste por turno, pero no cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| Haidass-Chat-2.0-146M | 146M | no disponible | Apache 2.0 | Hugging Face, demo ZeroGPU | Optimizado para chat casual conciso en ingles; 89,13% en su arena propia |
| LiquidAI/LFM2.5-350M | 350M | no disponible | no disponible | Hugging Face | 80,50% frente a Haidass en la arena del autor |
| Qwen/Qwen3-0.6B (non-thinking) | 600M | no disponible | no disponible | Hugging Face | 84,75% frente a Haidass en la arena del autor |
| HuggingFaceTB/SmolLM2-360M-Instruct | 360M | no disponible | no disponible | Hugging Face | 87,25% frente a Haidass en la arena del autor |
| unsloth/gemma-3-270m-it | 270M | no disponible | no disponible | Hugging Face | 84,75% frente a Haidass en la arena del autor |

Los porcentajes comparan cada oponente contra Haidass-Chat en la arena ciega del autor (mayor porcentaje = mejor rendimiento del oponente). Se trata de un benchmark propio, no de un leaderboard de terceros, y la rubrica premia el estilo conciso, por lo que la comparativa debe interpretarse con cautela.

## Limitaciones y advertencias

- Alcance acotado: no es un asistente generalista; la model card lo desaconseja explicitamente para matematicas, programacion, extraccion estricta de JSON o razonamiento STEM multi-paso.
- Solo ingles: no hay soporte multilingue declarado.
- Benchmark propio: la arena de 100 dialogos fue creada internamente y su rubrica favorece el estilo del modelo; los resultados no son comparables con leaderboards de terceros.
- Sesgos: no se han publicado analisis de sesgos; al ser entrenado con dialogos sinteticos generados por un profesor, puede heredar sesgos y estilos del modelo profesor.
- Alucinacion: riesgo esperable en un modelo de 146M; la rubrica del autor indica que las alucinaciones penalizan mas que el estilo, pero no hay evaluaciones de factualidad publicadas.
- Longitud de contexto: no disponible, lo que impide planificar usos con historiales largos.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero no se publican terminos especificos sobre el dataset sintetico.
- Custom code: los pesos requieren `trust_remote_code` en transformers, lo que implica revisar el codigo del repositorio antes de ejecutarlo en produccion.
- Madurez: modelo reciente (diciembre de 2026) con 140 descargas y 2 likes; ecosistema de herramientas y cuantizaciones muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DALabCommunity/Haidass-Chat-2.0-146M
- Modelo base: https://huggingface.co/DALabCommunity/Haidass-2.0-146M-Base
- Dataset SFT: https://huggingface.co/datasets/DALabCommunity/Haidass-Chat-2.0-146M-Data
- Demo interactiva (ZeroGPU): https://huggingface.co/spaces/umeiko/Haidass-Chat-2.0-146M-demo
- Motor Ascend C: https://github.com/Haidass/Haidass2.0-Ascend
