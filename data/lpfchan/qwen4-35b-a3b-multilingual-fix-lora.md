# LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA

## Resumen

Qwen4-35B-A3B Multilingual Fix LoRA es un adaptador LoRA de rango 24 desarrollado por el usuario LPFchan sobre el modelo base Qwen/Qwen4-35B-A3B. Su proposito no es mejorar capacidades cognitivas, sino corregir un sesgo de fuga de script detectado en el modelo base: la tendencia a emitir caracteres Hanzi simplificados, ruso o palabras en ingles no solicitadas cuando se le pide generar texto en lenguas asiaticas no chinas. El adaptador actua exclusivamente sobre la capa `output.weight` (la matriz de desembebido de 248.320 tokens) y pesa apenas 11,46 MiB.

La relevancia del proyecto es doble. Por un lado, aborda un problema practico de produccion en modelos multilingues: el sesgo de vocabulario del tokenizador favorece desproporcionadamente al chino simplificado y al ASCII frente a scripts con menos representacion (tibetano con 10 tokens, lao con 37, khmer con 79). Por otro, demuestra una metodologia de interpretabilidad mecanicista: identifica un subespacio lineal de lengua casi perfecto en las activaciones `result_norm` (AUROC de 0,9995 a 1,0000 en 23 de 24 grupos) y lo usa para construir una correccion quirurgica sin reentrenamiento.

El adaptador cubre 24 grupos de script que abarcan mas de 35 lenguas asiaticas, mantiene intacto el rendimiento en chino simplificado, ingles, codigo, lenguas europeas y arabe, y se distribuye en dos formatos matematicamente identicos: un GGUF f16 para llama.cpp y un adaptador PEFT bf16 para transformers y vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre la capa `output.weight` / `lm_head` de un transformer MoE (modelo base Qwen4-35B-A3B) |
| Parametros totales | 6.008.832 (adaptador LoRA); el modelo base es de 35B con 3B activos segun nomenclatura |
| Parametros activos | No aplica al adaptador; el base es MoE con 3B activos (segun nombre del modelo) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen4-35B-A3B) |
| Tipos de cuantizacion | Adaptador en bf16 (PEFT) y f16 (GGUF); compatible con cualquier cuantizacion GGUF del base: UD-IQ3_S, Q4_K_M, Q6_K, Q8_0, BF16 |
| Idiomas soportados | 35+ lenguas en 24 grupos de script: coreano, japones, chino tradicional (Taiwan y cantonés), vietnamita, tailandes, indonesio, malayo, tagalo, javanes, sundanés, cebuano, uzbeko, birmano, khmer, lao, hindi, nepalí, maratí, bengalí, asamés, tamil, telugu, malabar, canares, guyaratí, punyabí, oriya, cingalés, urdu, persa, mongol, kazajo, kirguís, tayiko, tibetano, georgiano, armenio e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT bf16) y GGUF (f16) |

## Arquitectura y entrenamiento

El adaptador es una LoRA de rango 24 con `alpha = 24` (escala efectiva 1,0) aplicada unicamente sobre `output.weight`, la matriz de desembebido de 248.320 tokens. La descomposicion es ΔW_out = B·A, donde A tiene dimensiones 24 × 2048 y B tiene dimensiones 248.320 × 24. La matriz A se obtiene resolviendo una regresion Ridge multiclase conjunta (λ = 3000) sobre activaciones `result_norm` en fp32, prediciendo +1,0 para el grupo de lengua activo y 0,0 para el resto, con cuatro anclas de control (chino simplificado, ingles mas codigo, europeo y arabe) ponderadas 6×.

La matriz B se construye con tres niveles calibrados de logits por grupo de lengua: −4,8 para Hanzi extranjero (los 55.328 Hanzi completos en grupos no CJK, 21.614 Hanzi no JIS X 0213 en japones, 26.865 Hanzi simplificados no Big5/HK en tradicional y cantonés) y bytes UTF-8 siempre invalidos; −3,6 para toda letra o marca Unicode no nativa y prefijos parciales UTF-8 extranjeros; y un tercer nivel para el resto. No hay entrenamiento en el sentido convencional: los pesos se calculan analiticamente a partir de las activaciones, de ahi que el autor hable de "zero training" y "zero extra latency" (el coste es una suma de rango 24 sobre la matriz de salida, despreciable frente al forward completo).

La base metodologica es el hallazgo de un subespacio lineal de lengua casi perfecto en `result_norm`: validacion cruzada 5-fold out-of-fold con AUROC de 0,9995 a 1,0000 en 23 de 24 grupos (0,9934 en lao), incluyendo 0,99998 para separar chino tradicional (zh-TW, yue) de chino simplificado (zh-CN). Las activaciones se capturaron sobre FLORES-200 `dev` mas conversacion casual.

## Capacidades

- Correccion de fuga de script en 24 grupos de lengua asiatica: elimina Hanzi simplificado, ruso y palabras en ingles no solicitadas en generacion nativa.
- Preservacion integra de scripts nativos con Δ = 0,0 declarado: Hangul, hiragana, katakana, kanji JIS X 0213, Hanzi tradicional Big5 y HK, tailandes, vietnamita con diacriticos, birmano, khmer, lao, devanagari, bengali, tamil, telugu, malabar, canares, guyaratí, gurmukhi, oriya, cingalés, perso-arabe, cirilico, tibetano, georgiano y armenio.
- Retencion de ingles y codigo cuando son solicitados o justificados por el contexto.
- Retencion de chino simplificado como ancla de control, sin penalizacion.
- Retencion de lenguas europeas y arabe como anclas de control.
- Sin perdida de capacidad declarada en MMLU, GSM8K ni MMLU-Pro (segun el autor).
- Compatible con el pipeline image-text-to-text del modelo base, aunque el adaptador no anade capacidades de vision propias.
- Sin latencia adicional: la correccion se aplica como suma de rango 24 sobre la matriz de salida.

## Casos de uso

- Generacion de contenido nativo en tailandes, birmano, khmer o lao: el adaptador bloquea la fuga de Hanzi y ruso que el modelo base produce en 7 de 8 prompts OFF y 8 de 8 LOW en tailandes, permitiendo usar Qwen4-35B-A3B como motor de redaccion para estos mercados sin postprocesado.
- Localizacion para Taiwan y Canton: separa con AUROC 0,99998 el chino tradicional del simplificado, lo que habilita generar texto en caracteres Big5 y HK sin contaminacion de Hanzi simplificado en productos editoriales o interfaces para Hong Kong y Taiwan.
- Atencion al cliente multilingue en el sudeste asiatico: cubre indonesio, malayo, tagalo, javanes, sundanés y cebuano con script latino sin penalizacion ASCII, util para chatbots de soporte en Indonesia, Filipinas y Malasia.
- Procesamiento de documentos en lenguas indias: hindi, nepalí, maratí, bengalí, asamés, tamil, telugu, malabar, canares, guyaratí, punyabí, oriya y cingalés, con eliminacion del "cross-script salad" (bengali dentro de malabar, arabigo y devanagari dentro de tamil) que produce el base.
- Traduccion y transcripcion para Asia Central y Caucaso: mongol, kazajo, kirguís y tayiko en cirilico, mas georgiano y armenio, con script nativo preservado, adecuado para pipelines de localizacion en esos mercados.
- Investigacion en interpretabilidad mecanicista: el adaptador sirve como caso de estudio reproducible de edicion de subespacios lineales en la matriz de salida, con matrices A y B publicadas y metodologia documentada, para experimentos de control de script y steering.
- Despliegue en produccion con llama.cpp: el GGUF de 11,46 MiB se carga con `--lora` sobre cualquier cuantizacion del base (UD-IQ3_S, Q4_K_M, Q6_K, Q8_0, BF16), lo que permite anadir la correccion a un despliegue ya existente sin recompilar ni recuantizar.

## Benchmarks y rendimiento

El autor declara que no hay perdida de capacidad en MMLU, GSM8K ni MMLU-Pro, pero no publica cifras numericas en la informacion disponible. Los unicos datos cuantitativos son las metricas de interpretabilidad y de fuga:

| Metrica | Resultado |
|---|---|
| AUROC out-of-fold (23 de 24 grupos) | 0,9995 – 1,0000 |
| AUROC out-of-fold (lao) | 0,9934 |
| AUROC separacion zh-TW/yue vs zh-CN | 0,99998 |
| Fuga en tailandes (base, prompts OFF) | 7/8 prompts con Hanzi, ruso o ingles |
| Fuga en tailandes (base, prompts LOW) | 8/8 prompts |
| Fuga en tradicional Taiwan (base, OFF / LOW) | 7/8 y 6/8 prompts |
| Fuga en japones (base, OFF / LOW) | 3/8 y 3/7 prompts |
| Fuga en coreano (base, OFF / HIGH) | 68,9% y 37,8% de prompts |

No se han publicado resultados de benchmarks de capacidad (MMLU, GSM8K, MMLU-Pro) con cifras numericas en la informacion disponible.

## Requisitos de hardware

- VRAM del adaptador: 11,46 MiB en bf16 o f16, despreciable frente al modelo base.
- VRAM total: la del modelo base Qwen4-35B-A3B segun cuantizacion; no disponible el detalle exacto en la informacion proporcionada.
- GPU recomendadas: las adecuadas para el base (A100, H100 para BF16; RTX 4090 y similares para cuantizaciones GGUF bajas como UD-IQ3_S o Q4_K_M).
- Cabe en GPU de consumo: si, en la medida en que el base cuantizado quepa; el adaptador no anade requisito significativo.
- Despliegue: llama.cpp con `--lora` (formato GGUF) y transformers o vLLM con PEFT (formato safetensors).
- Latencia y throughput: sin coste adicional declarado por el autor; la operacion extra es una suma de rango 24 sobre la matriz de salida.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Multilingual Fix LoRA | LoRA de correccion de script | 6.008.832 (adaptador) | Heredado del base | Apache 2.0 | Corrige fuga de script en 24 grupos; sin perdida de capacidad declarada |
| Qwen4-35B-A3B (base) | MoE multimodal | 35B totales / 3B activos | No disponible | Apache 2.0 | Presenta fuga de Hanzi, ruso e ingles en lenguas asiaticas no chinas |
| Ajuste fino completo multilingue | Fine-tuning supervisado | Depende del base | Depende del base | Depende | Requiere reentrenamiento y puede degradar capacidades; el LoRA evita ambos |
| Steering vector / activation editing | Intervencion en activaciones | 0 parametros persistentes | No aplica | No aplica | Actua en inferencia sin pesos; el LoRA persiste la correccion en el modelo |

No se dispone de datos de benchmarks comparativos con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo corrige la capa de salida (`output.weight`); no modifica el resto de la red, por lo que sesgos internos del base persisten.
- Las cifras de retencion de capacidad (MMLU, GSM8K, MMLU-Pro) son declaraciones del autor sin tabla numerica publicada; conviene validarlas en el caso de uso propio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, lo que implica ausencia de validacion independiente por la comunidad.
- La correccion esta calibrada sobre FLORES-200 `dev` y conversacion casual; dominios muy especializados (juridico, medico, tecnico) pueden no estar cubiertos.
- El nivel −3,6 penaliza toda letra o marca Unicode no nativa del grupo activo, lo que puede afectar a mezclas legitimas de script (por ejemplo, terminos tecnicos en latin dentro de texto devanagari) si el contexto no las justifica.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen4-35B-A3B, cuya licencia debe verificarse por separado.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el adaptador no aborda este problema.
- El modelo base tiene fecha de creacion del repositorio en diciembre de 2026 segun los metadatos, lo que sugiere que el ecosistema y las evaluaciones externas pueden ser aun escasos.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- No se han encontrado en la busqueda web papers, blogs, repositorios o demos adicionales asociados a este adaptador.
