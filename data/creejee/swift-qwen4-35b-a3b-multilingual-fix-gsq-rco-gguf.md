# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF es una distribucion en formato GGUF de un modelo Qwen4 de arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos. Lo publica el usuario CreeJee a partir de una cadena de merges sobre ukisai/Swift-Qwen4-35B-A3B, con la metodologia de cuantizacion GSQ-RCO de ISTA-DASLab y dos LoRA de correccion: Baguvics langleak-fix (escala 1.0 sobre 190 modulos del tronco) y LPFchan Multilingual-Fix v3.2 (rank 37, escala 0.80 sobre lm_head).

El objetivo declarado es doble: corregir fugas de idioma y degradacion multilingue del modelo base, y ofrecer una matriz completa de cuantizaciones de 2 y 3 bits por peso (IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S) que mantenga la precision sin el desvio tipico de la doble cuantizacion. Para ello los merges se aplican en FP32 desde tensores BF16 y se cuantizan una sola vez a Q8_0. El resultado son ficheros de entre 23,9 y 26,75 GiB, ejecutables en equipos de consumo con 32-48 GB de RAM.

Es relevante porque demuestra un flujo reproducible de "fix por LoRA + remerge de precision + cuantizacion calibrada por capas" y porque anade soporte de vision (proyector mmproj BF16 de 0,84 GiB), bloques de decodificacion especulativa MTP y drafters DFlash2, manteniendo compatibilidad con llama.cpp, LM Studio, Ollama, Strata y Basalt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con proyecciones GDN y atencion (layout qwen4exp); bloques GDN/attention con permutacion PERM32 y gdn_index |
| Parametros totales | 56.376.690.560 segun metadatos del Hub (denominacion comercial 35B); no disponible el desglose exacto tronco/expertos |
| Parametros activos | 3.000 millones (etiqueta A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_S (2,75 bpw), Q2_K_XL (3,00 bpw), IQ3_XXS (3,25 bpw), IQ3_S (3,50 bpw); Q8_0 para tronco y lm_head; IQ4_NL para PLE; Q8_0 opcional para PLE; BF16 para proyector de vision |
| Idiomas soportados | no disponible en metadatos; la model card enfatiza la correccion multilingue (multilingual-fix) y etiqueta coreano |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (sharded: 00001-of-00002 tronco/expertos + 00002-of-00002 PLE), safetensors no disponible en este repo |

## Arquitectura y entrenamiento

El modelo parte de ukisai/Swift-Qwen4-35B-A3B, una variante MoE de la familia Qwen4 con 35B totales y 3B activos, y aplica dos merges LoRA sobre 190 modulos del tronco (proyecciones de atencion y GDN) y sobre lm_head. Los deltas se calculan desde tensores BF16 puros, se suman en FP32 en el layout de Hugging Face, se reordenan bit a bit al layout GGUF qwen4exp (PERM32 / gdn_index) y se cuantizan una unica vez a Q8_0, lo que elimina el desvio de doble cuantizacion. Los tensores attn_k, attn_v y ssm_beta_alpha, originalmente en BF16, se promocionan tambien a Q8_0, de modo que no quedan tensores flotantes en tronco ni en la cabeza de salida.

La cuantizacion de expertos sigue la metodologia GSQ-RCO de ISTA-DASLab, con asignacion de bits por capa y calibracion con imatrix: 2,75 bpw para IQ2_S, 3,00 bpw para Q2_K_XL (Q2 con expertos criticos en Q4_K/IQ3_S), 3,25 bpw para IQ3_XXS y 3,50 bpw para IQ3_S. La segunda particion contiene los embeddings por capa (PLE/Engram) en IQ4_NL (10,73 GiB) con una variante Q8_0 opcional de 20,27 GiB para equipos con 64 GB o mas de RAM. Se preserva el bloque de draft MTP del 7 de diciembre (blk.40) y se incluyen drafters de decodificacion especulativa DFlash2 (Q8_0 de 431 MB y Q4_K_M de 240 MB). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento en un modelo MoE de activacion esparsa.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector mmproj-Qwen4-35B-A3B-BF16.
- Soporte de vision segun etiquetas del repo (vision) y capacidades multiplataforma en llama.cpp.
- Decodificacion especulativa con drafters MTP/DFlash2 para reducir latencia de generacion.
- Correcciones de fuga de idioma (langleak-fix) y multilingues (Multilingual-Fix v3.2), con enfasis declarado en coreano.
- Compatibilidad con tool calling y agentes: no disponible explicitamente en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional multilingue en produccion: el merge Multilingual-Fix v3.2 y langleak-fix buscan mitigar respuestas en el idioma equivocado; util para atencion al cliente con usuarios en varios idiomas, aunque la lista de idiomas soportados no esta detallada.
- Analisis de documentos con imagenes: usando el proyector BF16 se pueden enviar capturas, formularios o diagramas junto a texto para extraccion estructurada en local.
- Despliegue en estaciones de trabajo con 32-48 GB de RAM: las variantes IQ2_S (23,91 GiB) y Q2_K_XL (24,85 GiB) caben en equipos sin GPU dedicada de gama alta mediante llama.cpp u Ollama.
- Servidores con 64 GB o mas: combinacion de IQ3_S (26,75 GiB) con PLE en Q8_0 (20,27 GiB) para maximizar fidelidad de embeddings por capa.
- Code-assistant o agentes locales con latencia reducida: los drafters DFlash2 habilitan decodificacion especulativa en llama.cpp, reduciendo el coste por token frente a un decodificado autoregresivo puro.
- Evaluacion comparativa de tecnicas de cuantizacion: la matriz de cuatro niveles con imatrix y la variante Q8_0 para tronco/cabeza permiten estudios reproducibles de perdida de precision entre 2,75 y 3,50 bpw.
- Inferencia embebida en aplicaciones de escritorio: compatibilidad con LM Studio, Ollama, Strata (v0.2.29+) y Basalt reduce la integracion a un unico fichero GGUF por tier.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card hace referencia a graficos de evaluacion upstream de ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF, pero no se incluyen cifras concretas (MMLU, HumanEval, GSM8K u otros) en los datos proporcionados.

## Requisitos de hardware

- Inferencia en CPU con 32-48 GB de RAM: IQ2_S (23,91 GiB) y Q2_K_XL (24,85 GiB) son los niveles mas ligeros; IQ3_XXS (25,81 GiB) e IQ3_S (26,75 GiB) requieren 32 GB o mas con margen.
- Equipos con 64 GB o mas de RAM: permiten la sustitucion por PLE en Q8_0 (20,27 GiB) en lugar de IQ4_NL (10,73 GiB), elevando el uso total a unos 37-47 GiB segun el tier de tronco.
- GPU: el repo no indica GPUs recomendadas; no disponible. La arquitectura MoE con 3B activos sugiere que la VRAM efectiva depende del tronco mas los expertos residentes, pero no se publican cifras.
- Compatibilidad en GPU de consumo: no disponible.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama, Strata (v0.2.29+), Basalt convert.py y, por tags, Unsloth.
- Latencia y throughput: no disponibles. Se menciona que los drafters DFlash2 habilitan decodificacion especulativa MTP, sin cifras.
- Proyector de vision: 0,84 GiB adicionales (902.822.016 bytes) a cargar junto al tronco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF | 35B MoE (3B activos); 56.376.690.560 en metadatos | no disponible | Apache 2.0 | GGUF en HF; 34.279 descargas | Merge de fixes multilingues y langleak sobre Swift |
| ukisai/Swift-Qwen4-35B-A3B | 35B MoE (3B activos) | no disponible | no disponible | HF base | Modelo base sin los fixes de idioma |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B MoE (3B activos) | no disponible | no disponible | HF | Metodologia GSQ-RCO y calibracion por capas |
| CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF | 35B MoE (3B activos) | no disponible | no disponible | HF | Misma mezcla, cuantizacion Unsloth UD alternativa |

Las cifras de rendimiento frente a estas alternativas no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- No se publican resultados de benchmarks ni evaluaciones cuantitativas del efecto de los merges LoRA; las ventajas atribuidas a langleak-fix y Multilingual-Fix son afirmaciones del autor.
- La cuantizacion a 2 y 3 bits implica perdida de precision frente a BF16/Q8_0; IQ2_S (2,75 bpw) es la variante mas agresiva y la mas expuesta a degradacion en tareas de razonamiento o codigo.
- La lista de idiomas soportados no esta disponible; no se puede asumir cobertura de un idioma concreto sin evaluacion propia.
- La longitud de contexto no esta disponible, lo que impide estimar costes de memoria KV y viabilidad para documentos largos.
- Riesgo de alucinacion y sesgos: no se documenta evaluacion de sesgos; los modelos de este tipo mantienen riesgo de alucinacion en uso conversacional y con vision.
- Licencia Apache 2.0 en este repo, pero las licencias de los modelos base (ukisai, ISTA-DASLab, Baguvics, LPFchan) no se listan; conviene verificar antes de uso comercial.
- Los drafters DFlash2 y el bloque MTP anaden ficheros auxiliares con su propio DFLASH_LICENSE y DFLASH_NOTICE: revisar condiciones antes de redistribuir.
- El repo pesa 97,6 GB por la matriz completa de cuatro tiers mas PLE Q8_0, proyector y drafters; descargar solo el tier necesario.
- La modificacion de tensores de atencion y GDN exige versiones recientes de los runtimes indicados (Strata v0.2.29+); versiones antiguas pueden no cargar los ficheros.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- Modelo base principal: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Base GGUF GSQ-RCO de ukisai: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Metodologia GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Variante Unsloth UD GGUF: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- Paquete unificado Apple Silicon: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
- Variante Strata: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Variante Basalt: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Repo Heretic GGUF: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- Repo Heretic-Cyber GGUF: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF
