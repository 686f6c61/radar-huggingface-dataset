# mrv777/Muse-Glimmer-1.5-30B-Abliterated-EXL3-SC-5.00bpw

## Resumen

Muse-Glimmer-1.5-30B-Abliterated-EXL3-SC-5.00bpw es una cuantizacion EXL3 (ExLlamaV3) de 5,00 bits por peso del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, sobre una variante "abliterated" (con los comportamientos de rechazo reducidos mediante edicion de pesos). La publica el usuario mrv777 y esta pensada para ejecucion local eficiente en GPU con la libreria exllamav3 y el runtime TensorFold.

El checkpoint conserva en BF16 literal la torre de vision de 50 capas, los embeddings, el `lm_head` en 6 bits y las layer norms, mientras que el decodificador de texto (52 capas, 104 proyecciones residuales) se cuantiza con codebook `mul1` y asignacion entera por tensor (4,9997 bpw efectivos). El resultado ocupa 23,3 GB en 6 shards safetensors y mantiene una fidelidad muy alta frente al BF16 de origen: +0,19 % de perplejidad en WikiText-2 y 97,23 % de coincidencia Top-1.

Su relevancia radica en que ofrece un modelo de ~30B con vision, contexto largo (32k+ verificado), tool calling y modo de razonamiento configurable, ejecutable en hardware de consumo o workstation con cuantizacion de 5 bits, y con decodificacion especulativa compatible con el drafter oficial DFlash-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto de 52 capas + torre de vision de 50 capas + adaptador/proyeccion) |
| Parametros totales | 30B nominales (11.642.536.832 parametros reportados en metadatos del Hub para los pesos del checkpoint) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32k+ verificado en pruebas needle-in-a-haystack |
| Tipos de cuantizacion | EXL3-SC 5,00 bpw (`mul1`, asignacion 4/5/6 bits por tensor: 38 tensores a 4 bits, 298 a 5 bits, 80 a 6 bits); `lm_head` en 6 bits; vision tower, embeddings y norms en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (6 shards, 23,3 GB / 21,7 GiB), libreria exllamav3 |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal con un decodificador de texto de 52 capas y una torre de vision de 50 capas que conserva `use_ij_pos_encoding` y `video_compression_ratio=4`. El checkpoint deriva de `meta-models/Muse-Glimmer-1.5-30B` (revision `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`) y no documenta en la informacion disponible los datos de entrenamiento originales (tokens, composicion del dataset, RLHF/DPO).

Sobre esa base se aplico primero una "abliteration" (edicion ortonormalizada en FP32 de las 104 proyecciones residuales `o_proj` y `down_proj` del decodificador de texto, dejando intactos vision tower, `embed_tokens`, `lm_head` y layer norms), seleccionada entre tres candidatos BF16 por menor degradacion en perplejidad y KL. Despues se cuantizo con ExLlamaV3 v1.7.4 mediante el flujo `sc_trace` -> `sc_measure --shaped` -> `sc_optimize` -> `convert.py`, con escalas automaticas y tying de hermanos GEMM (`q/k/v/gate` y `gate/up`). La decodificacion especulativa es compatible con el drafter oficial `meta-models/Muse-Glimmer-1.5-30B-assistant` (DFlash-2).

## Capacidades

- Generacion de texto conversacional multi-turno con modo de razonamiento configurable (`reasoning_effort`, recomendado `medium`).
- Razonamiento matematico de nivel olimpiada (6/6 en la suite de evaluacion del autor).
- Generacion y depuracion de codigo, incluidos casos adversariales (6/6).
- Contexto largo de 32k+ tokens con recuperacion tipo needle-in-a-haystack (4/4).
- Vision multimodal: entrada de imagenes PNG, JPEG y WebP y video MP4 (5/5 en pruebas del autor).
- Tool calling / function calling en formato OpenAI (modos `auto` y `required`).
- Salida estructurada con esquema JSON estricto mediante xgrammar.
- Razonamiento agente y multi-paso (4/4 en logica agentica, herramientas y seguridad).
- Cadena de pensamiento intacta (30/30 en la verificacion de rechazos) con etiquetas think.
- Comportamiento "uncensored": 0/30 rechazos frente a 5/10 rechazos duros del modelo stock en la comparativa del autor.

## Casos de uso

- Asistente de codigo local en workstation: el modelo combina generacion de codigo, tool calling y 32k+ de contexto, por lo que puede integrarse en un IDE o pipeline de CI/CD para revision de parches y generacion de tests sin salir de la maquina.
- Analisis de imagenes y video en flujos de inspeccion: la torre de vision en BF16 y el soporte de PNG/JPEG/WebP/MP4 permiten clasificar, describir o extraer informacion de capturas y clips en procesos batch.
- Atencion al cliente automatizada multi-turno: la ventana de 32k+ y el modo de razonamiento `medium` permiten mantener historiales largos con salida JSON estricta para integrarse en backends de ticketing.
- Agentes autonomos con herramientas: el soporte de function calling en modos `auto` y `required` y la evaluacion 4/4 en logica agentica lo hacen apto para orquestacion de tareas con APIs externas.
- Razonamiento matematico y analisis tecnico: los 6/6 en problemas de olimpiada y el modo de razonamiento lo hacen util para tutoria o verificacion de calculos en documentacion tecnica.
- Generacion de datos sinteticos y evaluacion de robustez: al estar "abliterated" y sin rechazos, es adecuado para red-teaming, generacion de datasets adversarios y pruebas de seguridad de sistemas propios.
- Despliegue con decodificacion especulativa: combinado con el drafter DFlash-2 oficial, sirve para servir chat interactivo con menor latencia en entornos TensorFold (Metal 4) o ExLlamaV3.

## Benchmarks y rendimiento

Datos de fidelidad de cuantizacion publicados por el autor (WikiText-2 `raw-v1`, 16 x 2048):

| Checkpoint | Perplejidad | Delta PPL | Mean KL | Median KL | p95 KL | Top-1 Match |
|---|---:|---:|---:|---:|---:|---:|
| Stock BF16 | 6,5752 | — | — | — | — | — |
| Abliterated BF16 (origen de cuantizacion) | 6,6175 | +0,0423 (+0,64 % vs stock) | — | — | — | — |
| Abliterated EXL3-SC 5,00 bpw | 6,6303 | +0,0128 (+0,19 % vs ablit BF16) | 0,00524 | 0,00158 | 0,01665 | 97,23 % |

Seleccion de abliteration en BF16 (bake-off del autor):

| Candidato (BF16) | Wiki2 PPL | Delta PPL | Wiki2 Mean KL | Wiki2 Top-1 | Chat Mean KL | Chat Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Stock BF16 (baseline) | 5,8465 | — | — | — | — | — |
| OpenUncensored (seleccionado) | 5,8872 | +0,041 | 0,00749 | 96,85 % | 0,1019 | 83,4 % |
| OpenUncensored (column-L2 norm-preserving) | 5,8872 | +0,041 | 0,00751 | 96,81 % | 0,1021 | 81,8 % |
| meepen/heretic-v2 | 6,0704 | +0,224 | 0,07502 | 89,77 % | 0,3878 | 69,1 % |

Evaluacion funcional del checkpoint EXL3-SC (`temp=0`, `reasoning_effort=medium`): 24/24 en la suite dura del autor (6/6 matematicas de olimpiada, 6/6 codigo adversarial, 4/4 contexto largo 32k+, 4/4 logica agentica/herramientas/seguridad, 4/4 vision de precision), 5/5 en comprobaciones multimodales y de salida estructurada (JSON estricto con xgrammar y tool calling OpenAI en `auto` y `required`), y 0/30 rechazos con 30/30 cadenas de pensamiento intactas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~22-24 GB para cargar los 21,7 GiB de pesos EXL3-SC 5,00 bpw, mas overhead de cache KV; con contexto de 32k la demanda crece de forma apreciable segun el batch.
- GPU recomendadas: NVIDIA A100 40/80 GB, H100, L40S o RTX 6000 Ada para produccion; en consumer, RTX 4090 (24 GB) o RTX 5090 son el minimo practico para el checkpoint completo.
- Cabe en GPU consumer de 24 GB con margen ajustado; no cabe en GPUs de 16 GB o menos sin reducir contexto o batch.
- Opciones de despliegue: ExLlamaV3 (>= v1.7.4) y TensorFold (Metal 4, con soporte de vision y decodificacion especulativa DFlash-2 mediante el drafter `Muse-Glimmer-1.5-30B-assistant`). No es compatible con llama.cpp/Ollama en formato GGUF, al ser un formato EXL3.
- Latencia y throughput: no disponibles; el autor recomienda `--reasoning-effort medium` para chat y codigo diario por equilibrio entre precision y overhead de razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Abliterated-EXL3-SC-5.00bpw (este) | 30B nominales | 32k+ | EXL3-SC 5,00 bpw | Apache-2.0 | Hugging Face, exllamav3/TensorFold |
| mrv777/Muse-Glimmer-1.5-30B-EXL3-SC-5.00bpw | 30B nominales | 32k+ | EXL3-SC 5,00 bpw | Apache-2.0 | Hugging Face; misma receta sin abliteration |
| meta-models/Muse-Glimmer-1.5-30B (stock) | 30B nominales | 32k+ | BF16 | Apache-2.0 | Hugging Face; modelo base oficial |
| meepen/heretic-v2 (candidato abliterated descartado) | no disponible | no disponible | BF16 | no disponible | Hugging Face; peor KL y Top-1 en el bake-off |

## Limitaciones y advertencias

- La abliteration elimina parte de los rechazos del modelo stock (0/30 frente a 5/10 rechazos duros en la comparativa del autor), por lo que puede producir contenido que el modelo original declinaria; el despliegue exige revision de salidas y cumplimiento normativo.
- Riesgo de alucinacion no cuantificado en la informacion disponible; la evaluacion publicada es una suite interna de 24 tareas, no benchmarks estandar.
- Idiomas soportados no disponibles; no hay garantia documentada de calidad multilingue fuera del ingles.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial, heredada del modelo base; no obstante, el autor declara responsabilidad del desplegador sobre las salidas.
- Formato EXL3 exclusivo de ExLlamaV3/TensorFold: no hay GGUF ni soporte en llama.cpp/Ollama, lo que limita la portabilidad.
- El checkpoint consume ~22 GiB de VRAM, lo que descarta GPUs de 16 GB o menos para el modelo completo.
- La cuantizacion a 5 bits introduce una degradacion acumulada de +0,84 % de perplejidad frente al BF16 stock; aceptable para chat y codigo, pero a considerar en tareas de precision extrema.
- Los datos de la model card proceden del propio autor (mrv777) y no han sido verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrv777/Muse-Glimmer-1.5-30B-Abliterated-EXL3-SC-5.00bpw
- Contrapartida sin abliteration: https://huggingface.co/mrv777/Muse-Glimmer-1.5-30B-EXL3-SC-5.00bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash-2 para decodificacion especulativa: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
