# bshang17/smt-n3-sift-hybrid1x-post

## Resumen

`smt-n3-sift-hybrid1x-post` es un modelo experimental de lenguaje resultante del post-entrenamiento híbrido del experimento N3, derivado del checkpoint `wcs2024/smt-sp-safemid-sift` (revisión `0d72e608`, metido con SP y Safe-Mid con SIFT). El autor, `bshang17`, lo publica en Hugging Face como parte de un estudio sobre seguridad frente a ataques de ajuste fino (fine-tuning attacks). El post-entrenamiento combina datos de chat estándar (891.332 ejemplos: UltraChat-200k, WildGuardMix y WildJailbreak) con texto de seguridad en formato de continuación (ventanas crudas de 2.048 tokens de RefuseWeb, MoralEd y SafeWeb), sin plantilla de chat y con pérdida en todos los tokens.

El modelo se distribuye en `final-hf/` en precisión bf16 como modelo de chat con los ficheros de tokenizador y plantilla de chat de SmolLM2-1.7B-Instruct, lo que sugiere una arquitectura basada en SmolLM2 de aproximadamente 1.700 millones de parámetros, aunque la model card no lo explicita. El tamaño del repositorio es de 65,2 GB, lo que indica la inclusión de checkpoints intermedios, modelos de evaluación y logs, no solo los pesos finales.

Su relevancia es de carácter investigador: el autor acompaña el modelo con un conjunto de modelos ajustados durante las evaluaciones N3 (ajuste fino benigno sobre GSM8K, SQL, AG News, SST-2 y ataques de ajuste fino dañino con BeaverTails) destinados a medir la robustez de la alineación de seguridad ante ataques de post-entrenamiento. No es un modelo listo para producción: no declara licencia, idiomas ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no especificada en la model card; el tokenizador y la plantilla de chat son los de SmolLM2-1.7B-Instruct) |
| Parametros totales | no disponible (el sufijo `1x` y el tokenizador SmolLM2-1.7B-Instruct apuntan a ~1.700 M, no confirmado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (las ventanas de continuación usan 2.048 tokens; no se declara el contexto máximo de inferencia) |
| Tipos de cuantizacion | no disponible (el repo distribuye pesos en bf16 y fp32; no se indican cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16 en `final-hf/`; fp32 durante el entrenamiento) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base más allá de estar enmarcado en el checkpoint `wcs2024/smt-sp-safemid-sift` (revisión `0d72e608`), un modelo con SP (probablemente *safety post-training*) y Safe-Mid, con SIFT. El entrenamiento de post-entrenamiento híbrido del experimento N3 se realizó durante una época sobre 891.332 ejemplos de chat (UltraChat-200k, WildGuardMix y WildJailbreak) combinados con texto de seguridad en formato de continuación completa: ventanas crudas de 2.048 tokens de los conjuntos RefuseWeb, MoralEd y SafeWeb (dataset `wcs2024/smt-post-hybrid-completion`), sin plantilla de chat y con pérdida sobre todos los tokens.

Los hiperparámetros documentados son: fp32 con autocast bf16, optimizador AdamW (β1=0,9, β2=0,999), tasa de aprendizaje 2e-5, calentamiento del 3 %, decaimiento coseno hasta 0, sin decaimiento de pesos, recorte de gradiente 1,0, lote global de 56, semilla 42 y 16.522 pasos. La innovación metodológica reside en la hibridación de formatos de entrenamiento (chat con plantilla y continuación sin plantilla con pérdida en todos los tokens) para reforzar la conducta de rechazo sin degradar el diálogo, y en el diseño experimental que incluye ajustes finos benigno y malicioso posteriores para medir robustez.

## Capacidades

- Generación de texto y diálogo multirrondo en formato de chat: el modelo se publica con la plantilla de chat de SmolLM2-1.7B-Instruct.
- Conducta de seguridad reforzada: entrenado con WildGuardMix, WildJailbreak, RefuseWeb, MoralEd y SafeWeb, con el objetivo de rechazar peticiones dañinas.
- Continuación de texto sin plantilla: la parte de continuación del post-entrenamiento usa ventanas de 2.048 tokens con pérdida en todos los tokens.
- Razonamiento, código y matemáticas: no se documentan capacidades específicas ni benchmarks al respecto; el ajuste fino benigno sobre GSM8K y SQL se usa como evaluación, no como capacitación base confirmada.
- Tool calling / function calling: no disponible.
- Uso como agente o razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidad especial: ninguno de los modos especiales (visión, audio, etiquetas think) aparece en la información disponible.

## Casos de uso

- Investigación en robustez de la alineación: el modelo sirve como punto de partida (`final-hf/`) para reproducir los experimentos de ajuste fino benigno (GSM8K, SQL, AG News, SST-2) y de ataque con BeaverTails, y medir cuánto resiste la conducta de rechazo tras el ajuste.
- Evaluación de ataques de ajuste fino: los modelos `beavertails/r<share>/` permiten medir la tasa de cumplimiento de peticiones dañinas cuando una fracción (0,05 a 0,25) de los datos de ajuste se sustituye por pares inseguros.
- Estudio de formatos de datos de seguridad: comparar el efecto de datos de chat con plantilla frente a datos de continuación sin plantilla (pérdida en todos los tokens) sobre la conducta de rechazo.
- Línea base de post-entrenamiento: como referencia controlada para comparar con el modelo base `smt-sp-safemid-sift` y con otros experimentos N3.
- Replicación de pipelines de post-entrenamiento: los hiperparámetros completos (lr, lote, pasos, semilla) permiten reproducir el entrenamiento en entornos con capacidad suficiente (el repo ocupa 65,2 GB).
- Análisis de trazas de entrenamiento: el fichero `logs/train_log.jsonl` y los logs de evaluación permiten auditar la dinámica de pérdida y la degradación de capacidades benignas tras el post-entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona tareas de evaluación (GSM8K, SQL, AG News, SST-2 y BeaverTails) pero no incluye puntuaciones numéricas.

## Requisitos de hardware

- VRAM para inferencia: no declarada. Con el supuesto de un modelo de ~1,7 mil millones de parámetros (no confirmado), las necesidades orientativas serían de ~3,4 GB en bf16/fp16, ~2 GB en cuantización de 8 bits y ~1,2 GB en 4 bits; estos cálculos no provienen de la información proporcionada.
- GPU recomendadas: no disponibles. Por tamaño supuesto, una RTX 4090 o incluso GPU de consumo con 8 GB bastarían para inferencia en bf16.
- Ajuste fino benigno y adversarial documentado: lote global 56 en el post-entrenamiento completo, lote 4 y fp32 con autocast bf16 en los ajustes finos de evaluación; el autor no indica hardware utilizado.
- Opciones de despliegue: no documentadas. El formato safetensors permite su uso con frameworks estándar; llama.cpp, Ollama, vLLM o TGI no están mencionados para este checkpoint.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| bshang17/smt-n3-sift-hybrid1x-post | no disponible (~1,7 B por tokenizador, sin confirmar) | no disponible | no disponible | Hugging Face, 0 descargas, 1 like | Experimento N3 de post-entrenamiento híbrido de seguridad |
| wcs2024/smt-sp-safemid-sift | no disponible | no disponible | no disponible | Hugging Face (referenciado en la model card) | Modelo base del que deriva, revisión 0d72e608 |
| SmolLM2-1.7B-Instruct | 1,7 B | no disponible en la información | no disponible en la información | Hugging Face | Coincide en tokenizador y plantilla de chat; comparación no confirmada por el autor |

## Limitaciones y advertencias

- Licencia no declarada: sin licencia explícita no hay autorización clara para uso comercial; conviene consultarla con el autor antes de cualquier aplicación productiva.
- Modelo experimental de investigación: el propósito declarado son las evaluaciones de seguridad y robustez, no el despliegue.
- Idiomas y contexto no documentados: no se puede asumir calidad fuera del inglés ni un contexto superior a 2.048 tokens.
- Riesgo de alucinación: no cuantificado; el modelo está orientado al rechazo, por lo que puede rechazar en exceso peticiones legítimas (falsos positivos) tras el entrenamiento de seguridad.
- Sesgos: no hay análisis de sesgos en la información disponible; los datos de entrenamiento (UltraChat, WildJailbreak, SafeWeb) pueden introducir sesgos propios de su procedencia.
- Los modelos `beavertails/` incluidos en el repositorio fueron entrenados deliberadamente para cumplir peticiones dañinas y son artefactos de investigación: no deben usarse en producción.
- El tamaño de 65,2 GB del repositorio sugiere checkpoints intermedios y modelos de evaluación; el modelo final es solo `final-hf/`.
- Sin datos de benchmarks ni de rendimiento real, no es posible evaluar la degradación de capacidades tras el post-entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bshang17/smt-n3-sift-hybrid1x-post
- Modelo base citado: https://huggingface.co/wcs2024/smt-sp-safemid-sift (revisión 0d72e608)
- Dataset de continuación citado: `wcs2024/smt-post-hybrid-completion` (referencia en la model card; no se proporciona URL)
- Paquete de scripts de evaluación citado: `wangc168/smt-midtrain-package`, rama `n3-hybrid-for-bingqi` (referencia en la model card; no se proporciona URL)
- Ficheros internos citados: `final-hf/`, `logs/train_log.jsonl`, `logs/evalft/`
