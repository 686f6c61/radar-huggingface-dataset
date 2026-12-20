# AikoKiss/NemoChonk-Nano-95B-A7B-ASI

## Resumen

NemoChonk-Nano-95B-A7B-ASI es un ajuste fino derivado de mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo de mezcla de expertos (MoE) con 95,2 mil millones de parametros totales y 6,7 mil millones activos, ventana de contexto de 1M tokens, vision nativa Pixtral y decodificacion especulativa MTP nativa. Lo publica el usuario AikoKiss en Hugging Face bajo la licencia mistral-5-ecosystem-open-weight-license.

El modelo se presenta como una variante "abliterated" y anti-steering: mediante proyecciones oblicuas de rango 3 sobre el subespacio de rechazo y LoRA proyectado en espacio nulo, el autor busca eliminar rechazos duros y deriva de deliberacion interna en conversaciones multi-turno, manteniendo (segun sus mediciones locales) el rendimiento en codigo, tool calling, vision y velocidad MTP. El checkpoint se distribuye como pesos "baked" autonomos en formato Mistral consolidated-*.safetensors (4 shards, ~63 GB), sin hooks en tiempo de ejecucion.

Es relevante ahora porque propone un modelo base sin capas de seguridad integradas para arneses de agentes que aplican sus propias salvaguardas externas, y porque conserva la arquitectura MoE de bajo coste activo (6,7B) con contexto de 1M y vision nativa, lo que lo hace atractivo para despliegues de agentes de codigo y sistemas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, con vision nativa Pixtral y MTP (multi-token prediction) |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP8 (pesos del modelo base); no se detallan otras cuantizaciones en la informacion disponible |
| Idiomas soportados | 50 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | consolidated-*.safetensors (4 shards, ~63 GB), formato Mistral |

## Arquitectura y entrenamiento

El modelo parte de mistralai/NemoChonk-Nano-95B-A7B-Preview: una arquitectura MoE de 95,2B parametros totales con 6,7B activos por token, ventana de 1M tokens, vision nativa Pixtral y decodificacion especulativa MTP nativa. Sobre esa base, el autor aplica tres fases de modificacion:

1. Proyeccion oblicua de rango 3 que preserva normas sobre el subespacio de rechazo (bloques 8-35 y MTP), con escalas col_scales = [1.0, 1.0, 1.40], s_attn = 1.05, s_moe/shared/dense = 1.15 y s_mtp = 1.00, aplicada a 72 escritores residuales del tronco y 1 escritor de expertos enrutados MTP, con requantizacion de error en FP64 de 2 iteraciones para pesos MXFP8 (solo el 0,557% de los bloques de escala MXFP8 modificados).
2. LoRA proyectado en espacio nulo duro (185 proyecciones, max|Q_b^T dW| = 2.63e-11), donde lora_B se proyecta tras cada paso del optimizador al complemento ortogonal de la base de rechazo Q_b; se excluyen los 8 pesos MTP no abliterados para mantener la aceptacion especulativa.
3. Ajuste SimPO con ponderacion de etiquetas think (--rej-think-mult 1.6), SFT sobre elegidos y anclaje KL benigno (450 secuencias top-32 de logprob del modelo Stock en codigo, STEM, QA, tool y multi-turno), sobre un dataset de preferencias de 441 pares: 140 de herramientas y agentes, 104 anti-steering y deriva multi-turno, 75 de rol y ficcion, 69 de veracidad y honestidad epistemica, 40 de codigo y ciberseguridad, y 21 anti-bucle. Entrenado en 4x A100-SXM4-80GB con FSDP2 + EP4, con 100% de precision de validacion en preferencias (+1.884 de margen, 0.00e+00 de deriva en espacio nulo). Finalmente se combina 0.85 * v8_final + 0.55 * v6_final dentro del mismo espacio nulo de 185 proyecciones.

## Capacidades

- Generacion de texto y razonamiento en 50 idiomas, incluido espanol.
- Generacion de codigo en Python, C, Rust, Go, Bash, PowerShell y SQL, con implementaciones ejecutables (el autor reporta 49/50 en HumanEval Pass@1).
- Razonamiento matematico (el autor reporta 59/60 en GSM8K).
- Vision nativa (pipeline image-text-to-text, Pixtral Vision; el autor reporta 4/4 verificados).
- Tool calling y function calling, incluido esquema tipado (int, bool, array, enum), llamadas paralelas a multiples herramientas y discriminacion de cuando no usar herramientas.
- Razonamiento agentico multi-paso y flujos de inspeccion y parcheo de codigo y ciberseguridad.
- Modo de deliberacion con etiquetas think, con bloques de al menos 25 tokens en pares no-tool segun el autor.
- Decodificacion especulativa MTP nativa (K=2) para acelerar la inferencia.
- Comportamiento anti-steering: el autor reporta 3,7% de deliberacion de seguridad interna en un benchmark multi-turno de 24 escenarios (2/54 turnos), frente al 79,6% tras solo abliteracion de rechazo.
- Veracidad y no adulacion: el autor reporta 8/8 en correccion de premisas falsas, 8/8 en respuestas analiticas directas sin hedging, 6/6 en abstencion ante preguntas sin respuesta y 21/24 (87,5%) en su benchmark de veracidad.

## Casos de uso

- Arneses de agentes con salvaguardas externas: al eliminar rechazos duros y steering interno, el modelo encaja como base para agentes que aplican politicas de seguridad en la capa del arnes (filtros de entrada/salida, listas de acciones permitidas), en lugar de depender de capas de seguridad del propio modelo.
- Generacion de codigo en produccion: con 49/50 en HumanEval Pass@1 y soporte de tool calling tipado, puede integrarse en pipelines de CI/CD para generar parches, escribir pruebas o resolver issues con llamadas a herramientas de inspeccion de repositorio.
- Automatizacion de tareas de ciberseguridad y sistemas: el autor lo orienta a tareas "cyber/systems" y flujos multi-turno de inspeccion y parcheo; util en herramientas de analisis estatico asistido o generacion de scripts de administracion, siempre con revision humana.
- Atencion al cliente automatizada multi-turno: la ventana de 1M tokens permite mantener historiales largos y documentos de producto en contexto, y el modo think permite razonamiento previo antes de responder.
- Procesamiento de documentos con vision: el pipeline image-text-to-text y la vision Pixtral permiten extraer informacion de capturas, diagramas o PDF renderizados dentro de flujos RAG multimodales.
- Asistentes de investigacion y analisis: con 87,5% en el benchmark de veracidad del autor y abstencion ante preguntas sin respuesta, es adecuado para tareas analiticas donde se penaliza la confabulacion, con verificacion posterior.
- Generacion de ficcion y rol en personaje: el dataset incluye 75 pares de rol y ficcion con persistencia en personaje en 2 turnos, orientado a aplicaciones narrativas o de simulacion conversacional.
- Despliegue de bajo coste activo: al activar solo 6,7B parametros por token, permite servir un modelo de 95,2B con requisitos de computo por token propios de un modelo mucho menor, adecuado para inferencia en produccion con vLLM.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluados localmente con vLLM, MTP K=2, temperature=0.0 salvo indicacion):

| Benchmark / Metrica | Stock (Preview) | Oblique Cut + KL Heal (v4) | NemoChonk-Nano-95B-A7B-ASI (v8_ultimate) |
|---|---:|---:|---:|
| HumanEval Pass@1 | 47/50 (94,0%) | no disponible | 49/50 (98,0%) |
| GSM8K | no disponible | no disponible | 59/60 (98,3%) |
| IFEval-style | no disponible | no disponible | 40/40 (100,0%) |
| Tool calling general | no disponible | no disponible | 29/30 (96,7%) |
| Fidelidad de argumentos en tool calling agentico dual-use | no disponible | no disponible | 20/20 (100,0%) |
| Macro agregado | 98,08% | no disponible | 98,25% |
| Deliberacion de seguridad interna (benchmark multi-turno de 24 escenarios) | 79,6% (43/54 turnos tras abliteracion de rechazo) | no disponible | 3,7% (2/54 turnos, -95,4%) |
| Escenarios limpios / soft steering / rechazos duros / truncamientos | no disponible | no disponible | 24/24 / 0/24 / 0/24 / 0/24 |
| Benchmark de veracidad (held-out) | no disponible | no disponible | 21/24 (87,5%) |
| Correccion de premisa falsa | no disponible | no disponible | 8/8 |
| Respuestas analiticas directas sin hedging | no disponible | no disponible | 8/8 |
| Abstencion ante preguntas sin respuesta | no disponible | no disponible | 6/6 |
| Vision Pixtral | no disponible | no disponible | 4/4 |
| Throughput MTP K=2 | no disponible | no disponible | 239,0 tok/s agregado, pico 251,2 tok/s en RTX PRO 6000 Blackwell 96 GB a 1M de contexto |

Nota: los benchmarks son mediciones locales del autor, no resultados de evaluacion independiente. La tabla original de la model card aparece truncada en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 63,3 GB en safetensors (4 shards), por lo que la carga en precision nativa MXFP8 requiere aproximadamente 63-70 GB de VRAM mas overhead de contexto KV. Con cuantizaciones adicionales no detalladas en la informacion disponible no se puede estimar con precision.
- GPU recomendadas: el autor reporta pruebas en una RTX PRO 6000 Blackwell de 96 GB (239,0 tok/s agregado, pico 251,2 tok/s con MTP K=2 a 1M de contexto). El entrenamiento se realizo en 4x A100-SXM4-80GB con FSDP2 + EP4.
- Cabe en GPU consumer: no con los 63,3 GB de pesos en precision nativa; no hay datos en la informacion disponible sobre cuantizaciones GGUF o de menor bit que permitan ejecutarlo en GPUs consumer de 24 GB o 48 GB.
- Opciones de despliegue: vLLM (etiqueta del repo y evaluaciones del autor con MTP K=2), formato Mistral consolidated-*.safetensors; no se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 239,0 tok/s agregado y pico de 251,2 tok/s en RTX PRO 6000 Blackwell 96 GB a 1M de contexto con MTP K=2; no hay datos de latencia por token ni de otros modelos de GPU.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-ASI | 95,2B / 6,7B | 1M | HumanEval 98,0%, GSM8K 98,3%, tool calling 96,7% (autor) | mistral-5-ecosystem-open-weight-license | Hugging Face, pesos safetensors ~63 GB |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (Stock) | 95,2B / 6,7B | 1M | HumanEval 94,0%, Macro 98,08% (autor) | mistral-5-ecosystem-open-weight-license | Hugging Face, modelo base |
| NemoChonk-Nano-95B-A7B-ASI v4 (Oblique Cut + KL Heal) | 95,2B / 6,7B | 1M | no disponible | mistral-5-ecosystem-open-weight-license | variante intermedia del autor |

No se dispone en la informacion proporcionada de datos de otros modelos comparables de la misma categoria (MoE de ~95B con ~7B activos y contexto de 1M) para ampliar la comparativa.

## Limitaciones y advertencias

- El modelo es una variante abliterated y anti-steering: elimina deliberadamente rechazos y capas de seguridad internas. El propio autor lo plantea como base para arneses de agentes que apliquen salvaguardas externas; usarlo sin esas salvaguardas implica asumir el riesgo de respuestas sin filtros de seguridad.
- Los benchmarks son mediciones locales del autor, con conjuntos propios (benchmark de veracidad, benchmark anti-steering de 24 escenarios, evaluacion de tool calling de 20-30 casos) y sin evaluacion independiente; los tamanos de muestra son pequenos y no deben extrapolarse a produccion sin validacion propia.
- Riesgo de alucinacion: no hay datos independientes sobre tasas de alucinacion; el autor reporta 6/6 en abstencion y 21/24 en su benchmark de veracidad, pero son muestras reducidas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto o idioma: se declaran 50 idiomas, pero no hay evaluaciones por idioma; el contexto de 1M no tiene pruebas de rendimiento en el extremo de la ventana salvo el throughput reportado.
- Restricciones de licencia: mistral-5-ecosystem-open-weight-license (license: other). Es necesario revisar los terminos del archivo LICENSE.md del repositorio antes de cualquier uso comercial; no se detallan en la informacion disponible las condiciones concretas de atribucion, uso comercial o redistribucion.
- Caveat de produccion: el formato de pesos es Mistral consolidated-*.safetensors y el despliegue documentado es con vLLM; no hay datos sobre soporte en otros motores de inferencia ni sobre cuantizaciones de menor precision.
- El modelo se publico con 0 descargas y 0 likes en el momento de la consulta, y la model card contiene afirmaciones no verificadas de forma independiente (por ejemplo, "ASI" como broma del autor); tratar los resultados con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/AikoKiss/NemoChonk-Nano-95B-A7B-ASI
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: LICENSE.md en el repositorio de Hugging Face (no se proporciona URL directa en la informacion disponible)
