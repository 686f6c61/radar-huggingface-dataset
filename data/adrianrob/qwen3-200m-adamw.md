# adrianrob/qwen3-200m-adamw

## Resumen

Qwen3-200M (AdamW, 80 TPP, FineWeb-Edu 350BT) es un modelo de lenguaje de 232,4 millones de parametros perteneciente a la familia Qwen3, publicado por el usuario adrianrob en Hugging Face. No se trata de un modelo afinado ni de un release oficial de Alibaba: es un checkpoint de preentrenamiento en bruto generado con Megatron-LM mediante la herramienta `evon-megatron` del proyecto team-approx-bayes, y su interes es fundamentalmente experimental y reproducible, no de producto.

El objetivo del autor es documentar una receta de entrenamiento concreta: optimizador AdamW (`mcore_adam`), 80 tokens por parametro sobre el subconjunto FineWeb-Edu 350BT, longitud de secuencia de 512 y un schedule WSD con una fraccion de decaimiento del 30%. El resultado es un modelo base pequeno, sin instrucciones ni alineacion, pensado para estudiar dinamicas de entrenamiento a escala reducida y servir como punto de partida para experimentos de scaling.

Su relevancia actual es acotada pero real: los modelos de ~200M con recetas abiertas y checkpoints completos (incluido estado del optimizador) son utiles para investigacion en eficiencia, comparacion de optimizadores y como base para fine-tuning ligero en entornos con recursos muy limitados. No obstante, al ser un checkpoint crudo de Megatron-LM, requiere conversion para su uso en ecosistemas estandar como transformers o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Qwen3 (no se detalla el numero de capas ni dimensiones en la model card) |
| Parametros totales | 232.430.848 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (no se publican pesos GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible (dataset de entrenamiento en ingles: FineWeb-Edu) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint Megatron-LM / `llama-train`), incluye `optimizer.pt` y estados RNG |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 en su variante pequena, es decir, un transformer decoder-only con atencion causal, aunque la model card no especifica numero de capas, dimension del modelo, cabezas de atencion ni vocabulario. El checkpoint se genero con Megatron-LM a traves de `evon-megatron`, un fork orientado a experimentos de entrenamiento, y se guarda en el formato nativo de Megatron (`model.safetensors`, `optimizer.pt`, `training_state.json`, `rng_state_rank*.json`), lo que permite reanudar el entrenamiento de forma exacta.

El entrenamiento consistio en 80 tokens por parametro (aproximadamente 18.600 millones de tokens) sobre FineWeb-Edu 350BT, un corpus educativo en ingles, con `sequence_length=512` y un schedule de learning rate WSD (warmup-stable-decay) con fraccion de decaimiento del 30%. El optimizador fue AdamW (`mcore_adam`). No se menciona uso de RLHF, DPO, SFT ni ninguna fase de alineacion posterior; es, por tanto, un modelo base puro. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva basica a partir de un prompt, propia de un modelo base sin alineacion.
- Razonamiento y conocimiento limitados por su tamano (232M) y por el corpus de entrenamiento (FineWeb-Edu, orientado a contenido educativo en ingles).
- Capacidad de continuacion de texto y modelado de lenguaje, no de seguir instrucciones de forma fiable.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas; el entrenamiento se realizo sobre un corpus en ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Investigacion en optimizadores: el checkpoint incluye `optimizer.pt` y estados RNG, lo que permite reproducir exactamente el entrenamiento con AdamW y compararlo con otras variantes (por ejemplo, Muon o Lion) sobre el mismo corpus.
- Estudio de scaling laws a pequena escala: con 80 TPP y una receta documentada, sirve para ajustar curvas de perdida frente a tokens por parametro sin coste elevado.
- Fine-tuning ligero para tareas de clasificacion o etiquetado: al ser un modelo base de 232M, se puede adaptar con LoRA en una unica GPU consumer para tareas de NLP acotadas.
- Generacion de texto asistida en dominios educativos: dado el sesgo de FineWeb-Edu, puede emplearse como base para continuar texto divulgativo o material didactico en ingles.
- Banco de pruebas de pipelines de conversion: util para validar herramientas de conversion Megatron a transformers o a GGUF antes de aplicarlas a modelos mayores.
- Experimentos de destilacion: al ser pequeno y con licencia Apache 2.0, puede actuar como alumno en procesos de destilacion desde modelos mayores.
- Educacion y docencia: ejemplo completo de checkpoint de preentrenamiento con todos los artefactos de entrenamiento para explicar el ciclo de vida de un LLM.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (evaluacion a 80 TPP):

| Metrica | Valor |
|---|---:|
| FineWeb-Edu Validation Loss (T80) | 2.7351 |
| MARS-M 8-Task Two-Shot Macro Accuracy | 47,12% |
| MARS-M 6-Task Normalized Accuracy | 52,85% |
| MARS-M 8-Task Mean Choice NLL | 4,7646 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,93 GB solo para pesos (232,4M x 4 bytes), mas overhead de activaciones y KV cache.
- VRAM estimada en fp16/bf16: aproximadamente 0,47 GB para pesos.
- VRAM estimada en int8: aproximadamente 0,23 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien cabe en CPU.
- Cabe en GPU consumer: si, con amplio margen, incluso en GPUs de 4-6 GB.
- Opciones de despliegue: el checkpoint esta en formato Megatron-LM, por lo que requiere conversion previa a transformers (Hugging Face) para usar vLLM, TGI o transformers; para llama.cpp u Ollama seria necesaria una conversion adicional a GGUF. El tokenizer incluido es `HuggingFaceTB/cosmo2-tokenizer`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-200M (AdamW, 80 TPP) | 232,4M | 512 | Apache 2.0 | Checkpoint Megatron-LM en HF |
| Qwen2.5-0.5B | ~494M | 32.768 | Apache 2.0 | Pesos transformers en HF |
| SmolLM2-135M | 135M | 8.192 | Apache 2.0 | Pesos transformers y GGUF en HF |
| Pythia-160M | 160M | 2.048 | Apache 2.0 | Pesos transformers en HF |

La comparacion con alternativas establecidas es desfavorable en contexto y en facilidad de uso: SmolLM2-135M y Pythia-160M ofrecen ventanas de contexto mucho mayores y pesos listos para transformers. El valor diferencial de este checkpoint es la inclusion del estado del optimizador y la reproducibilidad exacta del entrenamiento, no el rendimiento en tareas.

## Limitaciones y advertencias

- Modelo base sin alineacion: no sigue instrucciones de forma fiable y puede generar contenido incoherente o inapropiado.
- Entrenado exclusivamente sobre FineWeb-Edu (ingles); el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera pobre.
- Ventana de contexto de solo 512 tokens, insuficiente para la mayoria de aplicaciones conversacionales o de analisis de documentos.
- Riesgo elevado de alucinacion por su tamano reducido y por la ausencia de fases de RLHF/DPO.
- Sesgos heredados de FineWeb-Edu (contenido educativo filtrado, predominantemente en ingles y con posibles sesgos de dominio).
- El checkpoint esta en formato Megatron-LM, no en transformers; requiere conversion y validacion antes de usarse en produccion.
- El repositorio incluye `optimizer.pt` (3,3 GB en total), lo que aumenta el espacio en disco respecto a un checkpoint de solo inferencia.
- Licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint experimental sin garantias, no se recomienda su despliegue en produccion sin evaluacion previa.
- No hay informacion sobre cuantizaciones oficiales ni sobre calidad tras cuantizar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adrianrob/qwen3-200m-adamw
- Repositorio de entrenamiento (evon-megatron): https://github.com/team-approx-bayes/evon-megatron
- Tokenizer utilizado (cosmo2): https://huggingface.co/HuggingFaceTB/cosmo2-tokenizer
- Dataset de entrenamiento (FineWeb-Edu): https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Megatron-LM: https://github.com/NVIDIA/Megatron-LM
