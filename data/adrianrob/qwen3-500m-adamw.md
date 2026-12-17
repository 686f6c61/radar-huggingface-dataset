# adrianrob/qwen3-500m-adamw

## Resumen

Qwen3-500M (AdamW, 80 TPP, FineWeb-Edu 350BT) es un modelo de lenguaje de 522,3 millones de parametros con arquitectura Qwen3, publicado por el usuario adrianrob en Hugging Face. Se trata de un checkpoint de preentrenamiento experimental entrenado con el optimizador AdamW (implementacion `mcore_adam` de Megatron-LM) sobre el corpus FineWeb-Edu 350BT, con una longitud de secuencia de 512 tokens y un presupuesto de computo de 80 tokens por parametro (TPP), es decir, aproximadamente 41.800 millones de tokens vistos.

El modelo emplea un schedule de learning rate WSD (warmup-stable-decay) con una fraccion de decaimiento del 30%, un batch total de 2048, learning rate de 2.0e-3, beta2 de 0.9795 y weight decay de 0.024. El repositorio incluye el checkpoint crudo de Megatron-LM junto con el estado del optimizador (`optimizer.pt`), el estado de entrenamiento y los estados RNG por rank, lo que lo convierte en un artefacto orientado a reproducibilidad de experimentos de preentrenamiento mas que a despliegue directo en produccion.

Su relevancia es acotada: no es un modelo instructivo ni un lanzamiento oficial de Qwen, sino una referencia reproducible de un experimento de escalado a 500M con AdamW sobre datos educativos filtrados, util para investigadores que estudian dinámicas de entrenamiento, comparativas de optimizadores o curvas de loss a esa escala. El tokenizador utilizado es `HuggingFaceTB/cosmo2-tokenizer`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (preentrenamiento con Megatron-LM) |
| Parametros totales | 522.260.992 (522,3M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (solo safetensors en precision de entrenamiento) |
| Idiomas soportados | no disponible (entrenado sobre FineWeb-Edu, predominantemente ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint crudo Megatron-LM / llama-train) + optimizer.pt |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 en su variante densa de ~500M de parametros, entrenada con Megatron-LM mediante el flujo `llama-train`. El preentrenamiento se realizo con AdamW (`mcore_adam`) durante 80 tokens por parametro sobre FineWeb-Edu 350BT, un dataset de contenido web educativo filtrado. La configuracion de entrenamiento incluye `total_batch_size=2048`, `sequence_length=512`, `lr=2.0e-3`, `beta2=0.9795`, `weight_decay=0.024` y un schedule WSD con fraccion de decaimiento del 30%.

No se documenta en la informacion disponible el uso de RLHF, DPO ni ninguna fase de ajuste por instrucciones o alineamiento. Tampoco se mencionan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o mecanismos hibridos. El repositorio conserva el estado completo del optimizador y los estados RNG por rank, lo que permite reanudar o reproducir el entrenamiento.

## Capacidades

- Generacion de texto autoregresiva basica a partir de un modelo de lenguaje preentrenado.
- Modelado de lenguaje y calculo de perplejidad/loss sobre texto en dominio educativo en ingles.
- Evaluacion zero-shot y few-shot mediante NLL de opciones (formato MARS-M).
- No dispone de ajuste por instrucciones, por lo que no es fiable como asistente conversacional sin fine-tuning posterior.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declaran idiomas soportados).
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Investigacion sobre optimizadores: el checkpoint permite comparar AdamW frente a otras alternativas (Muon, Lion, etc.) a la misma escala de 500M y mismo presupuesto de 80 TPP, gracias a que se conserva el estado del optimizador y del entrenamiento.
- Reproducibilidad de experimentos de escalado: al incluir `training_state.json` y `rng_state_rank*.json`, se puede reanudar el entrenamiento o verificar curvas de loss en condiciones identicas.
- Analisis de curvas de aprendizaje en FineWeb-Edu: util para estudiar como evoluciona la loss de validacion (2.5565 a 80 TPP) en funcion de tokens vistos y del schedule WSD.
- Base para fine-tuning supervisado (SFT): al ser un checkpoint de preentrenamiento limpio de 522M, es un punto de partida economico para experimentos de SFT en tareas concretas con GPUs de gama media.
- Evaluacion de tecnicas de tokenizacion: al usar `HuggingFaceTB/cosmo2-tokenizer`, sirve para medir el impacto de ese tokenizador en modelos de ~500M.
- Benchmarking de infraestructura de entrenamiento: el checkpoint y su configuracion (batch 2048, seq 512, Megatron-LM) sirven como referencia para validar pipelines de entrenamiento distribuido a pequena escala.
- Estudio de sesgos y calidad de datos educativos: permite analizar que tipo de conocimiento adquiere un modelo de 500M tras 80 TPP sobre FineWeb-Edu.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---:|
| FineWeb-Edu Validation Loss (T80) | 2.5565 |
| MARS-M 8-Task Two-Shot Macro Accuracy | 51,94% |
| MARS-M 6-Task Normalized Accuracy | 59,55% |
| MARS-M 8-Task Mean Choice NLL | 4.1366 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. No hay comparativas publicadas frente a modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,1 GB solo para pesos (522M x 2 bytes), mas overhead de activaciones y KV cache; en la practica, entre 1,5 y 3 GB segun longitud de contexto y batch.
- VRAM estimada en cuantizacion int8: alrededor de 0,6 GB para pesos; en int4, aproximadamente 0,3 GB (aunque no se distribuyen cuantizaciones oficiales).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente, incluidas RTX 3060, RTX 4060, RTX 4090; tambien cabe en GPUs de datacenter como A100 o H100 sin aprovechar su capacidad.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: al ser un checkpoint crudo de Megatron-LM, requiere conversion previa a formato Hugging Face (transformers) o GGUF para usar con llama.cpp u Ollama. vLLM y TGI son viables tras la conversion a safetensors compatibles con transformers. No se documenta soporte directo en ninguna de estas herramientas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, en una RTX 4090 se esperaria un throughput alto (cientos de tokens por segundo en batch 1), pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| adrianrob/qwen3-500m-adamw | 522,3M | 512 (entrenamiento) | apache-2.0 | Hugging Face (checkpoint crudo) | Solo preentrenamiento, sin SFT |
| Qwen3-0.6B (oficial) | ~600M | hasta 32K (segun variante) | apache-2.0 | Hugging Face, ampliamente soportado | Modelo oficial con versiones base e instruct |
| SmolLM2-360M | ~360M | 8K | apache-2.0 | Hugging Face | Preentrenado en corpus mayor y con SFT disponible |
| Pythia-410M | ~410M | 2K | apache-2.0 | Hugging Face | Referencia clasica de preentrenamiento abierto |

La comparativa se basa en caracteristicas publicas conocidas de esos modelos; no hay resultados de benchmarks comparativos directos en la informacion disponible para este checkpoint.

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento sin ajuste por instrucciones: no responde de forma fiable a prompts conversacionales ni sigue instrucciones.
- Entrenado exclusivamente sobre FineWeb-Edu (predominantemente ingles); el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera pobre.
- Ventana de contexto de 512 tokens en entrenamiento, muy inferior a la de modelos actuales; el rendimiento mas alla de esa longitud no esta garantizado.
- Presupuesto de computo limitado (80 TPP, ~41.800M tokens), por debajo de lo habitual en modelos de referencia de ese tamano, lo que implica mayor perplejidad y menor calidad que alternativas como Qwen3-0.6B o SmolLM2.
- Riesgo de alucinacion y de reproducir sesgos presentes en FineWeb-Edu; no se han publicado evaluaciones de seguridad ni de sesgo.
- El repositorio contiene el estado del optimizador (`optimizer.pt`) y estados RNG, lo que infla el tamano del repo a 7,3 GB y puede no ser necesario para inferencia.
- Requiere conversion desde el formato crudo de Megatron-LM antes de poder cargarse con transformers, llama.cpp, vLLM u Ollama; no se documenta el procedimiento de conversion.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de SFT y de evaluaciones de calidad hace desaconsejable su uso directo en produccion.
- El numero de descargas (37) y likes (0) sugiere que es un artefacto experimental sin validacion comunitaria significativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adrianrob/qwen3-500m-adamw
- Tokenizador utilizado: https://huggingface.co/HuggingFaceTB/cosmo2-tokenizer
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Megatron-LM (repositorio de entrenamiento): https://github.com/NVIDIA/Megatron-LM
- No se han encontrado papers, blogs, demos ni repositorios adicionales asociados a este modelo en la informacion disponible.
