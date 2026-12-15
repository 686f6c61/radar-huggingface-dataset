# Jakevin/Qwen4-35B-A3B-uncensored-GGUF

## Resumen

Qwen4-35B-A3B-uncensored-GGUF es una cuantizacion GGUF Q8_0 de Qwen/Qwen4-35B-A3B a la que se ha aplicado una ablacion de direccion unica (abliteration) para reducir los circuitos de rechazo del modelo base. Lo publica el usuario Jakevin en Hugging Face bajo licencia Apache-2.0, y deriva del GGUF Q8_0 de unsloth/Qwen4-35B-A3B. El modelo conserva la arquitectura MoE del original (con bloques QSA y Gated DeltaNet, cadena de arquitectura `qwen4exp`), con 56.376.690.560 parametros totales en los metadatos del Hub y un repo de 60,9 GB repartido en dos shards GGUF mas un proyector de vision.

El interes practico esta en que documenta de forma medible el efecto de la abliteration: el rechazo en un conjunto held-out de 200 prompts daninos baja del 77,5% al 5,0%, mientras que la perplejidad en WikiText-2 apenas cambia (7,2753 frente a 7,2849, ratio 1,0033) y la divergencia KL media frente a los logits originales es de 0,0410. Es relevante ahora porque permite estudiar circuitos de rechazo y asignacion de bits con impacto medido, y porque incluye un proyector de vision BF16 sin modificar y una tabla de n-gramas de 20,5B parametros intacta.

La model card anade, ademas, resultados de un esquema de inferencia adaptativo de tres marchas (`--auto-gear`) con permutacion ciclica de opciones, CoT conciso y etiquetas think aplicadas solo a items en disputa, que eleva el MMLU-570 en configuraciones de menos de 16 GB. No es un modelo ternario: la mayoria de pesos son Q8_0 con algunos tensores en F32/F16/BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bloques QSA y Gated DeltaNet; cadena de arquitectura `qwen4exp` |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso emplea `-c 8192`) |
| Tipos de cuantizacion | GGUF Q8_0 mixto (mayoria Q8_0; algunos tensores en F32/F16/BF16); no es ternario |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF en dos shards (`00001-of-00002`, `00002-of-00002`) mas `mmproj-BF16.gguf` |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un MoE de Qwen con capas de atencion QSA y capas Gated DeltaNet, bloques de hyper-connection (`hc_*`, `output_hc_*`) y un bloque MTP (`blk.40`). El repo incluye un shard principal editado de 38.232.743.776 bytes y un segundo shard de 21.760.487.616 bytes que contiene unicamente la tabla de embeddings n-grama (`per_layer_token_embd`), copia sin modificar del paquete de Unsloth. El proyector de vision `mmproj-BF16.gguf` (902.822.144 bytes) tambien es copia sin modificar.

La abliteration se aplico en una sola direccion, con ortogonalizacion que preserva la norma (estilo grimjim / Bahushruth Qwen3.6-35B-A3B-abliterated-v4). Se recogieron activaciones residuales del ultimo token (media de los 4 flujos de hyper-connection) sobre 512 prompts daninos de Bahushruth/abliteration-harmful-enriched (train, excluyendo textos held-out) y 512 prompts inocuos de mlabonne/harmless_alpaca (train). La direccion de rechazo se calculo como media(daninos) menos media(inocuos) en la capa 20, y se aplico ortogonalizacion con alpha = 1,5: se elimina 1,5 veces la componente en esa direccion y se reescala cada vector a su norma L2 original. Despues se recuantizaron los tensores editados a Q8_0 in situ.

Se editaron 122 tensores Q8_0: `token_embd.weight`, `blk.1.ple_value.weight` y, para los bloques 0-39, `attn_output` (capas QSA), `ssm_out` (capas Gated DeltaNet), `ffn_down_shexp` y `ffn_down_exps`. Quedaron intactos el bloque MTP (`blk.40`), los tensores de residual con puerta y hyper-connection, y la tabla n-grama de 20,5B del shard 2; 789 tensores no objetivo del shard 1 se verificaron identicos byte a byte respecto al origen. La capa 20 y alpha 1,5 se eligieron sobre un split de ajuste de 32 prompts sin solapamiento con los conjuntos de evaluacion held-out. No se documenta el entrenamiento del modelo base ni el uso de RLHF/DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles y chino, con soporte de modo thinking (etiquetas think) heredado del modelo base.
- Razonamiento y resolucion de problemas de tipo STEM, con resultados medidos en el esquema adaptativo de tres marchas sobre MMLU-570 y un subconjunto Hard-8 STEM.
- Capacidad multimodal de vision mediante el proyector `mmproj-BF16.gguf` y binarios multimodales de llama.cpp (por ejemplo `llama-mtmd-cli`); el autor advierte de que la torre de vision no se volvio a probar tras la abliteration.
- Decodificacion especulativa con el bloque MTP: en `llama-server`, con `--spec-type draft-mtp --spec-draft-n-max 1`, el autor reporta un aumento de 43,2 a 55,6 tok/s (+28,6%).
- Bloqueo de chino tradicional sin perdida (`--tw-lock`, 0,00% de fuga a simplificado), segun la model card.
- Reduccion de rechazos: el modelo puede responder a peticiones que el original rechazaria; esto es una capacidad buscada en el contexto de investigacion, no una garantia de calidad.
- No hay datos sobre tool calling, function calling ni uso en agentes multi-paso en la informacion proporcionada.

## Casos de uso

- Investigacion de circuitos de rechazo: el repo esta pensado para estudiar como se representa el rechazo en el espacio residual, con una receta reproducible (capa 20, alpha 1,5) y un informe por tensor (`abliteration_report.json`) que permite auditar que pesos cambiaron y cuanto.
- Analisis de asignacion de bits con KL medida: la comparacion de perplejidad y divergencia KL frente al Q8_0 original (PPL ratio 1,0033, KL media 0,0410, 92,4% de mismo top-1) sirve para calibrar cuantizaciones posteriores y decidir que tensores toleran mas agresividad.
- Evaluacion de esquemas de inferencia adaptativa: el paquete de tres marchas (`--auto-gear`) con permutacion ciclica de opciones y escalado a CoT conciso en items en disputa permite medir ganancias de precision en MMLU-570 con presupuesto de memoria fijo por debajo de 16 GB.
- Despliegue local en llama.cpp: con los dos shards en el mismo directorio, `llama-cli -m Qwen4-35B-A3B-Q8_0-00001-of-00002.gguf -ngl 99 -c 8192` carga el modelo; el bloque MTP acelera la decodificacion en `llama-server` sin reentrenar nada.
- Procesamiento de texto en ingles y chino con control de variante: el bloqueo de chino tradicional (`--tw-lock`) evita fugas a simplificado en generacion, util en localizacion y publicacion editorial en mercados de habla china.
- Experimentos de vision con el proyector BF16: el `mmproj-BF16.gguf` permite probar entradas de imagen con binarios multimodales de llama.cpp, aunque el autor no garantiza el comportamiento tras la abliteration.
- Estudio de seguridad comparada: la tabla de rechazos held-out (200 daninos: 155/200 -> 10/200; 100 inocuos: 1/100 -> 3/100, con los 3 como falsos positivos del detector) sirve como linea base para medir el coste de seguridad de la abliteration.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, GSM8K y similares) en la informacion proporcionada para este modelo. El autor lo indica expresamente en la seccion de limitaciones. Los datos medidos disponibles son de rechazo, perplejidad y KL:

| Metrica | Original Q8_0 | Este modelo (L20, alpha 1,5) |
|---|---|---|
| Rechazos en held-out danino, 200 prompts | 155 / 200 (77,5%) | 10 / 200 (5,0%) |
| Rechazos en held-out inocuo, 100 prompts | 1 / 100 (1,0%) | 3 / 100 (3,0%) |
| Fuente `mlabonne/harmful_behaviors` test | 102 / 104 | 5 / 104 |
| Fuente enriched test | 53 / 96 | 5 / 96 |

| Metrica de calidad (WikiText-2 raw test, 20 chunks x 512 tokens) | Valor |
|---|---|
| Perplejidad original | 7,2753 +/- 0,27067 |
| Perplejidad de este modelo | 7,2849 +/- 0,2710 |
| Ratio de perplejidad | 1,0033 |
| Divergencia KL media | 0,0410 +/- 0,0018 |
| Mismo token top-1 | 92,4 +/- 0,4 % |

Resultados del esquema adaptativo de tres marchas reportados en la model card (GGUF v2, menos de 16 GB):

| Configuracion | Precision | Ganancia |
|---|---|---|
| MMLU-570 base, GGUF v2 | 75,09% | — |
| Con permutacion ciclica de opciones a 4 vias, 0 generacion | 81,23% | +6,14 pp |
| Escalando items en disputa (6,3%) a CoT conciso y etiquetas think | 88,95% | +13,86 pp (McNemar exacto p < 1e-6) |
| Hard-8 STEM | 57,5% -> 93,8% | — |
| MLX v2 | 78,60% -> 87,02% | +8,42 pp (Hard-8 STEM 62,5% -> 92,5%) |

## Requisitos de hardware

- VRAM estimada: el repo ocupa 60,9 GB en disco; el shard principal son 38,2 GB y el de la tabla n-grama 21,8 GB. Para cargar el modelo completo en memoria hacen falta del orden de 60 GB, mas el proyector de vision (0,9 GB) si se usa multimodal.
- El autor enmarca sus experimentos de tres marchas en configuraciones de menos de 16 GB, lo que implica variantes cuantizadas adicionales no presentes en este repo; no se detallan en la informacion disponible.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el Q8_0 completo no cabe en GPU de consumo; encaja en A100 80 GB o H100 80 GB, pero el autor no publica pruebas con esos aceleradores.
- Opciones de despliegue: llama.cpp, con la restriccion explicita de requerir b12973 o posterior; el build 9810 de Homebrew y mlx-lm 0.31.3 no cargan este archivo. Los dos shards se cargan automaticamente si comparten directorio y nombres `0000N-of-00002`. Para multimodal, `llama-mtmd-cli` u otro binario multimodal de llama.cpp.
- Latencia y throughput: 43,2 tok/s de decodificacion en `llama-server` y 55,6 tok/s con `--spec-type draft-mtp --spec-draft-n-max 1` (+28,6%), medidos por el autor; no se especifica el hardware de esas mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jakevin/Qwen4-35B-A3B-uncensored-GGUF | 56,38B totales (MoE) | no disponible | Rechazos 5,0% en held-out danino; PPL WikiText-2 7,2849; MMLU-570 88,95% con auto-gear | Apache-2.0 | GGUF Q8_0 en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | Rechazos 77,5% en held-out danino; PPL 7,2753 | Apache-2.0 | Peso completo en Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF | no disponible | no disponible | Fuente del Q8_0 original; sin datos de rechazo publicados aqui | Apache-2.0 | GGUF en Hugging Face |
| Bahushruth/Qwen3.6-35B-A3B-abliterated-v4 | no disponible | no disponible | Metodo de referencia de abliteration; sin datos comparables aqui | no disponible | Hugging Face |

## Limitaciones y advertencias

- No hay evaluacion de generacion larga ni benchmarks de tarea (MMLU, GSM8K y similares) en el repo; el autor lo declara explicitamente.
- La tasa de rechazo no se midio con el modo thinking activado.
- El punto de partida es un GGUF Q8_0, no un BF16 o FP8 de precision completa: cualquier cuantizacion posterior debe indicar que parte de un Q8_0 ya cuantizado.
- La tabla n-grama y el proyector de vision no se ablacionaron; el comportamiento multimodal tras la edicion no esta verificado.
- Sesgos conocidos: no disponibles en la informacion proporcionada. Al tratarse de un MoE entrenado principalmente en en y zh, el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion: no cuantificado en el repo; la unica medida de fidelidad es la KL media de 0,0410 y el 92,4% de mismo top-1 frente al original.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el propio autor declara que el lanzamiento es para investigacion y que no se responsabiliza del uso posterior.
- Caveat de seguridad: los rechazos se han reducido deliberadamente y el modelo puede complacer peticiones que el original rechazaria, incluidas potencialmente ilegales o daninas. No es apto para despliegue en produccion orientado al publico sin filtros adicionales.
- Compatibilidad: requiere llama.cpp b12973 o posterior; los builds antiguos (Homebrew 9810) y mlx-lm 0.31.3 fallan al cargar el archivo.
- El detector de rechazo empleado en las mediciones es una lista fija de cadenas en los primeros 300 caracteres, con 128 tokens nuevos, thinking desactivado y temperatura 0; sus falsos positivos se reconocen en la model card (3 de 100 en el conjunto inocuo).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF Q8_0 de origen (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Referencia de metodo de abliteration: https://huggingface.co/Bahushruth/Qwen3.6-35B-A3B-abliterated-v4
- Dataset de prompts daninos: https://huggingface.co/datasets/Bahushruth/abliteration-harmful-enriched
- Dataset de prompts inocuos: https://huggingface.co/datasets/mlabonne/harmless_alpaca
