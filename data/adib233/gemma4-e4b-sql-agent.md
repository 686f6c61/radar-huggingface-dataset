# adib233/gemma4-e4b-sql-agent

## Resumen

Gemma 4 E4B SQL Agent es un checkpoint fusionado en BF16 del modelo google/gemma-4-E4B-it, ajustado por adib233 mediante el framework Halo 1.3.1 para convertirlo en un agente de text-to-SQL multi-turno orientado a bases de datos SQLite locales. El modelo explora esquemas en modo lectura a traves de una herramienta `execute_sql` (hasta 6 turnos), verifica valores y borradores de consultas, y emite una consulta final evaluada por igualdad exacta del conjunto de resultados. Fue presentado a la competicion White Circle Halo (pista `ft-gemma`).

El ajuste combina un SFT multi-turno sobre 7.953 filas (3.766 trayectorias SQL verificadas por ejecucion, generadas por gemma-4-26B-A4B-it y gemini-3-flash-preview, mas 4.187 filas de auto-replay on-policy para preservar habilidades generales) con un GRPO offline sobre 433 grupos de puntos de decision con recompensa mixta. El resultado es un agente especializado que mejora de forma estadisticamente significativa la precision de ejecucion SQL frente al modelo base, a costa de una caida moderada en IFEval.

Es relevante para quienes necesitan un agente SQL local de tamano contenido (repo de 15,9 GB en BF16) desplegable con vLLM y con un parser de herramientas Gemma 4, sin depender de APIs externas para la fase de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E4B), ajuste LoRA all-linear sobre torres de lenguaje; torres de vision y audio sin tocar |
| Parametros totales | no disponible (alcance del recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (segun el comando de servicio con `--max-model-len 32768`) |
| Tipos de cuantizacion | BF16 en el checkpoint publicado; otras cuantizaciones no disponibles |
| Idiomas soportados | en |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (checkpoint fusionado BF16) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it y se post-entrena en dos etapas sobre Halo 1.3.1 en una unica GPU H200, con la plantilla de chat original de Gemma 4 E4B y el modo thinking desactivado. La etapa 1 aplica un LoRA all-linear sobre las proyecciones `q/k/v/o/gate/up/down` (r=64, alpha=128, lr=5,5e-5, 3 epocas) sobre 7.953 filas: 3.766 trayectorias SQL multi-turno verificadas por ejecucion y 4.187 filas de auto-replay on-policy (2.187 trayectorias de la herramienta `native_math` sobre GSM8K train y 2.000 respuestas generales de UltraChat/AI2-ARC). El collator completion-only de Halo enmascara cada observacion del bloque de respuesta de herramienta fuera de la perdida.

La etapa 2 realiza un GRPO offline: se fusionan los pesos de la etapa 1, se recogen 6.000 rollouts on-policy con K=4 sobre 1.500 preguntas dificiles y se extraen 433 grupos de puntos de decision con recompensa mixta (421 turnos de apertura y 12 turnos de divergencia tras observacion, tamano medio de grupo 3,96). Se entrena con `OfflineGRPOTrainer` (`loss_type: dapo`, `kl_beta: 0,04`, `lora_r=32`, lr=1,5e-5, 2 epocas) y se fusiona a BF16 con `merge_peft_adapters.py`. No hay solapamiento de bases de datos ni de preguntas (Jaccard 5-gramas >= 0,6) entre entrenamiento y los 409 conjuntos de validacion y test retenidos.

## Capacidades

- Generacion de consultas SQLite a partir de lenguaje natural sobre esquemas desconocidos.
- Exploracion interactiva de bases de datos en modo lectura mediante la herramienta `execute_sql`, con hasta 6 turnos de tool calling.
- Verificacion de esquema y valores antes de emitir la consulta final.
- Razonamiento multi-paso orientado a agentes (apertura, observacion, correccion y respuesta final).
- Capacidad matematica preservada mediante la herramienta `native_math` (GSM8K).
- Capacidades generales de chat e instrucciones heredadas del modelo base, con cierta degradacion en IFEval.
- Soporte de tool calling y function calling mediante el parser `gemma4` de vLLM.
- Multilingue: solo ingles declarado.

## Casos de uso

- Analitica sobre SQLite local: un analista formula preguntas en lenguaje natural y el agente inspecciona el esquema, valida valores y devuelve la consulta ejecutable, reduciendo el ciclo manual de prueba y error.
- Asistentes de BI embebidos: integrado en una aplicacion de escritorio o notebook, el modelo traduce preguntas a SQL sobre la base de datos del usuario sin salir del entorno local.
- Generacion de consultas en pipelines de datos: el agente puede colocarse como paso previo a la ejecucion para producir y verificar consultas sobre tablas SQLite en procesos ETL o de validacion.
- Educacion y formacion en SQL: el caracter multi-turno y la verificacion por ejecucion permiten explicar y corregir consultas paso a paso en un entorno controlado de solo lectura.
- Agentes de soporte a datos internos: con contexto de 32.768 tokens, el modelo puede manejar esquemas extensos y conversaciones multi-turno con historial de observaciones de la herramienta.
- Evaluacion y benchmarking de text-to-SQL: sirve como referencia reproducible en competiciones o estudios comparativos gracias a su script `eval_sql.sh` y a la separacion estricta de conjuntos de validacion y test.
- Prototipado de agentes con tool use: util para experimentar con el bucle de llamada a herramienta y observacion en vLLM antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Precision de ejecucion SQL (3 semillas, temperature=1,0, top_p=0,95, thinking off):

| Benchmark | Preguntas | Base E4B | Stage 1 SFT | Final (SFT + GRPO offline) | Ganancia pareada vs base (IC 95%) |
|---|---:|---:|---:|---:|---:|
| BIRD mini-dev (SQLite) | 500 | 9,9% | 13,4% | 15,8% (15,4 / 17,0 / 15,0) | +5,9 ± 2,2 pts (+60% rel) |
| SynSQL held-out test | 239 | 44,6% | 48,8% | 51,0% (49,4 / 50,6 / 53,1) | +6,4 ± 3,9 pts |
| Messy fresh-DB test | 239 | 39,3% | 47,1% | 46,4% (47,3 / 46,9 / 45,2) | +7,1 ± 3,5 pts |
| Validation SynSQL (2 semillas) | 150 | 52,0% | 58,3% | 58,0% | +6,0 pts |
| Validation BIRD-train (2 semillas) | 150 | 55,7% | 62,3% | 61,0% | +5,3 pts |

El GRPO offline anadio +2,4 ± 1,6 pts en BIRD mini-dev y +2,2 ± 2,5 pts en SynSQL sobre el SFT de la etapa 1, y redujo la tasa de 0 llamadas a herramienta en BIRD mini-dev del 41,1% al 0,0%.

Comprobaciones de habilidad general (greedy, thinking off):

| Benchmark | Base E4B | Stage 1 SFT | Final (SFT + GRPO offline) | Diferencia vs base |
|---|---:|---:|---:|---:|
| Halo `native_math` GSM8K (1.319) | 90,5% | 91,3% | 91,7% | +1,2 pts |
| MMLU-Pro-500 (500) | 61,0% | 60,6% | 59,6% | −1,4 pts |
| GSM8K (1.319) | 76,3% | 75,4% | 74,8% | −1,5 pts |
| IFEval (541) | 84,8% | 73,8% | 76,2% | −8,6 pts |

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el repo ocupa 15,9 GB en BF16, por lo que la inferencia en BF16 requiere al menos ese orden de memoria mas overhead de KV cache para 32.768 tokens.
- GPU recomendadas: el autor entreno en 1x H200; para servicio con vLLM se recomienda A100 80 GB o H100 para maxima longitud de contexto; en BF16 cabe en GPUs de 24-32 GB con contexto reducido.
- Consumer GPU: probable en tarjetas de 24 GB (RTX 3090/4090) con cuantizacion o contextos mas cortos; no confirmado por el autor.
- Despliegue: vLLM con `--enable-auto-tool-choice --tool-call-parser gemma4 --reasoning-parser gemma4` y `--max-model-len 32768`; imagen probada `vllm-0.32.0-1.3.1`. Otros backends (llama.cpp, Ollama, TGI) no estan documentados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BIRD mini-dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma4-e4b-sql-agent (este) | no disponible | 32.768 | 15,8% | gemma | Hugging Face |
| google/gemma-4-E4B-it (base) | no disponible | 32.768 | 9,9% | gemma | Hugging Face |
| google/gemma-4-26B-A4B-it | no disponible | no disponible | no disponible | gemma | Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables de text-to-SQL en la informacion proporcionada.

## Limitaciones y advertencias

- IFEval cae 8,6 puntos porcentuales respecto al modelo base (recuperado parcialmente desde −11,0 tras el anclaje KL del GRPO offline).
- Entrenado y evaluado solo sobre SQLite en modo lectura y con thinking desactivado; no se probaron otros dialectos SQL ni decodificacion con thinking activado.
- Solo declara ingles; el rendimiento en otros idiomas no esta evaluado.
- Hereda los Gemma Terms of Use de google/gemma-4-E4B-it, con las restricciones de uso comercial que dicha licencia impone.
- Riesgo de alucinacion en esquemas o valores no presentes en la base de datos; la verificacion por ejecucion mitiga pero no elimina este riesgo.
- Sin datos publicados sobre sesgos; al derivar de Gemma 4, hereda los sesgos del modelo base.
- El checkpoint es un artefacto de competicion con 0 descargas y 0 likes en el momento de la consulta; no hay garantia de mantenimiento.
- El alcance del recuento de parametros no esta verificado; no debe inferirse el tamano ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adib233/gemma4-e4b-sql-agent
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/adib233/halo-sql-data
- Codigo del proyecto: https://github.com/Adib234/halo
- Competicion White Circle Halo: no disponible
