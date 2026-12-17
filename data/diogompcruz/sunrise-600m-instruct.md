# Diogompcruz/sunrise-600m-instruct

## Resumen

Sunrise 600M Instruct es la version ajustada por instrucciones del modelo Sunrise 600M, un transformer decoder-only de 604 millones de parametros entrenado desde cero por Diogo Cruz, un estudiante en Portugal. El modelo esta disenado para conversar y seguir instrucciones en portugues (con preferencia por la variante europea, pt-PT) y en ingles, con enfasis en asistencia de estudio, generacion de codigo y desarrollo de videojuegos (Godot/GDScript y Roblox/Luau).

La arquitectura sigue el esquema LLaMA (RMSNorm, SwiGLU, RoPE y grouped-query attention) con 22 capas, una dimension de modelo de 1536 y una ventana de contexto de 2048 tokens. El entrenamiento se realizo con recursos gratuitos (TPUs de Kaggle y Google Colab para el preentrenamiento, y 2x NVIDIA T4 en Kaggle para el SFT), lo que lo convierte en un ejemplo accesible de modelo entrenado desde cero fuera de los grandes laboratorios.

Su relevancia radica en ser un modelo pequeno y abierto orientado al portugues europeo, un idioma con escasa representacion en modelos de codigo abierto de este tamano, y en usar una arquitectura y codigo de inferencia propios (no compatible con `transformers.AutoModel`) que sirven como material didactico para entender el ciclo completo de entrenamiento e inferencia de un LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo LLaMA (RMSNorm, SwiGLU, RoPE theta 10.000, grouped-query attention, embeddings atados, sin biases) |
| Parametros totales | 604.048.896 (~604M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | Portugues (pt-PT preferido) e ingles |
| Licencia | CC BY-SA 3.0 |
| Formato de pesos | safetensors (fp16, `model.safetensors`), codigo PyTorch propio (`sunrise_model.py`) |

Datos adicionales: 22 capas, `d_model` 1536, FFN 4096, 12 cabezas de atencion de consulta y 4 cabezas KV. Tokenizer BPE a nivel de byte con vocabulario de 32.768 tokens y tokens especiales `<|endoftext|>` (0), `<|pad|>` (1), `<|im_start|>` (2) e `<|im_end|>` (3). Formato de chat ChatML. Tamano del repositorio: 1.2 GB.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con 22 capas, dimension de modelo 1536 y capa feed-forward de 4096, que emplea RMSNorm, activacion SwiGLU, embeddings posicionales rotatorios (RoPE con theta 10.000), grouped-query attention (12 cabezas de consulta y 4 cabezas KV) y embeddings de entrada/salida atados. No utiliza biases. El tokenizer es un BPE a nivel de byte con vocabulario de 32.768 tokens y formato de conversacion ChatML.

El preentrenamiento se realizo desde cero sobre computo gratuito (TPUs de Kaggle y Google Colab) y el ajuste por instrucciones (SFT) sobre 2x NVIDIA T4 en Kaggle. El autor indica que se usaron herramientas de IA para preparar datos, ejecutar el entrenamiento y evaluar respuestas. Los datasets de SFT listados en la model card incluyen `amalia-llm/PT-Culture_Data`, `amalia-llm/SAUDADE-SFT`, `databricks/databricks-dolly-15k`, `openai/gsm8k`, `EleutherAI/hendrycks_math`, `OpenAssistant/oasst2`, `HuggingFaceTB/smoltalk2`, `nvidia/Nemotron-SFT-Safety-v2`, `nvidia/Nemotron-Instruction-Following-Chat-v1`, `truthfulqa/truthful_qa`, `CohereForAI/aya_dataset`, `wallstoneai/godot-gdscript-dataset`, `Roblox/luau_corpus`, `TorpedoSoftware/RobloxQA-v1.0`, `0xRavenBlack/godot-gamedev-instruct` y `bigcode/commitpackft`. No se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset de preentrenamiento ni si se aplico RLHF o DPO.

Una innovacion destacable es el uso de codigo de inferencia propio: el modelo no carga con `transformers.AutoModel`/`AutoModelForCausalLM` y requiere `sunrise_model.py` junto con la libreria `tokenizers` para la tokenizacion.

## Capacidades

- Generacion de texto conversacional en portugues (pt-PT) e ingles con formato ChatML.
- Seguimiento de instrucciones y asistencia de estudio.
- Generacion y explicacion de codigo, con enfasis en GDScript (Godot) y Luau (Roblox) gracias a los datasets de SFT especificos.
- Razonamiento matematico basico, alineado con los datos de GSM8K y Hendrycks Math incluidos en el SFT.
- Capacidad de seguir un prompt de sistema y turnos multi-turno dentro de la ventana de 2048 tokens.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistencia de estudio en portugues europeo: el modelo puede explicar conceptos y resolver dudas en pt-PT, aprovechando su entrenamiento con datos de cultura portuguesa y conversacion en ese idioma.
- Tutoria de programacion en Godot/GDScript: puede generar y explicar scripts de GDScript para prototipos de videojuegos, apoyandose en los datasets de Godot incluidos en el SFT.
- Soporte de scripting en Roblox/Luau: util para generar fragmentos de codigo Luau y responder preguntas sobre la plataforma Roblox, gracias a `Roblox/luau_corpus` y `RobloxQA-v1.0`.
- Chat conversacional ligero en local: con 604M de parametros en fp16 (aproximadamente 1,2 GB de pesos) puede ejecutarse en GPU de consumo o incluso en CPU para prototipos y demos.
- Generacion de codigo general: al haberse ajustado con `bigcode/commitpackft`, puede asistir en tareas basicas de autocompletado y explicacion de codigo.
- Proyecto educativo de referencia: sirve para estudiar el ciclo completo de preentrenamiento, SFT, tokenizacion y decodificacion con codigo PyTorch propio, sin depender de `transformers`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una seccion de evaluacion, pero no se han proporcionado cifras concretas de MMLU, HumanEval, GSM8K u otros benchmarks en los datos disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,2 GB para los pesos, mas memoria para el contexto (hasta 2048 tokens) y overhead de ejecucion; en la practica cabe en GPUs con 4 GB o mas.
- GPU recomendadas: el autor entreno el SFT en 2x NVIDIA T4; para inferencia basta una T4, una RTX 3060 o cualquier GPU consumer con 4-6 GB de VRAM. Tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con al menos 4 GB de VRAM.
- Opciones de despliegue: no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el despliegue previsto es con PyTorch y el archivo `sunrise_model.py` incluido en el repositorio, junto con `tokenizers` y `safetensors`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| Sunrise 600M Instruct | 604M | 2048 | pt-PT, en | CC BY-SA 3.0 | Codigo PyTorch propio |
| SmolLM2-360M-Instruct | ~360M | no disponible en esta ficha | en (principalmente) | no disponible en esta ficha | `transformers` |
| Qwen2.5-0.5B-Instruct | ~500M | no disponible en esta ficha | multilingue | no disponible en esta ficha | `transformers` |
| TinyLlama-1.1B-Chat | ~1,1B | no disponible en esta ficha | en | no disponible en esta ficha | `transformers` |

Nota: los datos de los modelos comparables no provienen de la informacion proporcionada en esta busqueda y se indican como referencia general; conviene verificarlos en sus respectivas model cards. Sunrise 600M Instruct destaca por su enfoque en portugues europeo y por su arquitectura y codigo propios, pero carece de integracion con el ecosistema `transformers` y de benchmarks publicados.

## Limitaciones y advertencias

- Modelo experimental: el propio autor advierte que es pequeno y comete muchos errores; puede inventar hechos y escribir codigo incorrecto.
- Riesgo de alucinacion elevado, agravado por el tamano reducido (604M) y la falta de benchmarks publicados.
- Ventana de contexto limitada a 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Soporte linguistico restringido a portugues (pt-PT) e ingles; no se garantiza calidad en otras variantes del portugues ni en otros idiomas.
- Licencia CC BY-SA 3.0: permite uso comercial pero exige atribucion y compartir derivados bajo la misma licencia (copyleft), lo que puede ser restrictivo para productos propietarios.
- No compatible con `transformers.AutoModel`: requiere cargar el codigo propio `sunrise_model.py`, lo que complica la integracion con pipelines estandar y herramientas de despliegue.
- No se documentan cuantizaciones ni soporte en motores de inferencia optimizados (vLLM, llama.cpp, Ollama, TGI).
- No se documenta el numero de tokens de entrenamiento ni la composicion del dataset de preentrenamiento, lo que dificulta evaluar sesgos y cobertura.
- El autor indica que se usaron herramientas de IA para preparar datos, entrenar y evaluar, lo que anade incertidumbre sobre la calidad de la evaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Diogompcruz/sunrise-600m-instruct
- Modelo base (checkpoint): https://huggingface.co/Diogompcruz/sunrise-600m-ckpt
- Modelo base sin filtros de seguridad (para fine-tuning): https://huggingface.co/Diogompcruz/sunrise-600m-base
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
