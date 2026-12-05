# brandonmusic/GLM-5.3-Flash-TrellisMX-2.375bpw-QEC

## Resumen

GLM-5.3-Flash-TrellisMX-2.375bpw-QEC es una cuantizacion de alta fidelidad del modelo Z.ai GLM-5.3-Flash-BF16, publicada por el usuario brandonmusic. Se trata de un checkpoint MoE (mezcla de expertos) con 9.669.466.974 parametros totales almacenados en safetensors, comprimido a 2.375 bits por peso (bpw) en los expertos enrutados mediante la tecnica TrellisMX de cuatro tasas, manteniendo los modulos no enrutados en BF16 tal y como se almacenan en el modelo original.

El objetivo de esta publicacion no es ofrecer un modelo nuevo, sino demostrar que es posible comprimir un modelo MoE de gran tamano hasta 2.375 bpw conservando una fidelidad de distribucion muy alta respecto a la referencia BF16. Para ello se emplea una recuperacion post-cuantizacion (Dual-Trellis QEC v2) entrenada sobre 27,78 millones de posiciones supervisadas sin solapamiento, y se acompanan sidecars opcionales Dual-Trellis Engram v2 en BF16 y FP8 E4M3. La relevancia actual reside en que permite desplegar un modelo de casi 10.000 millones de parametros con un consumo de memoria muy reducido, validado con divergencia KL medida en FP64 sobre paneles sellados de hasta 64K tokens de contexto.

El checkpoint se distribuye bajo licencia MIT, con un repositorio de 116,7 GB, y ha sido verificado con paneles de evaluacion que cubren contextos de 2K, 8K, 32K y 64K. La computa utilizada para la cuantizacion, el archivado de logits del profesor y la verificacion KLD fue donada por Lambda Labs mediante 8 GPU NVIDIA B200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), derivada de GLM-5.3-Flash |
| Parametros totales | 9.669.466.974 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 64K tokens verificados en los paneles de fidelidad (contexto nativo del modelo base no disponible) |
| Tipos de cuantizacion | TrellisMX de cuatro tasas a 2.375 bpw en expertos enrutados; modulos no enrutados en BF16; sidecars Engram v2 en BF16 y FP8 E4M3 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia GLM-5.3-Flash. La cuantizacion se aplica exclusivamente a los expertos enrutados, con cuatro tasas de bits asignadas por experto: k2=4839 expertos, p25=5624, k3=1542 y k4=91, con compresion de escalas CSF y el codec procedural-npk. Los modulos no enrutados (atencion, embeddings, capas densas) se mantienen en BF16 tal y como estan almacenados en el checkpoint original. El resultado es un peso medio de 2.375 bits por peso en la parte enrutada.

El proceso de recuperacion posterior a la cuantizacion (Dual-Trellis QEC v2) se entreno hasta el paso 200 sobre 27,78 millones de posiciones supervisadas sin solapamiento, usando logits de un profesor Nemotron-100M archivados en el dataset brandonmusic/GLM-5.3-Flash-BF16-Nemotron-100M-Teacher-Logits. La verificacion de fidelidad se realizo con estimador de vocabulario completo en FP64, comparando la distribucion del candidato contra la referencia BF16. Se emplearon ademas componentes de la linea QTIP y EXL3 (Turboderp), la tabla de operandos KQuant/QSRT y la asignacion ShapleyMCG. Los sidecars Engram v2 (BF16 y FP8 E4M3) son opcionales y se acoplan al checkpoint para tareas de recuperacion o memoria extendida.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base GLM-5.3-Flash-BF16, incluyendo conversacion multi-turno y razonamiento de varios pasos.
- Codigo y matematicas: el modelo base esta orientado a tareas de programacion y resolucion de problemas, aunque no se detallan evaluaciones especificas en la informacion disponible.
- Tool calling y function calling: no disponible en la informacion proporcionada; depende de las capacidades del modelo base.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: no disponible; el modelo base GLM suele ser multilingue, pero no se confirma en esta ficha.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision y audio: no disponible.
- Recuperacion mediante sidecars Engram: el checkpoint incluye sidecars opcionales Dual-Trellis Engram v2 en BF16 y FP8 E4M3 para memoria o recuperacion extendida.
- Fidelidad de distribucion verificada: mantiene una divergencia KL baja respecto a la referencia BF16 en contextos de 2K a 64K.

## Casos de uso

- Despliegue en hardware con memoria limitada: al comprimir los expertos a 2.375 bpw, el checkpoint reduce drasticamente el espacio necesario frente al BF16 original, lo que permite servir un MoE de casi 10.000 millones de parametros en GPUs con menos VRAM de la habitual.
- Investigacion en cuantizacion extrema: sirve como referencia reproducible para estudiar tecnicas de cuantizacion post-entrenamiento (TrellisMX, QEC, CSF) y medir su impacto con divergencia KL en FP64 sobre paneles sellados.
- Evaluacion de fidelidad de distribucion: los paneles de 2K, 8K, 32K y 64K permiten comparar la salida del checkpoint contra el modelo BF16 en tareas de generacion y medir la degradacion introducida por la compresion.
- Servicio de generacion de texto en produccion con requisitos de memoria ajustados: adecuado cuando se necesita un modelo de gran tamano pero el presupuesto de VRAM es limitado, aceptando la perdida controlada de fidelidad.
- Recuperacion aumentada con sidecars Engram: los sidecars opcionales en BF16 y FP8 E4M3 permiten anadir mecanismos de memoria o recuperacion sin reentrenar el modelo completo.
- Reproduccion de experimentos de cuantizacion: el repositorio incluye metadatos de procedencia (fidelity-provenance/v1) que facilitan replicar el pipeline de cuantizacion y verificacion.
- Fine-tuning ligero sobre el checkpoint cuantizado: al mantener los modulos no enrutados en BF16, es posible aplicar adaptadores o ajustes sobre esas capas sin descuantizar los expertos.

## Benchmarks y rendimiento

Los resultados declarados por el autor miden fidelidad de distribucion (divergencia KL token a token, en nats, direccion referencia hacia candidato, estimador de vocabulario completo en FP64). Menor es mejor.

| Panel | Ventanas | Posiciones evaluadas | KLD media (nats) |
|---|---|---|---|
| OOD confirmation (28 x 2K) | 28 | 57.316 | 0,04508583439706719 |
| Sealed final panel (all 25 x 2K) | 25 | 51.175 | 0,05286200593125694 |
| Sealed final panel (clean 17 x 2K) | 17 | 34.799 | 0,0614313717757276 |
| Long-context 8K (24 x 8K) | 24 | 196.584 | 0,07915470817064775 |
| Long-context 32K (8 x 32K) | 8 | 262.136 | 0,03235691410638439 |
| Long-context 64K (6 x 64K) | 6 | 393.210 | 0,010211220946009809 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos anteriores son declarados por el autor y no estan verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 116,7 GB, pero el checkpoint cuantizado a 2.375 bpw en expertos reduce el peso efectivo; el calculo exacto de VRAM depende del runtime y de si se cargan los sidecars Engram. No disponible una cifra oficial.
- GPU recomendadas: la cuantizacion se realizo sobre 8 GPU NVIDIA B200; para inferencia se recomienda hardware de centro de datos con memoria suficiente para el checkpoint completo (A100 80 GB, H100, B200) o configuraciones multi-GPU.
- Cabe en GPU de consumo: no disponible; dado el tamano del repositorio (116,7 GB) y los 9.669 millones de parametros, no es probable que quepa en una unica GPU de consumo sin offloading o sharding.
- Opciones de despliegue: no se especifican en la informacion disponible; al ser un formato safetensors con cuantizacion propietaria TrellisMX, requiere runtimes compatibles con el codec procedural-npk y la tabla de operandos KQuant/QSRT (no se confirma soporte en vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brandonmusic/GLM-5.3-Flash-TrellisMX-2.375bpw-QEC | 9.669.466.974 | hasta 64K verificado | 2.375 bpw en expertos, BF16 en no enrutados | MIT | Hugging Face |
| zai-org/GLM-5.3-Flash-BF16 (modelo base) | no disponible | no disponible | BF16 | no disponible | Hugging Face |
| Alternativas de cuantizacion extrema de MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con modelos de la misma categoria en terminos de rendimiento en tareas. La comparacion principal es contra el modelo base BF16, del que este checkpoint es una version comprimida con fidelidad medida.

## Limitaciones y advertencias

- La cuantizacion a 2.375 bpw introduce una perdida de fidelidad medible: la KLD media oscila entre 0,0102 y 0,0792 nats segun el panel, lo que puede traducirse en degradacion en tareas sensibles a la distribucion exacta.
- Los resultados de fidelidad son declarados por el autor y no han sido verificados de forma independiente (campo verified: false en el model-index).
- No se han publicado evaluaciones en tareas estandar (MMLU, HumanEval, GSM8K), por lo que no se puede afirmar el rendimiento real en codigo, matematicas o razonamiento.
- El formato de cuantizacion TrellisMX con codec procedural-npk es propietario y puede no ser compatible con runtimes estandar; verificar el soporte antes de integrarlo en produccion.
- Los sidecars Engram v2 son opcionales; su omision puede afectar a tareas de recuperacion o memoria extendida.
- El modelo base GLM-5.3-Flash-BF16 puede tener sus propias restricciones de uso; aunque este checkpoint se distribuye bajo MIT, conviene revisar la licencia del modelo base para uso comercial.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; se heredan los del modelo base.
- Idiomas soportados no confirmados; no se garantiza un comportamiento multilingue optimo.
- El repositorio tiene 116,7 GB, lo que exige planificacion de almacenamiento y transferencia.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/brandonmusic/GLM-5.3-Flash-TrellisMX-2.375bpw-QEC
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash-BF16
- Dataset de logits del profesor: https://huggingface.co/datasets/brandonmusic/GLM-5.3-Flash-BF16-Nemotron-100M-Teacher-Logits
- Repositorio de referencia de la linea EXL3 (Turboderp): no disponible en la informacion proporcionada
- Paper o blog de TrellisMX: no disponible en la informacion proporcionada
- Demo o espacio asociado: no disponible en la informacion proporcionada
