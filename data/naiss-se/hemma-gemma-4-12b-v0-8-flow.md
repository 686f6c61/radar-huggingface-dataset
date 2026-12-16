# naiss-se/hemma-gemma-4-12b-v0.8-flow

## Resumen

`naiss-se/hemma-gemma-4-12b-v0.8-flow` es un ajuste fino de 12B parámetros densos en sueco, desarrollado por NAISS (National Academic Infrastructure for Supercomputing in Sweden) sobre `naiss-se/hemma-gemma-4-12b-v0.7`, que a su vez parte de `google/gemma-4-12B-it`. El modelo se entrena mediante GRPO directo on-policy con una recompensa de "flujo" de prosa sueca (task-gated), orientada a mejorar la naturalidad, concisión y claridad del sueco escrito, en particular en el registro administrativo conocido como *klarspråk* (lenguaje claro).

La relevancia del modelo radica en que aborda un problema poco cubierto en la comunidad open source: la calidad de prosa en sueco para uso público y administrativo. En lugar de un ajuste genérico multilingüe, aplica RL verificable (RLVR) sobre tareas estructurales y de dominio público sueco (Kolada, SCB, *förvaltningsrätt*, MCP), con una recompensa de flujo activada solo en prosa sueca abierta. El entrenamiento completo requirió solo 1,75 horas-GPU en una NVIDIA H200, lo que lo convierte en un caso de post-entrenamiento soberano de bajo coste.

El checkpoint es una actualización del `v0.8` exploratorio, con *gating* estricto por tipo de tarea, una guarda contra etiquetas think sin cerrar y regularización KL más ajustada (β = 0,06, lr = 6e-7, 200 pasos GRPO).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4, `gemma4_unified`) |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en BF16 safetensors) |
| Idiomas soportados | Sueco (sv), ingles (en) |
| Licencia | Gemma |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Gemma 4 (`gemma4_unified`), con 11,96 mil millones de parámetros. Hereda la arquitectura base de `google/gemma-4-12B-it` a través del checkpoint intermedio `naiss-se/hemma-gemma-4-12b-v0.7`. No se dispone de información sobre el número de tokens de preentrenamiento ni sobre la composición del dataset original de Gemma 4 en la información proporcionada.

El post-entrenamiento se realizó en Berzelius (NVIDIA H200) mediante GRPO directo on-policy: 200 pasos, LoRA con rango 16, tasa de aprendizaje 6e-7, coeficiente KL β = 0,06, G = 4 muestras por prompt, temperatura 0,6, y posterior fusión a BF16. Las recompensas combinan RLVR determinista sobre datos públicos suecos (`naiss-se/svenska-rl`, mezcla DAPO de *förvaltningsrätt* y Kolada/MCP, 320 tareas verificables de LIX, recuento de palabras, diacríticos y colación) con una recompensa de flujo de prosa sueca (peso 0,15, calibrada sobre prosa sueca CC0) aplicada exclusivamente a prosa sueca abierta mediante *task-type gating*. El coste total fue de 1,75 horas-GPU en una H200.

## Capacidades

- Generación de texto en sueco e inglés, con especial énfasis en prosa sueca natural y registro *klarspråk* (lenguaje claro administrativo).
- Razonamiento y respuesta a prompts abiertos en sueco, con reducción de bucles de repetición de tokens de parada de tipo think observados en la versión 0.7 (0/10 bucles en auditoría cualitativa, frente a 10/10 en 0.7).
- Tareas verificables de dominio público sueco: cálculo de LIX, recuento de palabras, manejo de diacríticos y colación sueca.
- Consulta y razonamiento sobre datos estructurados suecos (Kolada v3, SCB) con verificación en Python.
- Conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Capacidad de modo de pensamiento (etiquetas think), con guarda contra etiquetas sin cerrar.
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información proporcionada, aunque el pipeline declarado en el Hub es `image-text-to-text` en los tags y `text-generation` en el pipeline; no hay detalle adicional.

## Casos de uso

- Redacción administrativa pública en sueco: el modelo está optimizado para *klarspråk*, de modo que puede reescribir textos burocráticos en lenguaje claro, como muestra el ejemplo de la model card (conversión de un aviso administrativo en tres frases directas). Es adecuado para ayuntamientos y organismos que necesitan cumplir con las guías de lenguaje claro suecas.
- Generación de prosa sueca de calidad en medios y comunicación: la recompensa de flujo y la mejora en concisión (de 3,75 a 4,58 sobre 5) lo hacen apto para artículos, columnas y textos divulgativos en sueco, donde la naturalidad idiomática es crítica.
- Asistencia en consultas sobre datos públicos suecos: con RLVR sobre Kolada v3 y SCB, puede responder preguntas cuantitativas sobre datos municipales y estadísticas oficiales, verificadas mediante Python, en flujos de análisis para periodistas o analistas de políticas públicas.
- Atención al ciudadano en sueco: el modelo mantiene conversaciones multi-turno y produce respuestas claras y concisas, adecuado para asistentes de portales públicos que deben evitar jerga administrativa.
- Evaluación y control de calidad de textos suecos: puede usarse para auditar textos contra criterios de *klarspråk* (concisión, gramática, congruencia, fidelidad), dado su entrenamiento con rúbricas de cinco dimensiones.
- Investigación en post-entrenamiento soberano: al ser un caso reproducible de GRPO con RLVR sobre datos públicos suecos y coste de 1,75 horas-GPU, sirve como referencia metodológica para equipos que quieran adaptar modelos base a idiomas de recursos medios.
- Generación de contenido en inglés: aunque el foco es el sueco, el modelo conserva capacidades en inglés heredadas de Gemma 4, útil para tareas bilingües sueco-inglés.

## Benchmarks y rendimiento

Todos los datos son evaluaciones internas en Berzelius (BF16) y no han sido verificadas de forma independiente en un leaderboard externo.

| Evaluacion | hemma-gemma-4-12b-v0.7 | hemma-gemma-4-12b-v0.8-flow | Delta |
|---|---|---|---|
| Kolla Snabbt Pairwise Gate (16 × 2, gemma-4-31B-it) | incumbent | 81,2 % (10W / 0L / 6T) | PASS, 0 derrotas |
| Rúbrica Klarspråk de 16 prompts | 89,5 / 100 (21 fallos) | 97,8 / 100 (8 fallos) | +8,3 pts (-62 % fallos) |
| Rúbrica Klarspråk 5 dimensiones, 60 prompts | 90,5 / 100 (56 fallos) | 95,5 / 100 (42 fallos) | +5,0 pts (-25 % fallos) |
| Concisión y flujo | 3,75 / 5 | 4,58 / 5 | +0,83 |
| Gramática y congruencia | 4,73 / 5 | 4,92 / 5 | +0,19 |
| Klarspråk | 4,87 / 5 | 4,97 / 5 | +0,10 |
| Fidelidad y veracidad | 4,68 / 5 | 4,75 / 5 | +0,07 |
| Sensibilidad lingüística e idiomatismo | 4,60 / 5 | 4,67 / 5 | +0,07 |
| sv-open-data(60) (Kolada v3 + SCB, verificado en Python) | 51/60 (85,00 %) | 52/60 (86,67 %) | +1,67 pp |
| StructProxy (15 sondas) | — | 63,28 % | — |
| EuroEval-Quick-SV (0-shot, n=1, val): MultiWikiQA | — | 72,56 F1 (48,7 % EM) | — |
| EuroEval-Quick-SV: SUC3 | — | 65,90 | — |
| EuroEval-Quick-SV: ScaLA | — | 43,03 | — |
| EuroEval-Quick-SV: SweFacts | — | 36,42 | — |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 24 GB para los pesos (tamaño del repo 24,0 GB), más overhead de activaciones y KV cache. En cuantización de 8 bits, alrededor de 12-13 GB; en 4 bits, alrededor de 7-8 GB (estimaciones basadas en el tamaño de parámetros; no publicadas en la model card).
- GPU recomendadas: NVIDIA H200 (usada en entrenamiento), A100 40/80 GB, H100. Para inferencia en BF16 se requiere al menos una GPU con 24-32 GB de VRAM.
- Cabe en GPU de consumo: sí, en cuantización de 4 u 8 bits en RTX 4090 (24 GB) o RTX 3090 (24 GB); en BF16 completo es ajustado para 24 GB y depende del contexto.
- Opciones de despliegue: `transformers`, `vLLM` (usado en los ejemplos de la model card), y presumiblemente `llama.cpp`/`Ollama`/TGI mediante conversión a GGUF, aunque no se documentan en la información proporcionada.
- Latencia y throughput: no disponibles. Los ejemplos verbatim se generaron con `vLLM` a temperatura 0,3.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hemma-gemma-4-12b-v0.8-flow | ~12B denso | No disponible | sv, en | Gemma | Hugging Face (0 descargas, 0 likes) |
| hemma-gemma-4-12b-v0.7 | ~12B denso | No disponible | sv, en | Gemma | Hugging Face |
| google/gemma-4-12B-it | ~12B denso | No disponible | Multilingüe (familia Gemma) | Gemma | Hugging Face |
| hemma-qwen4-35b-a3b-v0.9 | 35B MoE (3B activos) | No disponible | sv, en | No disponible | Hugging Face |

La comparativa directa con modelos de la misma categoría (12B orientados al sueco) no está disponible en la información proporcionada. El modelo 0.8-flow supera a su predecesor 0.7 en todas las métricas internas reportadas, especialmente en concisión y flujo (+0,83 sobre 5) y en la rúbrica Klarspråk de 16 prompts (+8,3 puntos).

## Limitaciones y advertencias

- Todos los benchmarks son internos, medidos en Berzelius en BF16, y no han sido verificados de forma independiente en un leaderboard externo; deben interpretarse con cautela.
- El modelo está especializado en sueco y su rendimiento en inglés, aunque soportado, no está documentado con métricas.
- Riesgo de alucinación en tareas factuales: SweFacts obtiene 36,42 en EuroEval-Quick-SV, lo que indica margen de mejora en conocimiento factual sueco.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de la Gemma License antes de desplegar en producción.
- El modelo se entrenó con LoRA (r=16) fusionado a BF16; no se documentan versiones cuantizadas oficiales, por lo que la cuantización corre a cargo del usuario.
- La longitud de contexto no está documentada en la información proporcionada; no debe asumirse un valor concreto sin verificar la configuración del tokenizador y del modelo base.
- El checkpoint tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- La guarda contra etiquetas think sin cerrar es una mitigación, no una garantía absoluta; en producción conviene monitorizar bucles de repetición.
- El pipeline declarado en el Hub es `text-generation`, pero los tags incluyen `image-text-to-text`; no hay documentación de capacidades de visión en la model card, por lo que no deben asumirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.8-flow
- Modelo base (v0.7): https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.7
- Arena interactiva en sueco: https://ai.naiss.se/hemma/hemma-hemma.html
- Paper tecnico (preprint): https://huggingface.co/naiss-se/hemma-qwen4-35b-a3b-v0.9/blob/main/paper/hemma_swedish_post_training.pdf
- Paper de evaluacion rapida (preprint): https://huggingface.co/naiss-se/hemma-qwen4-35b-a3b-v0.9/blob/main/paper/kolla_snabbt.pdf
