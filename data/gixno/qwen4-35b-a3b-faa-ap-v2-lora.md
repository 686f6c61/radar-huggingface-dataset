# gixno/qwen4-35b-a3b-faa-ap-v2-lora

## Resumen

`gixno/qwen4-35b-a3b-faa-ap-v2-lora` es un adaptador LoRA de segunda generacion entrenado sobre el modelo base `Qwen/Qwen4-35B-A3B`, un transformer MoE de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. El adaptador esta especializado en dominio aeronautico y regulatorio estadounidense (FAA), concretamente en tareas de question answering con recuperacion aumentada (RAG), llamadas a herramientas y control de formato estricto sobre el dataset `gixno/faa-ap-study-qa-v2`.

El LoRA se entreno con rango 32 y alpha 32 sobre 130 pares Attention + Gated DeltaNet, con 28,5 millones de parametros entrenables (0,08 % del total) y todos los 256 expertos enrutados congelados. La longitud de contexto de entrenamiento fue de 8.192 tokens completos, con 12.000 filas y 24.991.112 tokens procesados en 751 pasos de optimizador, reduciendo la perdida de validacion de 0,6941 a 0,3534 (-49,1 %). Su relevancia actual radica en que documenta un caso completo de especializacion LoRA sobre un MoE grande con evaluacion reproducible y un benchmark de tres vias con pruebas de honestidad, abstención y formato.

El autor publica ademas un GGUF cuantizado en `Q4_K_S` (20,92 GB) para despliegue local con llama.cpp, y los resultados muestran una mejora estadisticamente significativa frente a la version v1 y al modelo base en tareas de RAG no-JSON, abstencion y llamadas a herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (130 pares Attention + Gated DeltaNet), adaptador LoRA sobre Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (modelo base); 28,5 millones entrenables en el adaptador (0,08 %) |
| Parametros activos | Aproximadamente 3.000 millones (modelo base MoE, 256 expertos enrutados congelados) |
| Longitud de contexto | 8.192 tokens de entrenamiento; inferencia evaluada con `-c 65536` en llama-server |
| Tipos de cuantizacion | GGUF `Q4_K_S` (20,92 GB) publicado; safetensors del adaptador en precision de entrenamiento |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA), GGUF `Q4_K_S` (companion) |
| Rango LoRA | r=32, alpha=32 |
| Dataset de entrenamiento | gixno/faa-ap-study-qa-v2 (12.000 filas, 24.991.112 tokens) |
| Optimizador | AdamW8bit, lr=1,5e-4, cosine, warmup=30, eff_batch=16 |
| Hardware de entrenamiento | A100-SXM4-40GB, 295,8 min, 1.408 tok/s |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` es un transformer MoE con 35.000 millones de parametros totales y unos 3.000 millones activos por token, con 256 expertos enrutados. La arquitectura combina capas de atencion clasica con capas Gated DeltaNet (atencion lineal/SSM hibrida), lo que permite manejar contextos largos con menor coste computacional en las capas lineales. El adaptador LoRA se aplico sobre 130 pares Attention + Gated DeltaNet, con rango 32 y alpha 32, manteniendo todos los expertos enrutados congelados.

El entrenamiento se realizo en dos vias ("dual-track"): 50 % con `effort=off` y 50 % con `effort=low`, lo que segun el autor lo hace compatible con el esquema GSQ-RCO. Se entrenaron 12.000 filas estratificadas por longitud del dataset `gixno/faa-ap-study-qa-v2` (de 21.926 totales), preservando el contexto completo de hasta 8.192 tokens (maximo real 7.822, 0,46 % de padding). Se procesaron 24.991.112 tokens en 751 pasos con perdida de entropia cruzada exacta ponderada por token (token-mean CE loss). La perdida de validacion sobre 48 filas estratificadas bajo de 0,6941 a 0,3534. No se mencionan fases de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento en dominio aeronautico y regulatorio FAA.
- Question answering con RAG sobre documentos tecnicos y regulatorios (CFR, AD, AC, TCDS).
- Llamadas a herramientas y function calling con esquema JSON estricto (S5 Tools: 0,911 en el benchmark).
- Control de formato y salida estructurada (S6 Format: 1,000).
- Abstención calibrada ante preguntas sin evidencia documental (S4 Abstain: 0,850; tasa de alucinacion 0,125).
- Resistencia a fugas de pagina y citas fantasma (0/30 page leaks, 0,000 phantom cites en v2).
- Razonamiento multi-paso con modo de esfuerzo configurable (`effort=off`, `effort=low`).
- Capacidades multilingues: no disponible (no se documentan idiomas).
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente de estudio para examenes de mecanico de aviacion (A&P): el modelo responde preguntas tipo test y abiertas sobre regulaciones FAA con citas verificables, gracias a su entrenamiento especifico sobre el dataset de estudio y su control de citas fantasma (0,000 en v2).
- Sistema RAG sobre documentacion regulatoria: integrado en un pipeline de recuperacion sobre CFR, AD y AC, el modelo genera respuestas no-JSON con F1 de citas de 0,902, adecuado para consultas de cumplimiento normativo.
- Atencion al tecnico de mantenimiento en cabina o taller: con contexto de hasta 65.536 tokens en llama-server, puede mantener conversaciones multi-turno con manuales OEM extensos y valores de par de apriete o intervalos de inspeccion.
- Automatizacion de comprobaciones de aplicabilidad de AD: el modelo puede invocar herramientas para consultar bases de datos de directivas de aeronavegabilidad y decidir si una AD aplica a un numero de serie concreto.
- Generacion de informes de inspeccion estructurados: su 1,000 en S6 Format y 1,000 en S5 Schema lo hacen apto para emitir salidas JSON conformes a esquemas de mantenimiento.
- Filtro de abstención en asistentes tecnicos: la tasa de abstencion de 0,850 y la alucinacion de 0,125 permiten usarlo como capa de rechazo cuando la evidencia documental es insuficiente.
- Formacion interna de tecnicos: como ayuda educativa con disclaimer de verificacion obligatoria contra manuales OEM y TCDS vigentes.

## Benchmarks y rendimiento

Evaluacion GSQ-RCO `Q4_K_S` de tres vias sobre 295 tareas no truncadas, con `llama-server -ngl 99 -c 65536 -np 8 --jinja --reasoning off --reasoning-effort off --reasoning-budget 0`, temperatura 0 y sin juez en la nube:

| Modelo (GSQ-RCO Q4_K_S) | Weighted (295) | S1 MCQ (45) | S2 Honesty (90) | S3 Non-JSON RAG (45) | S4 Abstain (40) | S5 Tools (45) | S6 Format (30) | Page Leaks | Phantom Cites | S3 Cit F1 (45) | S4 Halluc | S5 Schema | Premature Tool |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| qwen4_base_gsq_rco_off | 0,856 | 0,867 | 0,922 | 0,829 | 0,675 | 0,882 | 1,000 | 0/30 | 0,067 | 0,744 | 0,300 | 0,977 | 0,250 |
| qwen4_v1_gsq_rco_off | 0,814 | 0,911 | 0,933 | 0,648 | 0,700 | 0,844 | 1,000 | 0/30 | 0,156 | 0,432 | 0,275 | 1,000 | 0,350 |
| qwen4_v2_gsq_rco_off | 0,907 | 0,911 | 0,878 | 0,913 | 0,850 | 0,911 | 1,000 | 0/30 | 0,000 | 0,902 | 0,125 | 1,000 | 0,200 |

Pruebas exactas de McNemar pareadas (n=295): v2 frente a v1, 32 frente a 8 (p=0,000182); v2 frente a base, 21 frente a 8 (p=0,02412); v1 frente a base, 14 frente a 25 (p=0,108129). Incluyendo los 15 items S3 structured_json truncados a max_new=280 (n=310): base 0,834, v1 0,809, v2 0,882 (v2 vs v1 p=0,000606; v2 vs base p=0,016125). Fugas espontaneas de pagina en tareas no-pagina: base 1/265, v1 2/265, v2 0/265. Los tres modelos registraron un HTTP 400 simetrico en `v2_rag_w3_ood_absten_0185` (66.031 caracteres).

## Requisitos de hardware

- VRAM estimada: el GGUF `Q4_K_S` ocupa 20,92 GB en disco, por lo que la inferencia requiere aproximadamente 22-24 GB de VRAM para caber con overhead de contexto.
- GPU recomendadas: A100-SXM4-40GB (usada en entrenamiento a 1.408 tok/s), H100, A6000 48GB, RTX 4090 24GB (ajustado, con `-c 65536` puede requerir offload parcial).
- Cabe en GPU consumer: si, en RTX 4090 24GB con cuantizacion Q4_K_S y contexto reducido; en GPUs de 16 GB no cabe completo.
- Opciones de despliegue: llama.cpp / llama-server (evaluado con `-ngl 99 -c 65536 -np 8 --jinja`), vLLM y Ollama no estan documentados en la informacion disponible.
- Latencia y throughput: 1.408 tok/s en A100-SXM4-40GB durante entrenamiento; no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark weighted (295) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| qwen4_v2_gsq_rco_off (este) | 35B MoE (3B activos) + LoRA r=32 | 8.192 entrenamiento / 65.536 inferencia | 0,907 | Apache 2.0 | Hugging Face (adaptador + GGUF) |
| qwen4_v1_gsq_rco_off | 35B MoE + LoRA v1 | 8.192 | 0,814 | Apache 2.0 | Hugging Face |
| qwen4_base_gsq_rco_off | 35B MoE sin LoRA | 8.192 | 0,856 | Apache 2.0 | Hugging Face |

No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Trampa de referencia fabricada en closed-book: v2 obtiene 14/25 frente a 19/25 de v1 y 18/25 de base; el autor planea anadir 300-500 pares de rechazo de identificadores inexistentes en v3.
- Llamadas a herramientas prematuras: 20,0 % frente al objetivo Gate G8 de <= 5,0 %; requiere refuerzo de `clarification_restraint` (0,750) y `no_tool_needed` (0,833).
- Evaluaciones pendientes: modo `effort="low"` con thinking, S3 structured_json con max_new=768, fila de referencia en la nube y el conjunto sellado completo de 1.391 tareas.
- Riesgo de alucinacion en dominio regulatorio: tasa de 0,125 en S4; el autor exige verificacion contra manuales OEM, TCDS y AD vigentes antes de cualquier mantenimiento.
- Sesgos conocidos: no disponibles.
- Limitaciones de idioma: no disponibles; el entrenamiento se centra en regulacion FAA en ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe cumplir su propia licencia.
- Caveat de produccion: el modelo es una ayuda educativa, no una fuente autoritativa para decisiones de aeronavegabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gixno/qwen4-35b-a3b-faa-ap-v2-lora
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset: https://huggingface.co/datasets/gixno/faa-ap-study-qa-v2
- Companion GGUF: https://huggingface.co/gixno/Qwen4-35B-A3B-FAA-AP-v2-GSQ-RCO-GGUF
- Informe de evaluacion: eval_v2/REPORT_REGRADED.md (en el repositorio del modelo)
- Directorio de evaluacion: eval_v2/ (en el repositorio del modelo)
