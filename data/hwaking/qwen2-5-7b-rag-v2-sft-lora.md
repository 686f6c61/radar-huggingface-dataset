# hwaking/qwen2.5-7b-rag-v2-sft-lora

## Resumen

hwaking/qwen2.5-7b-rag-v2-sft-lora es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen/Qwen2.5-7B-Instruct. Lo publica el usuario hwaking en Hugging Face y su proposito declarado es el ajuste supervisado (SFT) orientado a tareas de generacion aumentada por recuperacion (RAG), segun el nombre del dataset de entrenamiento citado en la model card: gtht_rag_sft_v2. El repositorio contiene unicamente los pesos del adaptador (0,2 GB), no el modelo completo, por lo que requiere cargar el modelo base de 7 mil millones de parametros para su uso.

El modelo hereda del base la arquitectura transformer decoder-only de Qwen2.5, con una ventana de contexto nativa de 32.768 tokens (ampliable hasta 131.072 mediante YaRN en la familia Qwen2.5), y se distribuye bajo la licencia "other" indicada por el autor, que remite a las condiciones del modelo base Qwen2.5.

La relevancia de esta ficha es limitada: se trata de un adaptador de nicho con muy pocas descargas (13) y sin documentacion tecnica sustantiva. La model card esta generada automaticamente por el Trainer y deja la mayoria de secciones como "More information needed". No se han publicado resultados de benchmarks ni detalles sobre la composicion del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-7B-Instruct) con adaptador LoRA |
| Parametros totales | 7B en el modelo base; el adaptador LoRA ocupa 0,2 GB en el repositorio |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base (ampliable con YaRN); no especificado para el adaptador |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | other (remite a las condiciones del modelo base Qwen2.5) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen2.5-7B-Instruct, un transformer decoder-only con atencion por causalidad estandar, RoPE y sesgo de atencion QKV. El adaptador es un LoRA gestionado con PEFT 0.18.1 y entrenado con LLaMA-Factory, segun las etiquetas del repositorio. El entrenamiento se realizo sobre el dataset gtht_rag_sft_v2 (no documentado publicamente en la informacion disponible).

Los hiperparametros declarados en la model card son: learning rate 2e-05, batch size de entrenamiento 2 con acumulacion de gradientes de 8 (batch efectivo 16), optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-08, scheduler coseno con warmup del 10%, 1,5 epocas y semilla 42. El entorno de entrenamiento fue PyTorch 2.14.1+cu130, Transformers 4.57.1, Datasets 4.0.0 y Tokenizers 0.22.2. No se detalla el rango del LoRA, el alpha, los modulos objetivo ni el numero de tokens de entrenamiento.

## Capacidades

- Generacion de texto conversacional y de respuesta a preguntas, heredadas del modelo base Qwen2.5-7B-Instruct.
- Orientacion declarada a RAG: el adaptador se entrena sobre un dataset de SFT cuyo nombre sugiere respuestas fundamentadas en contexto recuperado, aunque no hay documentacion que lo confirme.
- Razonamiento y matematicas basicas: capacidades del base Qwen2.5-7B-Instruct, no verificadas tras el ajuste.
- Generacion de codigo: capacidad del base, no evaluada en el adaptador.
- Soporte de tool calling y function calling: el base lo soporta; no se especifica si el adaptador lo conserva.
- Capacidades multilingues: el base soporta varios idiomas; el adaptador no declara idiomas.
- No se declaran capacidades especiales adicionales (vision, audio, thinking mode).

## Casos de uso

- Respuesta a preguntas sobre documentacion interna: el adaptador puede emplearse en un pipeline RAG que recupere fragmentos de un corpus y los pase como contexto al modelo, aprovechando el ajuste SFT sobre datos de tipo RAG.
- Asistentes de atencion al cliente con base de conocimiento: integrado con un retriever vectorial, el modelo puede generar respuestas ancladas en articulos de ayuda, con la ventana de 32.768 tokens del base para incluir varios fragmentos.
- Generacion de resumenes de documentos largos: el contexto nativo del base permite procesar actas, contratos o informes extensos en una sola pasada.
- Extraccion de informacion estructurada de textos: el modelo puede transformar fragmentos recuperados en campos JSON o tablas, util en pipelines de ingestión de datos.
- Prototipado rapido de asistentes conversacionales: al ser un adaptador ligero (0,2 GB), se puede servir junto al base con vLLM o TGI y comparar el comportamiento frente al base sin ajuste.
- Investigacion sobre SFT y LoRA: util como referencia para reproducir el flujo de LLaMA-Factory con hiperparametros documentados y evaluar el impacto del ajuste en tareas de grounding.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index del autor declara el nombre gtht-rag-grounded-sft-lora pero con la lista de resultados vacia.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base en FP16: aproximadamente 14-16 GB solo para pesos, mas cache KV; en la practica se recomienda 24 GB o mas.
- En cuantizacion de 8 bits: en torno a 8-10 GB de VRAM; en 4 bits (GGUF/AWQ/GPTQ): en torno a 5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100 para servicio de alta concurrencia; RTX 4090 (24 GB) para FP16 en una sola GPU; RTX 3090/4080 para cuantizacion 8 o 4 bits.
- Cabe en GPU de consumo: si, con cuantizacion 4 u 8 bits en GPUs de 8-24 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere fusionar el adaptador y convertir a GGUF), Ollama (previo merge) y transformers + PEFT para cargar el adaptador directamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hwaking/qwen2.5-7b-rag-v2-sft-lora | 7B (base) + LoRA | 32.768 (base) | Adaptador LoRA sobre Qwen2.5-7B-Instruct | other | Hugging Face, 13 descargas |
| Qwen/Qwen2.5-7B-Instruct | 7B | 32.768 (ampliable a 131.072 con YaRN) | Modelo completo | Apache 2.0 (Qwen2.5) | Hugging Face, ampliamente usado |
| Mistral-7B-Instruct-v0.3 | 7B | 32.768 | Modelo completo | Apache 2.0 | Hugging Face |
| Llama-3.1-8B-Instruct | 8B | 128.000 | Modelo completo | Llama 3.1 Community License | Hugging Face |

No hay datos de rendimiento publicados para el adaptador que permitan una comparacion cuantitativa con estas alternativas.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: la model card esta autogenerada y deja sin responder descripcion, usos previstos, datos de evaluacion y composicion del dataset.
- Sin benchmarks: no hay evidencia publicada de mejora frente al modelo base en tareas RAG.
- Licencia "other": las condiciones reales remiten a la licencia del modelo base Qwen2.5; conviene revisarlas antes de uso comercial.
- Riesgo de alucinacion: inherente a los modelos generativos; el ajuste SFT no garantiza fidelidad al contexto recuperado sin una evaluacion especifica.
- Idiomas no declarados: no se especifica si el adaptador conserva el multilingüismo del base.
- Dataset de entrenamiento no documentado: se desconoce su tamano, procedencia y posibles sesgos, lo que impide evaluar riesgos de contaminacion o sobreajuste.
- Baja adopcion (13 descargas, 0 likes): sin validacion por parte de la comunidad.
- Requiere cargar el modelo base de 7B, por lo que el coste de despliegue es el del modelo completo, no el del adaptador.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/hwaking/qwen2.5-7b-rag-v2-sft-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- LLaMA-Factory: https://github.com/hiyouga/LLaMA-Factory
- PEFT: https://github.com/huggingface/peft
