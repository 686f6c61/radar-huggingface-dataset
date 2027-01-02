# AxiomicLabs/GPT-X3-150M

## Resumen
GPT-X3-150M es un modelo de lenguaje base de 149,4 millones de parametros desarrollado por AxiomicLabs. Se construye sobre la arquitectura hibrida TX5, que combina capas GDN2 (un mecanismo recurrente de estado) con capas de atencion gated GQA en proporcion 3:1, un enfoque que reduce el coste de atencion respecto a un transformer denso clasico manteniendo capacidad de recuperacion de contexto.

El modelo se entrena desde cero con un presupuesto de calculo de 75.000 millones de tokens y un vocabulario de 65.536 tokens tomado del tokenizer de LFM2.5. Segun la model card, es el primer modelo por debajo de 150 millones de parametros en superar un Intelligence Index de 30 en el Open SLM Leaderboard de AxiomicLabs (33,05), superando a SmolLM2-135M con aproximadamente 27 veces menos tokens de entrenamiento.

Su relevancia actual esta en el segmento de modelos pequenos: sirve como base para fine-tuning, prototipado rapido y despliegue en entornos con VRAM limitada, con licencia Apache 2.0 que facilita uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TX5 hibrida: GDN2 + gated GQA (proporcion 3:1), 24 capas |
| Parametros totales | 149.400.930 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (block_size) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, custom_code) |

## Arquitectura y entrenamiento
GPT-X3-150M usa la arquitectura TX5, un stack hibrido de 24 capas con 18 bloques GDN2 y 6 bloques de atencion gated GQA, es decir, tres capas GDN2 por cada capa de atencion completa. La dimension de embedding es de 576, con 9 cabezas GDN2 y 9 cabezas de consulta GQA (3 cabezas KV, ratio 3:1), dimension de cabeza de 64 y rotary en 32 de las 64 dimensiones. Las capas GQA incorporan OffsetRMSNorm en queries y keys mas una puerta de salida; las ablaciones citadas en la model card indican que el mecanismo XSA de la generacion anterior resultaba redundante con el gating de atencion. Los MLP son SwiGLU con ratio 2,75 (1.584 unidades), activaciones SiLU, normalizacion RMSNorm, embeddings atados y dropout 0.

El entrenamiento cubre 143.052 pasos, con un batch global de 524.288 tokens de calculo por paso. Durante el primer 30 % se emplea entrenamiento TST de seis tokens (prediccion de seis tokens objetivo por posicion) y despues se pasa a prediccion de siguiente token, sumando 75.000 millones de tokens de calculo y unos 187.500 millones de tokens brutos. El optimizador es hibrido Muon + AdamW: Muon para matrices y AdamW para embeddings, normas y sesgos. Los datos provienen de una mezcla fija de nueve fuentes, entre ellas nvidia/Nemotron-ClimbMix, openbmb/UltraData-Code, openbmb/UltraData-Math, AxiomicLabs/SFTset-SLM, AxiomicLabs/FactBase-DCLM e IFM/TxT360-v2. El entrenamiento se ejecuto en dos GPU.

## Capacidades
- Generacion de texto en ingles como modelo base (no es un instruct, salvo por los conjuntos de SFT citados en la mezcla de datos).
- Razonamiento aritmetico basico: la model card reporta 50,90 % en ArithMark-3, el mejor valor de su franja de tamano en la tabla mostrada.
- Razonamiento de sentido comun y comprension lectora estimada via HellaSwag (46,16 %), ARC-Easy (59,64 %), ARC-Challenge (31,31 %) y PIQA (71,33 %).
- Contexto corto de 2.048 tokens, adecuado para tareas de ventana pequena.
- Soporte de codigo heredado de las fuentes de datos (UltraData-Code), aunque no se publican benchmarks especificos de programacion.
- Tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso
- Clasificacion y etiquetado de texto a gran escala: con 149 millones de parametros, puede ejecutarse en CPU o en GPU de gama baja para procesar lotes masivos de documentos cortos con coste minimo.
- Clasificacion de sentimiento y moderacion preliminar: la ventana de 2.048 tokens cubre comentarios y resenas estandar; el modelo sirve como primera pasada antes de un modelo mayor.
- Fine-tuning especifico de dominio: al ser un base model con licencia Apache 2.0 y solo 149 millones de parametros, se puede reentrenar completo con SFT en una sola GPU orientada al consumidor para nichos concretos (soporte, legal breve, catalogos).
- Completado de plantillas y generacion de texto auxiliar en entornos embebidos: util en aplicaciones con presupuesto de memoria reducido donde un modelo de miles de millones no cabe.
- Generacion de funciones de Python sencillas en pipelines de CI/CD: aunque no se publican resultados de HumanEval, las fuentes UltraData-Code y el tokenizer de 65k pueden aprovecharse tras un SFT ligero para autocompletado de fragmentos cortos.
- Investigacion educativa y reproducibilidad: el entrenamiento documentado (143.052 pasos, mezcla fija de nueve fuentes, optimizador hibrido Muon + AdamW) lo convierte en una referencia para estudiar tecnicas de eficiencia en modelos pequenos.
- Prototipado de asistentes conversacionales de bajo coste: con la ventana de 2.048 tokens se pueden gestionar turnos breves de chat tras aplicar una capa de alineamiento SFT o DPO.

## Benchmarks y rendimiento
Datos tomados de la model card (Open SLM Leaderboard de AxiomicLabs):

| Modelo | Parametros | Int Index | HellaSwag | ARC-Easy | ARC-Challenge | PIQA | ArithMark-3 |
|---|---:|---:|---:|---:|---:|---:|---:|
| AxiomicLabs GPT-X3-150M | 149M | 33,05 | 46,16 % | 59,64 % | 31,31 % | 71,33 % | 50,90 % |
| LiquidAI LFM2.5-350M-Base | 354,5M | 30,50 | 44,98 % | 68,86 % | 40,96 % | 67,68 % | 35,90 % |
| OpenCerebral Boris-2-Preview-1 | 144M | 27,91 | 45,23 % | 58,38 % | 29,95 % | 69,21 % | 37,60 % |
| Bench Labs cagliostro-v3.5 | 146,35M | 27,49 | 43,41 % | 53,75 % | 29,35 % | 68,06 % | 45,30 % |
| HuggingFace SmolLM2-135M | 135M | 27,13 | 43,22 % | 58,63 % | 29,69 % | 68,44 % | 39,20 % |
| Google Gemma-3-270M | 268,1M | 25,16 | 41,33 % | 57,11 % | 28,24 % | 68,66 % | 35,60 % |
| Facebook MobileLLM-R1-140M-base | 140M | 24,64 | 33,84 % | 49,92 % | 24,74 % | 63,22 % | 65,70 % |

El Intelligence Index normaliza HellaSwag, ARC combinado, PIQA y ArithMark-3 con pesos de 1,00, 1,00, 1,00 y 0,65 respectivamente. Segun la model card, GPT-X3-150M supera a SmolLM2-135M en el indice con 75.000 millones de tokens de entrenamiento frente a 2 billones. Los datos de MMLU, HumanEval y GSM8K no se publican en la informacion disponible.

## Requisitos de hardware
- VRAM estimada en FP16/BF16: aproximadamente 300 MB solo para pesos (0,6 GB de repo), mas overhead de activaciones y cache KV; en la practica, por debajo de 1 GB.
- Cuantizacion: aunque no se listan formatos de cuantizacion publicados, al ser safetensors bajo transformers se puede convertir a GGUF (q4, q5, q8) para reducir el consumo por debajo de los 200 MB.
- GPU recomendadas: cualquier GPU con >= 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4090 sobrada); tambien funciona en CPU si se cuantiza.
- Cabe holgadamente en GPU de consumo: si, en practicamente cualquier GPU moderna y en muchos mini-PCs con NPU.
- Opciones de despliegue: transformers (libreria oficial), llama.cpp y Ollama tras conversion a GGUF, TGI y vLLM (con transformers backend), por citar las habituales.
- Latencia y throughput: no disponibles en la informacion proporcionada; con 149M de parametros y 2.048 de contexto, en una RTX 4090 se esperan decenas o cientos de tokens por segundo, pero no hay cifra publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Int Index | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| GPT-X3-150M | 149M | 2.048 | 33,05 | Apache 2.0 | Hugging Face |
| SmolLM2-135M | 135M | no disponible | 27,13 | no disponible en la informacion | Hugging Face |
| LFM2.5-350M-Base | 354,5M | no disponible | 30,50 | no disponible en la informacion | Hugging Face |
| Gemma-3-270M | 268,1M | no disponible | 25,16 | no disponible en la informacion | Hugging Face |
| MobileLLM-R1-140M-base | 140M | no disponible | 24,64 | no disponible en la informacion | Hugging Face |

GPT-X3-150M lidera la comparativa en el Intelligence Index pero saca ventaja sobre LFM2.5-350M-Base y SmolLM2-135M, sobre todo en ArithMark-3 (50,90 % frente a 35,90 % y 39,20 %); en ARC-Easy y ARC-Challenge, sin embargo, es superado por LFM2.5-350M-Base (68,86 % y 40,96 %). Frente a MobileLLM-R1-140M-base, este ultimo obtiene 65,70 % en ArithMark-3 pero cae a 33,84 % en HellaSwag.

## Limitaciones y advertencias
- Modelo base entrenado sobre todo en ingles; no se reporta soporte multilingue, por lo que el rendimiento en castellano no esta garantizado.
- Ventana de contexto de solo 2.048 tokens, insuficiente para tareas de razonamiento largo o documentos extensos.
- El autor indica la existencia de una version nueva (AxiomicLabs/GPT-X3.1-150M) que conviene evaluar antes de fijar produccion sobre esta.
- Las capacidades de agente, tool calling y function calling no estan documentadas; no conviene asumirlas sin evaluacion propia.
- Al tratarse de un modelo base, la alineacion inicial (evitar alucinaciones, formatos rigurosos, seguridad) requiere SFT/DPO adicional antes del despliegue.
- Riesgo de alucinacion consustancial a un modelo pequeno (149M); se recomienda validar salidas criticas con un modelo superior.
- Los benchmarks mostrados provienen de un leaderboard gestionado por el propio autor (Open SLM Leaderboard); conviene contrastar con evaluaciones independientes.
- La cuantizacion no esta documentada oficialmente; las conversiones a GGUF deben validarse por perdida de precision.
- El modelo requiere custom_code en transformers; revisar compatibilidad de la version de la libreria antes de integrar en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/AxiomicLabs/GPT-X3-150M
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Version nueva: https://huggingface.co/AxiomicLabs/GPT-X3.1-150M
- Datasets citados:
  - https://huggingface.co/datasets/nvidia/Nemotron-ClimbMix
  - https://huggingface.co/datasets/openbmb/UltraData-Code
  - https://huggingface.co/datasets/openbmb/UltraData-Math
  - https://huggingface.co/datasets/AxiomicLabs/SFTset-SLM
  - https://huggingface.co/datasets/AxiomicLabs/FactBase-DCLM
  - https://huggingface.co/datasets/IFM/TxT360-v2
