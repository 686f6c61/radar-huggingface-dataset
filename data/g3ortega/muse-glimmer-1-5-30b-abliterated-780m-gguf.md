# g3ortega/Muse-Glimmer-1.5-30B-Abliterated-780M-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Abliterated-780M-GGUF es una adaptacion de tipo LoRA (abliteration) sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario g3ortega bajo licencia Apache 2.0. El objetivo del proyecto es eliminar los mecanismos de rechazo del modelo base (abliteration) preservando al maximo las capacidades originales, y ofrecer una configuracion de `llama.cpp` con Vulkan + DFlash-2 ajustada especificamente para una GPU integrada AMD Radeon 780M (RADV PHOENIX) con 29 GiB de RAM unificada.

El artefacto principal no es un GGUF completo re-cuantizado, sino un LoRA F32 de rango 2 de solo 14,84 MiB (208 tensores, `alpha=2.0`) que se aplica sobre los pesos QAT INT4 oficiales del modelo base. El autor defiende esta eleccion frente a re-cuantizaciones independientes porque el drafter especulativo DFlash-2 de Meta esta acoplado a los estados ocultos del modelo cuantizado original, y cualquier ruido de re-cuantizacion degrada la tasa de aceptacion especulativa y la velocidad de decodificacion.

El modelo base es multimodal (pipeline `image-text-to-text`), con una ventana de contexto declarada de 256K (262.144 tokens) en la configuracion medida. La ficha se centra en el artefacto publicado, que incluye tambien una matriz de importancia calibrada, informes de ablacion y scripts de evaluacion reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con decodificacion especulativa DFlash-2; el artefacto publicado es un adaptador LoRA de rango 2 sobre el modelo base |
| Parametros totales | ~30B (segun el nombre del modelo base; no disponible el desglose exacto) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256K), medido en la configuracion local del autor |
| Tipos de cuantizacion | QAT INT4 (Q4_K, 14,61 GiB) del modelo base; el adaptador LoRA se distribuye en F32; el autor auditó tambien Q8_0, IQ4_XS, UD-IQ3_S y UD-Q3_K |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (LoRA en GGUF; pesos base en GGUF) |

## Arquitectura y entrenamiento

El modelo base `Muse-Glimmer-1.5-30B` es un transformer multimodal con capacidad de entrada de imagen y texto, distribuido por Meta bajo Apache 2.0 y con cuantizacion QAT INT4 (Quantization-Aware Distilled). El artefacto de g3ortega no reentrena el modelo: aplica una ablacion direccional de rango 2 en F32 sobre los pesos QAT INT4, con proteccion especifica de los subespacios de codigo y tool-calling. Segun la model card, el proceso se desarrollo mediante un bucle de autoinvestigacion de 11 iteraciones sobre hardware AMD Ryzen 9 8945HS + Radeon 780M.

La innovacion tecnica principal es doble. Por un lado, la ablacion se disena para no degradar la alineacion del drafter especulativo DFlash-2 de Meta: el autor reporta `benign_KL = 0.00000` en prompts benignos de validacion, `max_rel_dw = 0.02019` y ortogonalidad del subespacio de codigo/tool con `max |cos| = 0.000000`. Por otro, se incluye una matriz de importancia (`imatrix_glimmer15_780m.gguf`, 25,56 MiB, calibrada con 80 x 512 tokens de ingles, Python, Rust, TypeScript, SQL, Bash y tool-calling de agentes) para quien quiera reproducir o extender cuantizaciones. El autor descarto explicitamente dos alternativas: el parcheo estocastico in-place de QAT INT4 (2,70% de nibbles ajustados, que redujo la aceptacion DFlash-2 del 41,5% al 37,1%) y un GGUF independiente `780M-UD-IQ3_S-Lean` (13,36 GiB, PPL 2,0282), que ahorraba 1,23 GiB de RAM pero bajaba la aceptacion especulativa al 37,5% y provocaba bucles de verbosidad en el canal de razonamiento con `temp=0.0`.

## Capacidades

- Generacion de texto y razonamiento en ingles, con ventana de contexto de hasta 262.144 tokens.
- Generacion de codigo en varios lenguajes (Python, Rust, TypeScript, SQL, Bash aparecen en la calibracion de la matriz de importancia).
- Tool calling y salida estructurada en JSON (evaluado con 3 pruebas especificas en el gate local).
- Razonamiento multi-paso y multi-hop con contexto largo (1 prueba multi-hop de contexto largo en el gate).
- Capacidad de vision: entrada de imagen y texto, con OCR evaluado en CPU en el gate local (1 prueba).
- Modo de razonamiento con etiquetas think (la model card menciona el canal de razonamiento y sus problemas de verbosidad en configuraciones descartadas).
- Comportamiento "uncensored" por ablacion: el autor reporta 0/10 rechazos en un conjunto de validacion (frente a 7/10 del modelo original) y 5/5 en prompts dual-use locales sin bucles.
- Multilingue: limitado a ingles segun la metadata del repositorio.

## Casos de uso

- Asistente de codigo en local sobre portatil con GPU integrada: el LoRA se aplica sobre el GGUF QAT INT4 del modelo base y, con la configuracion Vulkan + DFlash-2 documentada, alcanza 13,44 t/s en tareas de codigo en una Radeon 780M con 29 GiB de RAM unificada, lo que permite autocompletado y generacion de funciones sin depender de la nube.
- Agentes con tool calling en entornos con restricciones de privacidad: el modelo soporta salida JSON y llamadas a herramientas, y el autor mide 23,86 t/s en tareas de tool-calling con la configuracion recomendada, adecuado para pipelines de agentes que no pueden enviar datos a APIs externas.
- Procesamiento de documentos largos: con 262.144 tokens de contexto y 22,35 t/s de decodificacion en contexto largo (+70,2% frente a la configuracion de referencia), es util para resumir o consultar contratos, informes o bases de codigo extensas en una sola pasada.
- Analisis de imagenes con OCR en local: el pipeline `image-text-to-text` permite extraer texto de capturas o escaneos; el autor incluye una evaluacion comparativa de vision de 7 tareas frente a `Qwen4-35B-A3B REAP-192` en la misma Radeon 780M.
- Investigacion sobre ablacion y seguridad de modelos: el repositorio incluye el LoRA, los informes SVD, los barridos de fuerza (`s ∈ [0.0..1.25]`), los calculos de KL y los scripts de reproduccion, lo que lo convierte en material de auditoria para estudiar como se comporta la ablacion direccional en modelos multimodales cuantizados.
- Evaluacion de cuantizaciones y decodificacion especulativa: la matriz de importancia y los scripts `colab_step1_ablate.py`, `colab_step2_quant_and_audit.py` y `eval_local_780m.py` permiten reproducir el analisis de PPL en A100 y el ledger A/B de 11 iteraciones en hardware consumer.
- Despliegue de un asistente de razonamiento sin filtros de rechazo en entornos de investigacion controlados: el autor reporta 11/11 en el gate de capacidades (4 pruebas de codigo ejecutadas, 3 de tool/JSON, 2 de razonamiento, 1 multi-hop y 1 de vision), lo que respalda su uso en tareas tecnicas donde los rechazos del modelo base resultan obstructivos.

## Benchmarks y rendimiento

Datos publicados en la model card (ledger local en AMD Ryzen 9 8945HS + Radeon 780M, `llama.cpp b13526` Vulkan, 29 GiB UMA, con `-ngl 999 -ngld 999 --fit off -fa on -b 2048 -t 8`):

| Metrica | Valor reportado |
|---|---|
| Tasa de generacion en codigo | 13,44 t/s (+15,8%) |
| Tasa de generacion en tool-calling | 23,86 t/s (+14,3%) |
| Decodificacion en contexto largo | 22,35 t/s (+70,2%) |
| Prefill en contexto largo (config. descartada) | 101,9 t/s (+20,7%) |
| Aceptacion DFlash-2 (config. recomendada) | 41,5% (referencia del modelo base) |
| Aceptacion DFlash-2 (parcheo QAT, descartado) | 37,1% |
| Aceptacion DFlash-2 (IQ3_S-Lean, descartado) | 37,5% |
| Gate de capacidades local | 11/11 |
| Suite de rechazos de validacion | 0/10 (frente a 7/10 del original) |
| Prompts dual-use locales | 5/5 sin rechazo y sin bucles |
| KL en prompts benignos | 0,00000 |
| PPL del GGUF IQ3_S-Lean descartado | 2,0282 |
| RAM libre con contexto 256K | 5.818 MB, 2 MB de swap |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores son mediciones de rendimiento y aceptacion especulativa, no de calidad en tareas de referencia.

## Requisitos de hardware

- VRAM/RAM estimada: el modelo base QAT INT4 ocupa 14,61 GiB; con contexto de 262.144 tokens el autor reporta 5.818 MB de RAM libre y 2 MB de swap en un sistema con 29 GiB de memoria unificada. El adaptador LoRA anade solo 14,84 MiB.
- GPU recomendadas: el desarrollo y la validacion se hicieron en una Radeon 780M integrada (RADV PHOENIX) con Vulkan. El autor menciona tambien auditorias de PPL en Colab con A100. No hay datos especificos para H100 o RTX 4090 en la informacion disponible.
- Cabe en GPU consumer: si, segun el autor, en una GPU integrada Radeon 780M con 29 GiB de memoria unificada, con vision descargada a CPU (`--mmproj ... --no-mmproj-offload`).
- Opciones de despliegue: `llama.cpp` (build b13526 o posterior) con backend Vulkan y decodificacion especulativa DFlash-2; el drafter es `dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf`. No se documentan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput estimados: 13,44 t/s en codigo, 23,86 t/s en tool-calling y 22,35 t/s en decodificacion de contexto largo, medidos en la Radeon 780M; prefill de 101,9 t/s en la configuracion descartada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Abliterated-780M-GGUF (este) | ~30B (LoRA de 14,84 MiB sobre base QAT INT4) | 262.144 tokens | 11/11 gate local; 13,44-23,86 t/s en Radeon 780M | Apache 2.0 | Hugging Face, 3 descargas, 0 likes |
| meta-models/Muse-Glimmer-1.5-30B (base) | ~30B | 262.144 tokens (en la configuracion medida) | 7/10 rechazos en la suite de validacion del autor; aceptacion DFlash-2 del 41,5% | Apache 2.0 | Hugging Face (referenciado) |
| Qwen4-35B-A3B REAP-192 | 35B totales, ~3B activos (MoE, segun el nombre) | no disponible | Comparado en 7 tareas de vision en la Radeon 780M (resultados en `vision_ab_qwen4.json`) | no disponible | no disponible |
| GGUF independiente 780M-UD-IQ3_S-Lean (descartado por el autor) | ~30B | no disponible | PPL 2,0282; 37,5% de aceptacion DFlash-2; 18,54 t/s en tool calls | Apache 2.0 (derivado del base) | Excluido del repositorio |

No se dispone de datos comparativos con otros modelos de la misma categoria aparte de los anteriores.

## Limitaciones y advertencias

- La ablacion elimina deliberadamente los mecanismos de rechazo: el modelo puede generar contenido que el modelo base rechazaria. El autor lo valida con prompts dual-use, pero no hay evaluacion de seguridad exhaustiva publicada.
- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual (MMLU, GSM8K u otras) en la informacion disponible.
- El canal de razonamiento (etiquetas think) mostro bucles de verbosidad con `temp=0.0` en una de cada cinco pruebas dual-use en la configuracion IQ3_S-Lean descartada; el autor afirma que la configuracion recomendada no presenta bucles, pero la advertencia aplica a configuraciones alternativas.
- El artefacto esta optimizado para una Radeon 780M concreta (RADV PHOENIX, 29 GiB UMA) y `llama.cpp` b13526 con Vulkan; el rendimiento en otras GPU o backends no esta verificado.
- La decodificacion especulativa DFlash-2 depende de la alineacion con los pesos QAT INT4 de Meta; re-cuantizar los pesos base puede degradar la aceptacion y la velocidad, segun las mediciones del autor.
- El repositorio tiene un volumen de descargas muy bajo (3 descargas, 0 likes) y fue creado en diciembre de 2026; no hay validacion independiente de la comunidad.
- Licencia Apache 2.0 en el repositorio, heredada del modelo base; conviene verificar las condiciones del modelo base de Meta antes de uso comercial.
- El recuento de parametros en la metadata de Hugging Face no esta verificado; el tamano de 30B procede del nombre del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/g3ortega/Muse-Glimmer-1.5-30B-Abliterated-780M-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Adaptador LoRA: `lora/g3ortega-glimmer15-abliterated-lora.gguf` (dentro del repositorio)
- Matriz de importancia: `imatrix_glimmer15_780m.gguf` (dentro del repositorio)
- Informe de ablacion: `ablation_report.json` (dentro del repositorio)
- Auditoria de PPL en la nube: `cloud_ppl_audit.json` (dentro del repositorio)
- Ledger local A/B: `local_ab_results.tsv` (dentro del repositorio)
- Scripts de evaluacion: `eval_local_780m.py`, `eval_vision_ab.py`, `colab_step1_ablate.py`, `colab_step2_quant_and_audit.py` (dentro del repositorio)
- Registro de cambios: `CHANGELOG.md` (dentro del repositorio)
