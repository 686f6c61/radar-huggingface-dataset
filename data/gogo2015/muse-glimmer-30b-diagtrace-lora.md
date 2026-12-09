# Gogo2015/muse-glimmer-30b-diagtrace-lora

## Resumen

Muse-Glimmer-30B DiagTrace LoRA es un adaptador PEFT de tipo LoRA publicado por el usuario Gogo2015 sobre el modelo base multimodal `meta-models/Muse-Glimmer-30B`, un vision-language model de 30.000 millones de parametros con 52 capas en su torre de lenguaje. El adaptador se entrena especificamente para la competicion White Circle Halo (pista `ft-meta`) y su objetivo es mejorar el razonamiento visual sobre diagramas de ingenieria: flowcharts, DAGs, maquinas de estados finitos y circuitos de logica digital.

Tecnicamente se trata de un adaptador standalone de 728 tensores con rango 64 y alpha 128, aplicado sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` de las 52 capas del modelo de lenguaje. El entrenamiento combina una fase de SFT supervisado (270 pasos, 2 epocas) sobre 4.320 filas y una fase posterior de GRPO offline (66 pasos) con normalizacion por pesos de probabilidad, seguida de un weight soup 50/50 entre ambos checkpoints.

La relevancia practica del adaptador es notable: segun los datos reportados por el autor, eleva la precision global en `eval_test` del 68,17% al 90,67% (+22,50 puntos) y reduce el numero medio de tokens de completion de 888,6 a 145,3 (unas 6,1 veces menos), lo que lo hace interesante para despliegues de razonamiento visual eficiente en dominios tecnicos acotados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer vision-language de 52 capas |
| Parametros totales | no disponible (adaptador de 728 tensores; el modelo base es de 30B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT) |
| Rango LoRA / alpha | 64 / 128 |
| Modulos adaptados | `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` |
| Modelo base | `meta-models/Muse-Glimmer-30B` (rev `1297fd7dfeac4598948a5d15886968435c81c2b7`) |
| Tamano del repo | 0,8 GB |
| Libreria | peft |

## Arquitectura y entrenamiento

El adaptador se monta sobre un vision-language model transformer de 52 capas en su rama de lenguaje. La LoRA cubre las siete proyecciones lineales principales de atencion y MLP en todas las capas, con rango 64 y alpha 128 (factor de escala 2,0). El entrenamiento se divide en dos etapas. La primera es un SFT de 270 pasos y 2 epocas sobre 4.320 filas: 4.000 diagramas de ingenieria generados programaticamente (flowchart, dag_path, fsm y circuit, restringidos a los temas de `TRAIN_THEMES`), mas 160 filas de replay de GSM8K y 160 de ChartQA. El SFT supervisa los canales nativos del modelo: `to=self` (razonamiento interno) y `to=user` (respuesta final con el formato `Final answer: <ans>`).

La segunda etapa es un GRPO offline de 66 pasos y 1 epoca con variante DAPO, ponderacion por probabilidad (`prob_weighted`), normalizacion z (`z_norm`) y `kl_beta=0.0`. Se generaron 264 grupos de rollouts on-policy no degenerados (k=6, 1.584 completions puntuadas) sobre diagramas ID con perturbaciones visuales, ChartQA train y GSM8K train. El checkpoint final es un weight soup 50/50 entre `sft270` y `grpo66`, seleccionado estrictamente sobre `eval_dev` y pruebas de regresion. No se documenta el numero total de tokens de entrenamiento ni la composicion completa del dataset base del modelo original.

## Capacidades

- Razonamiento visual sobre diagramas tecnicos: interpretacion de flowcharts, DAGs, maquinas de estados finitos y circuitos de logica digital.
- Generacion de respuesta final estructurada con el formato `Final answer: <ans>`, lo que facilita el parseo automatico.
- Modo de razonamiento interno nativo del modelo base, supervisado en el canal `to=self`.
- Reduccion drastica de la verbosidad: pasa de 888,6 a 145,3 tokens medios por respuesta, manteniendo o mejorando la precision.
- Generalizacion a estilos visuales no vistos y topologias mas profundas (evaluacion OOD).
- Razonamiento matematico basico (GSM8K) y comprension de graficos reales (ChartQA), gracias al replay incluido en el entrenamiento.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada (el modelo base no documenta idiomas en la ficha).

## Casos de uso

- Verificacion automatica de diagramas de arquitectura de software: el adaptador puede recibir una imagen de un flowchart o DAG y responder preguntas sobre rutas, nodos alcanzables o ciclos, con una precision reportada del 99,11% en el conjunto ID y 65,33% en OOD.
- Analisis de circuitos de logica digital en entornos educativos o de EDA: con una mejora de +45,67 puntos en la categoria Digital Logic Circuit, es util para tareas de interpretacion de esquemas y deteccion de errores de conexion.
- Extraccion de informacion de graficos en pipelines de documentacion tecnica: el adaptador mantiene y mejora ChartQA (89,38% frente a 83,13% del base), por lo que sirve para digitalizar graficos de informes y papers.
- Asistencia a ingenieros en revision de maquinas de estados: dado que el SFT cubre `fsm`, puede responder consultas sobre transiciones, estados inalcanzables o condiciones de salida en diagramas de control.
- Despliegue de bajo coste en razonamiento visual: la reduccion de 6,1 veces en tokens de salida (145,3 frente a 888,6) abarata la inferencia en produccion para tareas de clasificacion o QA sobre diagramas.
- Evaluacion comparativa de modelos VLM en benchmarks internos: el adaptador y el dataset asociado (`Gogo2015/diagtrace-muse-glimmer-data`) permiten reproducir la comparacion base vs SFT vs GRPO en un entorno controlado.
- Filtrado y moderacion de contenido tecnico visual: al responder con formato `Final answer:` y baja verbosidad, encaja en pipelines que necesitan respuestas cortas y parseables sobre imagenes tecnicas.

## Benchmarks y rendimiento

Datos reportados por el autor con `reasoning_effort="low"` y `max_new_tokens=2048`:

| Benchmark | Base | Stage 1 SFT (`sft270`) | Final (`soup_grpo66`) | Delta vs base |
|---|---:|---:|---:|---:|
| `eval_test` overall (400 x 3 seeds) | 68,17% | 89,75% | 90,67% | +22,50 pts |
| `eval_test` ID (300 x 3 seeds) | 77,78% | 99,00% | 99,11% | +21,33 pts |
| `eval_test` OOD (100 x 3 seeds) | 39,33% | 62,00% | 65,33% | +26,00 pts |
| `eval_test` Digital Logic Circuit | 40,33% | 85,33% | 86,00% | +45,67 pts |
| Tokens medios de completion (`eval_test`) | 888,6 | 145,1 | 145,3 | 6,1x menos |
| `fresh_999` (200 items) | 66,50% | no disponible | 90,50% | +24,00 pts |
| ChartQA test (160) | 83,13% | 87,50% | 89,38% | +6,25 pts |
| GSM8K test (120) | 95,00% | 85,83% | 91,67% | -3,33 pts (+5,84 vs SFT) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, un modelo base de 30B en precision BF16 requiere del orden de 60 GB solo para pesos, pero el adaptador no documenta requisitos propios.
- GPU recomendadas: no disponibles. Por tamano del modelo base, un despliegue en BF16 necesitaria GPUs de clase A100 80 GB o H100; en cuantizacion de 4 bits podria caber en una RTX 4090 de 24 GB, aunque esta estimacion no esta confirmada por el autor.
- Cabe en consumer GPU: no confirmado; depende de la cuantizacion del modelo base, no del adaptador.
- Opciones de despliegue: al ser un adaptador PEFT en safetensors, es compatible con el ecosistema Hugging Face (transformers + PEFT). El soporte en vLLM, llama.cpp, Ollama o TGI no esta documentado en la informacion disponible.
- Latencia y throughput: no disponibles. La unica metrica de eficiencia reportada es la reduccion de tokens de salida (145,3 frente a 888,6), que reduce el coste de decodificacion aproximadamente 6,1 veces.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La comparativa mas directa disponible es contra el propio modelo base `meta-models/Muse-Glimmer-30B`, cuyos resultados se recogen en la tabla de benchmarks anterior. Para alternativas de la misma categoria (VLM de 30B orientados a diagramas tecnicos) no hay datos en la informacion suministrada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-30B DiagTrace LoRA | 30B (base) + LoRA r=64 | no disponible | apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador esta entrenado exclusivamente sobre los temas de `TRAIN_THEMES` (flowchart, dag_path, fsm, circuit); el rendimiento en dominios fuera de ese conjunto cae al 65,33% en OOD, lejos del 99,11% en ID.
- Regresion en GSM8K: el adaptador final obtiene 91,67% frente al 95,00% del modelo base (-3,33 puntos), por lo que no debe usarse como sustituto de un modelo de matematicas general.
- Riesgo de alucinacion en diagramas visualmente ambiguos o con topologias mas profundas que las vistas en entrenamiento; la evaluacion OOD sugiere una brecha de generalizacion de aproximadamente 34 puntos respecto a ID.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas soportados: no documentados; el entrenamiento se realizo presumiblemente en ingles (benchmarks GSM8K y ChartQA), por lo que el rendimiento en castellano no esta validado.
- Restricciones de licencia: el adaptador es apache-2.0, pero el uso comercial depende tambien de la licencia del modelo base `meta-models/Muse-Glimmer-30B`, que no se detalla en la informacion disponible.
- Es un adaptador PEFT, no un modelo autonomo: requiere cargar el modelo base en la revision exacta `1297fd7dfeac4598948a5d15886968435c81c2b7` para garantizar compatibilidad.
- El checkpoint final es un weight soup 50/50 entre SFT y GRPO; reproducir exactamente los resultados requiere replicar ese proceso de mezcla, no solo cargar uno de los adaptadores.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gogo2015/muse-glimmer-30b-diagtrace-lora
- Dataset asociado: `Gogo2015/diagtrace-muse-glimmer-data` (referenciado en la model card, sin URL directa en la informacion proporcionada)
- Modelo base: `meta-models/Muse-Glimmer-30B` (referenciado en la model card, sin URL directa en la informacion proporcionada)
- Paper, blog o demo: no disponible en la informacion proporcionada.
