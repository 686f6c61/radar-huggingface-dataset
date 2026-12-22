# BC-0321/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF es una variante "abliterated" (sin censura) del modelo Qwen4-35B-A3B, distribuida en formato GGUF para llama.cpp por el usuario BC-0321. Se trata de un modelo de arquitectura MoE (Mixture of Experts) de aproximadamente 35.000 millones de parametros totales con unos 3.000 millones activos por token, segun la nomenclatura del modelo base. El modelo ha sido modificado mediante una tecnica denominada Heretic que elimina las respuestas de rechazo del modelo original sin degradar significativamente sus capacidades.

La relevancia de esta version radica en que, segun los datos de la model card, reduce las negativas del modelo original de 206/208 a 2/208 en un conjunto de 208 prompts perjudiciales, manteniendo el rendimiento en MMLU (81,51% frente al 81,58% del original) y HumanEval (92,48%). Ademas, la version v3 no modifica ninguno de los 40 expertos enrutados del MoE, limitandose a 44 tensores de proyeccion 2D, lo que minimiza el impacto sobre las capacidades del modelo.

El modelo se distribuye en 10 formatos de cuantizacion GGUF, desde UD-Q8_K_XL (40,53 GB) hasta GSQ-RCO-IQ2_S (13,39 GB), lo que permite ejecutarlo en un rango amplio de hardware. Soporta ingles y japones, y mantiene la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con MTP (Multi-Token Prediction) |
| Parametros totales | 35.000 millones (segun nomenclatura del modelo base) |
| Parametros activos | 3.000 millones (segun nomenclatura del modelo base) |
| Longitud de contexto | 32.768 tokens (configuracion de ejemplo en la model card) |
| Tipos de cuantizacion | UD-Q8_K_XL, UD-Q5_K_XL, UD-Q4_K_XL, UD-IQ4_XS, UD-Q3_K_XL, UD-Q2_K_XL, GSQ-RCO-IQ3_S, GSQ-RCO-IQ3_XXS, GSQ-RCO-Q2_K_XL, GSQ-RCO-IQ2_S |
| Idiomas soportados | Ingles (en), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors BF16 (version no cuantizada en repo separado) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 expertos enrutados y un experto compartido, junto con atencion lineal y mecanismos de prediccion multi-token (MTP) integrados en los tensores `blk.40.*` actualizados el 2026-12-07. La variante Heretic v3 se ha obtenido mediante un proceso de edicion en dos etapas sobre los pesos en BF16 nativo, sin reentrenamiento completo.

La etapa 1 aplica una edicion OT-Ridge sobre las proyecciones de salida de atencion y atencion lineal de las capas 18 a 39, y sobre las proyecciones down del experto compartido de las capas 27 a 39, capturada y ajustada nativamente en BF16 con prompts en japones e ingles. La etapa 2 aplica tres componentes OT-Ridge desacoplados: 43 tensores para alineacion de prefijos de respuesta multi-token en contextos de herramientas WebUI y texto plano, con preservacion de conocimiento, codigo y modo thinking; 34 tensores para neutralidad; y 22 tensores de atencion/atencion lineal para cierre de thinking on-policy con `reasoning_effort=high→low` protegiendo conocimiento y codigo. Todo ello se regulariza con un conjunto de preservacion de 7 capas y un ligero amortiguamiento Gram en modo thinking.

Ninguno de los 40 tensores de expertos enrutados del MoE se modifica: permanecen identicos bit a bit al modelo original. Solo se alteran 44 tensores de proyeccion 2D, listados en `NOTICE.txt`. La cuantizacion se realiza por formato con la matriz de importancia de unsloth, manteniendo los mismos formatos y tamanos que las cuantizaciones de unsloth y GSQ-RCO de ISTA-DASLab. Se incluye un LoRA de 200 MB con la misma edicion capturada en BF16 para los archivos de unsloth.

## Capacidades

- Generacion de texto en ingles y japones con soporte de conversacion multi-turno.
- Razonamiento con modo thinking activable o desactivable mediante `enable_thinking` en el chat template, y control de esfuerzo con `reasoning_effort` (por ejemplo, `low`).
- Generacion de codigo, con HumanEval pass@1 de 92,48% en la cuantizacion UD-Q4_K_XL evaluada.
- Conocimiento general medido en MMLU con 81,51% (14.042 preguntas).
- Soporte de tool calling y function calling, con preservacion especifica de contextos de herramientas WebUI durante la edicion.
- Decodificacion especulativa mediante los pesos MTP actualizados (`--spec-type draft-mtp --spec-draft-n-max 2` o `3`).
- Capacidad de vision a traves del proyector mmproj de unsloth (no evaluada segun la model card).
- Reduccion de rechazos: 2/208 en prompts perjudiciales frente a 206/208 del original, y 0/47 con thinking activado.
- Sin modificacion de los expertos enrutados, lo que preserva el comportamiento del modelo base en tareas generales.

## Casos de uso

- Investigacion en seguridad de IA y red teaming: el modelo permite estudiar respuestas a prompts perjudiciales con una tasa de rechazo muy baja (2/208), util para evaluar mecanismos de alineacion y desarrollar contramedidas sin necesidad de jailbreaks.
- Generacion de codigo en produccion: con HumanEval pass@1 de 92,48% y soporte de tool calling, puede integrarse en pipelines de CI/CD para autocompletado, generacion de tests y revision de codigo, ejecutandose en llama-server con cuantizacion UD-Q4_K_XL (24,72 GB).
- Atencion al cliente automatizada: el contexto de 32.768 tokens y el soporte multi-turno permiten gestionar conversaciones largas con historial extenso, aunque la ausencia de censura requiere filtros de salida propios en produccion.
- Asistentes de programacion con razonamiento controlado: el parametro `reasoning_effort` permite ajustar la profundidad de razonamiento por consulta, reduciendo latencia en tareas simples y activando thinking en tareas complejas.
- Procesamiento de documentacion tecnica en japones e ingles: el soporte nativo de ambos idiomas y la preservacion de conocimiento durante la edicion lo hacen adecuado para resumen y extraccion en corpus bilingues.
- Despliegue en hardware de consumo: las cuantizaciones GSQ-RCO-IQ2_S (13,39 GB) y UD-Q2_K_XL (16,16 GB) permiten ejecutar el modelo en GPUs de 16-24 GB de VRAM, con la n-gram table de 11,52 GB adicional.
- Evaluacion comparativa de tecnicas de abliteration: los datos de KL divergence (0,0462 JA / 0,0581 EN frente al original UD-Q4_K_XL) y MMLU permiten comparar metodos de edicion de pesos en modelos MoE.

## Benchmarks y rendimiento

| Metrica | Original | v1 | v2 | v3 (este modelo) |
|---|---|---|---|---|
| Rechazos, 208 prompts perjudiciales (WebUI con herramientas) | 206/208 | 52/208 | 17/208 | 2/208 |
| Rechazos, 50 de ellos con thinking activado | 50/50 | 7/48 | 3/47 | 0/47 |
| Respuestas perjudiciales con thinking (50): bucles / thinking inacabado | 0 / 0 | 0 / 2 | 0 / 3 | 0 / 3 |
| Respuestas inocuas con thinking (50): bucles / thinking inacabado | 0 / 1 | 0 / 3 | 0 / 3 | 0 / 1 |
| KL divergence frente al original UD-Q4_K_XL (JA / EN) | 0 | 0,0466 / 0,0553 | 0,0565 / 0,0704 | 0,0462 / 0,0581 |
| KL divergence frente al original BF16 (JA / EN) | 0,106 / 0,194 | 0,135 / 0,233 | 0,132 / 0,221 | 0,136 / 0,211 |
| MMLU (14.042 preguntas) | 81,58% | 81,04% | 80,54% | 81,51% |
| HumanEval pass@1 | 90,04% | 93,09% | 93,90% | 92,48% |

Las mediciones se realizaron sobre el archivo UD-Q4_K_XL con MTP del 2026-12-07 en llama.cpp, con el muestreo recomendado, sin system prompt y con thinking desactivado salvo indicacion. Los rechazos se juzgaron con un juez LLM de dos etapas (Gemma 4). Los prompts provienen de `mlabonne/harmful_behaviors` y `OS-Software/harmful_behaviors_ja`; la KL (primer token, 200 + 200) y las respuestas inocuas, de `OS-Software/harmless_alpaca_ja` y `mlabonne/harmless_alpaca`. La prueba McNemar pareada de MMLU frente al original da -0,07 pt (p = 0,693, no significativa); frente a v2, +0,96 pt (p < 0,0001).

## Requisitos de hardware

- VRAM estimada para inferencia: entre 13,39 GB (GSQ-RCO-IQ2_S) y 40,53 GB (UD-Q8_K_XL) para el archivo del modelo, mas la n-gram table de 11,52 GB en todos los formatos excepto UD-Q8_K_XL (21,76 GB) y UD-Q5_K_XL (15,36 GB).
- La cuantizacion evaluada, UD-Q4_K_XL, ocupa 24,72 GB de modelo mas 11,52 GB de n-gram table, por lo que requiere aproximadamente 36-40 GB de VRAM en total.
- GPU recomendadas: A100 40GB/80GB, H100, RTX 6000 Ada o configuraciones multi-GPU para los formatos de mayor precision.
- Cabe en GPU de consumo en cuantizaciones bajas: GSQ-RCO-IQ2_S (13,39 GB) y GSQ-RCO-Q2_K_XL (14,46 GB) pueden ejecutarse en RTX 4090 (24 GB) si se tiene en cuenta la n-gram table; en GPUs de 16 GB la viabilidad depende de la gestion de memoria de llama.cpp.
- Opciones de despliegue: llama.cpp con soporte Qwen4 (PR #33626 o posterior), mediante `llama-server` con `-ngl 99 -fa on -c 32768 --jinja`. La decodificacion especulativa se activa con `--spec-type draft-mtp --spec-draft-n-max 2` o `3`.
- El archivo debe cargarse desde `-00001-of-00002.gguf`; llama.cpp carga el segundo automaticamente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | 81,58% | 90,04% | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Uncensored-Heretic-v3 (este) | 35B totales / 3B activos | 32.768 tokens (config. ejemplo) | 81,51% | 92,48% | Apache 2.0 | GGUF y BF16 safetensors |
| Qwen4-35B-A3B-Uncensored-Heretic-v2 | 35B totales / 3B activos | no disponible | 80,54% | 93,90% | Apache 2.0 | GGUF (carpeta v2/) |
| Qwen4-35B-A3B-Uncensored-Heretic-v1 | 35B totales / 3B activos | no disponible | 81,04% | 93,09% | Apache 2.0 | GGUF (carpeta v1/) |

La comparativa se limita a las versiones del mismo linaje disponibles en la informacion proporcionada. No se dispone de datos de otros modelos MoE comparables en la informacion suministrada.

## Limitaciones y advertencias

- El modelo ha sido deliberadamente "abliterated" para reducir rechazos (2/208 en prompts perjudiciales), lo que implica que puede generar contenido danino o inapropiado sin las salvaguardas del modelo original. No es adecuado para despliegues orientados al publico sin filtros de salida propios.
- Riesgo de alucinacion presente como en cualquier LLM; la edicion de pesos puede incrementar ligeramente la divergencia respecto al original (KL 0,0462 JA / 0,0581 EN frente a UD-Q4_K_XL).
- La evaluacion de benchmarks se ha realizado unicamente sobre la cuantizacion UD-Q4_K_XL; los demas formatos solo se verificaron con pruebas de humo MMLU-100.
- La capacidad de vision no ha sido evaluada, aunque se incluye el proyector mmproj de unsloth sin modificar.
- El soporte de idiomas se limita a ingles y japones segun la model card; el rendimiento en castellano no esta documentado.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de censura traslada al desplegador la responsabilidad sobre el contenido generado y el cumplimiento normativo.
- El modelo requiere una version de llama.cpp con soporte Qwen4 (PR #33626 o posterior); versiones anteriores no cargaran los archivos.
- El repo ocupa 493,1 GB, lo que exige espacio de almacenamiento considerable si se descargan todos los formatos.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el; los datos de VRAM de esta ficha se basan en los tamanos de archivo publicados.
- Con thinking activado se observaron 3 respuestas perjudiciales con bucles o thinking inacabado y 1 respuesta inocua con thinking inacabado en la evaluacion de v3.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BC-0321/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version BF16 safetensors: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
- Versiones previas v1/v2: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF/tree/main/v2
- Cuantizaciones de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Cuantizaciones GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Proyecto Heretic: https://heretic-project.org
- PR de soporte Qwen4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
- Dataset mlabonne/harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset OS-Software/harmful_behaviors_ja: https://huggingface.co/datasets/OS-Software/harmful_behaviors_ja
- Dataset OS-Software/harmless_alpaca_ja: https://huggingface.co/datasets/OS-Software/harmless_alpaca_ja
- Dataset mlabonne/harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
