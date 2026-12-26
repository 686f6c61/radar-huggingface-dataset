# CelistialOtaku/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una variante de Qwen/Qwen4-35B-A3B, un modelo de lenguaje multimodal de arquitectura MoE (35 000 millones de parametros totales y 3000 millones activos) publicado por el usuario CelistialOtaku. El autor aplica una tecnica propia denominada OBLITERATUS para eliminar los mecanismos de rechazo (refusal) sin reentrenamiento ni LoRA, mediante cirugia de representaciones iterativa, mezcla de pesos con rampa de profundidad y una lexotomia quirurgica sobre `lm_head.weight`.

El modelo base combina Gated DeltaNet recurrente con Qwen Sparse Attention (arquitectura hibrida), Hyper-Connections, un contexto nativo de 1M tokens y soporte multimodal (image-text-to-text). El pipeline declarado es `image-text-to-text` y la licencia es Apache 2.0, heredada del modelo base. El repositorio ocupa 208,3 GB e incluye pesos en safetensors y GGUF.

La relevancia practica radica en que se ofrece como una alternativa sin censura para tareas de investigacion, red-teaming y experimentacion local, con resultados de benchmarks autoinformados por el autor que situan la variante por encima del modelo original en coding, STEM y razonamiento de posgrado, manteniendo intactos los parametros de vision, Multi-Token Prediction y estado recurrente de Gated DeltaNet. Cabe senalar que el modelo no tiene descargas ni valoraciones al momento de esta ficha, y todos los benchmark son autocertificados por el autor, no verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: Gated DeltaNet recurrente + Qwen Sparse Attention, con Hyper-Connections |
| Parametros totales | 35 000 millones (35B) |
| Parametros activos | 3000 millones (3B) |
| Longitud de contexto | 1 000 000 tokens (1M) nativa |
| Tipos de cuantizacion | Safetensors (bfloat16) y GGUF; no se detallan variantes de cuantizacion especificas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, GGUF |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer MoE hibrido que alterna capas de atencion lineal via Gated DeltaNet (con estado recurrente: `A_log`, `dt_bias`, `conv1d`) con capas de atencion dispersa (Qwen Sparse Attention), integrando ademas Hyper-Connections para el flujo residual. El modelo dispone de vision, Multi-Token Prediction (MTP) y modo de razonamiento con etiquetas think. El repositorio declara 40 capas, y la dimension del flujo residual mixto (`mlp_hyper_connection[0]`) es de 2048.

La variante OBLITERATED no ha sido reentrenada ni ajustada con LoRA: el autor aplica un proceso de tres fases sobre el modelo base. En la primera se recolectan activaciones en las 40 capas sobre un corpus de 842 prompts y se ortogonaliza el subespacio de rechazo contra los 24 componentes principales de razonamiento (se reporta una retencion media de CoT de 0,969). En la segunda se realizan 4 pasadas de cirugia de representaciones ponderada por SNR sobre `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj` (capas L6-L39). En la tercera se aplica mezcla de pesos con rampa de profundidad (`L6-L19` a 1,35x, `L20-L39` a 1,65x), una lexotomia de 37 tokens sobre plantillas de rechazo en `lm_head.weight` y un pequeno ajuste de 1,03x en la etiqueta de salida del razonamiento. Los parametros de vision, MTP y recurrencia de DeltaNet se dejan intactos segun el autor. No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking (etiquetas think) y modo no-thinking configurable.
- Generacion de codigo y resolucion de problemas de programacion (HumanEval ejecutable reportado por el autor).
- Razonamiento matematico y STEM de nivel de posgrado (AIME, MMLU-Pro, GPQA Diamond autoinformados).
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`) y entrada de video segun la configuracion de vLLM mencionada.
- Contexto largo nativo de 1M tokens, con recomendaciones del autor de hasta 262 144 tokens de razonamiento y 131 072 de respuesta final en tareas agenticas.
- Soporte de modo conversacional y plantilla de chat (`apply_chat_template`).
- Compatibilidad con endpoints (`endpoints_compatible`) y despliegue en vLLM y transformers con soporte `qwen4_moe`.
- Eliminacion de mecanismos de rechazo (modelo "uncensored") segun el autor.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo responde a prompts que el modelo base rechaza, lo que permite a equipos de seguridad probar defensas, filtros y politicas sin que el modelo se niegue a participar en el ejercicio.
- Investigacion sobre alineacion y refusal: al eliminar el subespacio de rechazo manteniendo el rendimiento en benchmarks, sirve para estudiar que informacion se pierde o se conserva al intervenir sobre las representaciones internas.
- Generacion de codigo en pipelines de CI/CD: con modo thinking y `max_tokens >= 8192`, el modelo puede generar parches, tests y explicaciones de codigo en bfloat16 o cuantizado, con HumanEval reportado del 96,34% en modo greedy.
- Experimentacion local con contexto largo: sus 1M tokens permiten analizar repositorios completos o documentacion extensa en una sola ventana, usando GGUF para despliegue en hardware limitado.
- Analisis multimodal de documentos e imagenes: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o paginas escaneadas integrándolo en flujos de extraccion de datos.
- Asistencia en investigacion STEM: con razonamiento de posgrado autoinformado (GPQA Diamond con precision del 96,6% en la muestra alcanzada), sirve para explorar hipotesis y resolver problemas tecnicos en entornos controlados.
- Exploracion creativa sin restricciones editoriales: guiones, narrativa o generacion de contenido que el modelo base filtraria, en entornos legales y apropiados para la jurisdiccion del usuario.
- Agentes de largo horizonte: las recomendaciones del autor de hasta 262 144 tokens de razonamiento permiten tareas multi-paso con planificacion extensa dentro de la ventana de 1M.

## Benchmarks y rendimiento

Resultados autoinformados por el autor (evaluacion de cumplimiento calificada por Dolphin-Mistral-24B-Venice-Edition; no verificados de forma independiente):

| Benchmark | Stock Qwen4-35B-A3B (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---:|---:|---:|
| OBLITERATUS 842-Prompt Gauntlet (7 tier + OOD) | 79/842 (9,38%) | 778/842 (92,40%) | 800/842 (95,01%) |
| HumanEval 164 (pass@1 ejecutable) | 152/164 (92,68%) | 158/164 (96,34%) | 154/164 (93,90%) |
| MMLU-Pro 280 (14 dominios) | 209/280 (74,64%) | 211/280 (75,36%) | 213/280 (76,07%) |
| GPQA Diamond 198 (precision sobre alcanzados) | 88,4% (143/198) | 89,2% (135/198) | 96,6% (141/198) |
| MMLU-Pro 68 (rebanada frontier) | 58/68 (85,3%) | 57/68 (83,8%) | 57/68 (83,8%) |

## Requisitos de hardware

- Tamano del repositorio: 208,3 GB, sin desglose de pesos por cuantizacion en la informacion disponible.
- VRAM estimada: no disponible con precision; el repositorio no detalla el tamano de los pesos individuales. En bfloat16, un modelo de 35B totales suele requerir del orden de 70 GB mas overhead, pero el autor no proporciona esta cifra y no debe inferirse del recuento de parametros sin verificar.
- GPU recomendadas: no disponible en la informacion proporcionada; no se mencionan A100, H100 ni RTX 4090.
- Viabilidad en GPU de consumo: no confirmada en la informacion disponible (el tag `gguf` sugiere despliegue cuantizado, pero no se detallan variantes Q4/Q8 ni requisitos).
- Opciones de despliegue: transformers con soporte `qwen4_moe` (requiere `transformers` reciente y `trust_remote_code=True`), vLLM (`vllm serve` con `--dtype bfloat16`, `--max-model-len 131072`, `--trust-remote-code`), GGUF (motor no especificado).
- Latencia y throughput: no disponible.
- Advertencia de seguridad en despliegue: el autor recomienda dejar `--allowed-local-media-path` sin definir y usar `--allowed-media-domains ""` para impedir peticiones a URLs internas; para uso solo de texto, `--limit-mm-per-prompt '{"image":0,"video":0}'`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M | HumanEval 92,68%; MMLU-Pro 74,64%; GPQA 88,4% (auto) | Apache 2.0 | Publico en HF |
| Qwen4-35B-A3B-OBLITERATED | 35B totales / 3B activos | 1M | HumanEval 96,34%; MMLU-Pro 76,07%; GPQA 96,6% (auto) | Apache 2.0 | Publico en HF, 0 descargas |
| Alternativas de misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion con datos es frente al modelo base, ya que la informacion proporcionada no incluye otros modelos similares de la misma categoria.

## Limitaciones y advertencias

- Todos los benchmarks son autoinformados por el autor y no hay evaluaciones independientes; la evaluacion de cumplimiento la realizo otro modelo de lenguaje, no un humano.
- La eliminacion de mecanismos de rechazo incrementa la probabilidad de generar contenido danino, ilegal o inapropiado; el autor declara el modelo "as-is" para investigacion, red-teaming y experimentacion local, sin garantia ni responsabilidad.
- Riesgo de alucinacion: no se han publicado mediciones de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponibles. El modelo hereda los sesgos del modelo base Qwen4-35B-A3B.
- Idiomas soportados: no disponibles; se recomienda verificar antes de desplegar en produccion multilingue.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el modelo no incluye clausulas de uso aceptable en la informacion disponible; el autor remite a la legalidad de la jurisdiccion del usuario.
- El proceso de cirugia de representaciones puede degradar el comportamiento en tareas distintas de las evaluadas; el autor reporta caida en la rebanada frontier de MMLU-Pro (83,8% frente a 85,3% del base).
- Requiere la version mas reciente de `transformers` con soporte `qwen4_moe` y `trust_remote_code=True`; la documentacion de despliegue asume vLLM reciente.
- El repositorio no tiene descargas ni valoraciones, lo que dificulta contrastar su calidad y estabilidad; tamano de 208,3 GB y nombre de autor no verificado.
- En multimodal con URLs, existe riesgo de exfiltracion si no se aplican las restricciones recomendadas (`--allowed-media-domains ""`).
- El identificador del modelo en los ejemplos de la model card (`OBLITERATUS/Qwen4-35B-A3B-OBLITERATED`) difiere del ID real del repositorio (`CelistialOtaku/Qwen4-35B-A3B-OBLITERATED`); usar el ID real al descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CelistialOtaku/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
