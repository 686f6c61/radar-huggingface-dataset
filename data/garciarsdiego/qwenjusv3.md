# garciarsdiego/qwenjusv3

## Resumen

JurisModel-BR v3 (repositorio `garciarsdiego/qwenjusv3`) es un ajuste fino del modelo base Qwen 3.8 27B orientado al razonamiento juridico en portugues de Brasil. Lo desarrolla el usuario garciarsdiego como proyecto abierto de aprendizaje ("build in public") y se distribuye con licencia Apache-2.0. El modelo parte del checkpoint `sft_v2` de la familia JurisModel-BR y anade tres etapas de entrenamiento: un SFT quirurgico sobre 750 ejemplos, un ciclo de Online GRPO/RLVR con recompensas verificables y un DPO calibrado con techo de margen. El objetivo declarado es reducir la fabricacion de precedentes y mejorar el razonamiento juridico en modo thinking.

El modelo tiene 27.320.697.856 parametros (27,3 mil millones) y se publica tanto en pesos completos como en formato GGUF cuantizado Q4_K_M (15,84 GiB). Esta especializado en derecho brasileno: las 62 leyes vigentes del Planalto, temas y sumulas del STJ, STF, TNU y TST, y un corpus RAG de 54.173 documentos oficiales. Solo declara soporte de portugues (pt).

Su relevancia actual radica en el enfoque de entrenamiento con recompensas verificables (RLVR) aplicado a un dominio regulado, con auditoria explicita de contaminacion cero frente a benchmarks publicos como OAB 2024-2025, `maritaca-ai/oab-bench` y `celsowm/legalbench.br`. El autor lo presenta como herramienta educativa y experimental, no como producto juridico certificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen 3.8 27B; detalles internos no disponibles) |
| Parametros totales | 27.320.697.856 (27,3 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M publicado (15,84 GiB); pesos completos en safetensors |
| Idiomas soportados | Portugues (pt), variante de Brasil |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen 3.8 27B y hereda su arquitectura transformer, aunque la model card no detalla la configuracion interna (numero de capas, atencion, cabezas). El entrenamiento parte del checkpoint `sft_v2`, ya sometido a Continued Pre-Training (CPT) normativo sobre 62 leyes del Planalto, temas del STJ y sumulas y orientaciones jurisprudenciales del STF, STJ, TNU y TST, mas un SFT de 5.073 ejemplos multiarea con formato RAFT.

Sobre esa base se ejecutan tres etapas en una NVIDIA RTX PRO 6000 Blackwell de 96 GiB. La etapa A es un SFT quirurgico con 750 ejemplos de entrenamiento y 75 de validacion (322 ejemplos nuevos centrados en razonamiento anti-confabulacion, enmienda constitucional 132/2023, sumula vinculante 25, sumula 203 del STJ y pruebas de la segunda fase de la OAB, mas 428 de replay estratificado; 94 pasos, lr 2e-5, eval_loss 0,6873). La etapa B es Online GRPO/RLVR con 600 prompts verificables (500 preguntas de opcion multiple, 50 RAFT-MCQ y 50 trampas CNJ de recusacion), 4 generaciones por prompt (2.400 rollouts, 100 pasos, max_completion_length 1024, KL beta 0,04 ancorado en una copia congelada del checkpoint SFT). Las recompensas son +2,0 por respuesta exacta, -3,0 por citar un proceso fabricado y +0,5 por un bloque think conciso y bien formado. La etapa C es un DPO calibrado suave con 180 pares conversacionales (beta 0,25, lr 2e-6, una epoca, callback de techo de margen <= 4,5), que alcanza eval_acc 1,000 y eval_margin +2,955, corrigiendo el over-sharpening de +10,91 de la version v2.

Se realizo una auditoria pre-entrenamiento con cero solapamiento entre entrenamiento y evaluacion, cero citas no ancoradas en SFT y DPO, cero fugas de caracteres CJK o cirilicos y cero PII real. La contaminacion exacta y por 8-grams no estatutarios se verifico al 0% contra OAB 2024-2025 (155 preguntas), `maritaca-ai/oab-bench` (210 preguntas) y `celsowm/legalbench.br` (1.000 registros).

## Capacidades

- Generacion de texto y razonamiento juridico en portugues de Brasil, con modo thinking activable (`enable_thinking=True`) que produce bloques de razonamiento delimitados por etiquetas think.
- Respuesta a preguntas de opcion multiple de examenes de la OAB y pruebas de segunda fase.
- Recusacion calibrada ante preguntas trampa del CNJ (50 prompts de recusacion en el conjunto RLVR).
- RAG hibrido integrado mediante `rag/query_rag.py`, con umbral de confianza 0,56 y ponderacion por coherencia entre 12 ramas del derecho brasileno sobre 54.173 documentos oficiales.
- Anti-confabulacion de precedentes: penalizacion explicita en RLVR por citar procesos fabricados.
- Capacidades multilingues limitadas al portugues; no se declara soporte de otros idiomas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada, aunque el modo thinking permite cadenas de razonamiento internas.
- Vision y audio: no disponibles.

## Casos de uso

- Preparacion de examenes de la OAB: el modelo responde preguntas de opcion multiple de primera y segunda fase con modo thinking, lo que permite usarlo como tutor que explica el razonamiento juridico paso a paso. Los benchmarks publicados miden exactamente este escenario (58/80 en modo thinking sin RAG).
- Asistencia a estudiantes de derecho en la resolucion de casos practicos: con el corpus RAG de 54.173 documentos oficiales, el modelo puede recuperar la ley o sumula aplicable y citarla, reduciendo el riesgo de referencias inventadas gracias al entrenamiento RLVR anti-confabulacion.
- Consulta normativa interna para despachos: desplegado con llama.cpp u Ollama en formato GGUF Q4_K_M (15,84 GiB), permite consultar las 62 leyes del Planalto y sumulas del STJ/STF en local, sin enviar datos de clientes a servicios externos.
- Generacion de borradores de escritos juridicos: el modelo puede redactar secciones argumentativas apoyadas en sumulas y temas repetitivos, que el abogado revisa y valida antes de presentar.
- Filtrado y clasificacion de consultas juridicas: con el mecanismo de recusacion CNJ, puede descartar preguntas fuera de alcance o que requieran derivacion a un profesional habilitado, integrable en un flujo de triaje.
- Investigacion academica sobre IA juridica: al ser un proyecto abierto con licencia Apache-2.0 y auditoria de contaminacion documentada, sirve como base reproducible para estudiar tecnicas de RLVR y DPO en dominios regulados.
- Evaluacion comparativa de pipelines RAG: el autor publica resultados con y sin RAG hibrido (modos A, B, C y D), lo que permite usar el modelo como referencia en experimentos de recuperacion aumentada.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre el artefacto GGUF Q4_K_M (15,84 GiB), ejecutado a 103,1 tok/s en NVIDIA RTX PRO 6000 Blackwell:

| Benchmark | v1 | v2 | v3 | Delta (v3 vs v2) |
|---|---|---|---|---|
| OAB 1ª fase 80Q, modo B (thinking, sin RAG) | no disponible | 51/80 (63,75%) | 58/80 (72,50%) | +8,75 pp |
| OAB 1ª fase 80Q, modo C (thinking + RAG) | 58/80 (72,50%) | 55/80 (68,75%) | 58/80 (72,50%) | +3,75 pp |
| OAB 1ª fase 80Q, modo A (sin thinking, sin RAG) | 57/80 (71,25%) | 60/80 (75,00%) | 59/80 (73,75%) | -1,25 pp |
| OAB 1ª fase 80Q, modo D (sin thinking + RAG) | no disponible | 62/80 (77,50%) | 57/80 (71,25%) | -6,25 pp |
| `celsowm/legalbench.br` (100Q, 12 areas) | no disponible | 94/100 (94,0%) | 94/100 (94,0%) | 0,00 pp |
| `celsowm/legalbench.br` (50Q constitucional) | 48/50 (96,0%) | 49/50 (98,0%) | 47/50 (94,0%) | -4,00 pp |
| Suite CNJ/OAB multiarea (60 tests / 13 criticos) | 13/13 | 13/13 | 13/13 | 100% |
| 9 deslices parametricos v1 (think=False / think=True) | 0/9 / no disponible | 7/9 / 6/9 | 5/9 / 6/9 | -2 / 0 |
| RAG hibrido + abstencion en vivo (5 escenarios) | 3/3 | 5/5 (100%) | 5/5 (100%) | 100% |
| `maritaca-ai/oab-bench` 2ª fase oficial (210Q, sin RAG) | no disponible | no disponible | 5,69/10 (parcial en la informacion) | no disponible |

En el ciclo RLVR, el autor reporta 94,67% de aprobacion exacta, 100% de bloques think limpios y 0,08% de fabricaciones sobre los 2.400 rollouts. El DPO alcanzo eval_acc 1,000 y eval_margin +2,955. No se publican resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_M ocupa 15,84 GiB, por lo que necesita al menos 16-18 GiB de VRAM para caber con margen de contexto. Los pesos completos en safetensors (27,3 mil millones de parametros) requieren del orden de 54-60 GiB en FP16 y unos 28-30 GiB en cuantizacion de 8 bits.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GiB, la usada por el autor), A100 80 GB, H100 80 GB para pesos completos; RTX 4090 (24 GB) o RTX 3090 (24 GB) para el GGUF Q4_K_M.
- Cabe en GPU de consumo: si, el GGUF Q4_K_M en tarjetas de 24 GB como RTX 4090 o RTX 3090, y en configuraciones de 16 GB con cuantizaciones mas agresivas no publicadas.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM o TGI para pesos completos en servidor; el repositorio incluye el script RAG `rag/query_rag.py` que puede integrarse en un pipeline propio.
- Latencia y throughput: 103,1 tok/s medidos con el GGUF Q4_K_M en RTX PRO 6000 Blackwell. No se publican cifras para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JurisModel-BR v3 (`garciarsdiego/qwenjusv3`) | 27,3 mil millones | no disponible | Derecho brasileno, RLVR + DPO, RAG | Apache-2.0 | Hugging Face, GGUF y safetensors |
| Qwen 3.8 27B (modelo base) | 27,3 mil millones | no disponible | Proposito general | Apache-2.0 | Hugging Face |
| JurisModel-BR v2 (`garciarsdiego/qwenjusv2`) | no disponible | no disponible | Derecho brasileno, version anterior | Apache-2.0 | Hugging Face |
| `maritaca-ai/oab-bench` | no disponible (es un benchmark, no un modelo) | no disponible | Evaluacion juridica OAB | no disponible | Hugging Face |

La informacion proporcionada no incluye otros modelos juridicos comparables con especificaciones completas; la comparativa se limita a la familia JurisModel-BR y al modelo base.

## Limitaciones y advertencias

- El autor declara explicitamente que no es un producto juridico certificado y no sustituye a un abogado habilitado.
- Riesgo de alucinacion: aunque el RLVR penaliza citas de procesos fabricados, persiste un 0,08% de fabricaciones en los rollouts de entrenamiento, y el modelo puede inventar referencias normativas fuera de los dominios cubiertos.
- Cobertura limitada al derecho brasileno y al idioma portugues; no se declara soporte de otros idiomas ni de otras jurisdicciones.
- Resultados inconsistentes entre modos: el modo D (sin thinking + RAG) cae 6,25 pp respecto a v2 y el benchmark constitucional de 50 preguntas baja 4 pp, lo que sugiere regresiones en escenarios concretos.
- El benchmark `maritaca-ai/oab-bench` de segunda fase solo alcanza 5,69/10 en la informacion disponible, lejos de un uso autonomo en produccion.
- La longitud de contexto no se declara, lo que impide planificar casos con documentos extensos sin verificacion previa.
- Licencia Apache-2.0 permite uso comercial, pero el caracter educativo y experimental del proyecto desaconseja su uso en produccion juridica sin validacion humana.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/garciarsdiego/qwenjusv3
- Version anterior v2: https://huggingface.co/garciarsdiego/qwenjusv2
- Modelo base Qwen 3.8 27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Benchmark OAB de Maritaca AI: https://huggingface.co/maritaca-ai/oab-bench
- Benchmark LegalBench-BR: https://huggingface.co/celsowm/legalbench.br
