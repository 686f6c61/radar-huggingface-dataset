# ChopinMaster8888/Hydra-1.1

## Resumen

Hydra-1.1 es un modelo de lenguaje causal de 360 millones de parametros desarrollado por ChopinMaster8888 y publicado en Hugging Face bajo licencia Apache 2.0. Se construye sobre `HuggingFaceTB/SmolLM2-360M` y se especializa en dos tareas concretas: razonamiento matematico paso a paso con formato Chain-of-Thought y respuesta a preguntas de ciencia de opcion multiple. El modelo esta pensado para entornos con recursos muy limitados (CPU, movil, edge), donde un modelo de 360M de parametros es la unica opcion viable.

La propuesta tecnica se apoya en un pipeline de entrenamiento en dos etapas: primero un ajuste supervisado (SFT) con ejemplos curados de `OpenThoughts-114k`, y despues un ajuste fino con Rejection Sampling Fine-Tuning (RFT) sobre trazas verificadas de `GSM8K` combinado con alineamiento para preguntas de ciencia de `ARC-Challenge`, `ARC-Easy` y `SciQ`. El modelo emplea formato ChatML con delimitadores estructurados de razonamiento y respuestas finales encerradas en `\boxed{}`.

Es relevante ahora porque demuestra que es posible obtener capacidades de razonamiento estructurado en un modelo de menos de 400M de parametros mediante tecnicas de destilacion y RFT, sin necesidad de arquitecturas MoE ni de modelos de decenas de miles de millones de parametros. Su tamano de repositorio de 1,4 GB y sus 361.824.960 parametros lo hacen desplegable en hardware muy modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (derivado de SmolLM2-360M) |
| Parametros totales | 361.824.960 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (segun la model card, no se recomienda superar este limite) |
| Tipos de cuantizacion | 4-bit y 8-bit (GGUF / AWQ, mencionados como opciones de post-entrenamiento) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Hydra-1.1 es un transformer causal de 360M de parametros basado en `HuggingFaceTB/SmolLM2-360M`. No emplea arquitecturas hibridas ni MoE: es un modelo denso convencional. El entrenamiento se realizo en dos etapas usando exclusivamente splits de `train` para evitar contaminacion con los conjuntos de test.

La primera etapa (Base Reasoning SFT) utilizo 3.243 ejemplos filtrados por curriculum de `open-thoughts/OpenThoughts-114k`, con longitudes entre 256 y 2.048 tokens. La segunda etapa (Multi-Task RFT + Science MCQ) combino Rejection Sampling Fine-Tuning sobre trazas de razonamiento autodestiladas de `openai/gsm8k` (split de train), filtradas mediante rejection sampling, junto con alineamiento para preguntas de ciencia de opcion multiple de `ARC-Challenge`, `ARC-Easy` y `SciQ`. El formato de entrenamiento usa ChatML (`<|im_start|>`, `<|im_end|>`) y delimitadores estructurados de razonamiento (`<|begin_of_thought|>`, `<|end_of_thought|>`, `<|begin_of_solution|>`, `<|end_of_solution|>`) con la respuesta final envuelta en `\boxed{}`. Para las preguntas de ciencia se entrena con el formato `Question: ... \nA. ... \nAnswer:`.

## Capacidades

- Generacion de texto y razonamiento paso a paso con formato Chain-of-Thought estructurado mediante delimitadores de pensamiento y solucion.
- Resolucion de problemas aritmeticos y algebraicos de nivel escolar (entrenado sobre GSM8K y mencionado para MATH-500).
- Respuesta a preguntas de ciencia y sentido comun de opcion multiple en formato zero-shot (ARC-Challenge, ARC-Easy, SciQ).
- Salida de respuesta final programaticamente extraible mediante `\boxed{}`.
- Soporte de inferencia en CPU, edge y movil por su tamano reducido.
- Capacidad de post-entrenamiento adicional con DPO, GRPO/RLVR o cuantizacion a 4-bit/8-bit.
- No dispone de soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de pensamiento nativo (las etiquetas de razonamiento son delimitadores de texto, no etiquetas think nativas).
- Multilingue: no disponible; solo ingles.

## Casos de uso

- Tutoria de matematicas escolares en dispositivos de bajo coste: el modelo genera explicaciones paso a paso en formato estructurado y devuelve la respuesta en `\boxed{}`, lo que permite extraerla programaticamente en una aplicacion educativa que corra en CPU o movil.
- Evaluacion de opcion multiple en entornos educativos: con el formato `Question: ... \nAnswer:` el modelo responde preguntas de ciencia de nivel escolar, util para generar bancos de preguntas o para autoevaluacion offline.
- Prototipado rapido de pipelines de razonamiento: al ser un modelo de 360M con salida estructurada, sirve como banco de pruebas para validar prompts, parsers de `\boxed{}` y estrategias de majority voting (`maj@8`) antes de escalar a modelos mayores.
- Despliegue en edge o movil: aplicaciones de asistencia matematica offline donde no hay conectividad ni GPU, con cuantizacion a 4-bit o 8-bit para reducir el consumo de memoria.
- Generacion de datos sinteticos de razonamiento: el modelo puede producir trazas de pensamiento etiquetadas que se usen como datos de entrenamiento para modelos mayores o para destilar conocimiento en dominios acotados.
- Investigacion en tecnicas de RFT y alineamiento: el pipeline documentado (SFT + RFT + MCQ alignment) sirve como referencia reproducible para estudiar como pequeñas cantidades de datos curados afectan a modelos de 360M.
- Clasificacion zero-shot de preguntas de ciencia: mediante scoring de log-likelihood sobre las opciones, el modelo puede usarse como clasificador ligero en tareas de opcion multiple.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| GSM8K | pass@1 | 0,12 (12 %) |
| ARC Challenge | acc_norm | 0,45 (45 %) |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. Los valores anteriores proceden del `model-index` de la model card y estan marcados como `verified: false`.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en fp16 (361M parametros x 2 bytes), alrededor de 0,35 GB en 8-bit y unos 0,18 GB en 4-bit, mas overhead de activaciones y KV cache.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en GPUs de datacenter (A100, H100) aunque estas estan sobredimensionadas para el modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (libreria nativa), text-generation-inference (TGI, segun los tags), llama.cpp y Ollama mediante conversion a GGUF, y vLLM para despliegue con batching.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Hydra-1.1 | 361,8M | 2.048 | Apache 2.0 | Especializado en CoT matematico y MCQ de ciencia |
| SmolLM2-360M | 360M | no disponible | Apache 2.0 | Modelo base sobre el que se construye Hydra-1.1; proposito general |
| Qwen2.5-0.5B | 500M | no disponible | Apache 2.0 | Modelo generalista de tamano similar, sin especializacion en CoT |
| Llama-3.2-1B | 1.000M | no disponible | Llama 3.2 Community License | Mayor tamano y capacidades generales, licencia mas restrictiva |

La comparativa se limita a datos de parametros y licencia porque no se dispone de resultados de benchmarks de los modelos alternativos en la informacion proporcionada. Hydra-1.1 se diferencia de SmolLM2-360M por el post-entrenamiento especifico en razonamiento y ciencia, y de Qwen2.5-0.5B por su enfoque acotado a dos tareas concretas.

## Limitaciones y advertencias

- Capacidad limitada por el tamano: con 360M de parametros puede cometer errores aritmeticos en calculos de varios digitos y tiene dificultades con geometria o calculo de nivel avanzado.
- Sensibilidad al formato de prompt: requiere ChatML con delimitadores de pensamiento para matematicas y el formato `Question: ... \nAnswer:` para opcion multiple; fuera de estos formatos el rendimiento puede degradarse.
- Contexto maximo de 2.048 tokens; no se recomienda superar ese limite.
- Solo ingles; no hay soporte multilingue.
- Riesgo de alucinacion en consultas factuales de dominio abierto, ya que el modelo no tiene conocimiento amplio del mundo.
- Sesgos heredados de SmolLM2-360M y de los datasets de entrenamiento (OpenThoughts-114k, GSM8K, AI2 ARC, SciQ).
- No apto para decisiones de alto riesgo en ambitos medico, legal, financiero o de seguridad.
- Los benchmarks declarados (GSM8K pass@1 = 0,12; ARC Challenge acc_norm = 0,45) no estan verificados y el rendimiento en GSM8K es bajo.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion y las licencias de los datasets subyacentes.

## Enlaces

- Hugging Face: https://huggingface.co/ChopinMaster8888/Hydra-1.1
- Repositorio mencionado en la model card: https://huggingface.co
- Dataset OpenThoughts-114k: https://huggingface.co/datasets/open-thoughts/OpenThoughts-114k
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset AI2 ARC: https://huggingface.co/datasets/allenai/ai2_arc
- Dataset SciQ: https://huggingface.co/datasets/allenai/sciq
- Modelo base SmolLM2-360M: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
