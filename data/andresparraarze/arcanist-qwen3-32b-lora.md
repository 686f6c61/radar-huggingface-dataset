# andresparraarze/Arcanist-Qwen3-32B-LoRA

## Resumen

Arcanist-Qwen3-32B-LoRA es un adaptador LoRA de PEFT desarrollado por Andres Parra Arze que especializa el modelo base Qwen3-32B en ingenieria de hardware, concretamente en el flujo de trabajo EDA con KiCad: captura de esquematicos, diseno de PCB, huellas y simbolos, verificacion ERC/DRC, listas de materiales (BOM), scripting en Python para KiCad y generacion de salidas de fabricacion (Gerber, taladro, pick-and-place). El adaptador se entrena sobre una cuantizacion de 4 bits del base (unsloth/Qwen3-32B-bnb-4bit) con el dataset bilingue Ailiance-fr/mascarade-kicad-dataset.

El repositorio contiene unicamente el adaptador (2,1 GB en bf16), no los pesos completos del modelo. El autor publica ademas una version GGUF Q4_K_M de 19,8 GB y una distribucion en Ollama para inferencia local directa. Con rango LoRA 64 sobre todas las proyecciones de atencion y MLP, el adaptador anade aproximadamente 32,8B de parametros base mas los pesos LoRA incrementales.

Su relevancia radica en que cubre un nicho poco atendido por los LLM generalistas: la asistencia tecnica verificable en diseno electronico y EDA, con capacidad de emitir ficheros KiCad en formato S-expression valido y de seguir estandares IPC. Es un caso de uso de fine-tuning de bajo coste (QLoRA) sobre un modelo de 32B para una vertical de ingenieria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (base Qwen3-32B) + adaptador LoRA |
| Parametros totales | 32,8B en el modelo base; adaptador LoRA de rango 64 sobre todas las proyecciones de atencion y MLP |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado con secuencias de 4.096 tokens; el base soporta 32.768 de forma nativa |
| Tipos de cuantizacion | LoRA en bf16 (PEFT); base entrenado contra bnb-4bit; GGUF Q4_K_M publicado aparte |
| Idiomas soportados | Ingles y frances (dataset de entrenamiento bilingue FR/EN) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | PEFT/safetensors (adaptador); GGUF Q4_K_M en el repo hermano; Ollama |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 aplicado sobre todas las proyecciones de atencion y MLP del Qwen3-32B, un transformer causal decoder-only de 32,8B de parametros. El adaptador se entrena con QLoRA (base cuantizado en 4 bits mediante bitsandbytes, segun el repositorio unsloth/Qwen3-32B-bnb-4bit) usando la libreria Unsloth. El entrenamiento se realizo sobre el dataset Ailiance-fr/mascarade-kicad-dataset, de caracter bilingue frances/ingles y centrado en el dominio KiCad y EDA.

La longitud de secuencia usada en entrenamiento es de 4.096 tokens, inferior a los 32.768 que soporta el base de forma nativa, lo que implica que el adaptador esta optimizado para intercambios de contexto medio. El adaptador se distribuye en formato PEFT para su uso con Transformers, vLLM (servido multi-LoRA) y para continuar el fine-tuning. El autor publica tambien una version GGUF Q4_K_M y una entrada en Ollama para inferencia local sin necesidad de montar el stack de PEFT.

## Capacidades

- Generacion de texto tecnico en el dominio de ingenieria de hardware y electronica.
- Asistencia en captura de esquematicos y diseno de PCB en KiCad.
- Creacion y edicion de huellas (footprints) y simbolos de componentes.
- Razonamiento sobre verificacion electrica (ERC) y de reglas de diseno (DRC).
- Generacion de listas de materiales (BOM) y salidas de fabricacion: Gerber, taladro y pick-and-place.
- Generacion de scripting en Python para KiCad.
- Emision de ficheros KiCad en formato S-expression valido.
- Seguimiento de estandares IPC en las recomendaciones de diseno.
- Conversacion multi-turno en ingles y frances.
- Soporte de modo de razonamiento del base Qwen3 (etiquetas think), desactivable en la llamada de generacion (`enable_thinking=False`).
- Integracion con Transformers, PEFT, Unsloth, vLLM (multi-LoRA) y Ollama.
- No se documenta soporte de tool calling ni de capacidades de vision o audio en la informacion disponible.

## Casos de uso

- Revision de esquematicos y deteccion de errores ERC: el modelo puede analizar descripciones de conectividad y senalar problemas tipicos de verificacion electrica, aprovechando su especializacion en el flujo ERC/DRC de KiCad.
- Generacion de huellas y simbolos de componentes: a partir de una descripcion de encapsulado y patillaje, el modelo produce definiciones de footprint o symbol en S-expression para importar en KiCad.
- Automatizacion de scripting KiCad: el modelo escribe scripts en Python para tareas repetitivas como renombrado de redes, generacion de BOM o exportacion de salidas de fabricacion.
- Asistencia en diseno de PCB y reglas de diseno: guia sobre apilamiento de capas, anchos de pista, separaciones y cumplimiento de reglas DRC, con referencias a estandares IPC.
- Preparacion de paquetes de fabricacion: ayuda a generar y validar Gerber, ficheros de taladro y pick-and-place antes de enviar a fabricacion.
- Documentacion tecnica y BOM: redaccion de notas de diseno y listas de materiales a partir de componentes y parametros indicados por el usuario.
- Chat de soporte tecnico bilingue (EN/FR): atencion a dudas de ingenieros o tecnicos en ingles y frances dentro del dominio electronico.
- Servido multi-LoRA en produccion: al ser un adaptador PEFT, puede convivirse en vLLM junto al base Qwen3-32B y otros adaptadores, compartiendo el peso del modelo base entre varias especializaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento medido que aparece en la model card es de inferencia: aproximadamente 69 tokens/s con la version GGUF Q4_K_M a 8k de contexto sobre una RTX 5090.

## Requisitos de hardware

- Transformers con base en 4 bits + adaptador: aproximadamente 22 GB de VRAM mas la cache KV; requiere bitsandbytes.
- Transformers con base en bf16 + adaptador: aproximadamente 66 GB de VRAM mas cache KV; calidad maxima, requiere multi-GPU o una tarjeta de 80 GB.
- GGUF Q4_K_M (llama.cpp / Ollama): aproximadamente 20 GB a 8k de contexto.
- GPU recomendadas: A100 80 GB o H100 para bf16; RTX 5090 (24 GB) o similar para la version GGUF Q4_K_M; en consumer GPU de 24 GB cabe la cuantizacion Q4_K_M.
- Opciones de despliegue: Transformers + PEFT, Unsloth, vLLM con `--enable-lora` (servido multi-LoRA), llama.cpp, Ollama (`ollama run andresparraarze/arcanist`) y LM Studio.
- Throughput medido: aproximadamente 69 tokens/s con GGUF Q4_K_M a 8k de contexto en una RTX 5090. No se dispone de datos de latencia para las configuraciones en bf16 o 4 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arcanist-Qwen3-32B-LoRA | 32,8B base + LoRA r64 | 4.096 en entrenamiento; 32.768 nativo del base | KiCad / EDA / electronica | CC-BY-SA-4.0 | LoRA PEFT, GGUF Q4_K_M, Ollama |
| Qwen3-32B (base) | 32,8B | 32.768 | Generalista | Apache 2.0 (segun el base) | Hugging Face |
| Qwen3-32B-GGUF cuantizado | 32,8B | 32.768 | Generalista | Apache 2.0 (segun el base) | Hugging Face, Ollama |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de Arcanist frente a otros modelos especializados en EDA, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- El adaptador esta entrenado sobre secuencias de 4.096 tokens; usarlo con contextos mucho mayores puede degradar la calidad respecto al base.
- El dominio de especializacion es estrecho (KiCad/EDA) y el dataset de entrenamiento es bilingue FR/EN, por lo que el rendimiento en castellano no esta documentado.
- La licencia CC-BY-SA-4.0 es copyleft y exige atribucion y compartir igual; conviene revisar las implicaciones antes de uso comercial en productos derivados.
- Al ser un adaptador LoRA, requiere cargar el modelo base Qwen3-32B completo; no es un modelo autonomo.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad frente al base ni frente a modelos generalistas en tareas de EDA.
- Riesgo de alucinacion en detalles tecnicos concretos (valores de componentes, reglas IPC, sintaxis de ficheros KiCad): se recomienda validar las salidas en KiCad antes de usarlas en produccion.
- El modelo se entrena contra una cuantizacion de 4 bits del base; el comportamiento en bf16 completo puede diferir ligeramente.
- No se documenta soporte de tool calling ni de capacidades multimodales.

## Enlaces

- Repositorio LoRA en Hugging Face: https://huggingface.co/andresparraarze/Arcanist-Qwen3-32B-LoRA
- Version GGUF: https://huggingface.co/andresparraarze/Arcanist-Qwen3-32B-GGUF
- Ollama: https://ollama.com/andresparraarze/arcanist
- Modelo base Qwen3-32B: https://huggingface.co/Qwen/Qwen3-32B
- Base cuantizado usado en entrenamiento: https://huggingface.co/unsloth/Qwen3-32B-bnb-4bit
- Dataset de entrenamiento: https://huggingface.co/datasets/Ailiance-fr/mascarade-kicad-dataset
- Paper referenciado (arXiv 2505.09388): https://arxiv.org/abs/2505.09388
- Licencia: https://huggingface.co/andresparraarze/Arcanist-Qwen3-32B-LoRA/blob/main/LICENSE
