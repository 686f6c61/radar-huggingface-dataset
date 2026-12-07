# artorialabs/MiniIndo-1B-A100M-MoE

## Resumen
MiniIndo-1B-A100M-MoE es un modelo de lenguaje de tipo Mixture-of-Experts desarrollado por artorialabs (Riel Augustus) orientado al indonesio. Se construye mediante sparse upcycling a partir de Qwen/Qwen2.5-0.5B-Instruct, expandiendo un modelo denso de 0,5B en una arquitectura MoE con 1.012,49M de parametros totales y solo 120,67M activos por token (11,92%). Incorpora un vocabulario BPE de 20.000 tokens centrado en indonesio y conserva la arquitectura Qwen2MoeForCausalLM para compatibilidad directa con llama.cpp.

El modelo resuelve el problema de obtener un asistente conversacional en indonesio de bajo coste computacional: al activar solo el 11,92% de los parametros por token, la inferencia es mas barata que la de un denso equivalente de 1B. Su entrenamiento combina destilacion KL desde Qwen2.5-1.5B-Instruct, SFT sobre 30.455 conversaciones indonesias de IndoLEM y datos de chat de WhatsApp, con un mecanismo de abtencion calibrada mediante la etiqueta ESKALASI_CLOUD.

Es relevante ahora porque demuestra el sparse upcycling como via para localizar modelos pequenos a idiomas de bajos recursos con un coste de entrenamiento modesto (2x T4), y porque su adaptacion de routing sin normalizacion (norm_topk_prob=false) garantiza equivalencia matematica con la implementacion qwen2moe de llama.cpp, lo que facilita el despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2MoeForCausalLM (transformer MoE con shared expert) |
| Parametros totales | 1.012.487.040 (1,01B) |
| Parametros activos | 120,67M (11,92%) |
| Longitud de contexto | 4096 tokens (rope_theta=1.000.000) |
| Tipos de cuantizacion | FP16 (repo principal), FP8 E4M3 blockwise 128x128, GGUF F16/Q8_0/Q6_K/Q5_K_M/Q4_K_M/Q3_K_M |
| Idiomas soportados | Indonesio (id), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16); GGUF en repo hermano |

## Arquitectura y entrenamiento
La arquitectura es un transformer MoE de 24 capas con hidden size 896, atencion GQA con 14 cabezas Q y 2 cabezas KV, 38 expertos enrutados con top-2 y moe_intermediate_size=384, mas un experto compartido con intermediate_size=128. El vocabulario es de 20.000 tokens con embeddings atados (17,92M parametros, 1,77% del total). El enrutamiento usa norm_topk_prob=false para paridad matematica con llama.cpp.

El entrenamiento se estructura en cuatro fases: (1) sparse upcycling clonando atencion, RMSNorm y subconjuntos de embeddings de 20.000 tokens desde Qwen2.5-0.5B-Instruct en 38 expertos enrutados escalonados y 1 experto compartido de norma alta; (2) Stage 1A y 1B de KL healing con FSDP FULL_SHARD sobre 2x T4, destilando los top-64 logits de Qwen2.5-1.5B-Instruct (seq=512 durante 650 pasos, luego seq=1024 durante 120 pasos, aux_coef=0,02); (3) Stage 2 de SFT sobre IndoLEM V4 con 30.455 conversaciones indonesias de IndoMMLU, IndoCulture, indo_story_cloze e IndoCareer, mas QA de WhatsApp saneado y disparadores de abtencion ESKALASI_CLOUD; (4) adaptacion de routing sin normalizacion con escalado de pesos del router 5,0x, 220 pasos de KL healing y 998 pasos de SFT (ce=1,6668, aux=0,0402).

## Capacidades
- Generacion de texto conversacional en indonesio, con registro informal y formal.
- Extraccion y resumen de informacion a partir de contexto en chat (in-context chat extraction).
- Dialogo multi-turno en indonesio casual.
- Abtencion calibrada: emite la etiqueta ESKALASI_CLOUD cuando no dispone de contexto suficiente, delegando a un servicio externo.
- Comprension de ingles como idioma secundario.
- Soporte de plantilla de chat estilo Qwen (apply_chat_template).
- Compatibilidad con tooling de llama.cpp y transformers.
- No dispone de vision, audio ni modo de razonamiento explicito.

## Casos de uso
- Atencion al cliente en indonesio: gestiona conversaciones multi-turno con 4096 tokens de contexto, suficiente para hilos de soporte tipicos, y usa ESKALASI_CLOUD para escalar a agentes humanos o a un modelo mayor cuando la consulta excede su conocimiento.
- Resumen de chats de mensajeria: extrae puntos clave de conversaciones de WhatsApp o grupos de trabajo en indonesio, tarea para la que fue especificamente entrenado con datos de QA de WhatsApp.
- Clasificacion y triaje de tickets: al ser un modelo pequeno con solo 120,67M parametros activos, puede desplegarse en CPU o GPU de gama baja para preclasificar consultas antes de enrutarlas.
- Asistente local en dispositivos con recursos limitados: la cuantizacion GGUF Q4_K_M permite ejecucion en portatiles consumer con llama.cpp u Ollama, manteniendo el idioma indonesio.
- Generacion de respuestas en entornos de bajo coste: su bajo numero de parametros activos reduce el coste por token frente a modelos densos de tamano similar, adecuado para volumen alto de peticiones cortas.
- Prototipado de aplicaciones de PLN en indonesio: sirve como baseline para experimentos de investigacion sobre MoE y localizacion linguistica, con licencia Apache 2.0 permisiva.
- Filtrado y moderacion de contenido en indonesio: puede clasificar mensajes y detectar cuando se requiere intervencion humana mediante la etiqueta de abtencion.

## Benchmarks y rendimiento

| Checkpoint | Dead Expert Slots | Norm Router Entropy | IndoMMLU Cloze (n=499) | IndoMMLU Instruct (n=249) | IndoCulture Cloze (n=240) | IndoCulture Instruct (n=240) | IndoStoryCloze (n=1135) |
|---|---|---|---|---|---|---|---|
| Stage-0 Init | 718/912 (78,7%) | 0,365 | 23,2% | 23,3% | 33,8% | 30,0% | 51,5% |
| Final FP16 | 117/912 (12,8%) | 0,820 | 26,1% | 26,5% | 25,0% | 28,8% | 50,7% |
| FP8 E4M3 | no disponible | no disponible | 26,3% | no disponible | 26,2% | no disponible | 50,7% |

Los items de holdout (n=500 IndoMMLU, n=240 IndoCulture, n=1135 IndoStoryCloze) se excluyeron estrictamente del entrenamiento. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en FP16: aproximadamente 2 GB para los pesos (1,01B parametros a 2 bytes), mas overhead de activaciones y KV cache.
- VRAM estimada en FP8 E4M3: aproximadamente 1 GB para pesos.
- VRAM estimada en GGUF Q4_K_M: aproximadamente 0,6-0,7 GB para pesos.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (RTX 3050, RTX 4060, GTX 1660) para FP16; T4 o superior para despliegue en servidor. El entrenamiento se realizo sobre 2x T4.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas con 4 GB o mas, e incluso en CPU via llama.cpp.
- Opciones de despliegue: transformers, llama.cpp (paridad nativa con qwen2moe), Ollama, vLLM y TGI mediante el formato safetensors; GGUF para llama.cpp y derivados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el bajo numero de parametros activos (120,67M) sugiere throughput alto en hardware modesto.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|---|
| MiniIndo-1B-A100M-MoE | 1,01B | 120,67M | 4096 | Apache 2.0 | id, en | Hugging Face (FP16, FP8, GGUF) |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | 0,5B (denso) | 32.768 | Apache 2.0 | multilingue | Hugging Face |
| Qwen2.5-1.5B-Instruct (profesor) | 1,5B | 1,5B (denso) | 32.768 | Apache 2.0 | multilingue | Hugging Face |

Frente a su base densa Qwen2.5-0.5B-Instruct, MiniIndo duplica los parametros totales pero activa solo 120,67M por token, y esta especializado en indonesio con un vocabulario reducido de 20.000 tokens. Frente al profesor Qwen2.5-1.5B-Instruct, activa menos de una decima parte de parametros por token. No se dispone de benchmarks comparativos directos con estos modelos en la informacion proporcionada.

## Limitaciones y advertencias
- Rendimiento academico limitado: los resultados en IndoMMLU se mantienen cerca del baseline (~26% en 5 opciones), por lo que no es fiable para recall factual sin contexto externo.
- Aritmetica multi-paso y trivia mundial: el autor advierte que el rendimiento es cercano al baseline; no usar sin contexto externo.
- Cada experto entrega actualizaciones sobre solo el 5,26% de los tokens bajo el presupuesto de SFT de una sola epoca, lo que limita el aprendizaje profundo por experto.
- Sesgos conocidos: no documentados explicitamente en la model card; el entrenamiento con chats de WhatsApp puede introducir sesgos de registro informal y de dominio.
- Riesgo de alucinacion: alto en preguntas factuales abiertas, dado el bajo rendimiento en IndoMMLU y la ausencia de datos de preentrenamiento masivos.
- Limitacion de contexto: 4096 tokens, inferior a los 32.768 de los modelos Qwen2.5 de origen.
- Limitacion de idioma: optimizado para indonesio; el rendimiento en ingles y otros idiomas es secundario y no evaluado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre idoneidad en produccion.
- Cero descargas y cero likes en el momento de la ficha: modelo muy reciente y sin validacion comunitaria.

## Enlaces
- Hugging Face (FP16): https://huggingface.co/artorialabs/MiniIndo-1B-A100M-MoE
- Hugging Face (FP8 E4M3): https://huggingface.co/artorialabs/MiniIndo-1B-A100M-MoE-FP8
- Hugging Face (GGUF): https://huggingface.co/artorialabs/MiniIndo-1B-A100M-MoE-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Modelo profesor: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset IndoLEM: https://huggingface.co/datasets/indolem
