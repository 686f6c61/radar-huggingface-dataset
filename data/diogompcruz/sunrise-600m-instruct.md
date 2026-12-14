# Diogompcruz/sunrise-600m-instruct

## Resumen

Sunrise 600M Instruct es un modelo de lenguaje de 604 millones de parametros, ajustado por instrucciones (SFT) a partir de Sunrise 600M, un modelo base preentrenado desde cero por Diogo Cruz, un estudiante en Portugal. El modelo esta disenado para conversacion, ayuda al estudio y desarrollo de codigo y videojuegos, con especial enfasis en portugues europeo (pt-PT) e ingles. Se distribuye con licencia CC BY-SA 3.0 y codigo PyTorch personalizado.

Arquitectura decoder-only estilo LLaMA con 22 capas, d_model de 1536, FFN de 4096, RMSNorm, SwiGLU, RoPE (theta 10.000), grouped-query attention (12 cabezas de consulta / 4 de clave-valor) y embeddings atados. La longitud de contexto es de 2048 tokens y el tokenizador es un BPE a nivel de byte con vocabulario de 32.768 entradas.

El modelo es experimental y esta etiquetado como tal por el autor: es pequeno y comete errores, incluidos inventos de hechos y codigo incorrecto. Su relevancia radica en ser un ejemplo de modelo pequeno entrenado desde cero con recursos gratuitos (Kaggle y Google Colab TPUs) y ajustado en 2x NVIDIA T4, orientado a un idioma con poca representacion en modelos abiertos como el portugues europeo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only Transformer estilo LLaMA (RMSNorm, SwiGLU, RoPE theta 10.000, GQA 12 query / 4 KV, embeddings atados, sin biases) |
| Parametros totales | 604.048.896 (~604M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16) |
| Idiomas soportados | Portugues (pt-PT preferido) e ingles |
| Licencia | CC BY-SA 3.0 |
| Formato de pesos | safetensors (fp16) con codigo PyTorch personalizado (`sunrise_model.py`) |
| Capas / anchura | 22 capas, d_model 1536, FFN 4096 |
| Tokenizador | BPE a nivel de byte, vocab 32.768; tokens especiales `<\|endoftext\|>` (0), `<\|pad\|>` (1), `<\|im_start\|>` (2), `<\|im_end\|>` (3) |
| Formato de chat | ChatML |
| Desarrollador | Diogo Cruz (Portugal) |

## Arquitectura y entrenamiento

El modelo base Sunrise 600M fue preentrenado desde cero en computo gratuito (Kaggle y Google Colab TPUs) con una arquitectura decoder-only estilo LLaMA: RMSNorm, activacion SwiGLU, RoPE con theta 10.000, grouped-query attention con 12 cabezas de consulta y 4 de clave-valor, embeddings atados y ausencia de biases. Consta de 22 capas con d_model de 1536 y FFN de 4096, y usa un tokenizador BPE a nivel de byte con vocabulario de 32.768.

El ajuste por instrucciones se realizo mediante SFT sobre el checkpoint base, usando una mezcla de datasets que incluye datos en portugues (PT-Culture_Data, SAUDADE-SFT), conversacion general (databricks-dolly-15k, OpenAssistant/oasst2, smoltalk2, aya_dataset), matematicas (gsm8k, hendrycks_math), seguridad e instrucciones de NVIDIA (Nemotron-SFT-Safety-v2, Nemotron-Instruction-Following-Chat-v1), veracidad (truthful_qa) y datos especificos de desarrollo de videojuegos y codigo (godot-gdscript-dataset, luau_corpus, RobloxQA-v1.0, godot-gamedev-instruct, commitpackft). El entrenamiento de ajuste se ejecuto en Kaggle con 2x NVIDIA T4. El autor indica que se usaron herramientas de IA para preparar datos, ejecutar el entrenamiento y evaluar respuestas. No se especifica el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno en portugues (pt-PT) e ingles.
- Ayuda al estudio y explicaciones didacticas.
- Generacion de codigo, con enfasis en GDScript (Godot) y Luau (Roblox).
- Razonamiento matematico basico, entrenado con gsm8k y hendrycks_math.
- Seguimiento de instrucciones y conversacion (SFT sobre dolly, oasst2, smoltalk2, Nemotron-Instruction-Following).
- Formato de chat ChatML con tokens especiales de sistema, usuario y asistente.
- Capacidades multilingues limitadas a portugues e ingles.
- No se documenta soporte de tool calling ni function calling.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Asistente conversacional en portugues europeo: el modelo puede mantener conversaciones multi-turno en pt-PT con un contexto de 2048 tokens, adecuado para consultas cotidianas y ayuda al estudio.
- Ayuda al estudio y explicaciones: puede explicar conceptos de programacion (por ejemplo, que es un ciclo for en Python) y responder preguntas educativas en portugues o ingles.
- Desarrollo de videojuegos en Godot: entrenado con godot-gdscript-dataset y godot-gamedev-instruct, puede generar y explicar fragmentos de GDScript para prototipos.
- Desarrollo en Roblox/Luau: entrenado con luau_corpus y RobloxQA-v1.0, puede asistir en la escritura de scripts Luau y responder dudas sobre la plataforma.
- Generacion de codigo general: con commitpackft en el entrenamiento, puede proponer fragmentos de codigo y parches sencillos, siempre con revision humana.
- Prototipado y experimentacion educativa: por su tamano (604M) y licencia abierta, sirve para experimentar con ajuste fino, evaluacion de modelos pequenos y despliegue en hardware modesto.
- Traduccion y redaccion basica portugues-ingles: puede asistir en tareas sencillas de redaccion y traduccion entre ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,2 GB solo para los pesos (604M parametros x 2 bytes), mas memoria para activaciones y cache KV; en la practica, unos 2-3 GB en fp16.
- GPU recomendadas: el autor entreno el ajuste en 2x NVIDIA T4; para inferencia basta una GPU consumer con al menos 4 GB de VRAM.
- Cabe en GPU consumer: si, en tarjetas como GTX 1650 (4 GB), RTX 3050, RTX 3060 o superiores.
- Opciones de despliegue: al usar codigo PyTorch personalizado (`sunrise_model.py`), no carga con `transformers.AutoModel`; es necesario cargar los pesos con `safetensors` y el codigo incluido. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Sunrise 600M Instruct | 604M | 2048 | pt, en | CC BY-SA 3.0 | Codigo PyTorch personalizado, no compatible con AutoModel |
| Qwen2.5-0.5B-Instruct | 494M | 32.768 | multilingue | Apache 2.0 | Compatible con transformers, amplio soporte de herramientas |
| SmolLM2-360M-Instruct | 362M | 8192 | principalmente en | Apache 2.0 | Compatible con transformers, orientado a ingles |
| TinyLlama-1.1B-Chat | 1,1B | 2048 | en (y otros) | Apache 2.0 | Mayor tamano, ecosistema amplio |

La comparativa se basa en caracteristicas publicas de modelos de tamano similar; no se dispone de resultados de benchmarks de Sunrise 600M Instruct para comparar rendimiento.

## Limitaciones y advertencias

- Modelo experimental: el autor advierte que comete muchos errores, inventa hechos y escribe codigo incorrecto; no debe usarse para decisiones importantes.
- Riesgo de alucinacion elevado por su tamano reducido (604M) y su entrenamiento limitado.
- Contexto corto de 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo soporta portugues e ingles; no es multilingue.
- Licencia CC BY-SA 3.0: permite uso comercial pero exige atribucion y compartir derivados bajo la misma licencia (copyleft).
- No carga con `transformers.AutoModel`; requiere codigo personalizado, lo que complica la integracion en pipelines estandar.
- No se documenta soporte de tool calling, agentes ni modo thinking.
- Entrenado con recursos gratuitos y con ayuda de herramientas de IA, sin detalles publicados sobre volumen de datos ni proceso de RLHF/DPO.
- Sesgos conocidos: no documentados explicitamente, pero previsiblemente heredados de los datasets de SFT utilizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Diogompcruz/sunrise-600m-instruct
- Modelo base: https://huggingface.co/Diogompcruz/sunrise-600m-ckpt
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
- Dataset PT-Culture_Data: https://huggingface.co/datasets/amalia-llm/PT-Culture_Data
- Dataset SAUDADE-SFT: https://huggingface.co/datasets/amalia-llm/SAUDADE-SFT
- Dataset databricks-dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Dataset gsm8k: https://huggingface.co/datasets/openai/gsm8k
- Dataset hendrycks_math: https://huggingface.co/datasets/EleutherAI/hendrycks_math
- Dataset oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Dataset smoltalk2: https://huggingface.co/datasets/HuggingFaceTB/smoltalk2
- Dataset Nemotron-SFT-Safety-v2: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Safety-v2
- Dataset Nemotron-Instruction-Following-Chat-v1: https://huggingface.co/datasets/nvidia/Nemotron-Instruction-Following-Chat-v1
- Dataset truthful_qa: https://huggingface.co/datasets/truthfulqa/truthful_qa
- Dataset aya_dataset: https://huggingface.co/datasets/CohereForAI/aya_dataset
- Dataset godot-gdscript-dataset: https://huggingface.co/datasets/wallstoneai/godot-gdscript-dataset
- Dataset luau_corpus: https://huggingface.co/datasets/Roblox/luau_corpus
- Dataset RobloxQA-v1.0: https://huggingface.co/datasets/TorpedoSoftware/RobloxQA-v1.0
- Dataset godot-gamedev-instruct: https://huggingface.co/datasets/0xRavenBlack/godot-gamedev-instruct
- Dataset commitpackft: https://huggingface.co/datasets/bigcode/commitpackft
