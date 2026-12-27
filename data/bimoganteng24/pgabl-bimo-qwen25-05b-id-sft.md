# BimoGanteng24/pgabl-bimo-qwen25-05b-id-sft

## Resumen

pgabl-bimo-qwen25-05b-id-sft es un ajuste fino (SFT) del modelo Qwen/Qwen2.5-0.5B realizado por Bimo Rahman Fauzan (bajo el usuario BimoGanteng24) como parte de un proyecto final PGABL. El modelo parte del checkpoint oficial de 0,5B parametros de Qwen2.5, que emplea una arquitectura transformer decoder-only con atencion por ventanas deslizantes y RoPE. Mediante QLoRA se ha especializado para generacion de texto conversacional en indonesio (codigo de idioma `id`) utilizando el conjunto de datos Ichsan2895/alpaca-gpt4-indonesian.

El contenido de la model card indica que el modelo esta pensado como componente generativo dentro de un sistema RAG (generacion aumentada por recuperacion), no como fuente unica de asesoramiento legal, y recomienda que cualquier referencia regulatoria se extraiga de documentos fuente oficiales. El ajuste se realizo con 800 pasos de optimizador y una perdida de validacion minima de 1.847306. La plantilla de conversacion utilizada es ChatML.

A pesar de su tamano reducido (494 millones de parametros efectivos), su relevancia practica radica en servir como demostracion reproducible de un pipeline SFT de bajo coste sobre un modelo base abierto de Qwen, ejecutable en GPU de consumo y orientado a un dominio linguistico especifico (indonesio). La licencia no esta declarada de forma explicita en la informacion disponible, lo que constituye una advertencia relevante para su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 (0,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-0.5B) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se puede cuantizar a GGUF/AWQ/Q8/Q4 via herramientas compatibles) |
| Idiomas soportados | indonesio (`id`), segun la model card |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-0.5B |
| Metodo de ajuste | QLoRA (SFT) |
| Pasos de optimizador | 800 |
| Perdida de validacion minima | 1.847306 |
| Plantilla de chat | ChatML |
| Tamano del repositorio | 1.0 GB |
| Dataset de entrenamiento | Ichsan2895/alpaca-gpt4-indonesian (CC BY-SA 4.0) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del checkpoint Qwen/Qwen2.5-0.5B: un transformer decoder-only con atencion multi-cabeza agrupada (GQA), normalizacion RMSNorm, Rotary Position Embeddings (RoPE) y bloques SwiGLU en el feed-forward. El contexto maximo nativo no se declara en la model card; segun la documentacion publica de Qwen2.5-0.5B, el modelo base soporta hasta 32.768 tokens, aunque esta ficha no confirma ese dato a partir de la informacion proporcionada.

El ajuste se realizo con QLoRA, es decir, cuantizacion en 4 bits del modelo base para el entrenamiento y adaptadores LoRA de bajo rango, lo que reduce sustancialmente los requisitos de memoria. Se empleo el dataset Ichsan2895/alpaca-gpt4-indonesian, conformado por instrucciones y respuestas generadas en indonesio a partir de plantillas tipo Alpaca. El procedimiento consistio en 800 pasos de optimizador (experimento A, segun la card) y se alcanzo una perdida de validacion minima de 1.847306. No se documenta el uso de RLHF, DPO ni tecnicas adicionales de alineamiento.

## Capacidades

- Generacion de texto conversacional en indonesio con formato ChatML.
- Instrucciones de tipo alpaca (algunos ejemplos de respuesta generica, reformulacion, resumen o generacion simple).
- Capacidad like de razonamiento basico y matematicas elementales heredada del modelo base Qwen2.5-0.5B, sin garantia de calidad tras el ajuste.
- No se declara soporte explicito de tool calling o function calling en la informacion proporcionada.
- No se declara soporte de agentes, multi-step reasoning, vision ni audio.
- Capacidades multilingues mas alla del indonesio no documentadas; el tag de idioma solo lista `id`.
- No se declara modo de pensamiento ni etiquetas think en la model card.

## Casos de uso

- Generacion conversacional de respuestas en indonesio: el modelo puede usarse como chatbot ligero en plataformas de atencion al cliente en indonesio, con la limitacion de su tamano reducido y la falta de evaluacion publicada.
- Componente generativo en un pipeline RAG en indonesio: tal y como indica la model card, el modelo esta disenado para producir respuestas grounded sobre documentos recuperados por un sistema RAG; el contexto deberia inyectarse en el prompt y la respuesta final validarse contra el documento fuente.
- Prototipado academico y docente: permite demostrar end-to-end un ajuste QLoRA sobre un modelo base Qwen2.5-0.5B con bajo coste de GPU, util en asignaturas de NLP o proyectos de final de grado.
- Clasificacion y resumen de texto en indonesio con prompts ChatML: util para tareas de triage de correos o tickets, siempre que se valide la calidad con un conjunto propio.
- Asistente FAQ sobre un corpus pequeno: mediante RAG o few-shot prompting, para responder preguntas frecuentes en indonesio sobre tematicas acotadas.
- Generacion de borradores y parafraseo en indonesio: como capa de generacion de bajo coste en entornos donde no se desea desplegar un modelo de mayor tamano.
- Evaluacion de tecnicas SFT/QLoRA y comparativa de checkpoints: el repositorio documenta hiperparametros (800 pasos, val_loss 1.847) que facilitan la reproducibilidad y la comparacion con otras variantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la perdida de validacion minima (1.847306) y el numero de pasos (800), sin metricas como MMLU, HumanEval, GSM8K ni evaluaciones de calidad en indonesio.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 1,0–1,2 GB de pesos (494M parametros) mas margen para el contexto y activaciones (aproximadamente 1,5–2,5 GB en total, dependiendo de la longitud del prompt).
- VRAM estimada con cuantizacion 4-bit (GPTQ/AWQ/GGUF Q4): aproximadamente 0,3–0,5 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650/1060 6GB, RTX 3050, RTX 3060, RTX 4070/4090) para inferencia; GPU de datacenter (A100, H100, L4) sobredimensionadas para este modelo salvo en despliegues con alto throughput.
- Cabe en GPU de consumo: si, ampliamente; incluso en CPU es viable para inferencia interactiva con llama.cpp/Ollama.
- Opciones de despliegue: transformers + PyTorch, vLLM, TGI, llama.cpp (tras conversion a GGUF), Ollama (via importacion de GGUF), Text Generation Inference de Hugging Face.
- Latencia y throughput: no disponibles; por el tamano del modelo y su arquitectura se esperan latencias de decenas de milisegundos por token en GPUs modernas, pero no hay mediciones publicadas.
- Entrenamiento adicional (continuar SFT con QLoRA): 4-bit + LoRA permite ajustar con aproximadamente 4–6 GB de VRAM en GPU de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BimoGanteng24/pgabl-bimo-qwen25-05b-id-sft | 0,494B | no disponible en la info (heredado Qwen2.5-0.5B) | val_loss 1.847 (sin benchmarks publicos) | no disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen2.5-0.5B | 0,49B | 32.768 (segun doc. publica de Qwen) | Modelo base con benchmarks publicados por Qwen | Apache 2.0 (segun Qwen) | Amplia (oficial) |
| Qwen/Qwen2.5-0.5B-Instruct | 0,49B | 32.768 (segun doc. publica de Qwen) | Ajuste instruct oficial, benchmarks publicados | Apache 2.0 (segun Qwen) | Amplia (oficial) |
| Modelos similares ajustados a indonesio (p.ej. Sahabat-AI, Llama/IndoBERT derivados) | 0,1B–9B | variable | no disponible para comparacion directa | variable | variable |

Nota: la comparativa con modelos de la misma categoria (SFT en indonesio de modelos ~0,5B) es limitada porque la informacion disponible solo identifica el modelo base y sus derivados instruct oficiales.

## Limitaciones y advertencias

- Licencia: la licencia no esta declarada en la informacion proporcionada. Antes de usar el modelo en produccion o distribuir derivados, es imprescindible consultar el repositorio y confirmar la licencia tanto del ajuste como del modelo base (Qwen/Qwen2.5-0.5B) y del dataset (Ichsan2895/alpaca-gpt4-indonesian, CC BY-SA 4.0).
- Sesgos y calidad: al tratarse de un ajuste sobre un dataset generado por GPT-4 en indonesio, el modelo puede reproducir sesgos del dataset y errores gramaticales o terminologicos del indonesio no cubiertos por el conjunto.
- Riesgo de alucinacion: elevado para un modelo de 0,5B; la model card advierte explicitamente que no debe usarse como fuente unica de asesoramiento legal y que las referencias regulatorias deben validarse contra documentos fuente.
- Limitacion de contexto e idioma: el contexto maximo no se documenta tras el ajuste; el idioma declarado es solo indonesio, sin garantia de buen rendimiento en castellano ni en otros idiomas.
- Uso en RAG: es el modo recomendado por el autor, pero requiere verificar que las respuestas generadas citen correctamente los documentos recuperados.
- Repositorio poco validado: 0 descargas, 0 likes y fecha de creacion reciente; no hay evaluacion externa ni benchmarks publicados, por lo que la fiabilidad en tareas agente/tool calling no es verificable.
- Compatibilidad: verificar que el tokenizer y el ChatML coincidan con el prompt del usuario; un formato incorrecto degrada drasticamente la calidad.
- Sin soporte declarado de tool calling ni function calling: no apto para flujos que dependan de llamadas a herramientas estructuradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BimoGanteng24/pgabl-bimo-qwen25-05b-id-sft
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset de entrenamiento: https://huggingface.co/datasets/Ichsan2895/alpaca-gpt4-indonesian
