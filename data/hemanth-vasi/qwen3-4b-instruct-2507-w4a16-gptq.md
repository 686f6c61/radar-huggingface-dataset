# Hemanth-Vasi/Qwen3-4B-Instruct-2507-W4A16-GPTQ

## Resumen
Qwen3-4B-Instruct-2507-W4A16-GPTQ es una version cuantizada en 4 bits (pesos de 4 bits, activaciones de 16 bits) del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, publicada por el usuario Hemanth-Vasi en Hugging Face. La cuantizacion se ha realizado con llm-compressor mediante GPTQModifier en formato compressed-tensors, pensada para inferencia rapida y de bajo consumo de memoria con vLLM.

El modelo base es un transformer denso de 4.000 millones de parametros en BF16, orientado a generacion de texto conversacional e instrucciones. La version cuantizada reduce el tamano de pesos de aproximadamente 7,6 GiB a unos 2,5 GiB, lo que facilita su despliegue en GPUs de consumo y en entornos con VRAM limitada.

Su relevancia radica en que permite ejecutar un modelo de la familia Qwen3 en hardware modesto manteniendo el formato de pesos compatible con vLLM y con la libreria transformers, aunque el autor no ha publicado todavia resultados de evaluacion de la version cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 4.000 millones (segun model card del autor) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (el ejemplo de vLLM usa --max-model-len 4096) |
| Tipos de cuantizacion | W4A16 GPTQ (pesos 4 bits, activaciones 16 bits), formato compressed-tensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento
El modelo base Qwen3-4B-Instruct-2507 es un transformer denso de 36 capas con 252 proyecciones lineales, segun los detalles de cuantizacion de la model card. La cuantizacion W4A16 se aplico con GPTQModifier de llm-compressor sobre todas las capas Linear, dejando lm_head y los embeddings atados en precision completa (BF16). El conjunto de calibracion fue HuggingFaceH4/ultrachat_200k (split train_sft, 256 muestras barajadas en formato chat, max_seq_length=2048).

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas del modelo base en la informacion proporcionada.

## Capacidades
- Generacion de texto conversacional e instrucciones en formato chat.
- Razonamiento y resolucion de problemas matematicos (el baseline BF16 obtiene 0,91 en gsm8k 5-shot).
- Generacion de codigo y respuesta a preguntas de conocimiento general (arc_challenge 0-shot acc 0,57 en baseline BF16).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso
- Asistente conversacional en produccion: el modelo puede gestionar dialogos multi-turno en formato chat gracias a su entrenamiento de instrucciones, con un consumo de VRAM reducido al estar cuantizado en W4A16.
- Despliegue en GPU de consumo: al ocupar unos 2,5 GiB en pesos, puede ejecutarse en GPUs como RTX 3060, RTX 4060 o RTX 4090, permitiendo prototipado local de aplicaciones de IA generativa.
- Servicio de inferencia con vLLM: el formato compressed-tensors es compatible directamente con vLLM, lo que permite servir el modelo con batching continuo y throughput elevado en entornos de produccion.
- Resolucion de problemas matematicos basicos: el baseline BF16 alcanza 0,91 en gsm8k 5-shot, por lo que es adecuado para tareas de aritmetica y razonamiento numerico de complejidad media.
- Generacion de respuestas a preguntas de conocimiento general: con un 0,57 de acc en arc_challenge 0-shot, puede emplearse en sistemas de QA de dominio general.
- Integracion en pipelines de transformers: al cargarse con la libreria transformers, puede integrarse en aplicaciones Python existentes sin cambios de infraestructura.
- Evaluacion comparativa de cuantizacion: sirve como referencia para medir el impacto de W4A16 GPTQ frente al baseline BF16 en tareas como gsm8k y arc_challenge.

## Benchmarks y rendimiento

| Benchmark | Metrica | BF16 baseline | W4A16 (GPTQ) |
|---|---|---|---|
| gsm8k (5-shot) | exact_match (strict) | 0,91 | TBD |
| gsm8k (5-shot) | exact_match (flexible) | 0,89 | TBD |
| arc_challenge (0-shot) | acc | 0,57 | TBD |
| arc_challenge (0-shot) | acc_norm | 0,53 | TBD |

Los resultados de la version cuantizada no estan publicados (TBD en la model card). Las evaluaciones del baseline se realizaron con lm-eval y --limit 100.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 2,5 GiB solo en pesos; con overhead de activaciones y cache KV, se recomienda al menos 4-6 GiB de VRAM para contexto moderado.
- GPU recomendadas: cualquier GPU con al menos 6-8 GiB de VRAM; RTX 3060 12GB, RTX 4060 8GB, RTX 4070, RTX 4090, A100, H100.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4070 y superiores.
- Opciones de despliegue: vLLM (recomendado, con --max-model-len 4096 en el ejemplo), transformers; compatibilidad con llama.cpp, Ollama o TGI no disponible en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-W4A16-GPTQ | 4.000 M (W4A16) | no disponible | gsm8k 0,91 (baseline BF16); cuantizado TBD | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (BF16) | 4.000 M | no disponible | gsm8k 0,91; arc_challenge 0,57 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3-4B (AWQ, GGUF) | 4.000 M | no disponible | no disponible | Apache 2.0 | no disponible en la informacion |

La comparativa con alternativas de otros fabricantes (Llama 3.2 3B, Phi-3.5 mini, Gemma 2 2B) no se incluye por falta de datos en la informacion proporcionada.

## Limitaciones y advertencias
- No se han publicado resultados de evaluacion de la version cuantizada (TBD en gsm8k y arc_challenge), por lo que se desconoce la degradacion real respecto al baseline BF16.
- La cuantizacion W4A16 puede introducir perdida de precision en tareas sensibles, especialmente en razonamiento numerico y generacion de codigo.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni validacion comunitaria.
- Los idiomas soportados no estan documentados; no se puede garantizar un rendimiento multilingue adecuado.
- El contexto maximo no esta documentado; el ejemplo de vLLM sugiere 4096 tokens, pero no se confirma el limite real del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre el comportamiento del modelo cuantizado.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 4.000 millones de parametros; se recomienda validacion en aplicaciones criticas.
- Sesgos conocidos: no disponible en la informacion proporcionada.

## Enlaces
- Hugging Face: https://huggingface.co/Hemanth-Vasi/Qwen3-4B-Instruct-2507-W4A16-GPTQ
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- llm-compressor: https://github.com/vllm-project/llm-compressor
- Dataset de calibracion: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
