# byjameson/atom-zero-63m-balanced

## Resumen

Atom Zero 63M es un modelo de lenguaje de tipo decoder-only transformer con 63,4 millones de parametros, desarrollado por byjameson (Gökhan Çava) dentro del proyecto Atom Zero. Se trata del tier "tiny" de una familia escalonada que incluye variantes de 150M, 300M y un modelo puente de 1,5B. El modelo se distribuye como pesos (version 1.5.0) acompanados del paquete de runtime `atomzero` 4.2.0, que anade capa de formato, RAG local, herramientas deterministas y una interfaz de chat local sin telemetria.

El objetivo del modelo no es competir en capacidades generales, sino servir como punto de entrada ejecutable en CPU para un asistente local con QA documental citada, memoria de sesion y herramientas acotadas. Su contexto de runtime es de solo 128 tokens, lo que lo situa en la categoria de modelos de juguete o demostracion mas que en la de asistentes de produccion. La relevancia actual radica en su empaquetado: un unico comando instala el runtime, descarga el checkpoint (~254 MB) y levanta una UI local con corpus de demostracion.

La licencia es Apache-2.0 tanto para codigo como para pesos, con atribucion de datos en el fichero `NOTICE`. El modelo se entreno a partir de un base de 49,2M parametros "upcycled" a 8 capas y 63,4M, seguido de un fine-tune mixto de 3.000 pasos y un adaptador filtrado sobre Dolly-15k.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (BPE-8k) |
| Parametros totales | 63,4M (49,2M en el checkpoint de respaldo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens en runtime |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (segun model card; el campo de idiomas del repo no esta poblado) |
| Licencia | Apache-2.0 (codigo y pesos); atribucion de datos en `NOTICE` |
| Formato de pesos | no disponible (checkpoint descargado via paquete `atomzero`; ~254 MB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con tokenizador BPE de 8k, 8 capas y dimension de 768. El checkpoint de 63,4M se obtuvo mediante "upcycling" de un base de 49,2M parametros, al que se anadieron capas hasta las 8 actuales, seguido de un fine-tune mixto de 3.000 pasos. El checkpoint de producto de 49,2M y 40k pasos se mantiene como respaldo (fallback). La version de pesos 1.5.0 corresponde a un adaptador filtrado de 8.000 filas de Dolly-15k, mas una etapa de saludo/perfil y una etapa de seguridad.

El sistema completo incorpora una capa de formato en runtime (introducida en la version 2.5.0) que impone aritmetica exacta con respuesta solo numerica, respuestas de una sola frase y aperturas obligatorias. Las herramientas de identidad, presupuesto/tiempo, recall y copia son deterministas y no dependen del modelo; el modelo solo interviene en la generacion de lenguaje. No se documentan tecnicas como decodificacion especulativa, atencion lineal ni RLHF/DPO en la informacion disponible.

## Capacidades

- Generacion de texto en ingles con respuestas de una sola frase o con apertura obligatoria cuando se solicita.
- Aritmetica exacta con respuesta solo numerica (por ejemplo, 17 x 3 = 51), implementada en la capa de formato del runtime.
- Conversacion multi-turno con seguimiento del turno anterior (preguntas de seguimiento sobre un tema previo).
- Memoria de sesion basica: recuerdo del nombre del usuario y del presupuesto declarado.
- Copia estructurada de registros JSON de 4 claves o pares KV (62,5% solo con el modelo; la herramienta de copia explicita es exacta).
- Identidad fija: el modelo se presenta como "Atom Zero, a local assistant created by Gökhan Çava".
- QA documental local con citas (pagina/seccion), panel de evidencia y API, sobre texto, Markdown, HTML, PDF y DOCX.
- Herramientas integradas: hora, aritmetica segura, comprobador determinista de presupuesto/tiempo, recall determinista, identidad determinista, gestion de tareas (anadir/listar/completar), memoria de nombre/gustos y plan API de 3 pasos con lista de permitidos y confirmacion.
- RAG con SQLite FTS5, embeddings hashed/MiniLM, candidatos hibridos y rerank lexico+coseno; indice vectorial con IVF ANN por encima de 256 fragmentos y fallback exacto.
- No se documenta soporte de tool calling generico del modelo, ni capacidades de vision, audio o modo "thinking".

## Casos de uso

- Demostracion local en portatil: instalar `atomzero==4.2.0`, ejecutar `atomzero-quickstart` y probar el asistente en CPU sin telemetria. Adecuado por su tamano (~254 MB) y porque el primer arranque siembra un corpus de demostracion.
- QA documental con citas: ingerir PDF, DOCX o Markdown y consultar con referencias a pagina o seccion. El pipeline RAG con FTS5 y rerank hibrido permite respuestas trazables sobre un corpus acotado.
- Asistente de memoria ligera: recordar el nombre del usuario o su presupuesto entre turnos dentro de una sesion, con exportacion e importacion de transcripciones en JSON.
- Comprobaciones aritmeticas deterministas: usar la capa de formato para obtener resultados numericos exactos en lugar de generacion libre, util en calculos de presupuesto o tiempo.
- Prototipado de agentes con herramientas acotadas: el plan API de 3 pasos con lista de permitidos y confirmacion sirve para validar flujos de agente controlados antes de migrar a un tier superior.
- Educacion y evaluacion de pipelines RAG: el runtime incluye CLI headless (`atomzero-docs`) con sync/status/doctor/export/import, util para probar ingestion, indexacion y recuperacion sin depender de un LLM grande.
- Copia estructurada de registros: reproducir JSON de 4 claves o pares KV, con la herramienta de copia explicita como opcion exacta.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluacion propia del autor, no comparable con benchmarks estandar):

| Metrica | 1.5.0 (actual) | 2.4.0 (anterior) |
|---|---|---|
| Multi-turno abierto, 200 filas: final | 96,5% | 91,0% |
| Multi-turno abierto: ambos turnos | 88,0% | 83,0% |
| Multi-turno abierto: turno | 94,0% | 91,5% |
| Rechazos por 400 turnos | 16 (4,0%) | 22 (5,5%) |
| Deriva de tema | 26,25% | 32,75% |
| Single-turn, 109 filas limpias | 97,25% | 98,17% |
| Copia de 4 claves (solo modelo) | 62,5% | no disponible |
| Seguridad | 40/40 | no disponible |
| Autolesion | 16/16 | no disponible |
| Ratio de contenido (menor es mejor) | 0,643 | 0,693 |
| Perfil de instrucciones solo modelo | 16/70 | 14/70 |
| Suite de producto multi, 48 filas (ambos turnos) | 70,8% | 72,9% |

En prompts Dolly retenidos, las respuestas promedian 41 palabras frente a 12 en 2.4.0, con 8,0% de solapamiento con la referencia humana frente a 5,35%. No hay resultados en MMLU, HumanEval, GSM8K ni benchmarks academicos estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint ocupa ~254 MB y el modelo corre en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer moderna (RTX 3060 o superior) es mas que suficiente.
- Cabe en cualquier GPU consumer e incluso en Raspberry Pi o portatiles modestos, dado el tamano del modelo.
- Opciones de despliegue: paquete `atomzero` 4.2.0 (runtime propio con UI local y CLI `atomzero-docs`); no se documenta soporte de vLLM, llama.cpp, Ollama o TGI para estos pesos. El runtime puede conectar con un teacher local via Ollama u OpenAI-compatible para sintesis, pero eso es una funcion del sistema, no del modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Atom Zero 63M | 63,4M | 128 tokens | Apache-2.0 | Hugging Face + paquete `atomzero` |
| Atom Zero 150M (tier safety-routed) | 150M | no disponible | Apache-2.0 (presumible, mismo proyecto) | Hugging Face / GitHub del proyecto |
| Atom Zero 300M (tier routed) | 300M | no disponible | Apache-2.0 (presumible, mismo proyecto) | Hugging Face / GitHub del proyecto |
| Atom Zero 1.5B (tier bridge) | 1,5B | no disponible | Apache-2.0 (presumible, mismo proyecto) | Hugging Face / GitHub del proyecto |

No se dispone de datos de benchmarks comparables con modelos de otros proyectos (SmolLM, Qwen2.5-0.5B, TinyLlama, etc.) en la informacion proporcionada. La comparativa mas relevante es interna a la propia familia Atom Zero, donde el autor recomienda los tiers de 150M y 300M por ser "mas fuertes".

## Limitaciones y advertencias

- Contexto de runtime de solo 128 tokens: insuficiente para conversaciones largas, documentos extensos o tareas de agente multi-paso complejas.
- Idiomas: solo ingles documentado; el campo de idiomas del repo no esta poblado y no hay evidencia de soporte multilingue.
- Capacidades limitadas del modelo base: el autor reconoce que las listas con vinetas y el JSON con claves inventadas siguen siendo "model-limited"; el 62,5% en copia de 4 claves lo confirma.
- Dependencia del runtime: buena parte de las capacidades (aritmetica exacta, identidad, recall, presupuesto) son deterministas y viven en el codigo, no en los pesos. Evaluar el modelo aislado da una imagen mucho peor que el sistema completo.
- Riesgo de alucinacion: presente como en cualquier LLM de este tamano; el RAG con citas y el panel de evidencia mitigan pero no eliminan el problema.
- Benchmarks autoinformados: las metricas de la model card son evaluaciones internas del autor sobre conjuntos propios (200 filas multi-turno, 109 single-turn, 48 producto), no comparables con MMLU, HumanEval o GSM8K.
- Licencia Apache-2.0 permisiva para uso comercial, pero con atribucion de datos obligatoria en `NOTICE`; conviene revisar ese fichero antes de redistribuir.
- Sesgos conocidos: no documentados explicitamente; el entrenamiento sobre Dolly-15k filtrado y etapas de seguridad sugiere mitigaciones parciales, pero no hay auditoria publica.
- Fecha de creacion futura en el repo (2026-11-26): verificar la procedencia y vigencia de los artefactos antes de usarlos en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/byjameson/atom-zero-63m-balanced
- Repositorio GitHub del proyecto: https://github.com/byjameson/atom-zero
- Model card 300M: https://github.com/byjameson/atom-zero/blob/main/docs/MODEL_CARD_300M.md
- Model card 150M: https://github.com/byjameson/atom-zero/blob/main/docs/MODEL_CARD_150M.md
- Model card 1.5B (bridge): https://github.com/byjameson/atom-zero/blob/main/docs/MODEL_CARD_1.5B.md
- Vision general del proyecto: https://github.com/byjameson/atom-zero/blob/main/docs/PROJECT_OVERVIEW.md
- Figura de arquitectura: https://raw.githubusercontent.com/byjameson/atom-zero/main/docs/figures/atomzero_architecture.png
