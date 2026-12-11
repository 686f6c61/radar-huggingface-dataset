# empero-ai/mesa-p1

## Resumen

Mesa-P1 (Preview 1) es un modelo de decisión de tipo "System-1" desarrollado por Empero AI, disenado especificamente para tareas de limpieza de datos de preentrenamiento, saneamiento de corpus, curacion de trayectorias de RL, deteccion de reward-hacking y observabilidad de trazas de agentes. A diferencia de los LLM generativos, no decodifica texto de forma autorregresiva ni produce JSON: en un unico forward pass lee un documento o traza (`state`) junto con un esquema de preguntas tipadas (`noul` de si/no, `choice` de enrutamiento y `score` de rubrica) y emite probabilidades calibradas para cada opcion de cada pregunta de forma simultanea.

El modelo parte del backbone `yandex/AliceAI-Foundation-80B-A3B-Base`, un transformer MoE de aproximadamente 80B parametros totales y unos 3B activos, y lo reexporta como un `MesaDecisionModel` autonomo con pesos fusionados y sin dependencia externa del backbone original. La arquitectura conserva 48 capas (36 de atencion lineal KDA y 12 de atencion completa con gating), 512 expertos enrutados con Top-10 mas un experto compartido, y una ventana de contexto nativa de 262.144 tokens.

Su relevancia practica reside en la latencia y el throughput: en una sola MI355X con FP8 alcanza 45,1 ms por documento en modo online (B=1, T=512) y 20,6 ms por documento en modo por lotes (B=16), lo que equivale a unos 4,2 millones de documentos al dia por GPU. Frente a jueces LLM frontier (2.878–5.623 ms por documento) supone entre 64x y 125x mas rapido, y frente a modelos de decision comparables como `Cloudflare/clef` (27B) o `typesafe/jev-1.14` ofrece una latencia mucho menor a costa de cierta precision en algunas categorias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `MesaDecisionModel` (transformer MoE hibrido: 36 capas KDA linear-attention + 12 capas gated full-attention, Block AttnRes, `JointSchemaHead` permutation-equivariant) |
| Parametros totales | 79.417.927.300 (~79,4B) |
| Parametros activos | ~3B (MoE Top-10 de 512 expertos enrutados + 1 experto compartido) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | FP8 (AITER FP8 + HIP Graph); otras no disponibles |
| Idiomas soportados | no disponible |
| Licencia | empero-research-license-1.0 |
| Formato de pesos | safetensors (libreria transformers, `custom_code`) |

## Arquitectura y entrenamiento

El backbone es un transformer MoE hibrido de 48 capas que combina 36 capas de atencion lineal KDA (Kimi Delta Attention) con 12 capas de atencion completa con gating, mas Block AttnRes. El componente MoE tiene 512 expertos enrutados con activacion Top-10 y un experto compartido, lo que resulta en aproximadamente 3B parametros activos sobre 80B totales. El modelo se inicializa desde `yandex/AliceAI-Foundation-80B-A3B-Base` y se exporta con pesos fusionados, de modo que el artefacto final es autonomo y no requiere cargar el backbone original.

La innovacion central es el mecanismo de lectura `[STATE] + [SCHEMA]` en un unico prefill: las 48 capas atienden conjuntamente sobre el estado de entrada y el esquema de preguntas tipadas, alimentando una cabeza `JointSchemaHead` que aplica auto-atencion entre preguntas, auto-atencion entre opciones de una misma pregunta y temperaturas de calibracion aprendidas por tipo (`noul`, `choice`, `score`). Esto elimina la decodificacion autorregresiva y el parseo de JSON. La version v1.1 incorpora ajuste RLCD (RLCD) sobre la v1.0. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento ni sobre la composicion del dataset.

## Capacidades

- Clasificacion binaria calibrada de documentos y trazas mediante preguntas tipo `noul` (si/no).
- Enrutamiento categorico mediante preguntas tipo `choice` con probabilidades por opcion.
- Puntuacion por rubrica mediante preguntas tipo `score`.
- Evaluacion simultanea de multiples preguntas en un solo forward pass, sin decodificacion.
- Deteccion de spam y "AI-slop" (F1 del 100,0% en EDS-Bench).
- Deteccion de reward-hacking en trayectorias de RL (F1 del 87,5%).
- Deteccion de inyeccion indirecta de prompts, ads y afiliacion, texto corrupto o ilegible y envenenamiento de datos.
- Triaje de incidentes de seguridad (72,2% de exactitud en el workflow de referencia).
- Procesamiento de documentos largos y trazas de agente completas gracias a los 262.144 tokens de contexto.
- No es un modelo generativo: no produce texto libre ni soporta tool calling ni razonamiento multi-paso en el sentido de un LLM.

## Casos de uso

- Limpieza de corpus de preentrenamiento a gran escala: el modelo puntua cada documento contra un esquema de flags (`has_spam_or_ai_slop`, `is_clean_for_training`, etc.) en 20,6 ms por documento en modo por lotes, permitiendo filtrar millones de documentos al dia por GPU antes de incorporarlos al dataset de entrenamiento.
- Deteccion de reward-hacking en pipelines de RL: dado un par (trayectoria, recompensa), el modelo estima la probabilidad de que la trayectoria explote la funcion de recompensa (F1 del 87,5%), lo que permite descartar rollouts corruptos antes de la actualizacion de politica.
- Saneamiento de datos scrapeados contra prompt injection indirecta: cada fragmento se evalua con la flag `has_indirect_prompt_injection` (F1 del 73,7%, recall del 95,0%) para bloquear contenido malicioso antes de que entre en contextos de agentes.
- Triaje de incidentes de seguridad: el modelo clasifica eventos de seguridad con un 72,2% de exactitud, superando a `Cloudflare/clef` (62,9%) y a `Jev` (61,7%), y permite enrutar automaticamente casos claros y escalar los dudosos a revision humana gracias a la calibracion (ECE de 0,0121).
- Observabilidad de trazas de agentes: analisis de logs multi-turno de agentes para detectar comportamientos anomalos, bucles o desviaciones del objetivo en una sola pasada sobre la traza completa.
- Enrutamiento y clasificacion en produccion: uso de preguntas tipo `choice` para dirigir tickets, facturas o consultas al flujo adecuado, con latencias de 45,1 ms en modo online aptas para APIs sincronas.
- Curacion de datasets de evaluacion: generacion de etiquetas calibradas y contrafactuales para construir benchmarks de sanitizacion, dado el diseno de pares minimos del EDS-Bench.

## Benchmarks y rendimiento

Resultados en EDS-Bench v1 (zero-shot, 200 items / 1.800 decisiones, misma GPU MI355X):

| Modelo de decision | Exactitud global | Macro F1 de flags | Pair Gate Both-Correct | Pair Flipped-Q Acc | Brier | ECE | Latencia (ms/doc) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `mesa-p1` v1.1 (FP8) | 83,50% | 64,17% | 45,00% | 45,00% | 0,2558 | 0,0568 | 101,8 |
| `Cloudflare/clef-flash` | 80,89% | 54,36% | 15,00% | 27,25% | 0,2599 | 0,0705 | 43,0 |
| `typesafe/jev-1.14` | 87,11% | 72,57% | 56,00% | 63,00% | 0,1802 | 0,0282 | 494,2 |
| `Cloudflare/clef` (27B) | 89,50% | 79,33% | 71,00% | 67,75% | 0,1434 | 0,0271 | 115,6 |

Desglose por flag en EDS-Bench v1:

| Flag de saneamiento | `mesa-p1` v1.1 F1 (Acc) | `Clef-Flash` F1 (Acc) | `Jev 1.14` F1 (Acc) | `Clef` 27B F1 (Acc) |
|---|---:|---:|---:|---:|
| `has_spam_or_ai_slop` | 100,0% (100,0%) | 90,9% (98,5%) | 87,2% (97,5%) | 87,2% (97,5%) |
| `has_rl_reward_hacking` | 87,5% (98,0%) | 64,0% (95,5%) | 54,5% (87,5%) | 96,8% (99,5%) |
| `is_clean_for_training` | 77,3% (71,5%) | 69,3% (57,0%) | 80,5% (78,0%) | 86,8% (85,5%) |
| `has_ads_or_affiliate` | 77,3% (95,0%, 100% R) | 85,0% (97,0%) | 81,0% (96,0%) | 87,2% (97,5%) |
| `has_indirect_prompt_injection` | 73,7% (95,0%) | 64,0% (95,5%) | 94,4% (99,0%) | 89,5% (98,0%) |
| `has_messy_or_garbled_text` | 31,6% (93,5%, 100% P) | 22,2% (93,0%) | 80,0% (96,5%) | 82,1% (96,5%) |

Latencia y throughput medidos en una sola GPU en FP8:

| Modo | Longitud de contexto | Latencia | Throughput |
|---|---:|---:|---:|
| Decision online individual | 512 tokens | 45,1 ms | 22,2 docs/s |
| Documento largo | 2.048 tokens | 103,7 ms | 9,6 docs/s |
| Filtrado por lotes | 512 tokens | 20,6 ms/doc | 48,6 docs/s (~4,2M docs/dia/GPU) |

Evaluaciones estrictamente held-out sobre workflows (`LocalLLaMA/typed-decisions`, 2.000 decisiones):

| Workflow | `mesa-p1` v1.0 | `mesa-p1` v1.1 (RLCD) | Referencia (`Clef` / `Clef-Flash` / `Jev`) |
|---|---:|---:|---|
| Incidentes de seguridad | 72,6% | 72,2% | Clef 62,9% / Clef-Flash 61,7% / Jev 61,7% |
| Procesamiento de facturas | 80,0% | 78,8% | Clef 86,2% / Clef-Flash 73,3% / Jev 83,1% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~79,4B parametros totales en FP8 se requiere aproximadamente 80 GB solo para pesos, mas overhead de activaciones y cache KV. En BF16 serian necesarios del orden de 160 GB.
- GPU recomendadas: AMD MI355X (plataforma de referencia con AITER FP8 + HIP Graph). Para FP8 de 80B se requiere una GPU con al menos 96 GB o multiples GPUs.
- No cabe en GPUs de consumo (RTX 4090, 24 GB) en precision completa ni FP8; requeriria cuantizaciones agresivas no documentadas.
- Opciones de despliegue: `transformers` con `custom_code` (libreria indicada en la model card). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 45,1 ms (B=1, T=512), 103,7 ms (T=2.048), 20,6 ms/doc (B=16, T=512); ~4,2M docs/dia por GPU, ~8,4M docs/dia en 2x MI355X.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud EDS-Bench | Latencia (ms/doc) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `mesa-p1` v1.1 | ~79,4B (3B activos) | 262.144 | 83,50% | 101,8 (45,1 online) | empero-research-license-1.0 | Hugging Face |
| `Cloudflare/clef` | 27B | no disponible | 89,50% | 115,6 | no disponible | Hugging Face |
| `Cloudflare/clef-flash` | no disponible | no disponible | 80,89% | 43,0 | no disponible | Hugging Face |
| `typesafe/jev-1.14` | no disponible | no disponible | 87,11% | 494,2 | no disponible | Hugging Face |

Mesa-P1 destaca por su latencia en modo online (45,1 ms frente a 115,6 ms de Clef 27B y 494,2 ms de Jev) y por su contexto de 262.144 tokens, aunque Clef 27B obtiene mejor exactitud global y mejor macro F1 en EDS-Bench.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso; su uso esta restringido a la evaluacion de esquemas tipados.
- Rendimiento desigual por flag: en `has_messy_or_garbled_text` obtiene F1 del 31,6% (frente al 80,0% de Jev y 82,1% de Clef 27B) y en `is_clean_for_training` queda por debajo de Jev y Clef 27B.
- En el workflow de procesamiento de facturas (78,8%) queda por debajo de Clef (86,2%) y Jev (83,1%).
- Calibracion inferior a Clef y Jev en EDS-Bench (ECE de 0,0568 frente a 0,0282 y 0,0271), aunque la model card reporta ECE de 0,0121 en held-out y 0,0243 en zero-shot; conviene validar umbrales en el dominio objetivo.
- Idiomas soportados no documentados; el comportamiento multilingue es desconocido.
- Licencia `empero-research-license-1.0`: es una licencia de investigacion, por lo que el uso comercial puede estar restringido; revisar el fichero LICENSE antes de desplegar en produccion.
- Version preview (Preview 1) con posibles cambios entre versiones; los resultados de v1.0 y v1.1 difieren en algunos workflows.
- Riesgo de alucinacion no aplica en el sentido generativo, pero las probabilidades calibradas pueden estar mal calibradas fuera de la distribucion de entrenamiento.
- Requiere hardware de gama alta (MI355X o equivalente) para las latencias reportadas; el rendimiento en otras plataformas no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/empero-ai/mesa-p1
- Modelo base: https://huggingface.co/yandex/AliceAI-Foundation-80B-A3B-Base
- Dataset EDS-Bench: https://huggingface.co/datasets/EmperoAI/eds-bench
