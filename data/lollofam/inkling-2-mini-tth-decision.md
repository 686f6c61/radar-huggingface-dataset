# lollofam/Inkling-2-Mini-TTH-Decision

## Resumen
Inkling-2-Mini-TTH-Decision es un adaptador de clasificación calibrada y razonamiento selectivo ("Think-Then-Head") construido sobre el modelo base `thinkingmachines/Inkling-2-Mini` (26,4B parámetros totales, 3,4B activos). Lo publica Lorenzo Famiglini (usuario `lollofam` en Hugging Face) y propone un enfoque híbrido de "sistema 1 / sistema 2": en una primera pasada se realiza un único prefill bidireccional que se detiene en la capa 17 y puntúa entre 1 y 64 preguntas tipadas en paralelo sin generar ningún token; solo las preguntas con margen insuficiente (`margin < tau`) disparan una traza breve de razonamiento con etiquetas think (mediana de 83 tokens) antes de volver a puntuarse.

El modelo resuelve un problema concreto de producción: obtener decisiones estructuradas y calibradas (intención, elección múltiple, ranking, puntuación) sobre contextos largos de hasta 16.384 tokens con coste de generación cero en la mayoría de los casos. Emplea `FlexAttention` fusionada y bidireccional con sink gating, y expone cinco modalidades (`noul`, `choice`, `score`, `multi_choice`, `rank`) compartiendo una única codificación `[STATE]`.

Es relevante ahora porque demuestra que un modelo MoE de 26,4B puede servir como clasificador calibrado de alta precisión con latencia inferior a 1.000 ms en una RTX PRO 6000, compitiendo en el ranking público Decision Index 0.3 (puesto 210 de 407) con modelos de 27B como Vega 27B y Kev 27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Inkling-2-Mini) con adaptador LoRA y cabeza de decisión calibrada; prefill bidireccional con FlexAttention fusionada |
| Parametros totales | 26,4B (modelo base) |
| Parametros activos | 3,4B (modelo base, MoE) |
| Longitud de contexto | Hasta 16.384 tokens (prefill); razonamiento selectivo limitado por defecto a 2.048 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento
El modelo parte de `thinkingmachines/Inkling-2-Mini`, un MoE de 26,4B parámetros totales con 3,4B activos, y le añade un adaptador LoRA junto con una cabeza de decisión calibrada. La innovación principal es el esquema Think-Then-Head en dos pasadas: la pasada 1 ejecuta un prefill bidireccional completo que se detiene en la capa 17 y puntúa simultáneamente hasta 64 preguntas tipadas sin emitir tokens; la pasada 2 activa únicamente una traza breve de razonamiento (etiquetas think, mediana de 83 tokens, presupuesto por defecto `max_think_tokens=128`) para las preguntas cuyo margen cae por debajo del umbral `tau`, y vuelve a puntuarlas combinando logits mediante un blend (`alpha_on=0.4533` leído de `calibration_v40.json`).

El entrenamiento incluye contexto largo real (8.500 ejemplos de entrenamiento y 1.050 de `id_val` disjuntos en el rango 2k–8k tokens), una puerta OOD calibrada `max_logit_ood_gate` que sustituye al offset fijo de "NONE" (mejora SGD de 67,5% a 75,5%) y un generador `SoT-TokenSkip` con router de prefijo determinista opcional. Se probó un generador RL con SimPO y se descartó por perder 6,0 puntos en MMLU-Pro. La evaluación se realizó sobre el conjunto Decision Index 0.3 (49/49 familias, 144.058 filas, 503.665 preguntas, 99,18% de cobertura), excluyendo DI 0.3 y Blind-5 del entrenamiento y la calibración.

## Capacidades
- Clasificación calibrada en cinco modalidades: `noul` (sí/no/desconocido), `choice`, `score`, `multi_choice` y `rank`.
- Puntuación paralela de entre 1 y 64 preguntas tipadas sobre un único `[STATE]` compartido.
- Razonamiento selectivo con etiquetas think activado solo cuando el margen es bajo (`margin < tau`), con presupuesto configurable (`max_think_tokens`).
- Modos de ejecución explícitos: `loop2` (salida temprana en bucle 2, 30 capas, 0 tokens), `s1` (prefill bidireccional completo en capa 17, 0 tokens), `tth_per_question` (por defecto), `tth_record` y `tth_full`.
- Prefijo de prompt opcional de 0 parámetros (`think_prefix`): `"auto"` selecciona una pista corta según las claves de `state`, `"none"` lo desactiva o se pasa una cadena literal.
- Puerta OOD calibrada (`max_logit_ood_gate`) para detectar entradas fuera de distribución y responder "NONE" de forma fiable.
- Soporte de contexto largo hasta 16.384 tokens con `FlexAttention` fusionada (2,8x–5,0x más rápida que `chunk_q=256`).
- Capacidad multilingüe: no disponible en la información proporcionada.

## Casos de uso
- Enrutamiento de intención en atención al cliente: con un `[STATE]` que contiene la consulta del usuario, el modelo clasifica la intención entre un conjunto cerrado de categorías en modo `s1` con 0 tokens generados, lo que permite latencias muy bajas en un pipeline de triaje de tickets.
- Moderación y verificación de contenido en contexto largo: el prefill bidireccional de hasta 16.384 tokens permite puntuar contratos, hilos de conversación o documentos completos con preguntas paralelas de cumplimiento (por ejemplo ContractNLI, con 80,1% reportado) sin fragmentar el contexto.
- Clasificación multi-etiqueta en pipelines de datos: las modalidades `multi_choice` y `score` permiten asignar varias etiquetas o puntuaciones ordinales a cada registro en una sola pasada, útil para anotación automática de datasets y control de calidad.
- Detección de consultas fuera de dominio: la puerta OOD calibrada (`max_logit_ood_gate`) responde "NONE" ante entradas fuera de distribución, lo que sirve para derivar a un humano o a un modelo mayor las consultas que el clasificador no cubre.
- Ranking de candidatos en recuperación: la modalidad `rank` permite ordenar respuestas o documentos candidatos en una única llamada, integrándose como re-ranker en pipelines RAG con contexto de hasta 16.384 tokens.
- Evaluación de agentes y herramientas: el modelo reporta resultados en familias de tool calling (BFCL 97,8%, ToolRet 92,5%, API-Bank 67,5%) en modo `s1`, por lo que puede usarse como verificador de decisiones de agentes en producción sin coste de generación.
- Razonamiento con presupuesto variable: en tareas de matemáticas o lógica con margen bajo, el modo `tth_per_question` activa una traza breve de razonamiento (mediana de 83 tokens) y, si la latencia no es crítica, se puede subir `max_think_tokens` a 256–1024 para preguntas de varios pasos.

## Benchmarks y rendimiento

| Modo | Macro Skill | Micro Acc | Macro Acc | ECE10 | EC_g | Public Rank (pub) |
|---|---:|---:|---:|---:|---:|---:|
| Thinking OFF (0-tok S1) | 54,41 | 86,69% | 65,81% | 0,0357 | 0,9460 | #222 / 407 |
| Thinking ON (SoT-TokenSkip) | 56,88 | 87,54% | 68,69% | 0,0314 | 0,9538 | #210 / 407 |

Resultados por familia en modo `s1` (0 tokens): BFCL 97,8%, ToolRet 92,5%, ContractNLI 80,1%, SGD 67,9%, API-Bank 67,5%.

Comprobaciones held-out en modo `s1`: Blind-5 82,50% (n=800, EC_g 0,9562), OOD-Dev 76,25% (n=240), SGD 75,50% (n=200), `v40_long_idval` 77,52% (n=1.050, 2k–8k tokens).

Sobre 51.999 trazas generadas (50.905 repuntuadas tras el filtro de >= 12 tokens), la longitud mediana es de 83 tokens, con un 6,03% truncadas y un 0,0% de trazas perezosas (< 12 tokens).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 0,7 GB (adaptador LoRA y artefactos), pero el modelo base de 26,4B parámetros totales requiere cargar los pesos completos. Con cuantización de 4 bits se situaría en torno a 13–15 GB, aunque el dato no está publicado.
- GPU recomendadas: el autor reporta latencias inferiores a 1.000 ms en una RTX PRO 6000 con `max_think_tokens=128`. No se especifican otras GPU.
- Cabe en GPU de consumo: no disponible; con 26,4B parámetros totales y 3,4B activos, una cuantización agresiva podría caber en GPU de 24 GB, pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: el quickstart usa la librería `inkling_tth` con `transformers` (`InklingTTH.from_pretrained`), `max_seq_length=16384`, `use_flex_attention=True` y `full_attention_bidirectional=True`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia inferior a 1.000 ms en RTX PRO 6000 con presupuesto de razonamiento de 128 tokens; `FlexAttention` fusionada es 2,8x–5,0x más rápida que `chunk_q=256`. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro Skill (DI 0.3 pub) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-TTH-Decision (Thinking ON) | 26,4B totales / 3,4B activos | 16.384 | 56,88 (#210/407) | Apache 2.0 | Hugging Face |
| Vega 27B | 27B (no confirmado) | No disponible | 56,97 | No disponible | No disponible |
| Kev 27B | 27B (no confirmado) | No disponible | 56,69 | No disponible | No disponible |
| Cloudflare clef-omni 30B-A3B | 30B totales / 3B activos | No disponible | 56,54 | No disponible | No disponible |
| Cloudflare clef-flash | No disponible | No disponible | 56,15 | No disponible | No disponible |

Los datos de comparación provienen del ranking público Decision Index 0.3 (`pub`, 407 modelos, 2026-12-21) citado por el autor. No se dispone de información detallada de arquitectura, contexto o licencia de los modelos comparados en la documentación proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: el modelo es un clasificador, no un generador abierto; el riesgo se concentra en la selección de categoría cuando el margen es bajo y en la puerta OOD, que puede clasificar como "NONE" entradas legítimas o aceptar entradas fuera de dominio.
- Limitaciones de contexto: el razonamiento selectivo (`tth_per_question`, `tth_record`) solo se aplica a entradas de hasta 2.048 tokens; las familias de contexto largo permanecen en modo `s1` de 0 tokens. `tth_full` fuerza razonamiento incluso por encima de 2.048 tokens, pero no es el modo por defecto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base `thinkingmachines/Inkling-2-Mini`, que no se detalla en la información proporcionada.
- Caveats para producción: el 6,03% de las trazas generadas se truncan; el presupuesto por defecto `max_think_tokens=128` prioriza latencia sobre profundidad de razonamiento y puede degradar tareas de verificación (RAGTruth, HoVer). Los splits privados (`same_skills`, `new_domains`) no se evaluaron localmente. El generador RL con SimPO se descartó por una pérdida de 6,0 puntos en MMLU-Pro, lo que sugiere que el ajuste con RL en este esquema no está resuelto. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es inexistente.

## Enlaces
- Hugging Face: https://huggingface.co/lollofam/Inkling-2-Mini-TTH-Decision
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Código en GitHub: https://github.com/lorenzofamiglini/inkling-2-mini-tth
- Referencias arXiv citadas en las etiquetas: arxiv:1706.04599, arxiv:1911.11132, arxiv:2312.03732, arxiv:2412.05496, arxiv:2502.12067, arxiv:2503.05179
