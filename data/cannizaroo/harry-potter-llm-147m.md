# cannizaroo/harry-potter-llm-147m

## Resumen

Harry Potter LLM (147M) es un modelo de lenguaje de tipo decoder-only con arquitectura estilo Llama-3, entrenado desde cero por el usuario cannizaroo sobre la infraestructura de Modal con GPUs H100. El modelo cuenta con aproximadamente 147,1 millones de parametros y un tokenizador propio de tipo Byte-Level BPE con un vocabulario de 16.384 tokens, disenado especificamente para el dominio de Harry Potter.

El entrenamiento combino datos generales de FineWeb-Edu con conocimiento especifico del dominio de Harry Potter, seguido de una fase de cooldown sobre el dominio y un ajuste fino supervisado (SFT). El resultado es un modelo pequeno orientado a la generacion de texto en ingles dentro de ese dominio concreto, con una ventana de contexto de 1024 tokens.

Su relevancia radica en que es un ejemplo reproducible de entrenamiento from-scratch de un transformer moderno (con GQA, RoPE, RMSNorm y SwiGLU) en un presupuesto reducido, util como referencia para quienes quieran replicar el pipeline o adaptarlo a otros dominios cerrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer estilo Llama-3 |
| Parametros totales | ~147,1 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (repo de 1,2 GB; no se especifican safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo sigue el diseno de un transformer decoder-only al estilo Llama-3 con dimension de modelo de 768, 18 capas, 12 cabezas de atencion y 4 cabezas KV mediante Grouped-Query Attention (GQA), con dimension oculta de 2560 en el bloque SwiGLU. Emplea pre-normalizacion con RMSNorm (epsilon 1e-6 en float32) y embeddings posicionales rotatorios RoPE con theta de 10000,0. El tokenizador es un Byte-Level BPE propio de 16.384 tokens (`hp_tokenizer.json`).

El entrenamiento se realizo desde cero en Modal con GPUs H100, usando una mezcla de FineWeb-Edu y conocimiento del dominio de Harry Potter, seguido de una fase de cooldown sobre el dominio y un ajuste fino supervisado (SFT). No se indica el numero total de tokens de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO, ni la composicion exacta del dataset. Las perdidas de validacion reportadas son 2,794 en la fase de pre-entrenamiento sobre el dominio (`hp_val`) y 1,121 tras SFT (`sft_val`).

## Capacidades

- Generacion de texto en ingles, orientada al dominio de Harry Potter (personajes, tramas, vocabulario propio de la saga).
- Capacidad generica de modelado de lenguaje heredada del pre-entrenamiento con FineWeb-Edu, aunque limitada por el tamano del modelo.
- Ajuste conversacional basico mediante SFT.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso estructurado.
- Capacidades multilingues limitadas al ingles (idioma declarado: `en`).
- No se documenta modo de razonamiento extendido (thinking), vision, audio ni otras modalidades.

## Casos de uso

- Generacion creativa en el universo Harry Potter: continuacion de escenas, dialogos entre personajes o fan-fiction breve. El modelo esta ajustado en SFT y entrenado con cooldown sobre el dominio, lo que le permite producir texto estilisticamente coherente dentro de esa tematica.
- Chatbot tematico de demostracion: gracias al ajuste fino supervisado puede mantener conversaciones cortas en ingles sobre la saga, adecuado para entornos educativos o de ocio con recursos muy limitados.
- Prototipado rapido de pipelines de entrenamiento from-scratch: el repositorio (1,2 GB) y el codigo de inferencia incluido sirven como plantilla reproducible para quienes quieran clonar el proceso con otros datasets de dominio.
- Investigacion sobre eficiencia en modelos pequenos: con 147 M de parametros y GQA, es un caso de estudio util para analizar el impacto del cooldown por dominio y del SFT en modelos de baja escala.
- Generacion de preguntas y respuestas fuera de linea: puede desplegarse en entornos sin conexion o con hardware modesto para responder consultas simples sobre la saga.
- Base para experimentos de adaptacion de dominio (LoRA, fine-tuning adicional): su tamano reducido permite iterar rapidamente sobre un dataset especializado distinto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni comparativas). Unicamente constan las perdidas de validacion:

| Metrica | Valor |
|---|---|
| Perdida de validacion pre-entrenamiento dominio HP (`hp_val`) | 2,7943 |
| Perdida de validacion tras SFT (`sft_val`) | 1,1215 |

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,6 GB solo de pesos, mas overhead de activaciones; en fp16/bf16 alrededor de 0,3 GB.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU con llama.cpp (si se convierte a GGUF, aunque no se distribuye en ese formato).
- GPUs de centro de datos (A100, H100) innecesarias para inferencia; se usaron H100 para el entrenamiento.
- Opciones de despliegue: el repositorio incluye `inference.py` basado en `torch`, `tokenizers` y `huggingface_hub`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; seria necesario convertir los pesos a esos formatos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Harry Potter LLM (147M) | ~147,1 M | 1024 | Solo perdidas de validacion HP | Apache 2.0 | Hugging Face (repo propio) |
| GPT-2 (small) | 124 M | 1024 | Benchmarks publicos estandar | MIT | Hugging Face |
| SmolLM-135M | 135 M | 2048 | Benchmarks publicos estandar | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 0,5 B | 32K | Benchmarks publicos estandar | Apache 2.0 | Hugging Face |

La comparativa de rendimiento directo no es posible porque el modelo solo reporta perdidas internas; los alternativos son modelos de proposito general con evaluaciones publicas estandar.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan analisis de sesgo; al estar entrenado sobre FineWeb-Edu y contenido de Harry Potter, puede reproducir sesgos presentes en ambas fuentes.
- Riesgo de alucinacion elevado: con 147 M de parametros y un contexto de 1024 tokens, la coherencia factual sobre la saga y sobre conocimiento general sera limitada.
- Limitacion de idioma: solo ingles.
- Limitacion de contexto: 1024 tokens restringen conversaciones largas y documentos extensos.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; conviene revisar las implicaciones de usar contenido derivado del universo Harry Potter, cuyos derechos pertenecen a sus titulares.
- Uso en produccion: no recomendado para tareas criticas; el modelo es experimental y con 0 descargas y 0 likes en el momento de la ficha.
- No se especifica el formato de pesos ni un script de conversion a GGUF; habria que verificar antes de integrarlo en stacks de inferencia optimizados.

## Enlaces

- Hugging Face: https://huggingface.co/cannizaroo/harry-potter-llm-147m
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
