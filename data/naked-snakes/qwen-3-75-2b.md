# Naked-Snakes/Qwen-3.75-2B

## Resumen

Qwen 3.75 2B es un checkpoint comunitario experimental para generacion de texto en ruso e ingles, desarrollado por el usuario Naked-Snakes y publicado en Hugging Face. A pesar del nombre, no procede del equipo oficial de Qwen: se trata de un fine-tuning de `huihui-ai/Huihui-Qwen3.5-2B-abliterated`, una version "abliterated" (sin rechazos) del Qwen3.5-2B oficial. El autor denomina "3.75" al proyecto de forma no oficial.

El modelo esta orientado a escritura creativa, roleplay, prosa y dialogos, con enfasis en el idioma ruso. Incorpora modificaciones de arquitectura etiquetadas como `qwen3_5_kda_qsa_hc`, con atencion delta estilo Kimi, atencion dispersa y hyper-connections, ademas de una etapa de post-entrenamiento anti-repeticion (AntiLoop) y DPO. El checkpoint completo en BF16 ocupa 5,6 GB y contiene 2.805.697.344 parametros.

Su relevancia es limitada pero concreta: es un ejemplo de fine-tuning comunitario agresivo sobre un modelo pequeno de 2B, con evaluacion local de 20 pruebas frente al Qwen3.5-2B oficial, donde mejora la media (57,63 % frente a 55,45 %) y reduce las repeticiones en la salida visible (19 % frente a 41 %), a costa de empeorar en Python, IFEval y Global-MMLU RU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con modificaciones propias (`qwen3_5_kda_qsa_hc`): Kimi delta attention, sparse attention y hyper-connections |
| Parametros totales | 2.805.697.344 (2,8 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card menciona un ajuste de 1M como limite de configuracion, sin confirmar calidad) |
| Tipos de cuantizacion | BF16 (pesos completos); no se documentan otras cuantizaciones |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (custom_code, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte de `huihui-ai/Huihui-Qwen3.5-2B-abliterated` y aplica cambios de arquitectura identificados en los tags como `kimi-delta-attention`, `sparse-attention` y `hyper-connections`, agrupados bajo el identificador `qwen3_5_kda_qsa_hc`. La model card indica que se requieren versiones de Transformers con los modulos `qwen3_5` y `qwen4_exp`, y que en el entorno de pruebas se usaron `flash-linear-attention` 0.6.1, `fla-core` 0.6.1 y Triton 3.9.0, con ramas PyTorch mas lentas como alternativa. El modelo usa `DynamicCache` y admite un modo de razonamiento opcional mediante etiquetas think.

El post-entrenamiento combina varias etapas sobre un conjunto amplio de datasets, muchos de ellos en ruso y centrados en narrativa, roleplay, dialogos y humor (por ejemplo `inkoziev/ru_stories`, `IlyaGusev/gpt_roleplay_realm`, `limloop/multi_engagement_roleplay_corpus`, `Den4ikAI/russian_dialogues`), junto con datasets de instrucciones en ingles como `allenai/tulu-3-sft-personas-instruction-following` y `nvidia/Nemotron-SFT-Instruction-Following-Chat-v4`. Tambien se incluyen datasets de DPO anti-repeticion (`qingy2024/SynGen-Antiloop-DPO`, `efe-T/bilingual-repetition-awareness-v1`) y de toxicidad (`AtesiT/ru-multitask-toxicity`). No se especifica el numero total de tokens de entrenamiento ni la composicion exacta por etapa.

## Capacidades

- Generacion de texto en ruso e ingles, con enfasis en prosa, narrativa y escritura creativa.
- Roleplay y dialogos multi-turno, apoyado por datasets especificos de personajes y conversacion.
- Modo de razonamiento opcional activable mediante etiquetas think (desactivado por defecto en el ejemplo de la model card).
- Reduccion de bucles y repeticiones en la salida visible gracias a la etapa AntiLoop.
- Generacion de codigo Python (con resultados inferiores al Qwen3.5-2B oficial en las pruebas locales).
- Seguimiento de instrucciones y tareas de conocimiento general (con caida en IFEval y Global-MMLU RU respecto al modelo base oficial).
- No se documenta soporte de tool calling, function calling, agentes ni vision, pese a que el tag de pipeline incluye `image-text-to-text` en los metadatos del Hub.

## Casos de uso

- Escritura creativa y narrativa en ruso: generacion de relatos, cuentos y prose larga aprovechando los datasets literarios rusos incluidos en el entrenamiento; adecuado por su especializacion en `ru_stories`, `ru-classic` y `wikisource-creative-ru`.
- Roleplay conversacional: simulacion de personajes en dialogos multi-turno, con datasets como `gpt_roleplay_realm` y `multi_engagement_roleplay_corpus` como base; util en prototipos de chatbots de personaje.
- Generacion de guiones y dialogos: creacion de escenas y guiones gracias a `screenplay-dataset` y `soda`, aplicable a prototipado de contenido audiovisual o teatral.
- Redaccion de humor y chistes en ruso: el modelo se entreno con `truha-jokes-ru` y `jokes_dialogues`, lo que lo hace candidato para generadores de contenido humoristico en ese idioma.
- Asistente conversacional bilingue ru/en de bajo coste: al ser un modelo de 2,8 B en BF16, puede desplegarse en una GPU de consumo para prototipos de atencion al cliente o asistentes internos en ruso.
- Generacion aumentada por recuperacion (RAG) en ruso: se incluyo `Grounded-RAG-RU-v2` en el entrenamiento, por lo que puede usarse como generador en pipelines RAG en ese idioma, aunque la caida en Global-MMLU RU aconseja validar el rendimiento real.
- Evaluacion de tecnicas anti-repeticion: util como referencia para investigar mitigacion de bucles en modelos pequenos, dado el contraste documentado de 19 % frente a 41 % en repeticiones visibles.

## Benchmarks y rendimiento

La model card reporta una comparacion local de 20 pruebas frente a `Qwen/Qwen3.5-2B` oficial en BF16, con 53.514 tareas por modelo y peso 1/20 por prueba:

| Metrica | Qwen3.5-2B | Qwen 3.75 2B |
|---|---:|---:|
| Media en 20 pruebas | 55,45 % | 57,63 % |
| Pruebas con puntuacion superior | 4 | 16 |
| Diferencias significativas | 1 | 10 |
| Python (soluciones con tests superados) | 229 / 421 | 214 / 421 |
| AntiLoop (repeticiones en salida visible) | 41,00 % | 19,00 % |

Mejoras destacadas del modelo: LogiQA (+12,29 puntos porcentuales), Belebele RU (+8,56) y SciQ (+5,90). Empeora en ambos tests de Python, en IFEval y en Global-MMLU RU, siendo esta ultima caida la unica que supera la correccion por comparaciones multiples. El propio autor advierte que estas 20 pruebas no miden calidad literaria, humor ni persuasion de personajes, y que el rendimiento con 1M de contexto no esta establecido.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 5,6 GB solo de pesos, mas cache KV y activaciones; en la practica, entre 7 y 10 GB segun longitud de contexto.
- GPU verificada por el autor: NVIDIA RTX 5090, con PyTorch 2.15.0+cu132, Transformers 5.23.0 y Accelerate 1.16.0.
- Cabe en GPU de consumo de gama alta (RTX 4090, RTX 5090) y previsiblemente en GPUs con 8-12 GB si se reduce el contexto; no se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ) para GPUs de menor VRAM.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y `attn_implementation="sdpa"`; existe un script local `generate.py` con flag `--thinking`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Dependencias especificas: `flash-linear-attention` 0.6.1, `fla-core` 0.6.1 y Triton 3.9.0 para las rutas rapidas; hay ramas PyTorch mas lentas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento local (20 pruebas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen 3.75 2B | 2,8 B | no disponible (config 1M) | 57,63 % medio; AntiLoop 19 % | no disponible | Hugging Face, custom_code |
| Qwen3.5-2B oficial | ~2 B | no disponible | 55,45 % medio; AntiLoop 41 % | no disponible en la informacion | Hugging Face |
| Huihui-Qwen3.5-2B-abliterated | ~2 B | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

No se dispone de datos para comparar con otros modelos de 2-3 B de la misma categoria (por ejemplo Llama o Gemma de tamano equivalente) en la informacion proporcionada.

## Limitaciones y advertencias

- El nombre "Qwen 3.75" es no oficial y puede confundirse con un lanzamiento del equipo Qwen; el modelo es un fine-tuning comunitario independiente.
- Licencia no disponible: no se puede confirmar si permite uso comercial; conviene verificar la licencia del modelo base y del checkpoint antes de produccion.
- Contenido adulto o potencialmente ofensivo: el modelo parte de una version abliterated (sin rechazos) y se entreno con datasets como `TinyErotica/TinyErotica` y de toxicidad; el repo esta marcado como `not-for-all-audiences`.
- Riesgo de alucinacion y de degradacion en tareas de conocimiento: empeora en Global-MMLU RU, IFEval y pruebas de Python frente al Qwen3.5-2B oficial.
- El ajuste de contexto de 1M es un limite de configuracion; el autor indica que la calidad a esa longitud no esta establecida.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo Python del repositorio; se recomienda fijar una revision concreta.
- Dependencias fragiles: necesita versiones especificas de Transformers con modulos `qwen3_5` y `qwen4_exp`, ademas de `flash-linear-attention` y Triton para rendimiento completo.
- Soporte linguistico limitado a ruso e ingles; no se documenta rendimiento en castellano.
- Evaluacion limitada a 20 pruebas locales en un solo GPU; no hay benchmarks externos ni resultados de calidad literaria, humor o roleplay.
- No se documenta soporte de tool calling, agentes ni vision, pese al tag `image-text-to-text` en los metadatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Naked-Snakes/Qwen-3.75-2B
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-2B-abliterated
- Qwen3.5-2B oficial (referencia de comparacion): https://huggingface.co/Qwen/Qwen3.5-2B
- Documentacion de entrenamiento: https://huggingface.co/Naked-Snakes/Qwen-3.75-2B/blob/main/TRAINING.md
- Metodologia y datos de evaluacion: https://huggingface.co/Naked-Snakes/Qwen-3.75-2B/blob/main/eval/README.md
- Script de generacion local: https://huggingface.co/Naked-Snakes/Qwen-3.75-2B/blob/main/generate.py
- Revision fijada para revision de codigo: https://huggingface.co/Naked-Snakes/Qwen-3.75-2B/tree/4ded487f86f7f9f04ed11963c9927d076ec23082
