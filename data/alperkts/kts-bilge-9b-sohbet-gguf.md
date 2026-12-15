# AlperKTS/KTS-Bilge-9B-Sohbet-GGUF

## Resumen

KTS-Bilge-9B-Sohbet-GGUF es la version cuantizada en formato GGUF del modelo conversacional KTS-Bilge-9B-Sohbet, un modelo de 9.000 millones de parametros orientado a chat en turco e ingles. Lo desarrolla el usuario independiente AlperKTS (KTS) como fine-tuning comunitario sobre el modelo base BILGEM-AI/Bilge-9B-base, desarrollado por TUBITAK BILGEM. No se trata de una publicacion oficial de TUBITAK ni cuenta con su certificacion, segun indica la propia model card.

El modelo esta disenado para conversacion multi-turno, generacion de texto en turco con fluidez y calidad de estilo, y resolucion de problemas matematicos y logicos. La version GGUF facilita su despliegue en entornos locales mediante llama.cpp, Ollama y LM Studio, con cuantizaciones calibradas especificamente para turco mediante imatrix (Q4_K_M y Q5_K_M) y embeddings/salida en Q8_0.

Su relevancia actual radica en que cubre un nicho poco atendido: modelos conversacionales de calidad en turco que pueden ejecutarse en GPU de consumo (8-12 GB de VRAM). El repositorio acumula 4.032 descargas y 4 likes en Hugging Face, con un tamano total de 55,6 GB que incluye multiples cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta qwen3 en la model card; detalles no disponibles) |
| Parametros totales | 9B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (valor usado en los ejemplos de despliegue) |
| Tipos de cuantizacion | Q4_K_M (5,56 GiB), Q5_K_M (6,34 GiB), Q8_0 (8,94 GiB), BF16 (16,83 GiB) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (etiqueta "other") |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card etiqueta el modelo con "qwen3", lo que sugiere una arquitectura basada en la familia Qwen3, aunque no se detallan capas, dimensiones ni mecanismos de atencion concretos. El modelo base es BILGEM-AI/Bilge-9B-base, sobre el que se aplico un proceso de ajuste supervisado (SFT) con QLoRA y posteriormente DPO (Direct Preference Optimization), segun las etiquetas del repositorio.

Los datasets empleados en el entrenamiento incluyen una mezcla de datos conversacionales e instructivos en turco e ingles: MarulAI/Marul-SFT-TR, cisimcik/turkish-chat-max-25k, serhatkagans/turkish-chat-sft-v3, AlicanKiraz0/Turkce-Atlas-Instruct, AlicanKiraz0/Turkish-SFT-Dataset-v1.0, TFLai/OpenOrca-tr-1-million-sharegpt, merve/turkish_instructions, Quardo/Turkish-Chat_GPT-4O, teknium/OpenHermes-2.5, malhajar/distilabel-intel-orca-dpo-pairs-tr, veripazari/Turkish-STEM-DPO-Dataset y HuggingFaceH4/ultrafeedback_binarized. No se especifica el numero total de tokens de entrenamiento ni la composicion exacta de la mezcla.

Las cuantizaciones Q4_K_M y Q5_K_M se generaron con imatrix calibrado para turco y con embeddings y capa de salida en Q8_0, una innovacion practica que preserva la calidad linguistica del turco en cuantizaciones agresivas. El formato de chat es ChatML.

## Capacidades

- Generacion de texto conversacional multi-turno en turco e ingles con estilo natural y control de formato.
- Razonamiento matematico y logico paso a paso, segun el prompt de sistema recomendado por el autor.
- Generacion de texto literario, poesia y traduccion con enfasis en fluidez en turco.
- Instrucciones y seguimiento de formatos mediante plantilla ChatML.
- Capacidad de pensamiento experimental disponible en la variante hermana KTS-Bilge-9B-Reasoning.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistentes conversacionales en turco: el modelo puede gestionar conversaciones multi-turno de hasta 8.192 tokens de contexto con un prompt de sistema que define tono y estilo, adecuado para chatbots de atencion al usuario en mercados turcohablantes.
- Generacion de contenido editorial en turco: redaccion de articulos, correos y textos de marketing con calidad de estilo, aprovechando el ajuste especifico en corpus turcos como OpenOrca-tr y Turkish-Chat_GPT-4O.
- Traduccion turco-ingles en entornos locales: al soportar ambos idiomas, puede emplearse en pipelines de traduccion sin conexion a servicios en la nube, ejecutandose con Ollama o llama.cpp.
- Tutoria educativa y resolucion de problemas STEM: el prompt de sistema recomendado enfatiza la verificacion de pasos en matematicas y logica, y el entrenamiento incluye Turkish-STEM-DPO-Dataset.
- Prototipado rapido en portatiles o estaciones con GPU de consumo: las cuantizaciones Q4_K_M y Q5_K_M caben en 8-12 GB de VRAM, permitiendo iterar sobre prompts sin infraestructura dedicada.
- Integracion en aplicaciones de escritorio con LM Studio: el modelo esta disponible en el buscador de LM Studio con parametros de muestreo predefinidos (temperature 0.6, top_p 0.9, top_k 20, min_p 0.05).
- Despliegue en servidor con vLLM: la variante BF16 (KTS-Bilge-9B-Sohbet) puede servirse con API compatible OpenAI para entornos de produccion con mayor capacidad de computo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta mediciones de rendimiento de inferencia en una RTX 3090 con contexto de 8K:

| Cuantizacion | Tamano | VRAM recomendada | Throughput RTX 3090 (8K ctx) | VRAM adicional |
|---|---:|---|---:|---:|
| Q4_K_M | 5,56 GiB | 8 GB | 111,7 tok/s | +6,5 GiB |
| Q5_K_M | 6,34 GiB | 8-12 GB | 97,7 tok/s | +7,3 GiB |
| Q8_0 | 8,94 GiB | 12 GB+ | 74,6 tok/s | +9,9 GiB |
| BF16 | 16,83 GiB | 20-24 GB | 41,2 tok/s | +17,2 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: 8 GB con Q4_K_M, 8-12 GB con Q5_K_M (recomendada), 12 GB o mas con Q8_0, 20-24 GB con BF16.
- GPU recomendadas: RTX 3090 (mediciones oficiales del autor), cualquier GPU consumer con 8 GB o mas de VRAM para cuantizaciones bajas, A100/H100 para despliegues BF16 en servidor.
- Cabe en GPU de consumo: si, desde 8 GB de VRAM con Q4_K_M.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio, vLLM (variante BF16), Transformers. Tambien existe un cuaderno de Google Colab enlazado en la model card.
- Latencia y throughput: 111,7 tok/s con Q4_K_M, 97,7 tok/s con Q5_K_M, 74,6 tok/s con Q8_0 y 41,2 tok/s con BF16 en una RTX 3090 con contexto de 8K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KTS-Bilge-9B-Sohbet-GGUF | 9B | 8K | tr, en | bilge-community-1.0 | GGUF en Hugging Face |
| KTS-Bilge-9B-Reasoning-GGUF | 9B | no disponible | tr, en | bilge-community-1.0 | GGUF en Hugging Face |
| BILGEM-AI/Bilge-9B-base | 9B | no disponible | tr, en | no disponible | Hugging Face |
| Modelos Qwen3 de 8-9B | 8-9B | no disponible | multilingue | Apache 2.0 (segun familia Qwen3) | Hugging Face |

La model card no proporciona datos comparativos con otros modelos turcos como Trendyol-LLM o Cosmos-LLM, por lo que la comparativa se limita a la familia KTS y al modelo base.

## Limitaciones y advertencias

- El modelo no es una publicacion oficial de TUBITAK ni de TUBITAK BILGEM; es un fine-tuning comunitario independiente sin certificacion ni aprobacion oficial.
- La licencia bilge-community-1.0 (etiqueta "other") puede imponer restricciones para uso comercial; es necesario consultar el archivo LICENSE antes de desplegarlo en produccion.
- El alcance linguistico se limita a turco e ingles; no hay garantias de calidad en otros idiomas.
- El contexto esta limitado a 8.192 tokens en los ejemplos de despliegue; no se documenta soporte de ventanas mayores.
- No se documenta soporte de tool calling, function calling ni capacidades de agente, lo que limita su uso en pipelines automatizados complejos.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan evaluar objetivamente su calidad frente a alternativas.
- Al ser un modelo de 9B, existe riesgo de alucinacion en tareas de conocimiento factual; el autor recomienda un prompt de sistema que enfatiza la verificacion de pasos en matematicas y logica.
- El recuento de parametros de 9B no esta verificado por Hugging Face; el tamano real de los pesos debe inferirse de los archivos GGUF.
- La model card esta redactada principalmente en turco, lo que puede dificultar su evaluacion a usuarios no turcohablantes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Sohbet-GGUF
- Modelo base de la variante BF16: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Sohbet
- Variante Reasoning: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning
- Variante Reasoning GGUF: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-GGUF
- Variante MLX 4-bit: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-8bit
- Variante FP8: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-FP8
- Variante NVFP4: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-NVFP4
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Cuaderno de Google Colab: https://colab.research.google.com/gist/alperktt/649751c48a6cc0fdede69793aeee65ad/KTS_Bilge_9B_Sohbet_Colab.ipynb
