# livingweights/ministral-3-14b-appworld-ul

## Resumen

Ministral-3-14B AppWorld-UL es un ajuste fino del modelo Ministral-3-14B-Instruct-2512-BF16 de Mistral AI, desarrollado por el usuario livingweights para la competicion White Circle Halo (pista ft-mistral). El modelo parte de una arquitectura Mistral 3 de aproximadamente 13.945 millones de parametros y se ha especializado en uso de herramientas (tool-use) y razonamiento agéntico multi-paso sobre entornos sinteticos de multiples aplicaciones, sin emplear datos de AppWorld en el entrenamiento.

El objetivo del ajuste es mejorar la finalizacion de tareas agénticas medidas con la metrica Interaction-Aware Task Goal Completion (I-TGC). Segun la model card, el modelo eleva esta metrica del 5,08 % al 40,00 % sobre 105 tareas reales de AppWorld-UL, un incremento de 7,88 veces, manteniendo un rendimiento general razonablemente estable en pruebas canario.

Es relevante porque demuestra que un pipeline de post-entrenamiento por etapas (SFT, GRPO, OPSD, PRL y RFT) sobre un modelo denso de 14B puede producir mejoras sustanciales en tareas de agentes con tool calling, con licencia Apache-2.0 y pesos en safetensors listos para servir con vLLM. El contexto declarado en la configuracion de servicio es de 131.072 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Mistral 3 (con encoder de vision Pixtral congelado) |
| Parametros totales | 13.945.031.680 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (segun configuracion de servicio en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Mistral 3, inicializado desde Ministral-3-14B-Instruct-2512-BF16. Incluye un encoder de vision Pixtral que permanecio congelado durante el ajuste: solo se entrenaron las capas decodificadoras de texto, y no se evaluo en entradas multimodales. El pipeline de post-entrenamiento consta de cinco etapas en BF16 con rsLoRA y plegado limpio de adaptadores entre etapas: sft_v3_3, grpo_v3_3_r1, opsd_v3_3_r1_jsd, prorl_v3_4_r1..r3 y rft_v3_8_tgc, con un esquema de replay general de cuatro pilares.

Los datos de entrenamiento provienen de mundos SQLite sinteticos con multiples aplicaciones, sin tareas de AppWorld y sin solapamiento de identificadores de tarea ni de instrucciones de ocho palabras con los conjuntos dev_ul_45 y test_ul_60. El replay general usa HuggingFaceH4/ultrachat_200k, NousResearch/hermes-function-calling-v1, allenai/tulu-3-sft-personas-instruction-following y openai/gsm8k. El entrenamiento se realizo con Halo 1.3.0 y las recetas completas estan publicadas en el fork de Halo del autor.

## Capacidades

- Generacion de texto y razonamiento en ingles con modo de razonamiento explicito mediante etiquetas think, que el autor recomienda mantener dentro de message.content antes del bloque de codigo Python.
- Uso de herramientas (tool calling) y ejecucion de acciones sobre entornos de multiples aplicaciones, con soporte de parser nativo mistral en vLLM para benchmarks como BFCL.
- Razonamiento agéntico multi-paso con hasta 30 turnos de interaccion en la evaluacion publicada.
- Generacion de codigo Python para manipular estado en entornos tipo AppWorld.
- Capacidades generales de instrucciones, matematicas y function calling, aunque con degradacion en GSM8K y BFCL respecto al modelo base.
- Capacidades multilingues limitadas al ingles segun la model card.
- Vision: el encoder Pixtral permanece en los pesos, pero no fue ajustado ni evaluado en entradas multimodales.

## Casos de uso

- Automatizacion de tareas sobre APIs y aplicaciones simuladas: el modelo puede encadenar llamadas a herramientas en entornos SQLite sinteticos, planificar pasos y verificar el estado resultante, aprovechando su entrenamiento especifico en tool-use agéntico.
- Evaluacion de pipelines agénticos: sirve como referencia para medir I-TGC en suites tipo AppWorld-UL, con logs y configuracion de evaluacion publicados por el autor.
- Generacion de codigo para manipulacion de estado: produce bloques de codigo Python tras el razonamiento, adecuado para entornos donde el agente ejecuta codigo contra una base de datos o API.
- Investigacion en post-entrenamiento: la receta de cinco etapas con rsLoRA, GRPO y RFT es reproducible mediante el script train_chain.sh, util para estudiar tecnicas de RL aplicadas a agentes.
- Asistentes de operaciones internas: con contexto de hasta 131.072 tokens, puede mantener historiales largos de interacciones multi-turno con herramientas en flujos de soporte tecnico o gestion de incidencias.
- Benchmarking de serving con vLLM: la configuracion publicada (config-format mistral, tokenizer-mode mistral, prefix caching) permite reproducir latencias y throughput en GPU H200 o equivalentes.
- Prototipado de agentes con function calling nativo: activando enable-auto-tool-choice y tool-call-parser mistral se puede integrar en frameworks que consumen la API compatible con OpenAI de vLLM.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados en 1x H200 con vLLM 0.32.0, temperatura 0,6, top_p 0,95, max_tokens 4096, max_turns 30 y simulador de usuario Nebius DeepSeek-V4.1-Flash-1017.

| Benchmark | Base Ministral-3-14B | rft_v3_8_tgc | Delta |
|---|---:|---:|---:|
| I-TGC combinado 105 tareas AppWorld-UL (media de 3 semillas +/- SD) | 5,08 % +/- 2,40 % | 40,00 % +/- 3,43 % | +34,92 pp (7,88x) |
| dev_ul_45 I-TGC (media de 3 semillas +/- SD) | 6,67 % +/- 2,22 % | 57,04 % +/- 3,39 % | +50,37 pp (8,55x) |
| test_ul_60 I-TGC (media de 3 semillas +/- SD) | 3,89 % +/- 2,55 % | 27,22 % +/- 5,09 % | +23,33 pp (7,00x) |
| Canario general 4 pilares (200 items, semilla 42) | 82,0 % | 81,5 % | -0,5 pp |
| IFEval (50 items, semilla 42) | 64 % | 74 % | +10 pp |
| MMLU (50 items, semilla 42) | 74 % | 76 % | +2 pp |
| GSM8K (50 items, semilla 42) | 94 % | 82 % | -12 pp |
| BFCL (50 items, semilla 42) | 96 % | 94 % | -2 pp |
| Perplejidad UltraChat test_sft (200 filas, semilla 42) | 3,919 | 2,505 | -1,414 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 28 GB solo para pesos, mas cache KV; con contexto de 131.072 tokens la demanda de memoria crece de forma significativa, por lo que se recomienda al menos 80 GB para produccion con contexto largo.
- GPU recomendadas: H200 (configuracion usada en la evaluacion oficial), H100 80 GB, A100 80 GB; en configuraciones con contexto reducido podria caber en A100 40 GB o RTX 6000 Ada con cuantizacion, aunque no se publican pesos cuantizados.
- GPU de consumo: no cabe en BF16 en RTX 4090 (24 GB); seria necesario cuantizar a 8 o 4 bits, opcion no publicada por el autor.
- Despliegue: vLLM 0.32.0 con --config-format mistral --tokenizer-mode mistral --max-model-len 131072 --enable-prefix-caching; para benchmarks de tool calling nativo, anadir --enable-auto-tool-choice --tool-call-parser mistral. Otras opciones como llama.cpp, Ollama o TGI no estan documentadas para este modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3-14B AppWorld-UL (este) | 13,9B | 131.072 | Tool-use agéntico (AppWorld-UL) | Apache-2.0 | Hugging Face |
| Ministral-3-14B-Instruct-2512-BF16 (base) | 13,9B | 131.072 (segun configuracion) | Instrucciones generales | Apache-2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros en la informacion proporcionada para establecer comparaciones con otros modelos agénticos de tamano similar.

## Limitaciones y advertencias

- Degradacion en matematicas: GSM8K cae del 94 % al 82 % en el canario de 50 items.
- Ligera degradacion en function calling estandar: BFCL baja del 96 % al 94 %.
- Dano colateral en dev_ul_45: sube del 7,41 % al 11,11 % respecto al base, aunque en test_ul_60 mejora del 15,56 % al 13,33 %.
- El modelo base rechazaba el 43,3 % de tareas normales sin escribir estado, lo que condiciona la comparacion de dano colateral.
- Solo se ajustaron las capas de texto; el encoder de vision Pixtral esta congelado y no se evaluo en entradas multimodales, por lo que no debe asumirse capacidad visual fiable.
- Idioma limitado al ingles segun la model card.
- Riesgo de alucinacion y de bucles en entornos agénticos no cuantificado fuera de la evaluacion publicada; la evaluacion reporta 0 errores y 0 abortos por bucle en 630 episodios, pero solo sobre las tareas de la suite.
- El conjunto test_ul_60 se uso una vez (semilla 0) para elegir entre dos candidatos finales, lo que introduce un sesgo leve en las cifras reportadas.
- La licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base de Mistral AI; conviene revisar los terminos de Mistral para despliegues en produccion.
- Modelo con muy pocas descargas (3) y sin likes en el momento de la consulta: no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/livingweights/ministral-3-14b-appworld-ul
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/livingweights/appworld-ul-halo-train
- Dataset de evaluacion: https://huggingface.co/datasets/livingweights/appworld-ul-halo-evals
- Repositorio Halo: https://github.com/whitecircle/halo
