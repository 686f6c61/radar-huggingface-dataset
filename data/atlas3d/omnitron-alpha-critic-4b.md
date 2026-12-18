# Atlas3D/Omnitron-Alpha-Critic-4B

## Resumen

Omnitron-Alpha-Critic-4B es un adaptador LoRA de 61 MB entrenado por Atlas3D sobre el modelo base Qwen/Qwen3.5-4B. Su funcion es actuar como critico verificador: dada una tarea (codigo o matematicas) y una respuesta candidata, estima si la solucion es correcta o incorrecta, con el objetivo de habilitar enrutamiento condicionado por critico (critic-gated routing) en pipelines de generacion.

El adaptador se entrena exclusivamente sobre 645 completions generadas por Qwen3.5-4B en cuantizacion Q4_K_M en los conjuntos HumanEval, MBPP-Sanitized y MATH-500. La model card es inusualmente honesta: documenta explicitamente que el adaptador no supera de forma consistente a Qwen/Qwen3.5-4B en BF16, ni en generadores Qwen3.5 mas grandes (9B, 27B, 35B-A3B), ni en slices prompt-disjoint clean/noisy/preselected. Varias de las afirmaciones pre-registradas del autor aparecen marcadas como "falsified".

Es relevante ahora por su enfoque metodologico: la model card incluye condiciones binarias de falsacion (kill conditions) y un ledger de verificacion, lo que lo convierte en un caso de estudio sobre evaluacion rigurosa de adaptadores criticos. No obstante, su utilidad practica en produccion esta limitada por los propios resultados negativos reportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Qwen/Qwen3.5-4B (200 modulos r=16, alpha=32) |
| Parametros totales | 30.474.240 (adaptador LoRA); base Qwen3.5-4B no especificado en la informacion |
| Parametros activos | no disponible |
| Longitud de contexto | 1280 tokens por defecto en el loader (`max_tokens=1280`) |
| Tipos de cuantizacion | Entrenado sobre completions Q4_K_M; cuantizaciones del adaptador no disponibles |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`, 60.993.080 B, sha256: 65379c3b...) |

## Arquitectura y entrenamiento

El adaptador es un LoRA con 200 modulos de rango 16 y alpha 32, que se fusionan sobre Qwen/Qwen3.5-4B mediante `load_critic.py`. El modelo base Qwen3.5-4B emplea una arquitectura hibrida con atencion y capas DeltaNet (se menciona "KV+DeltaNet prefix cache" en la model card). El adaptador anade 30.474.240 parametros entrenables sobre el modelo base.

El entrenamiento se realizo unicamente sobre 645 completions generadas por Qwen3.5-4B en cuantizacion Q4_K_M, procedentes de HumanEval, MBPP-Sanitized y MATH-500. No se reporta RLHF ni DPO. El adaptador se evalua como critico binario (correcto/incorrecto) mediante AUROC macro. Se mencionan experimentos A1-A5 y B1-B2: evaluacion con prompt omitido, prefijos parciales (25%, 50%), slices prompt-disjoint, generadores mas grandes y LoRAs suffix-only de 48 tokens. El loader recorta prompts a 1800 caracteres y candidatos a 2600 caracteres, y trunca secuencias a 1280 tokens.

## Capacidades

- Verificacion de soluciones de codigo (Python) y matematicas de competicion: estima correccion de una respuesta candidata dada la tarea.
- Critico binario con salida de puntuacion para enrutamiento condicionado (critic-gated routing).
- Deteccion de errores en trazas completas: macro AUROC de 0.7593 en los ultimos 64 tokens (frente a 0.5531 del modelo base sin adaptador).
- Evaluacion bajo prompt omitido: macro AUROC 0.8106 (frente a 0.8133 con prompt).
- Analisis de prefijos parciales: AUROC cercano al azar en prefijos del 25% y 50% (0.508 y 0.515).
- Soporte de tool calling: no disponible.
- Capacidades multilingues: solo ingles (en).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Verificacion de soluciones en pipelines de generacion de codigo: el adaptador puede puntuar candidatos generados por Qwen3.5-4B en Q4_K_M para descartar respuestas incorrectas antes de devolverlas al usuario, aprovechando su AUROC de 0.7593 en la cola de la traza.
- Enrutamiento condicionado por critico: en un sistema con varios generadores, el critico decide si una respuesta requiere regeneracion o escalado a un modelo mayor, aunque la model card advierte que la ventaja no se generaliza a generadores mas grandes.
- Filtrado de candidatos en evaluacion de matematicas de competicion (MATH-500): puntuar respuestas antes de calcular exactitud final para reducir coste de evaluacion.
- Analisis postmortem de fallos: la model card menciona tags de "postmortem" y "falsification", orientados a auditar por que un generador produce respuestas incorrectas.
- Investigacion sobre calibracion de criticos: como referencia metodologica para disenar evaluaciones con kill conditions binarias y ledger de verificacion.
- Deteccion de prefijos erroneos en cache KV: el adaptador se uso para estudiar si el sufijo de 48 tokens lee estado de la cache KV+DeltaNet del generador (resultado: overlap del 0% con el wrapper token-0, afirmacion falsada).
- Prototipado de verificadores suffix-only: los experimentos B1 comparan LoRAs de sufijo de 48 tokens frente al control pretrained (resultado: los LoRAs entrenados puntuan por debajo del stock).

## Benchmarks y rendimiento

| Metrica | Adaptador | Qwen3.5-4B pretrained | Notas |
|---|---|---|---|
| Macro AUROC con prompt (A1/A2, n=234) | 0.8133 | no disponible | Q4_K_M, held-out |
| Macro AUROC prompt omitido | 0.8106 | no disponible | Delta -0.0027 |
| Macro AUROC ultimos 64 tokens | 0.7593 | 0.5531 | Ventaja clara en cola |
| AUROC prefijo 25% | 0.508 | no disponible | Cerca del azar |
| AUROC prefijo 50% | 0.515 | no disponible | Cerca del azar |
| AUROC BF16 matched (A3) | 0.5182 | 0.6400 | Pretrained superior |
| AUROC BF16 same-prompt (A3) | 0.3889 | 0.6333 | Pretrained superior |
| Generadores 9B/27B/35B-A3B (A4) | sin ganancia significativa | no disponible | Pooled p=0.134, 0/6 slices significativos |
| OOF PPV (A4) | 28.89% | 31.46% | Pretrained superior |
| Slices prompt-disjoint (A5) | inferior en 17/18 | superior | 3/4 clean, 14/14 noisy |
| Suffix-only 48 tokens (B1, n=791) | 0.6030 Z CV / 0.5309 Z LODO | 0.6603 Z | Stock superior |
| Energia GPU-board (NVML) | -18.7% J/pass, ~11.3 J/check | 48.91 J/req (B1) | Solo telemetria GPU, no wall-PDU |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa ~61 MB; el modelo base Qwen3.5-4B en BF16 requiere aproximadamente 8 GB de VRAM, y en Q4_K_M alrededor de 2.5-3 GB (estimacion estandar para 4B, no reportada en la model card).
- GPU recomendadas: no especificadas en la informacion; por tamano del base, cabe en RTX 3060/4060 (8-12 GB) en cuantizacion y en A100/H100 para BF16.
- Cabe en GPU consumer: si, en GPUs de 8 GB o mas con cuantizacion Q4_K_M; en BF16 requiere ~8 GB.
- Opciones de despliegue: `load_critic.py` (wrapper propio del autor) sobre transformers; no se mencionan vLLM, llama.cpp, Ollama ni TGI. La model card advierte que la inferencia en CPU, las fusiones con base cuantizada y la deriva de API de transformers no estan verificadas.
- Latencia y throughput: no disponibles. Se reportan estimaciones de energia GPU-board (~11.3 J/check, 12.69 J/req vs. 48.91 J/req en B1) pero no latencias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omnitron-Alpha-Critic-4B | 30,47 M (LoRA) sobre Qwen3.5-4B | 1280 tokens (loader) | Critico verificador | apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B | 4B (base) | no disponible | Generador general | no disponible en la informacion | Hugging Face |
| Qwen3.5-9B / 27B / 35B-A3B | 9B / 27B / 35B-A3B | no disponible | Generadores mayores | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros criticos o verificadores de la misma categoria en la informacion proporcionada. La comparativa disponible es contra el propio modelo base y generadores mayores de la familia Qwen3.5, donde el adaptador no muestra ventaja consistente.

## Limitaciones y advertencias

- La model card declara `certifies_zero_unknowns: false`: pasar checks held-out, cross-GPU o Leave-One-Domain-Out no certifica ausencia de atajos ocultos.
- Sin garantia de verificacion en produccion ni cross-generator: entrenado solo sobre 645 completions Q4_K_M de Qwen3.5-4B; no establece ventaja consistente sobre el base en BF16 ni en generadores 9B/27B/35B-A3B.
- Afirmaciones falsadas: el adaptador no supera al base en BF16 (0.5182 vs. 0.6400 matched; 0.3889 vs. 0.6333 same-prompt), no generaliza a generadores mayores (pooled p=0.134), y pierde en 17/18 slices prompt-disjoint.
- Cache KV+DeltaNet: el wrapper token-0 no reutiliza la cache del generador (overlap 0%, afirmacion falsada).
- LoRAs suffix-only de 48 tokens: puntuan por debajo del stock pretrained (0.6030 Z CV / 0.5309 Z LODO vs. 0.6603 Z).
- Energia: todas las cifras son telemetria NVML de GPU-board; no se midio energia de sistema completo (GPU+CPU+DRAM+PSU) en wall PDU.
- Descomposicion de cues incompleta: AUROC macro igual bajo omision de prompt puede ocultar cambios de ranking por item; veredicto A3 pre-registrado es INCONCLUSIVE.
- Fronteras no testadas: familias no-Qwen3.5, backbones mayores (27B), dominios fuera de Python y matematicas de competicion (SQL, C++/CUDA, tool calling, QA cientifica), inyeccion adversaria en prompts/comentarios, ruido en test-suites con etiquetas debiles.
- Loader con recortes duros: prompts a 1800 caracteres, candidatos a 2600 caracteres, secuencias a 1280 tokens; no fija revision del modelo base; inferencia CPU y fusiones cuantizadas no verificadas.
- Idioma: solo ingles.
- Uso comercial: licencia apache-2.0 permite uso comercial, pero el rendimiento reportado no respalda su uso en produccion sin validacion propia.
- Riesgo de alucinacion del critico: AUROC cercano al azar en prefijos cortos (25%/50%) indica que la senal depende de la traza completa.

## Enlaces

- Hugging Face: https://huggingface.co/Atlas3D/Omnitron-Alpha-Critic-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper referenciado (arxiv:2312.02741): https://arxiv.org/abs/2312.02741
- Evidencia de falsacion post-release: `post_release_falsification_evidence_20261208.json` (referenciado en la model card, sin URL directa disponible)
- Script de carga: `load_critic.py` (referenciado en la model card, sin URL directa disponible)
