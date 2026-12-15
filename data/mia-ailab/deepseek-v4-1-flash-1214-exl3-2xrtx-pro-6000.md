# Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-2xRTX-PRO-6000

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2xRTX-PRO-6000 es una cuantización EXL3 (`mul1`, 2,5 bits por peso) del modelo multimodal DeepSeek-V4.1-Flash-1214, publicada por Mia-AiLab. El modelo base es un transformer MoE de DeepSeek con capacidades de texto e imagen (pipeline `image-text-to-text`), y esta versión cuantizada está diseñada específicamente para ejecutarse en estaciones de trabajo con 192 GB de VRAM, como dos NVIDIA RTX PRO 6000 Blackwell de 96 GB.

La ficha técnica destaca por su enfoque en despliegue local de alta fidelidad: cuantiza las 40 capas MoE enrutadas a 2,5 bpw uniformes, mantiene la torre de visión en BF16 sin cuantizar, incluye un borrador especulativo DSpark MTP (3 bpw) y externaliza las tablas Engram FP8 a SSD mediante `mmap`. Con un tamaño de repo de 184 GB y 91.905.110.354 parámetros totales declarados en los metadatos del Hub, el checkpoint ocupa 172 GiB en disco y permite contexto de hasta 1.048.576 tokens.

Su relevancia radica en que demuestra que un modelo MoE multimodal de gran escala puede servirse en hardware de estación de trabajo con pérdida de calidad mínima medida frente a los pesos originales: KL global de 0,01529 nats y 96,40 % de acuerdo top-1 sobre 123 conversaciones de evaluación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (DeepSeek-V4.1) con torre de visión y DSpark MTP |
| Parametros totales | 91.905.110.354 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | EXL3 `mul1` 2,5 bpw en capas MoE enrutadas; 5-6 bpw en densas/shared/indexers/head; MTP a 3,0 bpw; visión en BF16 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3, librería `exllamav3`) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es un transformer de mezcla de expertos (MoE) multimodal. Esta versión cuantizada conserva la arquitectura original y aplica cuantización EXL3 uniforme de 2,5 bpw sobre las 40 capas MoE enrutadas, sin capas a 2,0 bpw, con calibración coherente `cal_v3.1` sobre 4K tokens. Las capas densas, compartidas, indexadores y cabeza de salida se mantienen a 5-6 bpw. La torre de visión (32 bloques más aligner) permanece en BF16 sin cuantizar, y el borrador especulativo DSpark MTP de 3 capas se cuantiza a 3,0 bpw para decodificación especulativa verificada por el modelo objetivo.

Las tablas Engram FP8 (capas 1 y 14, aproximadamente 189 GiB sin cuantizar) se mantienen externas en SSD y se acceden mediante `mmap` desde los shards 47 y 48 del modelo original, evitando duplicarlas en el checkpoint. El mecanismo de atención DSA utiliza únicamente 4 capas paginadas de KV (`[2, 8, 14, 20]`) más anillos SWA fijos de 0,50 GiB, lo que permite cachear 1M de contexto en 3,13 GiB en FP16 o 2,10 GiB en Q8. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Procesamiento multimodal de imagen y texto (`image-text-to-text`), con torre de visión BF16 sin cuantizar.
- Generación de código y edición de código, con buen rendimiento medido en dominios de código (KL 0,00535 en generación de código).
- Matemáticas, con KL de 0,00616 en el dominio de matemáticas.
- Soporte de tool calling simple y paralelo (KL 0,00932 y 0,01001 respectivamente).
- Razonamiento agéntico multietapa y encadenamiento de herramientas (dominios *Agentic Coding* y *Multi-Step Tools* evaluados).
- Abstención de llamadas a herramientas (*Tool Abstention*) cuando corresponde.
- Conversación multiturno y chat general.
- Decodificación especulativa mediante DSpark MTP para acelerar la generación.
- Contexto largo de hasta 1M tokens con caché DSA paginada.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multiturno con contexto de hasta 1M tokens, lo que permite mantener el historial completo de una sesión larga sin truncar, con abstención de herramientas cuando la consulta no requiere acción.
- Generación de código en producción: soporta tool calling simple y paralelo, con KL bajo en dominios de código, y puede integrarse en pipelines de revisión o edición de código donde el modelo propone parches y llama a herramientas de validación.
- Agentes de automatización multietapa: los dominios *Agentic Coding* y *Multi-Step Tools* evaluados muestran que el modelo mantiene coherencia al encadenar llamadas a herramientas, adecuado para orquestadores que ejecutan tareas largas con múltiples pasos.
- Análisis de documentos con imagen: al conservar la torre de visión en BF16, el modelo puede procesar capturas, diagramas o documentos escaneados junto con texto en un flujo `image-text-to-text`.
- Asistente de investigación en contexto largo: con 1M de tokens de ventana, es viable cargar artículos completos, libros o bases de código extensas y hacer preguntas sobre ellos en una sola pasada.
- Razonamiento matemático asistido: el dominio de matemáticas presenta KL de 0,00616 y perplejidad cuantizada de 1,8957, lo que lo hace apto para resolución de problemas paso a paso con verificación.
- Despliegue local en estación de trabajo: para equipos que necesitan privacidad de datos, el checkpoint está pensado para ejecutarse íntegramente en 2× RTX PRO 6000 sin depender de la nube.

## Benchmarks y rendimiento

Evaluación de fidelidad de la cuantización frente a los pesos originales FP8/MXFP4 de DeepSeek-V4.1-Flash-1214, sobre 123 conversaciones reservadas de 4K tokens (268.575 tokens totales, 128.774 tokens de asistente puntuados):

| Metrica | EXL3 2,5 bpw (INT8) | EXL3 2,5 bpw (FP16) |
|---|---:|---:|
| KL global vs fuente (nats) | 0,01529 | 0,01488 |
| Acuerdo top-1 global | 96,40 % | 96,45 % |
| Perplejidad cuantizada (fuente 2,3318) | 2,3237 (−0,35 %) | 2,3234 (−0,36 %) |
| KL en contexto largo (pos 2049-4096) | 0,00961 | 0,00958 |
| Tamaño de pesos en RAM/VRAM | 172 GiB | 172 GiB |

Resultados por dominio (INT8 / FP16):

| Dominio | KL INT8 | KL FP16 | Top-1 INT8 | Top-1 FP16 |
|---|---:|---:|---:|---:|
| Generación de código | 0,00535 | 0,00507 | 97,33 % | 97,35 % |
| Matemáticas | 0,00616 | 0,00603 | 97,67 % | 97,72 % |
| Tool calls simples | 0,00932 | 0,00919 | 98,27 % | 98,41 % |
| Tool calls paralelos | 0,01001 | 0,00961 | 98,85 % | 98,88 % |
| Agentic coding | 0,02099 | 0,01855 | 98,32 % | 98,52 % |
| Multi-step tools | 0,02124 | 0,02206 | 94,23 % | 94,15 % |
| Chat general | 0,02165 | 0,02145 | 95,21 % | 95,35 % |
| Tool abstention | 0,02177 | 0,02037 | 95,02 % | 95,06 % |
| Edición de código | 0,02304 | 0,02221 | 98,52 % | 98,52 % |
| Chat corto | 0,02314 | 0,02288 | 95,58 % | 95,62 % |
| Chat multiturno | 0,03204 | 0,03139 | 93,88 % | 94,08 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 171,2 GiB de pesos totales (165,3 GiB texto + 0,9 GiB visión + 5,1 GiB MTP) sobre 192 GB de VRAM, dejando ~20 GiB para caché KV de 1M, scratch y CUDA graphs.
- GPU recomendadas: 2× NVIDIA RTX PRO 6000 Blackwell de 96 GB (95,6 GiB utilizables por GPU); el checkpoint está diseñado para este perfil concreto.
- Cabe en consumer GPU: no; requiere 192 GB de VRAM agregada.
- Opciones de despliegue: ExLlamaV3 (v1.7.1) con Pipeline Split (`autosplit`) o `TP=2`. Para `TP=2` con MTP, los 3 bloques del borrador se reparten 2+1 porque DSpark MTP no soporta tensor parallelism (`supports_tp: false`).
- Modos de lanzamiento sugeridos: Full Stack con MTP y contexto 1M FP16; `TP=2` sin MTP en VRAM con 1M FP16 (~166,2 GiB de pesos, ~83,1 GiB/GPU); `TP=2` con MTP 3 bpw y KV Q8 (`k8/v8`, 2,10 GiB/GPU) con `max_batch_size=4`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3-2xRTX-PRO-6000 | 91.905.110.354 | 1.048.576 | MIT | Hugging Face (Mia-AiLab) |
| DeepSeek-V4.1-Flash-1214 (original FP8/MXFP4) | no disponible | 1.048.576 | MIT | Hugging Face (deepseek-ai) |
| Otras cuantizaciones EXL3 del mismo base | no disponible | no disponible | MIT | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas de otros autores o de la misma categoría.

## Limitaciones y advertencias

- Requiere las tablas Engram FP8 externas (shards 47 y 48 del modelo original, ~189 GiB) accesibles en SSD mediante `mmap`; sin ellas el modelo no funciona correctamente.
- El checkpoint está optimizado para 2× RTX PRO 6000 Blackwell con 192 GB de VRAM; otros perfiles de hardware requieren reconfiguración o no son viables.
- DSpark MTP no soporta tensor parallelism, lo que condiciona el reparto en modo `TP=2`.
- Idiomas soportados únicamente inglés y chino; no hay datos de rendimiento en castellano.
- Riesgo de alucinación no cuantificado en la información disponible; los datos publicados son de fidelidad de cuantización, no de calidad absoluta del modelo.
- Sesgos conocidos: no disponible.
- Licencia MIT, sin restricciones conocidas para uso comercial, pero el modelo base y las tablas Engram externas deben cumplir su propia licencia.
- La cuantización a 2,5 bpw introduce una degradación medible (KL global 0,01529, acuerdo top-1 96,40 %); en dominios como chat multiturno el acuerdo baja al 93,88 %.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan comparar calidad absoluta frente a otros modelos.

## Enlaces

- Hugging Face: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-2xRTX-PRO-6000
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
