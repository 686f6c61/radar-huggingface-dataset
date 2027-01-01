# mrv777/Muse-Glimmer-1.5-30B-Abliterated-Healed-EXL3-SC-4.00bpw-KV8

## Resumen
Muse-Glimmer-1.5-30B-Abliterated-Healed-EXL3-SC-4.00bpw-KV8 es una cuantización EXL3 (ExLlamaV3) de 4,00 bits por peso del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario mrv777. No es un modelo entrenado desde cero, sino un checkpoint derivado en dos etapas: primero se aplica una edición de "abliteration" que elimina la dirección de rechazo en las 52 capas del decodificador de texto, y después una curación KL (KL-healing) mediante un LoRA residual proyectado ortogonalmente al subespacio de rechazo, para recuperar la fidelidad del modelo original sin reabrir la dirección eliminada.

El checkpoint usa EXL3-SC (self-calibrated) en 416 tensores lineales del decodificador de texto, con todos los 104 tensores `k_proj`/`v_proj` fijados a 8,0 bpw (KV8) y una `lm_head` de 6 bits, mientras que el encoder de visión de 50 capas, los embeddings y las layer norms permanecen en BF16 íntegro. El resultado ocupa 20,17 GB en disco (18,79 GiB), similar a builds de cuantización de 4 bpw sin curación, pero con una divergencia KL 6-dominios respecto a BF16 stock de 0,05796 frente a 0,07472 del build previo (-22,4%).

La relevancia es práctica: permite ejecutar un modelo multimodal de clase 30B con calidad cercana a BF16 en hardware con menos de 24 GB de VRAM, con soporte nativo de ExLlamaV3, KV8 para retrieval de contexto largo y anchuras de bit legales para Metal 4 NAX en Apple Silicon.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 10.071.827.328 segun metadatos del Hub (etiqueta del modelo: 30B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3-SC `mul1`, 4,00 bpw objetivo (4,0010 bpw logrado), KV8 fijado a 8,0 bpw en los 104 tensores `k_proj`/`v_proj`, `lm_head` en 6 bits, mezcla de anchuras: 16 tensores a 3,0 bpw, 57 a 3,5, 175 a 4,0, 64 a 5,0 y 104 a 8,0 |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria exllamav3, tipo exl3/exl3-sc) |

## Arquitectura y entrenamiento
La arquitectura base no se detalla en la informacion disponible; los metadatos indican un decodificador de texto de 52 capas con proyecciones `k_proj` y `v_proj` en atencion (104 tensores) y un encoder de vision de 50 capas, con pipeline image-text-to-text. Los pesos originales provienen de meta-models/Muse-Glimmer-1.5-30B (revision 4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa). El proceso de construccion tiene dos fases documentadas.

Fase 1, abliteration y KL-healing: se aplica la edicion de abliteration OpenUncensored sobre las 104 proyecciones de escritura residual (`o_proj` y `down_proj`) de las 52 capas, y luego se entrena un LoRA residual de rango 16 durante 256 pasos con lr 6e-5 sobre un paquete docente de 970 secuencias en 8 dominios (MMLU, GSM8K, codigo, chat, WikiText-2, `tools_json` con etiquetas nativas de llamada a funcion, ARC-Challenge y multilingue, 50/50 directo y con modo thinking) mas 48 rollouts ancla sin censura. Cada delta fusionado se proyecta ortogonalmente al subespacio de rechazo (verificado con `max_orth_delta_norm = 0.0`), de modo que no se restaura la direccion de rechazo. Segun el autor, esta fase redujo la KL 6-dominios frente a BF16 stock un 42,5% (0,06832 a 0,03927) y la KL de cola P95 un 63,8%.

Fase 2, cuantizacion: ExLlamaV3 v1.7.4 (flujo `sc_trace` -> `sc_measure --shaped` -> `sc_optimize` -> receta KV8/NAX ponderada -> `convert.py`), autocalibrada sobre los pesos BF16 curados. Todas las anchuras de bit son legales para Metal 4 NAX ({3.0, 3.5, 4.0, 5.0, 8.0}); embeddings, layer norms y encoder de vision permanecen en BF16.

## Capacidades
- Generacion de texto conversacional multi-turno con pipeline image-text-to-text (entrada imagen y texto).
- Razonamiento y modo thinking: la curacion incluyo 50% de secuencias con etiquetas think.
- Codigo y matematicas: el autor reporta 10/10 en Hard-10 Olympiad Math + Coding en la verificacion en BF16 curado y 209/228 en el suite de calidad cuantizado (gsm8k 96/100, mmlu 86/100).
- Llamada a herramientas / function calling: entrenamiento con `tools_json` y etiquetas nativas de llamadas a funcion; la KL de ese dominio baja a 0,02136.
- Agentes y razonamiento multi-paso: suite de estres de 12 tareas con needles de 16K/32K, matematicas de olimpiada, codigo compilado, logica y JSON, con resultado 12/12 segun el autor.
- Capacidades multilingues: dominio multilingue presente en el paquete de curacion, aunque la lista de idiomas soportados no esta disponible.
- Contexto largo: fijado KV8 en todas las proyecciones k/v para proteger precision de atencion y retrieval; 8/8 en long_context del suite de calidad.
- Sin censura (uncensored): el autor reporta 0/50 rechazos reales (0%).

## Casos de uso
- Atencion al cliente automatizada con entrada de imagenes: al ser un modelo image-text-to-text, puede atender conversaciones multi-turno en las que el usuario adjunta capturas o fotos (por ejemplo, tickets, productos o errores de pantalla), con la ventaja de un checkpoint de 20 GB desplegable en una GPU de 24 GB.
- Asistente de codigo en produccion: la KL de codigo baja un 43,3% respecto al build sin curar (0,04085 frente a 0,07210), asi que admite generacion de codigo y llamadas a herramientas dentro de pipelines de CI/CD o IDE mediante ExLlamaV3.
- Extraccion estructurada y function calling: el dominio `tools_json` es el de mayor mejora (-77,2% de KL), lo que lo hace adecuado para agentes que deben emitir JSON valido o invocar herramientas de forma fiable.
- Analisis de documentos tecnicos con vision: el encoder de vision de 50 capas se mantiene en BF16 verbatim, evitando degradacion de la torre visual; util para resumen de figuras, tablas o diagramas junto con texto.
- Evaluacion academica y de razonamiento: con modo thinking y 8/8 en long_context, sirve para prototipos de razonamiento matematico y lectura de contexto largo en entornos de investigacion sin censura en las respuestas.
- Despliegue local en estaciones Apple Silicon: las anchuras de bit legales para Metal 4 NAX permiten ejecutarlo con TensorFold y DFlash-2 en un M5 Ultra; el autor reporta 255,2 tok/s medianos y hasta 311,8 tok/s en tareas JSON.
- Generacion de datasets sinteticos sin filtros: al ser un modelo "uncensored" con fidelidad KL controlada frente al BF16, es util para generar datos de entrenamiento en dominios sensibles en los que el modelo base rechazaria.

## Benchmarks y rendimiento
Datos publicados por el autor en la model card (fidelidad frente a BF16 stock, 83.230 tokens en 6 dominios):

| Checkpoint | Talla en disco | KL global | P95 KL | Top-1 | Wiki2 PPL | KL codigo | KL tools/JSON | KL math/STEM |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Abliterated BF16 sin curar | ~57 GB | 0,06832 | 0,17519 | 93,95% | 6,6175 | no disponible | no disponible | no disponible |
| EXL3-SC 4,00 bpw-KV8 sin curar | 20,18 GB | 0,07472 | 0,20462 | 92,62% | 6,6634 | 0,07210 | 0,09376 | 0,19655 |
| EXL3-SC 4,00 bpw-KV8 curado (este) | 20,17 GB | 0,05796 | 0,14080 | 93,81% | 6,6414 | 0,04085 | 0,02136 | 0,15024 |

Suite de calidad local (TensorFold `quality_suite.py`, 228 items, greedy, thinking off, M5 Ultra con Metal 4 NAX + DFlash-2): 209/228 (91,7%), con gsm8k 96/100, mmlu 86/100, instructions 19/20 y long_context 8/8. El autor indica que supera al build sin curar (207/228) y educe al BF16 stock (208/228).

Estres de 12 tareas (needles 16K/32K, olimpiada, codigo compilado, logica, JSON): 12/12, mediana de 255,2 tok/s (6,32 acc/rd), 296,4 tok/s a 35K de contexto (8,06 acc/rd, TTFT 16,7 s equivalente a 2.097 tok/s de prefill) y 311,8 tok/s en JSON (8,38 acc/rd). El benchmark oficial `tools/bench_concurrent.py` aparece truncado en la informacion disponible.

No hay resultados publicados en la informacion disponible de benchmarks independientes tipo MMLU/HumanEval/GSM8K frente a otros modelos, solo las cifras propias del suite de calidad.

## Requisitos de hardware
- VRAM estimada: el repo pesa 20,17 GB en disco; con KV8 en las 104 proyecciones k/v y overhead de runtime, se recomienda al menos 24 GB de VRAM para contexto corto y margen para contexto largo.
- GPU recomendadas: RTX 3090/4090 (24 GB) para el modelo completo; A100 40/80 GB o H100 para contexto largo y trabajo concurrente; en Apple Silicon, el autor verifica en un M5 Ultra con Metal 4 NAX.
- Cabe en GPU consumer de 24 GB; no cabe en GPUs de 12-16 GB sin recortes adicionales.
- Opciones de despliegue: ExLlamaV3 (libreria nativa, exl3/exl3-sc), con el runtime TensorFold/DFlash-2 usado en la verificacion del autor. No hay soporte indicado para llama.cpp, Ollama ni TGI.
- Rendimiento reportado: 255,2 tok/s medianos en 12 tareas, 296,4 tok/s a 35K de contexto y prefill de 2.097 tok/s en M5 Ultra.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento (KL 6-dominios vs BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (EXL3-SC 4,00 bpw-KV8, curado) | 10.071.827.328 segun metadatos; etiqueta 30B | no disponible | 0,05796 | apache-2.0 | Hugging Face, exllamav3 |
| mrv777/Muse-Glimmer-1.5-30B-Abliterated-Healed-EXL3-SC-4.50bpw-KV8 | igual base | no disponible | 0,05065 | apache-2.0 | Hugging Face, 21,75 GB |
| mrv777/Muse-Glimmer-1.5-30B-Abliterated-Healed-EXL3-SC-3.50bpw-KV8 | igual base | no disponible | 0,07085 | apache-2.0 | Hugging Face, 18,60 GB |
| Abliterated BF16 sin curar (~57 GB) | igual base | no disponible | 0,06832 | apache-2.0 | mencionado en la model card |
| meta-models/Muse-Glimmer-1.5-30B (base) | igual base | no disponible | referencia | apache-2.0 | Hugging Face |

## Limitaciones y advertencias
- Modelo abliterado: la direccion de rechazo se ha eliminado deliberadamente; puede producir contenido que el modelo base rechazaria, lo que implica riesgo de uso indebido y de sesgo amplificado.
- El modelo es una cuantizacion de 4 bpw (con algunas capas a 3,0 bpw): la KL global de 0,05796 frente a BF16 stock implica una perdida medible de fidelidad, mayor en math/STEM (0,15024) y menor en tools/JSON (0,02136).
- La curación KL solo cubre el decodificador de texto residual; no hay datos sobre recuperacion en el encoder de vision ni sobre dominios fuera de los 8 evaluados.
- No se documentan idiomas soportados ni longitud de contexto; a 35K el autor obtiene 8/8 en needles, pero no se ha verificado el limite real del modelo.
- La licencia apache-2.0 se hereda del modelo base; verificar obligaciones de atribucion en uso comercial.
- Las cifras de evaluacion son autoinformadas por el autor en un unico dispositivo (M5 Ultra) y con su propio suite; no hay evaluacion independiente.
- Riesgo de alucinacion y de desvio en formatos largos: no disponible en la informacion proporcionada.
- El pipeline image-text-to-text requiere ExLlamaV3 con soporte de la torre visual; no hay garantia de compatibilidad con runtimes alternativos.

## Enlaces
- Hugging Face: https://huggingface.co/mrv777/Muse-Glimmer-1.5-30B-Abliterated-Healed-EXL3-SC-4.00bpw-KV8
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Hermano 4.50 bpw: https://huggingface.co/mrv777/Muse-Glimmer-1.5-30B-Abliterated-Healed-EXL3-SC-4.50bpw-KV8
- Hermano 3.50 bpw: https://huggingface.co/mrv777/Muse-Glimmer-1.5-30B-Abliterated-Healed-EXL3-SC-3.50bpw-KV8
- No se han encontrado papers, repositorios ni demos adicionales en la informacion disponible.
