# AuroraSystem/Verity-1.0-0.6B-Lithium

## Resumen

Verity 1.0 Lithium 0.6B es un modelo generativo de evaluacion (generative judge) desarrollado por Aurora System, disenado para emitir veredictos en JSON estricto sobre respuestas candidatas dadas una pregunta y una referencia. Se construye sobre el checkpoint puro preentrenado Qwen/Qwen3-0.6B (751.632.384 parametros) mediante un adaptador LoRA r16/alpha 32/dropout 0.05 que posteriormente se fusiono en los pesos base, de modo que el modelo solo conoce un unico formato de salida: JSON estricto seleccionado por sufijo de prompt.

El modelo esta orientado a tareas de evaluacion automatica tipo LLM-as-a-judge y reward modeling, con soporte bilingue ingles-ruso y seis modos de evaluacion (FULL, COMPACT, CRITIQUE, PAIRWISE, RUBRIC, AGENT). Su relevancia radica en que ofrece un juez compacto de ~0.6B parametros que cabe en un presupuesto de inferencia de aproximadamente 2 GB de VRAM, lo que facilita su despliegue en pipelines de evaluacion y RLHF/DPO a bajo coste. La longitud de contexto configurada es de 40.960 tokens, aunque el entrenamiento se realizo con maxlen 384.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer denso, 28 capas de atencion completa) |
| Parametros totales | 751.632.384 (~0.6B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens (config); entrenado a maxlen 384 |
| Tipos de cuantizacion | BF16 (checkpoint publicado); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles, ruso |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | Safetensors (BF16, ~1.51 GB) |

## Arquitectura y entrenamiento

El modelo emplea la pila Qwen3: 28 capas de atencion completa, hidden size 1024, 16 cabezas de consulta y 8 cabezas KV, dimension de cabeza 128, tamano intermedio 3072, vocabulario de 151.936 tokens y embeddings no atados. El valor de RoPE theta es 1.000.000 y la longitud maxima configurada de posiciones es de 40.960 tokens.

El entrenamiento partio de un base puro preentrenado (sin SFT/Instruct previo) mediante LoRA r16/alpha 32/dropout 0.05 con enmascaramiento de perdida por prompt (loss solo sobre la respuesta) y alineacion a fronteras BPE; los primeros 20 tokens de cada respuesta (veredicto y puntuacion) se ponderaron 8x. Hiperparametros: LR 2e-4, batch 2, acumulacion 8, maxlen 384, 2 epocas, schedule coseno, BF16. El mejor adaptador alcanzo val_loss 0.00823 en el paso 1120 y se fusiono en los pesos base. El conjunto de datos consta de 1900 filas de entrenamiento y 197 de validacion (split determinista), con composicion: FULL 646, COMPACT 646, CRITIQUE 262, PAIRWISE 198, RUBRIC 107, AGENT 41.

## Capacidades

- Generacion de veredictos en JSON estricto en seis modos seleccionables por sufijo de prompt: FULL, COMPACT, CRITIQUE, PAIRWISE, RUBRIC y AGENT.
- Evaluacion de correccion, seguimiento de instrucciones, completitud y factualidad con puntuaciones y confianza.
- Comparacion por pares (PAIRWISE) con seleccion de ganador A/B/empate y puntuaciones exactas.
- Generacion de rubricas de evaluacion (RUBRIC) con criterios y pesos.
- Evaluacion de trayectorias de agente (AGENT) con deteccion de tipos de error como ignored_tool_error, no_verification, contradicts_observation y no_final_answer.
- Salida determinista y controlada por formato, adecuada para matching exacto tipo ABench.
- Capacidades multilingues limitadas a ingles y ruso.
- No se documentan capacidades de vision, audio, tool calling general ni modo de razonamiento extendido.

## Casos de uso

- Evaluacion automatica de respuestas en pipelines de RLHF/DPO: el modelo actua como reward model o juez emitiendo puntuaciones y veredictos en JSON estricto, lo que permite integrarlo directamente en bucles de entrenamiento sin postprocesado complejo.
- Control de calidad de asistentes conversacionales: dado un par pregunta-respuesta con referencia, devuelve verdict, score y errores detallados (span, tipo, severidad) para filtrar respuestas incorrectas antes de servirlas.
- Comparacion A/B de variantes de modelo o prompt: el modo PAIRWISE permite seleccionar el ganador entre dos candidatos con puntuaciones exactas 1.0/0.0, util en experimentacion de prompts y despliegues canary.
- Generacion de rubricas para evaluacion humana: el modo RUBRIC produce criterios ponderados (peso 1..3) que pueden usarse como guia para anotadores o para construir benchmarks internos.
- Auditoria de trayectorias de agentes: el modo AGENT detecta fallos como ignorar errores de herramientas o no verificar observaciones, adecuado para validar agentes multi-paso antes de produccion.
- Evaluacion bilingue ingles-ruso: soporta de forma nativa ambos idiomas, lo que lo hace util en productos con mercados angloparlantes y rusoparlantes que requieran el mismo juez.
- Filtrado de datos de entrenamiento: con el modo COMPACT (score 1.0/0.0) puede clasificar rapidamente pares de alta calidad para curar datasets SFT.

## Benchmarks y rendimiento

| Modelo | Parametros | Sonda funcional | Mejor val_loss |
|---|---:|---:|---:|
| Verity 1.0 Lithium | ~0.6B | 27/27 | 0.00823 |

La sonda funcional de 27 casos construidos a mano cubre los seis modos (FULL con marcas de estres, unidades con matching estricto, identicos RU/JSON/frases, aritmetica, hechos, codigo bueno/malo, parcialmente correcto, palabras no vistas; COMPACT 1.0/0.0; CRITIQUE; PAIRWISE con puntuaciones exactas 1.0/0.0; RUBRIC; AGENT). No se registraron discrepancias residuales en la comprobacion estricta. Esta sonda es una prueba de humo funcional de formato y cumplimiento de modo, no un benchmark de precision general; no se ha publicado puntuacion ABench75 del juez.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB en BF16 (presupuesto declarado por el autor para la linea Verity 1.0 Lithium).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (por ejemplo RTX 3050, RTX 4060, RTX 4090); tambien A100/H100 para despliegues en lote.
- Cabe en GPU consumer: si, con holgura en tarjetas de 4 GB o superiores.
- Opciones de despliegue: transformers (libreria declarada), text-embeddings-inference, endpoints compatibles; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Verity 1.0 Lithium | ~0.6B | 40.960 (config) / 384 (entrenamiento) | Sonda funcional 27/27; val_loss 0.00823 | Apache 2.0 | Hugging Face (AuroraSystem) |
| Verity 1.0 Helium | no disponible | no disponible | Inferior a Lithium segun el autor, mismo presupuesto de ~2 GB VRAM | no disponible | Linea Verity 1.0 |
| Qwen/Qwen3-0.6B (base) | ~0.6B | 40.960 | Modelo base preentrenado, no especializado en juicio JSON | Apache 2.0 | Hugging Face |

No se dispone de datos publicados de otros jueces comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo emite JSON estricto en los seis modos definidos; no es un asistente conversacional general ni admite otros formatos de salida.
- Entrenado con maxlen 384, muy por debajo del contexto configurado de 40.960 tokens; el rendimiento en entradas largas no esta validado.
- La sonda funcional de 27 casos no constituye una evaluacion de precision general; no hay benchmark publico tipo ABench75 del juez.
- Cobertura linguistica limitada a ingles y ruso; otros idiomas pueden degradar el cumplimiento de formato.
- Riesgo de alucinacion en la evaluacion de hechos: el juez puede emitir veredictos incorrectos si la referencia es ambigua o insuficiente (el propio esquema incluye campos de auditoria como ambiguous_question e insufficient_evidence).
- Licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base Qwen3-0.6B y conviene revisar sus terminos.
- El repositorio no incluye adaptadores LoRA separados (fueron fusionados) ni cuantizaciones alternativas; solo se publica el checkpoint BF16.
- El modelo se entreno con un dataset pequeno (1900 filas), lo que puede limitar la generalizacion a dominios no representados.

## Enlaces

- Hugging Face: https://huggingface.co/AuroraSystem/Verity-1.0-0.6B-Lithium
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
