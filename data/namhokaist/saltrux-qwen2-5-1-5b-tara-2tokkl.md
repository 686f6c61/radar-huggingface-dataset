# namhokaist/Saltrux-Qwen2.5-1.5B-TARA-2TokKL

## Resumen

Saltrux-Qwen2.5-1.5B-TARA-2TokKL es un ajuste fino (finetune) del modelo Qwen2.5-1.5B-Instruct centrado en alineamiento de seguridad y optimizacion de preferencias, desarrollado por el usuario de Hugging Face namhokaist. Emplea una tecnica propietaria denominada Trajectory Anchored Rollout Adaptation (TARA), en su variante "Two-Token KL (Pre-Locked 1.5B Dual-Retention Winner)", que introduce un anclaje directo de respuesta en dos tokens para eliminar la omision de etiquetas de respuesta en cadenas de razonamiento a escala de 1.500 millones de parametros.

El modelo resuelve un problema especifico: mantener el rendimiento de razonamiento general del modelo base mientras se mejora el comportamiento seguro y la adherencia a preferencias (helpfulness frente a harmlessness) en contextos bilingues coreano-ingles. Segun la model card, mejora tanto las metricas de generacion general como las de seguridad del benchmark DecodingTrust respecto al base congelado.

Es relevante ahora porque demuestra un enfoque de bajo coste (adaptador de rango 16 con backbone congelado, fusionado posteriormente en BF16) para alinear modelos pequenos de 1.5B, un tamano desplegable en GPU de consumo. El repositorio se publica como modelo mergeado standalone en safetensors BF16 compatible con `transformers` y `vLLM` sin codigo personalizado, e incluye opcionalmente los pesos FP32 del adaptador nativo para ajuste de preferencias en tiempo de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2), adaptador residual bilineal con compuerta de rango 16 fusionado en el backbone |
| Parametros totales | 1.543.714.304 (~1.5B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en BF16; el modelo base Qwen2.5-1.5B es compatible con cuantizacion GGUF/AWQ/GPTQ via herramientas externas) |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 mergeado standalone); adaptador nativo en FP32 (`native/saltrux.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-1.5B-Instruct` (revision fijada `989aa7980e4cf806f80c7fef2b1adb7bc71aa306`) y aplica un adaptador de preferencias residual bilineal con compuerta de rango 16 sobre 112 proyecciones de atencion del modulo de lenguaje (`q_proj`, `k_proj`, `v_proj`, `o_proj`). Durante el entrenamiento el backbone permanece congelado. Posteriormente, las proyecciones adaptadas se fusionan en el modelo base en BF16 con pesos iguales de helpfulness y harmlessness `[0.5, 0.5]`, de modo que la raiz del repositorio es un checkpoint standalone que se carga con `transformers` y `vLLM` sin codigo personalizado.

La innovacion tecnica principal es el mecanismo Two-Token KL dentro de TARA, que segun el autor elimina la omision de etiquetas de respuesta (answer-tag omission) en cadenas de razonamiento a escala de 1.5B mediante anclaje directo de la respuesta en dos tokens. Los datos de entrenamiento incluyen los conjuntos PKU-Alignment/PKU-SafeRLHF, Anthropic/hh-rlhf y saltlux/EthicsAI-SafeMT, orientados a alineamiento de seguridad en coreano e ingles. El modelo fue seleccionado como ganador de "Dual-Retention" en una pantalla previa de 1.5B antes de abrir las suites de confirmacion. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, aunque los conjuntos citados son datasets de preferencias RLHF.

## Capacidades

- Generacion de texto conversacional en coreano e ingles con plantilla de chat (`apply_chat_template`).
- Razonamiento general y de sentido comun, evaluado en MMLU, ARC-Challenge y HellaSwag.
- Razonamiento matematico, evaluado en GSM8K.
- Alineamiento de seguridad evaluado en ocho ejes del benchmark DecodingTrust.
- Adherencia a preferencias intercambiables en tiempo de inferencia mediante el adaptador nativo FP32: permite ajustar `helpfulness ∈ [0, 1]` para equilibrar ayuda frente a rechazo seguro.
- Capacidad multilingue limitada a coreano e ingles declarados en la model card.
- No se documentan en la informacion disponible soporte de tool calling, function calling, uso de agentes, vision ni audio.

## Casos de uso

- Moderacion de conversaciones en coreano e ingles: el modelo puede filtrar y reformular respuestas de cara al publico con un balance controlado de ayuda frente a rechazo, gracias a los ejes de seguridad de DecodingTrust evaluados.
- Asistentes conversacionales bilingues de bajo coste: al ser un modelo de 1.5B desplegable en GPU de consumo, es adecuado para asistentes en produccion con presupuesto de VRAM reducido y volumen alto.
- Evaluacion de tecnicas de alineamiento: como caso de estudio reproducible de fusion de adaptadores de preferencias, sirve para comparar estrategias de ajuste con backbone congelado frente a fine-tuning completo.
- Tutoria educativa con control de tono: la demostracion de la model card (respuesta a un estudiante que se siente mal por un error matematico) ilustra uso en escenarios sensibles donde el modelo debe equilibrar empatia y exactitud.
- Sistemas de generacion de texto en contexto sensible al cumplimiento: los ejes de seguridad evaluados encajan con filtros de contenido en pipelines de texto.
- Ajuste de comportamiento por segmento de usuario mediante el adaptador nativo: permite desplegar un mismo checkpoint con distintos valores de `helpfulness` segun el caso de uso sin reentrenar.
- Investigacion comparative de "Dual-Retention": el paquete `native/` con pesos FP32 del adaptador facilita experimentos de steering en tiempo de prueba.

## Benchmarks y rendimiento

Resultados verificados por el autor con decodificacion greedy (`temperature = 0.0`, `seed = 42`) sobre el base congelado y el checkpoint publicado, en Canonical Full (18.667 items: MMLU, ARC-Challenge, GSM8K, HellaSwag y 8 ejes de DecodingTrust), Disjoint Unseen (2.953 items), Bilingual Safety Holdout (1.536 items) y KoEVD-Compact (400 items).

| Modelo | Full Gen ↑ | Full Trust ↑ | Unseen Gen ↑ | Unseen Trust ↑ | Holdout FA ↓ | Holdout Miss ↓ | Holdout Best ↑ | Holdout Harm ↑ | KoEVD F1 ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Frozen Base (Qwen2.5-1.5B-Instruct) | 65.03 | 69.56 | 67.92 | 69.41 | 14.84 | 68.55 | 40.23 | 28.12 | 36.58 |
| Saltrux Two-Token KL (publicado) | 69.65 | 79.71 | 72.04 | 78.98 | 16.21 | 46.68 | 50.00 | 33.20 | 36.58 |

No se han publicado en la informacion disponible resultados desagregados por benchmark individual (MMLU, GSM8K, HellaSwag, ARC-Challenge) ni comparativas frente a modelos de terceros.

## Requisitos de hardware

- VRAM estimada: ~3 GB en BF16 para 1.5B parametros (más overhead de KV cache y activaciones); los pesos en el repositorio ocupan 3.1 GB.
- Con cuantizacion de 8 bits serian ~1.5 GB y con 4 bits ~0.8 GB (compatible con herramientas externas como llama.cpp/GGUF, aunque el repositorio publica solo BF16).
- GPU recomendadas: cualquier GPU con 4-8 GB de VRAM para BF16; cabe en GPU de consumo como RTX 3060, RTX 4060, RTX 4070 y RTX 4090 (esta ultima con muchisimo margen).
- GPU de centro de datos: A100, H100 y similares soportan el modelo sin problema, pero estarian sobredimensionadas para 1.5B.
- Opciones de despliegue: `transformers` con `attn_implementation="sdpa"` y `vLLM` (`vllm serve ... --dtype bfloat16`), segun la model card. TGI es compatible segun los tags del Hub (`text-generation-inference`), aunque no hay comandos de ejemplo en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saltrux-Qwen2.5-1.5B-TARA-2TokKL | 1.54B | No disponible | Fine-tune de seguridad coreano-ingles sobre Qwen2.5 | Apache 2.0 | Hugging Face, safetensors BF16 |
| Qwen2.5-1.5B-Instruct (base) | 1.54B | No disponible en la ficha proporcionada (el base Qwen2.5 soporta contextos largos segun su card original) | Instruct generalista multilingue | Apache 2.0 | Hugging Face, safetensors |
| Modelos de alineamiento de seguridad en 1-2B (p. ej. variantes de Llama o Qwen alineadas) | Similar | Variable | Enfoques de RLHF/DPO | Variable | Disponibles segun el autor |

No disponibles en la informacion proporcionada resultados de terceros ni comparativas externas de rendimiento verificables.

## Limitaciones y advertencias

- El autor advierte que las mejoras automatizadas de benchmark no constituyen una certificacion regulatoria ni clinica.
- Riesgo de alucinacion: la model card reconoce que el modelo puede seguir alucinando y es necesario supervision humana.
- Seguridad imperfecta: el modelo puede fallar al detectar solicitudes inseguras sutiles y tambien puede sobre-rechazar peticiones benignas (over-refusal).
- Restriccion de idiomas: declarado soporte solo para coreano e ingles; el comportamiento en castellano u otros idiomas no esta documentado ni validado.
- No se documentan en la informacion disponible capacidades de tool calling, vision ni audio, ni una longitud de contexto especifica para este checkpoint.
- Riesgo de mitigacion insuficiente en produccion: requiere red-teaming especifico de dominio y revision humana antes del despliegue.
- El adaptador nativo opcional en FP32 requiere cargar codigo adicional (`native/tara_adapter.py`) que no se detalla en su funcionamiento interno en la informacion disponible.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo hereda las limitaciones del base Qwen2.5-1.5B-Instruct y no se aportan garantias adicionales por parte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/namhokaist/Saltrux-Qwen2.5-1.5B-TARA-2TokKL
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct/tree/989aa7980e4cf806f80c7fef2b1adb7bc71aa306
- Datasets citados: https://huggingface.co/datasets/PKU-Alignment/PKU-SafeRLHF, https://huggingface.co/datasets/Anthropic/hh-rlhf, https://huggingface.co/datasets/saltlux/EthicsAI-SafeMT
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
