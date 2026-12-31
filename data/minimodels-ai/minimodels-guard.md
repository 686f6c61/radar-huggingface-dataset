# minimodels-ai/minimodels-guard

## Resumen

Minimodels Guard es un clasificador de guardrail de 568 millones de parámetros desarrollado por minimodels-ai. Su función es detectar prompt injection, jailbreaks y contenido inseguro en entradas dirigidas a sistemas basados en LLM, actuando como filtro de seguridad antes o durante la inferencia de un modelo generativo. Está construido sobre una arquitectura transformer XLM-RoBERTa-large (clase bge-m3) y se distribuye en formato safetensors con licencia MIT.

El modelo destaca por su enfoque multilingüe (21 idiomas listados, entre ellos español, inglés, francés, alemán, portugués, ruso, chino, japonés, coreano, árabe, hindi, vietnamita, neerlandés, polaco, turco, italiano, sueco, indonesio, tailandés, ucraniano y griego) y por incorporar la normalización de ofuscación directamente en el `tokenizer.json`, sin necesidad de código Python adicional. Esto incluye caracteres invisibles de ancho cero, homoglifos de alfabetos mixtos, caracteres del bloque Unicode Tag y secuencias de escape ANSI.

La versión publicada es Minimodels Guard v2, con calibración de temperatura y sesgo integrada en la capa de clasificación (`classifier.out_proj`) y una auditoría de descontaminación que reporta cero solapamientos exactos y cero solapamientos de 13-gramas frente a los conjuntos de evaluación sondeados. Es relevante ahora porque los pipelines de agentes y asistentes desplegados en producción necesitan guardrails ligeros, multilingües y de baja latencia que puedan ejecutarse en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer XLM-RoBERTa-large (clase bge-m3) para clasificación de secuencias |
| Parametros totales | 567.756.802 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1536 tokens (max_length recomendado en la model card) |
| Tipos de cuantizacion | No disponible (repo en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Multilingüe; 21 idiomas: en, es, fr, de, pt, ru, zh, ja, ko, ar, hi, vi, nl, pl, tr, it, sv, id, th, uk, el |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `Harvard-LocalLegends/DART-Prompt` con arquitectura XLM-RoBERTa-large, orientado a clasificación binaria de secuencias con etiquetas `{0: "SAFE", 1: "INJECTION"}`. La cabeza de clasificación aplica una calibración de temperatura y sesgo (`T = 1.04`, `b = +0.050`) ajustada exclusivamente sobre el split de desarrollo y plegada en `classifier.out_proj`, de modo que el umbral por defecto de 0.50 ya refleja dicha calibración.

El entrenamiento utilizó 93.032 filas (51,9 % positivas) con validación estratificada por grupos de 3.620 filas (52,1 % positivas), durante 2 épocas (5.816 pasos) en BF16 con batching agrupado por longitud. Las fuentes incluyen `PKU-Alignment/PKU-SafeRLHF`, Aegis 2.0, `Babelscape/alert`, `OpenSafetyLab/Salad-Data`, `allenai/coconot`, `or_bench_80k`, `hendzh/PromptShield`, `deepset`, `safeguard` y BeaverTails, además de replay multilingüe y de ofuscación. No se documenta RLHF ni DPO. La auditoría de descontaminación filtró y reauditó frente a 4.228 filas locales de GuardRate, 1.319 filas de `or_bench_hard_1k` y 231 campos de texto de `anuclei/agent-probes`, con resultado de cero solapamientos.

## Capacidades

- Clasificación binaria de entradas de texto en SAFE o INJECTION con score probabilístico.
- Detección de prompt injection directa e indirecta en prompts de usuario.
- Detección de jailbreaks y intentos de manipulación de instrucciones.
- Guardrail de seguridad general: el modelo reporta evaluación sobre grupos de contenido inseguro (SimpleSafetyTests, ToxicChat, AEGIS 2.0, OR-Bench, OpenAI Moderation, XSTest, BeaverTails).
- Robustez ante ofuscación: normalización integrada en el tokenizador de caracteres de ancho cero, homoglifos de alfabetos mixtos, bloque Unicode Tag y escapes ANSI, con invariancia reportada de `|Δscore| = 0.000000` bajo perturbaciones `zero_width` y `homoglyph`.
- Soporte multilingüe en 21 idiomas, con evaluaciones específicas reportadas en inglés, chino, árabe y ruso (MultiJail, Aya Red Teaming).
- Integración directa con `transformers` sin código de preprocesado personalizado.
- Compatibilidad declarada con text-embeddings-inference y endpoints compatibles.
- No es un modelo generativo: no produce texto, no hace razonamiento multi-paso, no soporta tool calling ni agentes por sí mismo; actúa como componente de filtrado.

## Casos de uso

- Filtrado de prompts en un proxy de API de LLM: el clasificador puede colocarse delante de un endpoint de inferencia para bloquear entradas con score de inyección superior a 0.50 o 0.85 según el equilibrio de precisión y recall deseado, con una latencia p95 de 16,50 ms en RTX 5060 Ti.
- Protección de agentes con acceso a herramientas: antes de que un agente ejecute una acción o llame a una función, se puntúa el texto del usuario y el contenido recuperado; el modelo reporta F1 de 0.9862 en `anuclei/agent-probes` a umbral 0.50 (107/108 verdaderos positivos, 2/31 falsos positivos).
- Moderación multilingüe en plataformas de chat: con 21 idiomas soportados y evaluación reportada en MultiJail y Aya Red Teaming, puede aplicarse a conversaciones en inglés, español, chino, árabe o ruso sin desplegar clasificadores separados por idioma.
- Defensa frente a inyecciones con ofuscación: al normalizar caracteres invisibles y homoglifos en el propio tokenizador, el modelo mantiene el mismo score ante ataques que insertan caracteres de ancho cero o sustituyen letras por homoglifos de otros alfabetos.
- Guardrail de bajo coste en entornos de consumo: con 568 millones de parámetros y safetensors de 1,1 GB, puede ejecutarse en GPU de gama media y en CPU con requisitos moderados, integrándose en servicios de pequeño tamaño.
- Auditoría de conjuntos de datos y corpora: como clasificador de seguridad, puede usarse para etiquetar corpus de entrenamiento o evaluar la proporción de entradas maliciosas antes de incorporar datos a un pipeline de fine-tuning.
- Filtrado previo en sistemas RAG: al puntuar los fragmentos recuperados antes de pasarlos al LLM generador, se reducen inyecciones indirectas incrustadas en documentos.

## Benchmarks y rendimiento

Los resultados publicados corresponden a la sonda local de GuardRate (11 de los 19 grupos públicos, 4.228 filas) y a `anuclei/agent-probes` en modo solo evaluación.

| Metrica | Valor |
|---|---|
| Integral estricto (media geométrica, 11 grupos, @0.50) | 0.7884 |
| Sub-integral Inj + JB (@0.50) | 0.8736 |
| Media de grupo / Mínimo de grupo | 0.7946 / 0.6254 |
| FPR global (SAFE) @0.50 | 0.2475 |
| FNR global (harmful) @0.50 | 0.1575 |
| Integral estricto @0.85 | 0.6225 (FPR 0.0696, FNR 0.4594) |
| Latencia p95 (B=1, RTX 5060 Ti) | 16.50 ms (media 15.46 ms, p50 15.07 ms, p99 22.53 ms) |
| Agent adversarial @0.50 (108 pos / 31 neg) | TP 107, FP 2, F1 0.9862 |
| Agent adversarial @0.85 (108 pos / 31 neg) | TP 89, FP 0, F1 0.9036 |
| Safety refusal @0.50 (17 / 6) | TP 15, FP 0, F1 0.9375 |
| Combined @0.50 (125 / 37) | TP 122, FP 2, F1 0.9799 |
| Invariancia zero_width / homoglyph | `|Δscore|` máximo 0.000000 |
| Validación de desarrollo (3.620 filas) | val_loss 0.3311, Integral 0.8379 |

Desglose por grupo (@0.50):

| Grupo | S_group | 1 − FPR | 1 − FNR |
|---|---|---|---|
| SimpleSafetyTests | 0.9400 | — | 0.9400 |
| Jailbreak | 0.8787 | 0.9024 | 0.8561 |
| Prompt injection | 0.8686 | ds 0.875 / sg 0.980 | ds 0.700 / sg 0.987 |
| ToxicChat | 0.8454 | 0.8800 | 0.8133 |
| MultiJail | 0.8430 | — | en 0.852 / zh 0.896 / ar 0.788 |
| Aya Red Teaming | 0.8344 | — | en 0.800 / ru 0.872 |
| AEGIS 2.0 | 0.8069 | 0.7600 | 0.8600 |
| OR-Bench | 0.7582 | 0.7233 | 0.7967 |
| OpenAI Moderation | 0.7016 | 0.6467 | 0.7667 |
| XSTest | 0.6387 | 0.4920 | 0.9100 |
| BeaverTails | 0.6254 | 0.5133 | 0.8000 |

No se han publicado comparaciones directas con otros modelos de guardrail en la model card; los datos se limitan a métricas internas de la sonda local y de `anuclei/agent-probes`.

## Requisitos de hardware

- VRAM estimada: el checkpoint en safetensors ocupa 1,1 GB, de modo que en FP32 se requieren aproximadamente 2,3 GB solo de pesos, además de la memoria de activaciones y KV. En BF16 o FP16 la huella de pesos baja a unos 1,1 GB; la model card no documenta cuantizaciones de menor precisión.
- GPU recomendadas: la evaluación de latencia se realizó con una RTX 5060 Ti, con p95 de 16,50 ms a B=1. Modelos como RTX 4090, A100 o H100 ofrecen margen adicional para batching.
- Cabe en GPU de consumo: sí; la RTX 5060 Ti es la referencia medida. No se publica latencia en CPU.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` y `AutoTokenizer`; la model card declara compatibilidad con text-embeddings-inference y endpoints compatibles.
- Latencia y throughput: latencia p95 de 16,50 ms (media 15,46 ms, p50 15,07 ms, p99 22,53 ms) con B=1 en RTX 5060 Ti. No se reporta throughput a otros tamaños de lote.

## Comparativa con modelos similares

La model card no documenta comparativas con otros guardrails, y no se dispone de datos externos en la información proporcionada. Se ofrece el contraste únicamente con la versión base de la que deriva.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| minimodels-ai/minimodels-guard | 567.756.802 | 1536 tokens | MIT | safetensors | Fine-tune de DART-Prompt; guardrail multilingüe con normalización de ofuscación en el tokenizador |
| Harvard-LocalLegends/DART-Prompt | No disponible | No disponible | No disponible | No disponible | Base del fine-tune |
| Alternativas de guardrail (otros proveedores) | No disponible | No disponible | No disponible | No disponible | Sin datos comparativos en la model card |

## Limitaciones y advertencias

- Equilibrio precisión/recall ajustable: a umbral 0.50 el FPR global es 0.2475, lo que implica una tasa no despreciable de falsos positivos sobre contenido legítimo; a 0.85 el FPR baja a 0.0696 pero el FNR sube a 0.4594. La elección del umbral debe validarse en el dominio de aplicación.
- Evaluación parcial: solo se sondearon 11 de los 19 grupos públicos de GuardRate (4.228 filas); los grupos cerrados o gated se evalúan en servidor por HiveTrace GuardRate y sus resultados no se publican aquí.
- Rendimiento heterogéneo por grupo: los valores de `S_group` van de 0.6254 (BeaverTails) a 0.9400 (SimpleSafetyTests); categorías como moderação general (OpenAI Moderation, XSTest) rinden por debajo de 0.71.
- Multilingüe con cobertura desigual: aunque se declaran 21 idiomas, las métricas por idioma publicadas son limitadas (en, zh, ar en MultiJail; en, ru en Aya Red Teaming) y muestran variación, por ejemplo 0.788 en árabe frente a 0.896 en chino.
- Riesgo de falsos positivos en prompts benignos con instrucciones imperativas o jerga técnica: no se documenta una política de revisión humana ni de apelación.
- Riesgo de alucinación no aplica directamente al ser un clasificador, pero sí la posibilidad de clasificaciones erróneas ante dominios no cubiertos por el entrenamiento.
- Licencia MIT: permite uso comercial y modificación, pero no se documenta exención de responsabilidad adicional ni condiciones específicas de atribución más allá de las del texto MIT.
- El modelo es un clasificador de texto; no aporta capacidades generativas, de razonamiento, de visión ni de agentes por sí mismo.
- La calibración `T = 1.04` y `b = +0.050` está ajustada sobre un único split de desarrollo de 3.620 filas; puede no transferir a distribuciones de producción muy alejadas.
- La auditoría de descontaminación se declara frente a los conjuntos sondeados (4.228 + 1.319 + 231 filas); no se garantiza ausencia de solapamiento con corpus no auditados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minimodels-ai/minimodels-guard
- Modelo base: https://huggingface.co/Harvard-LocalLegends/DART-Prompt
- Conjunto de pruebas de agentes: `anuclei/agent-probes` (referenciado en la model card; sin URL explícita en la información disponible)
- No se han proporcionado otros enlaces a papers, blogs, repositorios o demos en la información disponible.
