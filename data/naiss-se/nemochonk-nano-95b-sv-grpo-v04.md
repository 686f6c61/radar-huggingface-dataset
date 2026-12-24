# naiss-se/nemochonk-nano-95b-sv-grpo-v04

## Resumen
NemoChonk-Nano-95B Swedish-GRPO v0.4 es un checkpoint de postentrenamiento de tipo GRPO/RLVR (Group Relative Policy Optimization, razonamiento con verificación de reglas) desarrollado por naiss-se sobre su modelo previo de SFT `nemochonk-nano-95b-culture-v03`. Está orientado en exclusiva al sueco (`sv`) y a conocimiento cultural, legal, financiero y municipal de Suecia, con un pipeline de dos fases SFT → GRPO y un formato nativo Mistral 5 MXFP4+BF16.

El modelo se describe como una arquitectura Mistral 5 con el conjunto completo de 32 módulos FFN en BF16 exacto (`bf16-ffn-lora`, sin cuantización MXFP4 en las capas feed-forward). El repositorio ocupa 63,3 GB y el nombre comercial indica 95B de parámetros, aunque la model card no desglosa el número exacto ni confirma si se trata de un modelo denso o MoE. Con 25 descargas y creado el 21 de diciembre de 2026, es un checkpoint experimental con pocas horas de vida.

Su relevancia radica en que muestra una propuesta poco común: RLVR cerrado (closed-book) con preguntas factuales de cultura sueca y pruebas EuroEval en sueco, donde el checkpoint pasa de 82,97 % a 86,65 % de F1 macro en `ScaLA-sv` y de 39,4 % a 45,0 % en el banco `sv-kulturkanon-bench-v1`. Es, por tanto, un caso de estudio del trade-off que introduce el RL sobre modelos ya ajustados por SFT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mistral 5 (familia declarada por tags; estructura interna no detallada) |
| Parámetros totales | 95B (según nombre del modelo; no desglosado en la model card) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Formato nativo MXFP4 + BF16; 32 módulos FFN en BF16 exacto |
| Idiomas soportados | Sueco (`sv`) |
| Licencia | No disponible |
| Formato de pesos | Mistral nativo (`--load-format mistral`), MXFP4 + BF16; compatibilidad safetensors no confirmada |
| Modelo base | `naiss-se/nemochonk-nano-95b-culture-v03` |
| Tamaño del repositorio | 63,3 GB |

## Arquitectura y entrenamiento
La arquitectura declarada es Mistral 5, y el checkpoint se sirve con el perfil `Mistral5-NemoChonk-Preview` de vLLM (`--tokenizer-mode mistral --config-format mistral --load-format mistral --reasoning-parser mistral`). El formato mezcla MXFP4 y BF16: los 32 módulos FFN se mantienen en BF16 exacto, mientras que el resto del modelo emplea pesos MXFP4. La model card no aclara el número de capas, la dimensión de atención ni el mecanismo de atención, y tampoco confirma si el modelo es denso o de mezcla de expertos.

El entrenamiento se divide en dos etapas: un ajuste supervisado (SFT, la versión v0.3 del mismo nombre) y un posterior GRPO on-policy con G = 4 rollouts por prompt, temperatura 0,7, normalización de ventaja por grupo, omisión de grupos con varianza cero y anclaje KL a nivel de token con `kl_beta = 0,15`, tasa de aprendizaje 8e-6, rango r = 32, alpha = 64 y 9 pasos de optimizador (`rel_dW = 0,00013`). Las recompensas provienen de entornos RLVR deterministas: recuperación factual cerrada de cultura sueca con hechos de SOU 2025:92 disjuntos del conjunto de entrenamiento, más el banco `naiss-se/sverige-domain-bench-v1` sobre derecho, finanzas y gestión municipal suecas. El autor afirma ausencia de contaminación exacta y de n-gramas respecto a `EuroEval/swedish-facts` en el checkpoint de partida.

## Capacidades
- Generación de texto en sueco con foco explícito en corrección lingüística y aceptabilidad gramatical (ScaLA-sv, 86,65 % de F1 macro).
- Conocimiento cultural cerrado (closed-book) sobre canon sueco, economía, religión y prosa.
- Dominio legal, financiero y administrativo municipal sueco, vía entrenamiento con entorno de recompensa específico.
- Razonamiento verificable con recompensas por reglas (RLVR), pensado para respuestas con verificación determinista.
- Conocimiento de datos abiertos suecos (Kolada, SCB) evaluado en un conjunto de 60 preguntas, donde obtiene 85,0 %.
- Rendimiento fuerte en tareas de completitud y ordenación de texto sueco: 100 % en ADD y en collation, y LIX MAE de 0,03 sobre 100.
- Modo de razonamiento (`--reasoning-parser mistral`); las evaluaciones adicionales se hicieron con razonamiento bajo a T = 0,0.
- No declarado: entrenamiento multilingüe, visión, audio, tool calling o uso de agentes.

## Casos de uso
- Revisión y corrección de texto sueco: el resultado de 86,65 % de F1 macro en ScaLA-sv lo hace adecuado para reescribir o validar aceptabilidad gramatical de frases en pipelines de edición y filtrado de corpus.
- Q&A sobre el canon cultural sueco en contextos sin acceso a red: el checkpoint responde con 45,0 % de acierto en el banco `sv-kulturkanon-bench-v1` (n = 109), un uso de referencia cerrada y no de búsqueda documental.
- Consistencia y accesibilidad de documentos suecos: las métricas de LIX (índice de legibilidad sueco) con MAE 0,03 y la collation al 100 % permiten controlar longitud de frase y orden alfabético en producción editorial.
- Asistente de consulta sobre normativa y finanzas locales suecas: entrenado con el entorno de dominio `sverige-domain-bench-v1`, sirve como base para responder sobre trámites municipales o terminología financiera, siempre con verificación humana.
- Enriquecimiento de informes con datos abiertos: el resultado de 85,0 % en 60 preguntas de Kolada y SCB permite completar plantillas de informes estadísticos sobre municipios suecos.
- Investigación sobre RLVR aplicado a modelos a escala de 95B: el protocolo publicado (G = 4, 9 pasos de optimizador, `rel_dW = 0,00013`) permite reproducir experimentos de RL de bajo coste sobre un SFT ya ajustado.
- Punto de partida para nuevos ajustes SFT/DPO en sueco: al estar en formato nativo Mistral y ser compatible con vLLM, se puede encadenar con entrenamientos posteriores sin cuantizar los módulos FFN.

## Benchmarks y rendimiento
Ablación EuroEval Swedish con 5 iteraciones, conjunto emparejado (`--num-iterations 5`):

| Benchmark | Base Nano-95B | v0.3 (SFT) | v0.4 (SFT → GRPO) | v0.4 vs base |
|---|---|---|---|---|
| ScaLA-sv F1 macro | 82,97 % ± 1,40 % | 85,47 % ± 1,20 % | 86,65 % ± 1,22 % | +3,68 pp |
| Skolprov accuracy | 87,50 % ± 5,12 % | 88,12 % ± 5,61 % | 88,12 % ± 5,61 % | +0,62 pp |
| MultiWikiQA-sv F1 / EM | 67,22 % / 47,42 % | 67,85 % / 47,28 % | 67,34 % / 47,55 % | +0,12 / +0,13 pp |
| swedish-facts accuracy | 65,94 % ± 4,15 % | 71,56 % ± 4,48 % | 62,81 % ± 2,25 % | -3,13 pp |
| SUC3 F1 micro | 72,33 % ± 1,96 % | 70,62 % ± 2,80 % | 69,55 % ± 1,30 % | -2,78 pp |

Evaluaciones suecas adicionales (pase determinista único, T = 0,0, razonamiento bajo):

| Evaluación | Resultado | Comparación |
|---|---|---|
| `sv-kulturkanon-bench-v1` Tier 1 (n = 109) | 45,0 % (49/109) | +5,6 pp vs base (39,4 %); +4,6 pp vs v0.3 (40,4 %) |
| Subcategorías Kulturkanon | Prosa 77,8 %; Economía 60 %; Religión 60 % | Economía pasa de 30 % a 60 % |
| `sv-open-data` (Kolada y SCB, 60 ítems) | 85,0 % (51/60) | No disponible comparativa |
| LIX MAE / ADD / Collation | 0,03 / 100 % / 100 % | No disponible comparativa |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks fuera del sueco en la información disponible.

## Requisitos de hardware
- El repositorio ocupa 63,3 GB, lo que corresponde a un modelo de unos 95B con pesos MXFP4 en la mayor parte de la red y 32 módulos FFN en BF16; la memoria de VRAM real supera con holgura esa cifra una vez cargados KV cache y activaciones.
- Inferencia en un único acelerador: no cabe en GPU de consumo (p. ej. RTX 4090 de 24 GB) ni en una A100 de 80 GB con pesos tan voluminosos; se requiere probablemente un nodo multi-GPU o GPUs de 141 GB (H200) o superiores. El autor no publica estimaciones de VRAM.
- Despliegue recomendado por el autor: `vllm serve naiss-se/nemochonk-nano-95b-sv-grpo-v04 --tokenizer-mode mistral --config-format mistral --load-format mistral --reasoning-parser mistral --trust-remote-code`, con perfil `Mistral5-NemoChonk-Preview`.
- Compatibilidad con llama.cpp, Ollama y TGI no está documentada; el formato Mistral nativo MXFP4 hace improbable un uso directo en esos motores sin conversión previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se han publicado comparaciones con modelos externos en la información disponible. La única referencia del autor es la comparación interna entre el modelo base `nemochonk-nano-95b-culture-v03` y su versión v0.3 SFT.

| Modelo | Parámetros | Contexto | Rendimiento sueco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B v0.4 (GRPO) | 95B (nombre) | No disponible | ScaLA-sv 86,65 %; Kulturkanon 45,0 % | No disponible | HF (25 descargas) |
| NemoChonk-Nano-95B v0.3 (SFT) | 95B (nombre) | No disponible | ScaLA-sv 85,47 %; swedish-facts 71,56 % | No disponible | HF (checkpoint previo) |
| Nano-95B base | 95B (nombre) | No disponible | ScaLA-sv 82,97 %; swedish-facts 65,94 % | No disponible | HF |
| Otros modelos suecos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- El GRPO deteriora el recuerdo factual general: `swedish-facts` baja 8,75 pp respecto a v0.3 (71,56 % → 62,81 %) y SUC3 baja 1,07 pp. El propio autor recomienda usar v0.3 para recuerdo factual y v0.4 solo para aceptabilidad lingüística y Kulturkanon.
- Riesgo alto de alucinación en preguntas factuales fuera de los dominios RLVR; el encuadre cerrado (closed-book) no verifica hechos externos.
- Fuertemente especializado en sueco (`sv`); no hay evidencia de rendimiento multilingüe ni en inglés en la información disponible.
- Evaluaciones adicionales hechas con un solo pase determinista a T = 0,0 y razonamiento bajo, por lo que la varianza no está controlada fuera de la ablación de 5 iteraciones.
- La licencia no está declarada, por lo que no puede asumirse uso comercial sin consulta previa al autor.
- La model card no indica context window, arquitectura de atención ni si el modelo es MoE; el "95B" del nombre debe considerarse no verificado.
- El formato Mistral nativo con MXFP4 puede limitar la portabilidad a motores que no sean vLLM con el perfil Mistral5-NemoChonk-Preview.
- La model card contiene etiquetas de razonamiento; se recomienda usar el parser correspondiente en producción en lugar de procesar el texto en bruto.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/naiss-se/nemochonk-nano-95b-sv-grpo-v04
- Modelo base (v0.3 SFT): https://huggingface.co/naiss-se/nemochonk-nano-95b-culture-v03
- Banco cultural: https://huggingface.co/datasets/naiss-se/sv-kulturkanon-bench-v1
- Banco de dominio: https://huggingface.co/datasets/naiss-se/sverige-domain-bench-v1
- Organización autora: https://huggingface.co/naiss-se
- Referencia de evaluación en sueco: https://huggingface.co/datasets/EuroEval/swedish-facts (y resto de tareas EuroEval Swedish)
- Documento de referencia para RLVR: SOU 2025:92 (no se ha facilitado URL)
