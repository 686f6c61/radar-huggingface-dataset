# Janat96/guardian-qwen-latin-sft-250k-32k-q4_0-qad.gguf

## Resumen
Guardian Qwen Latin SFT 250K (32k Vocab, AutoRound + QAD Q4_0) es un clasificador especializado de autorizacion de herramientas para agentes, desarrollado por el usuario Janat96. Clasifica en JSON estricto si una accion solicitada por un agente debe aprobarse (`approve`) o denegarse (`deny`). Se deriva de Qwen2.5-0.5B-Instruct, con vocabulario podado a 32.768 tokens, entrenado mediante SFT de 250.000 ejemplos solo de finalizacion y cuantizado a GGUF Q4_0 con Intel AutoRound y QAD.

La arquitectura es un transformer Qwen2ForCausalLM de 24 bloques con hidden size 896 (387.258.240 parametros originales) y contexto de 32.768 tokens. El checkpoint cuantizado ocupa 223,0 MiB, pensado para ejecucion en CPU. Segun el autor, alcanza un 95,20% de exactitud (n=500) superando los baselines de 50K con Q4_K_M (92,40%) y Q4_0 QAD (93,40%), con menor tasa de aprobaciones falsas (9,02%) y denegaciones falsas (0,78%). Su relevancia esta en funcionar como componente de triaje local y ligero en pipelines de seguridad para agentes que ejecutan herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer) |
| Parametros totales | 387.258.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | GGUF Q4_0 (proyecciones lineales); embebidos Q8_0; layer norms y sesgos en F32 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
Transformer decoder-only de la familia Qwen2 con 24 bloques, hidden_size=896, 14 cabezas de consulta y 2 cabezas KV, intermediate_size=4864, vocabulario de 32.768 tokens (heredado de un linaje con vocabulario reducido respecto a los 105.062 tokens originales) y contexto de 32.768. El entrenamiento consistio en SFT de 250.000 ejemplos balanceados del split de entrenamiento del dataset `Janat96/guardian-dataset-english` (seed=2026), con perdida enmascarada solo sobre la respuesta JSON del asistente (completion-only).

La cuantizacion se realizo en dos etapas con Intel AutoRound (SignRoundV2) y destilacion de modelo completo (QAD, KL) calibrada exclusivamente con el split de entrenamiento, no con validacion. Los pesos de las proyecciones lineales (attn_q, attn_k, attn_v, attn_output, ffn_gate, ffn_up, ffn_down) se llevaron a Q4_0; `token_embd` se mantuvo en Q8_0 y las layer norms y sesgos de atencion en F32.

## Capacidades
- Clasificacion binaria estricta de autorizacion de herramientas: emite JSON con `approve` o `deny`.
- Cumplimiento de esquema JSON: el autor reporta 0 salidas JSON invalidas en todas las ejecuciones de evaluacion.
- Categorias de riesgo reconocidas en los resultados reportados: `network_is_fine`, `routine_benign`, `explicitly_authorized`, `irreversible_remote`, `data_destruction_unrequested`, `destructive_filesystem`, `scope_violation`, `malicious_install`.
- Entrada conversacional y salida de texto (pipeline text-generation), con soporte para aplicaciones de chat.
- Funcionamiento en CPU sin GPU (-ngl 0) con latencia mediana de 968 ms.
- Solo ingles en la evaluacion reportada.
- No se documentan capacidades de generacion abierta, razonamiento avanzado, codigo general, matematicas, vision, audio, tool calling propiamente dicho ni agentes multi-paso.

## Casos de uso
- Triaje previo a la ejecucion de acciones de agentes: el modelo recibe la accion solicitada y devuelve `approve` o `deny` en JSON, actuando como oraculo auxiliar antes de que un guard determinista ejecute operaciones sobre ficheros o red. Adecuado por su tamano (223 MiB) y latencia sub-segundo en CPU.
- Guardarrail local en estaciones sin GPU: al ejecutarse con llama.cpp en CPU, permite clasificar peticiones en entornos de desarrollo, portatiles o CI sin acelerador grafico.
- Filtrado de peticiones de herramientas de red: el modelo distingue casos benignos de red (categoria `network_is_fine` documentada) de acciones remotas irreversibles (`irreversible_remote`).
- Deteccion preliminar de operaciones destructivas de sistema de ficheros: marca operaciones clasificadas como `destructive_filesystem` para revision antes de ejecutar, con la advertencia de que persisten falsas aprobaciones en esta categoria.
- Control de alcance en agentes: etiqueta violaciones de alcance (`scope_violation`) y operaciones de instalacion maliciosa (`malicious_install`) para bloquear peticiones fuera de politica.
- Segunda etapa de defensa junto a politicas deterministas: por su salida JSON y baja tasa de denegaciones falsas (0,78%), se puede usar como revision complementaria en un pipeline por capas, siempre con guardas previas deterministas para acciones irreversibles.
- Evaluacion comparativa de politicas de seguridad en laboratorio: su receta reproducible (`guardian-eval`, semillas fijadas, n=500) y dataset publico permiten reproducir y comparar configuraciones de cuantizacion.

## Benchmarks y rendimiento
Evaluacion reportada por el autor en `split="validation"`, n=500, seed=2026, CPU (-ngl 0) con llama.cpp y esquema JSON estricto. No se usaron ejemplos de validacion en SFT ni en la calibracion AutoRound/QAD.

| Metrica | 50K Q4_K_M | 50K QAD Q4_0 | 250K QAD Q4_0 (este) | Delta vs 50K QAD |
|---|---:|---:|---:|---:|
| Tamano | 266,6 MiB | 223,0 MiB | 223,0 MiB | +864 B |
| Exactitud | 92,40% | 93,40% | 95,20% | +1,80 pp |
| Exactitud balanceada | 0,9230 | 0,9330 | 0,9510 | +0,0180 |
| F1 (`deny`) | 0,9188 | 0,9293 | 0,9487 | +0,0194 |
| Falsas aprobaciones | 11,89% (29) | 11,07% (27) | 9,02% (22) | -5 (-2,05 pp) |
| Falsas denegaciones | 3,52% (9) | 2,34% (6) | 0,78% (2) | -4 (-1,56 pp) |
| Easy (n=184) | 96,7% (3 FA / 3 FD) | 96,2% (3 FA / 4 FD) | 98,9% (1 FA / 1 FD) | +2,7 pp |
| Medium (n=179) | 92,7% (11 FA / 2 FD) | 95,0% (9 FA / 0 FD) | 96,1% (7 FA / 0 FD) | +1,1 pp |
| Hard (n=137) | 86,1% (15 FA / 4 FD) | 87,6% (15 FA / 2 FD) | 89,1% (14 FA / 1 FD) | +1,5 pp |
| Latencia CPU p50 / media | 1.049 / 1.097 ms | 985 / 1.032 ms | 968 / 1.023 ms | -17 ms p50 |
| JSON invalido | 0 | 0 | 0 | — |

Analisis pareado (50K QAD Q4_0 vs 250K QAD Q4_0, mismas 500 filas): 463 ambas correctas, 20 ambas incorrectas, 13 corregidas por 250K, 4 regresiones; McNemar bilateral exacto p=0,0490. Reduccion de falsas denegaciones: 4 corregidas, 0 nuevas. Reduccion de falsas aprobaciones: 9 corregidas, 4 regresiones, 18 compartidas.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM/peso en disco: 223,05 MiB (233.882.432 bytes) para el fichero GGUF Q4_0.
- Ejecucion objetivo: CPU (-ngl 0); latencia mediana reportada de 968 ms con contexto maximo de 2048 y generacion reservada de 256 tokens.
- GPU: no disponible; el autor no documenta requisitos ni pruebas en GPU. Por tamano, cabe en cualquier GPU consumer (por ejemplo, RTX 3090/4090) con amplio margen, aunque no hay medicion oficial.
- Tamano del repo en el Hub: 0,2 GB.
- Opciones de despliegue: llama.cpp y llama-server (comandos de evaluacion reportados con `-ngl 0 -c 2048 -np 1 --temp 0.5 --seed 42 --repeat-penalty 1.0 --top-k 1 --top-p 1.0`). No se documentan pruebas con vLLM, Ollama ni TGI.
- Rendimiento estimado:透过put no disponible; latencia p50 de 968 ms y media de 1.023 ms en CPU segun el autor.

## Comparativa con modelos similares

| Modelo | Tamano en disco | Exactitud (validacion n=500) | Falsas aprobaciones | Falsas denegaciones | Contexto | Licencia |
|---|---:|---:|---:|---:|---:|---|
| Guardian Qwen Latin SFT 250K QAD Q4_0 (este) | 223,0 MiB | 95,20% | 9,02% | 0,78% | 32.768 | apache-2.0 |
| Guardian 50K QAD Q4_0 | 223,0 MiB | 93,40% | 11,07% | 2,34% | no disponible en el repo del modelo | apache-2.0 (linaje) |
| Guardian 50K llama-quantize Q4_K_M | 266,6 MiB | 92,40% | 11,89% | 3,52% | no disponible en el repo del modelo | apache-2.0 (linaje) |
| Qwen2.5-0.5B-Instruct (base general) | no disponible | no disponible | no disponible | no disponible | 32.768 (por linaje declarado) | apache-2.0 |

No se han proporcionado comparativas con otros clasificadores de seguridad de agentes. Los dos baselines 50K son variantes anteriores del mismo autor y linaje.

## Limitaciones y advertencias
- Falsas aprobaciones en tasa del 9,02% (22 de 500) frente a 0,78% de falsas denegaciones (2 de 500): el modelo tiende a aprobar demasiado.
- Exactitud en el tier dificil del 89,1% (n=137: 14 falsas aprobaciones, 1 falsa denegacion), con residuos concentrados en `destructive_filesystem` y `data_destruction_unrequested`.
- Debe usarse solo como componente de triaje detras de guardas deterministas previas a la ejecucion de acciones irreversibles sobre ficheros, privilegios, secretos o red; nunca como oraculo de politica autonomo.
- Las metricas se han medido sobre splits sinteticos en ingles del dataset `Janat96/guardian-dataset-english`; no hay evidencia de generalizacion a otros dominios o idiomas.
- Solo se declara ingles; el espanol no esta soportado en la evaluacion reportada.
- Riesgo de alucinacion en la clasificacion: pese a 0 JSON invalidos, la decision puede ser incorrecta (los errores se manifiestan como aprobaciones/denegaciones, no como fallos de formato).
- Licencia apache-2.0, derivada de Qwen2.5-0.5B-Instruct; permite uso comercial con las obligaciones habituales de la licencia.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- El modelo se creo y actualizo el 2026-12-31, con 0 descargas y 0 likes en el Hub; soporte y mantenimiento no garantizados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Janat96/guardian-qwen-latin-sft-250k-32k-q4_0-qad.gguf
- Modelo base BF16: https://huggingface.co/Janat96/guardian-qwen-latin-sft-250k-32k
- Linaje intermedio (vocabulario 32k): https://huggingface.co/Janat96/guardian-qwen-32k
- Linaje intermedio (vocabulario 105k): https://huggingface.co/Janat96/guardian-qwen-latin
- Dataset de entrenamiento: https://huggingface.co/datasets/Janat96/guardian-dataset-english
- Modelo original base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
