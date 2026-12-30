# dakeldani/qwen4-35b-a3b-filibustero-legacy-FITQ2-5.7bpw

## Resumen

`qwen4-35b-a3b-filibustero-legacy-FITQ2-5.7bpw` es una cuantizacion de 5,7 bits por peso (bpw) del arbol fusionado en BF16 de `qwen4-35b-a3b-filibustero-legacy`, un fine-tune derivado de `Qwen/Qwen4-35B-A3B` orientado a la comprension y documentacion de codigo COBOL de mainframe. Lo publica el usuario de Hugging Face `dakeldani` bajo licencia Apache 2.0.

El modelo parte de una base MoE hibrida de Qwen4 con 40 capas (30 de atencion lineal GatedDeltaNet y 10 de atencion completa QSA), 256 expertos enrutados mas uno compartido y un vocabulario de 248.320 tokens, con torre de vision y capa MTP. Sobre esa base se aplico una reduccion de rechazos (abliteration en la banda 17-28) y un SFT con LoRA especifico de documentacion COBOL (r16, alpha 32, 1 epoca, 360 filas de entrenamiento).

La relevancia practica de esta variante es el compromiso entre tamano y fidelidad: los 46,8 GB en disco de 14 shards permiten servir el modelo con 23,866 GiB de pesos de texto en GPU y TP nativo 1/2/4, manteniendo una divergencia KL media de 0,015970 frente al BF16 de referencia y un 95,72 % de coincidencia top-1 en 84 documentos retenidos. Es, ademas, un caso poco habitual de cuantizacion evaluada con metricas de fidelidad publicadas en lugar de solo con benchmarks de tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration: MoE hibrida de 40 capas (30 GatedDeltaNet de atencion lineal + 10 QSA de atencion completa), 256 expertos enrutados + expertos compartidos, 2048 ocultos, torre de vision, capa MTP y tabla de ngram embeddings |
| Parametros totales | 29.197.519.876 (pesos reportados por metadatos del Hub); el nombre del repo indica 35B-A3B |
| Parametros activos | No disponible de forma explicita en la informacion proporcionada (la nomenclatura A3B sugiere ~3B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FITQ 2.0 a 5,70 bpw medios (prediccion 5,6998), cuantizacion de activaciones A8 dinamica por bloques de 128, 14 shards, 46,795 GB en disco |
| Idiomas soportados | No disponible (la model card menciona un dominio de evaluacion "multilingual" sin listar idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (8-bit); existen variantes `-FP8` y `-GGUF` del mismo modelo fusionado |

## Arquitectura y entrenamiento

La base es un transformer MoE hibrido de tipo `Qwen4MoeForConditionalGeneration`: 40 capas, de las cuales 30 usan atencion lineal GatedDeltaNet y 10 usan atencion completa QSA, con 256 expertos enrutados mas expertos compartidos y una dimension oculta de 2048. El vocabulario es de 248.320 tokens e incluye torre de vision, capa de prediccion multi-token (MTP) y tabla de ngram embeddings. La revision concreta de la base es `Qwen/Qwen4-35B-A3B` en el commit `c06f0c19d9411aba77f8d5948f69ae825c7161cb`.

El post-entrenamiento del linaje `filibustero-legacy` consistio en una fase de reduccion de rechazos (abliteration en la banda de capas 17-28) seguida de un SFT con LoRA para documentacion COBOL (rango 16, alpha 32, 0,05, lr 3e-5, 1 epoca, secuencia 512 con troceado por parrafos y perdida solo sobre la completacion). El conjunto de SFT tiene 360 filas: 324 de documentacion y 36 de replay (10 %), sin duplicados exactos ni cercanos. Las semillas son 849 ficheros COBOL procedentes de 23 repositorios publicos (568 MIT y 281 Apache 2.0), fuera del conjunto de retencion de LegacyCodeBench. Las filas de documentacion se sintetizaron y filtraron mediante verificacion estatica y de compilacion (324 aceptadas de 333); no se verifico la ejecucion de las filas de entrenamiento, solo del conjunto retenido. El slice de replay usa fuentes Apache 2.0 (`cesare-montresor/DeepMind-Mathematics-Dataset` y `ChristophSchuhmann/basic-math-problems-with-step-by-step-solutions`) para mantener capacidades aritmeticas y generales. Ni las semillas ni las filas sintetizadas se redistribuyen con el modelo.

La cuantizacion FITQ 2.0 aplica 5,70 bpw medios con activaciones A8 dinamicas por bloques de 128 e incluye una fase de curacion (healing) de 60 pasos con `alpha=0.75`, que reduce la val_kl a 0,01769 (-3,194 % respecto a B0 0,018274). El pipeline declarado es `image-text-to-text`, coherente con la presencia de torre de vision en la base.

## Capacidades

- Generacion de documentacion en lenguaje natural y especificaciones de programa para codigo COBOL sin documentar, que es el objetivo declarado del fine-tune.
- Comprension de codigo de mainframe y generacion de texto tecnico estructurado a partir de fuentes COBOL.
- Capacidades heredadas de la base Qwen4 MoE: generacion de texto, razonamiento, codigo y matematicas, con un slice de replay aritmetico explicito en el entrenamiento.
- Procesamiento de imagen y texto (`pipeline_tag: image-text-to-text`, torre de vision en la arquitectura), aunque no se detallan tareas concretas de vision.
- Dominios de evaluacion reportados que implican soporte de uso agentico, chat, contexto largo, multilingue y salida estructurada (medidos en la evaluacion de fidelidad de la cuantizacion).
- Modo de razonamiento desactivado en la evaluacion publicada (temp 0,0, top_p 1,0, max_tokens 16384); la base dispone de capa MTP y la model card del linaje menciona etiquetas think, aunque esta variante se evaluo con razonamiento off.

## Casos de uso

- Documentacion de sistemas legados COBOL: el modelo genera descripciones en lenguaje natural y especificaciones de programa para ficheros COBOL sin documentar, que es exactamente la tarea de su SFT; encaja en proyectos de modernizacion donde el primer paso es levantar inventario funcional.
- Auditoria y transferencia de conocimiento en banca y seguros: equipos que mantienen aplicaciones de mainframe pueden generar documentacion de mantenimiento antes de la jubilacion del personal que conoce el codigo.
- Analisis de impacto en cambios: dado un programa COBOL y una descripcion de cambio propuesta, el modelo produce una especificacion de parrafo o modulo que sirve de borrador revisable por un analista.
- Revision de conformidad documental: generar descripciones trazables de rutinas para alimentar procesos de cumplimiento o auditoria interna sobre sistemas autorizados.
- Asistencia en refactorizacion manual: aunque el modelo no se entrena para convertir COBOL a lenguajes modernos (la model card lo excluye expresamente), su documentacion intermedia sirve como entrada para equipos que si realizan esa conversion por otras vias.
- Evaluacion comparativa de cuantizaciones: con 23,866 GiB de pesos de texto en GPU y TP nativo 1/2/4, es un candidato para desplegar en infraestructura con VRAM limitada manteniendo fidelidad verificada frente al BF16 (KL media 0,015970).
- Procesamiento de documentos escaneados combinados con codigo: la torre de vision de la base permite flujos de imagen mas texto (por ejemplo, listados impresos o capturas junto con el fuente), siempre que se valide el comportamiento real en esa modalidad.

## Benchmarks y rendimiento

Resultados de las puertas de calidad declaradas por el autor (temp 0,0 / top_p 1,0 / max_tokens 16384 / razonamiento off):

| Gate | Resultado | Umbral | Veredicto |
|---|---:|---|---|
| LegacyCodeBench media / aprobados | 87,08 / 194 | >86,89 / >187 | PASS |
| Conjunto retenido de documentacion (8 programas) | 82,09 | >81,92 | PASS |
| Retencion, coseno minimo | 0,991023 | >=0,985 | PASS |
| KL frente al modelo original | 0,189636 | <=0,20 | PASS |

Fidelidad de la cuantizacion frente al arbol BF16 fusionado, sobre 84 documentos retenidos (91.807 tokens puntuados, 839,02 s):

| Metrica | Resultado | Umbral | Veredicto |
|---|---:|---:|---|
| KL forward media | 0,015970 | <=0,06 | PASS |
| KL reverse media | 0,016208 | — | — |
| Coincidencia top-1 | 95,72 % | — | — |
| Coincidencia top-5 | 99,84 % | — | — |
| Volteos de alta confianza (>=0,9) | 10 / 54.875 (0,0182 %) | — | — |
| PPL (BF16 → FITQ2) | 2,5093 → 2,5036 (-0,227 %) | <=+10 % | PASS |
| KL p95 / p99 / max | 0,0696 / 0,1995 / 8,1320 | — | — |

Desglose por dominio:

| Dominio | KL media | Top-1 | Delta PPL |
|---|---:|---:|---:|
| agentic | 0,01187 | 94,99 % | +0,109 % |
| chat | 0,02309 | 93,85 % | -0,401 % |
| code | 0,00684 | 98,07 % | -0,285 % |
| long_context | 0,01535 | 94,40 % | -0,065 % |
| multilingual | 0,02754 | 94,94 % | -0,295 % |
| raw_anchor | 0,02018 | 94,36 % | -0,338 % |
| stem | 0,00816 | 97,81 % | -0,226 % |
| structured | 0,00643 | 98,31 % | -0,253 % |

No se ejecuto una suite estandar de evaluacion de LLM (MMLU, HumanEval, GSM8K u otras); los datos disponibles son de tarea y de fidelidad de cuantizacion. El autor indica parametros de evaluacion con razonamiento desactivado y un conjunto de 84 documentos retenidos.

## Requisitos de hardware

- Pesos de texto en GPU: 23,866 GiB segun la model card; el repositorio completo ocupa 46,795 GB en 14 shards (incluye torre de vision y el resto de componentes).
- Tensor parallelism nativo: TP=1, TP=2 y TP=4, lo que permite repartir el modelo entre dos o cuatro GPU del mismo tipo.
- Cabe en GPU de consumo de gama alta solo si la VRAM disponible cubre los ~24 GiB de pesos de texto mas el KV cache y las activaciones; con exactitud de configuracion no disponible en la informacion proporcionada.
- Cuantizacion A8 dinamica por bloques de 128 en activaciones, aplicada en el propio formato FITQ 2.0.
- El linaje dispone de variantes `-FP8` y `-GGUF`, que amplian las opciones de despliegue respecto a este formato.
- No se publican cifras de latencia ni throughput en la informacion disponible.
- No se detallan motores de despliegue compatibles (vLLM, llama.cpp, Ollama, TGI); la informacion solo confirma soporte nativo de TP 1/2/4 y la existencia de una variante GGUF del modelo fusionado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Evaluacion | Disponibilidad |
|---|---|---|---|---|---|
| qwen4-35b-a3b-filibustero-legacy-FITQ2-5.7bpw | 29.197.519.876 (pesos Hub); nomenclatura 35B-A3B | No disponible | Apache 2.0 | LegacyCodeBench 87,08 / 194; KL media 0,015970 frente al BF16 | Hugging Face, repo de 46,8 GB con acceso con aprobacion (gate) |
| qwen4-35b-a3b-filibustero-legacy-FP8 | No disponible | No disponible | Apache 2.0 | No disponible en esta informacion | Referenciada en la model card como variante FP8 del mismo arbol |
| qwen4-35b-a3b-filibustero-legacy-GGUF | No disponible | No disponible | Apache 2.0 | No disponible en esta informacion | Referenciada en la model card como variante GGUF del mismo arbol |
| Qwen/Qwen4-35B-A3B (base) | No disponible (commit `c06f0c19d9411aba77f8d5948f69ae825c7161cb`) | No disponible | Apache 2.0 | No disponible en esta informacion | Hugging Face |

No se dispone en la informacion proporcionada de datos comparativos frente a otros modelos de documentacion de COBOL ni frente a cuantizaciones alternativas del mismo modelo; las unicas alternativas identificables son las variantes del propio linaje `filibustero-legacy`.

## Limitaciones y advertencias

- Las salidas son documentacion de mejor esfuerzo: la propia model card exige verificacion humana antes de cualquier uso y restringe el modelo a sistemas sobre los que el usuario tenga autorizacion.
- No apto para conversion de COBOL a lenguajes modernos: la model card lo excluye expresamente, el SFT solo cubre comprension y documentacion.
- La reduccion de rechazos (abliteration) implica una politica de seguridad degradada; el autor advierte que el uso debe restringirse a sistemas autorizados.
- No se verifico la ejecucion de las filas de entrenamiento (solo del conjunto retenido), por lo que las descripciones generadas pueden no corresponder al comportamiento en tiempo de ejecucion de los programas COBOL.
- No se ejecuto una suite estandar de benchmarks de LLM (MMLU, HumanEval, GSM8K y similares), de modo que no existe evidencia publicada sobre capacidades generales fuera de la tarea de documentacion.
- El conjunto de entrenamiento es pequeno (360 filas) y procede de 23 repositorios publicos; no se redistribuye con el modelo, por lo que la reproducibilidad del fine-tune no esta garantizada.
- La cuantizacion introduce errores acotados pero no nulos: KL maxima puntual de 8,1320 y 10 volteos de alta confianza sobre 54.875 tokens.
- Requiere aceptar un gate de acceso en el Hub y la infraestructura debe soportar TP de 1, 2 o 4 para servir el modelo con su VRAM completa.
- La licencia Apache 2.0 no anade permisos adicionales mas alla del modelo base; persisten las restricciones del linaje original.
- No se dispone de datos de contexto maximo ni de lista de idiomas, lo que impide garantizar el comportamiento multilingue fuera de los dominios evaluados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dakeldani/qwen4-35b-a3b-filibustero-legacy-FITQ2-5.7bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de la base: `c06f0c19d9411aba77f8d5948f69ae825c7161cb`
- Variantes del linaje mencionadas en la model card: `qwen4-35b-a3b-filibustero-legacy-FP8` y `qwen4-35b-a3b-filibustero-legacy-GGUF` (sin URL completa en la informacion proporcionada)
- Fuente del slice de replay matematico: https://huggingface.co/datasets/cesare-montresor/DeepMind-Mathematics-Dataset
- Fuente del slice de replay aritmetico: https://huggingface.co/datasets/ChristophSchuhmann/basic-math-problems-with-step-by-step-solutions
- Paper, blog o demo: no disponible en la informacion proporcionada.
