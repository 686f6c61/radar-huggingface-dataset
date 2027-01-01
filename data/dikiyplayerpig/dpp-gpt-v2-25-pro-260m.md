# dikiyplayerpig/dpp-gpt-V2.25-Pro-260m

## Resumen

dpp-gpt V2.25 Pro (260M) es un modelo de lenguaje multilingue de 260 millones de parametros (259M unicos, 293M con embeddings atados) desarrollado por el usuario individual dikiyplayerpig y entrenado integramente desde cero en ruso, ingles y frances con recursos domesticos: una RTX 4060 y TPUs gratuitas de Kaggle y Colab. Emplea una arquitectura de tipo Llama (`LlamaForCausalLM`) con 20 capas, hidden size de 1024, 16 cabezas de atencion, 4 cabezas KV (GQA) y FFN SwiGLU de 2816, con una ventana de contexto de 8192 tokens y un vocabulario BPE propio de 32.768 tokens.

El modelo parte de dpp-gpt-V2.25-base-260m (43,7B tokens de preentrenamiento, con transplante de vocabulario de 16k a 32k y 12,7B tokens de CPT) y se afina en dos fases: SFT en fp32 sobre un dataset propio de 126,2M tokens unicos (292,5k dialogos en ruso, ingles y frances, con GSM8K en los tres idiomas, verificacion de rimas caracter a caracter y trazas multi-paso de tool calling), seguido de 605 pasos de GRPO v1 on-policy con replay de SFT sobre 29 categorias de tarea. Segun los datos del autor, la version final alcanza un 41,72% de media en su suite propia de 13 benchmarks, frente al 24,22% de la version 2.2 Pro y al 36,89% de Gemma 3 270M-it.

Es relevante ahora porque demuestra que un modelo de 260M entrenado desde cero por una sola persona con hardware consumer puede superar en su suite propio a modelos de Google o Alibaba del mismo orden de tamano, e incluye capacidades poco habituales a esta escala: modo de razonamiento con etiquetas think, tool calling, entrenamiento con RL (GRPO) y cuantizaciones GGUF desde f16 hasta Q2_K. Su licencia Apache 2.0 facilita el uso comercial y la integracion en entornos locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama-style (`LlamaForCausalLM`), transformer decoder con GQA |
| Parametros totales | 260M (259M unicos / 293M con embeddings atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (`rope_theta = 50000`, `rms_norm_eps = 1e-5`) |
| Tipos de cuantizacion | GGUF: f16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K |
| Idiomas soportados | Ruso (ru), ingles (en), frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (494 MB), GGUF, weights-only .pth |

Detalles arquitectonicos adicionales: 20 capas, hidden size 1024, 16 cabezas de atencion y 4 cabezas KV (GQA), FFN SwiGLU con dimension intermedia 2816, vocabulario de 32.768 tokens con BPE propio (numeros de un solo digito, token de herramienta `<|im_start|>tool`, 0 merges con `\r`).

## Arquitectura y entrenamiento

El modelo es un transformer decoder de tipo Llama con attention multi-query agrupada (GQA, 16 cabezas de query y 4 de KV) y FFN SwiGLU. El preentrenamiento se realizo integramente desde cero sobre 43,7B tokens en ruso, ingles y frances, con una fase de transplante de vocabulario de 16k a 32k tokens seguida de 12,7B tokens de CPT (continued pre-training) sobre datos limpios. El autor reporta la correccion de dos bugs importantes: uno en el entrenamiento puro en bf16 (corregido con pesos maestros en fp32) y otro de tokenizacion bajo Windows con `\r\n`.

El post-entrenamiento combina SFT en fp32 sobre el dataset dpp-gpt-2.25-sft-dataset (126,2M tokens unicos, 292,5k dialogos con contexto de 8192, incluyendo GSM8K de entrenamiento en los tres idiomas, verificacion de rimas caracter a caracter dentro de etiquetas think, codigo Python y HTML/CSS/JS, y trazas multi-paso de tool calling) con 605 pasos de GRPO v1 on-policy con rehechosrazonamiento experto (SFT replay) sobre 29 categorias de tarea equilibradas. El RL incluye comprobaciones de consistencia entre razonamiento y respuesta, y penaliza la fuga de pensamientos en el modo `[NOTHINK]`. Esta fase de RL eleva la media de la suite propia del 39,24% (SFT) al 41,72% (GRPO).

## Capacidades

- Generacion de texto conversacional multi-turno en ruso, ingles y frances.
- Razonamiento con modo "thinking" opcional mediante etiquetas think y modo directo `[NOTHINK]`.
- Tool calling y function calling, con token especial de herramienta `<|im_start|>tool` y trazas de agente multi-paso.
- Aritmetica y matematicas con formato numerico digito a digito (benchmark propio `math` de 73,4%).
- Generacion de codigo Python (tareas pequenas y abiertas) y HTML/CSS/JS en fase beta.
- Salida estructurada en JSON (81,5% en la prueba propia `json`).
- Seguimiento de instrucciones y tareas de comprension lectora, conocimiento y MCQ.
- Generacion creativa: poemas y ensayos (con verificacion de rimas en modo thinking).
- Capacidades de agente multi-paso y razonamiento encadenado (CoT).

## Casos de uso

- Atencion al cliente multilingue local: con 8192 tokens de contexto y soporte ru/en/fr, el modelo puede gestionar conversaciones multi-turno y consultas frecuentes en un entorno desplegado en local sin depender de APIs externas ni enviar datos a terceros.
- Asistente de razonamiento aritmetico embebido: la prueba propia de matematicas y el formato digito a digito permiten usarlo como asistente de calculo paso a paso en entornos educativos o de gestion de facturas internas donde interesa libertad de uso comercial (Apache 2.0).
- Agente con tool calling para automatizacion: el modelo soporta trazas de agente multi-paso y el formato de llamada a herramientas, por lo que se puede conectar a herramientas locales (calendarios, consultas a bases de datos, scripts) en pipelines de automatizacion de bajo coste.
- Validacion y conversion a JSON en pipelines de datos: su 81,5% en la prueba propia de generacion JSON lo hace util como componente de extraccion estructurada en procesos internos batch sobre documentos pequenos.
- Generacion de codigo y plantillas frontend en entorno privado: con Python y HTML/CSS/JS basicos puede asistir en la creacion de prototipos y plantillas en entornos sin conexion, donde la velocidad de carga local prima sobre la calidad del codigo de modelos mayores.
- Despliegue en dispositivos con recursos limitados: las cuantizaciones GGUF desde Q8_0 hasta Q2_K permiten ejecutarlo en portatiles, mini-PCs o Raspberry Pi mediante llama.cpp, habilitando asistentes locales con licencia Apache 2.0.
- Experimentacion academica y educativa: al ser un modelo pequeno entrenado desde cero con receta documentada (preentrenamiento, CPT, SFT, GRPO), sirve como caso de estudio y base para investigacion con cuantizacion y ajuste fino en GPU consumer.

## Benchmarks y rendimiento

El autor publica tres bloques de resultados. La suite propia de 13 benchmarks (2.450 preguntas ru/en/fr por dos pasadas + 2.200 tareas aritmeticas) es favorable al modelo por usar formatos nativos (ChatML, `<tool_call>`, aritmetica digito a digito):

| Modelo | Parametros | Avg (13) | suite (12) | math | instr | read | wmath | json | tools | know | mcq | pysmall | pyopen | poem | essay | chat |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen3 0.6B | 600M | 59,20 | 60,13 | 48,0 | 65,8 | 96,0 | 86,8 | 91,3 | 65,8 | 42,3 | 66,4 | 40,7 | 48,1 | 32,7 | 55,8 | 29,8 |
| SmolLM2 360M | 360M | 47,64 | 50,87 | 8,8 | 56,1 | 73,7 | 27,7 | 92,1 | 0,0 | 80,6 | 35,0 | 71,9 | 24,0 | 36,1 | 74,4 | 38,9 |
| Qwen2.5 0.5B | 500M | 46,74 | 48,62 | 24,2 | 36,3 | 85,0 | 61,7 | 85,3 | 73,9 | 28,4 | 51,5 | 63,1 | 27,7 | 27,0 | 27,3 | 16,3 |
| **dpp-gpt 2.25 Pro (GRPO v1)** | **260M** | **41,72** | **39,08** | **73,4** | **51,8** | **71,8** | **25,3** | **81,5** | **68,2** | **11,1** | **25,8** | **50,1** | **12,9** | **34,6** | **30,9** | **4,8** |
| dpp-gpt 2.25 Pro (SFT) | 260M | 39,24 | 36,74 | 69,2 | 49,5 | 65,5 | 21,8 | 80,5 | 65,0 | 11,7 | 26,1 | 42,7 | 11,1 | 32,2 | 31,4 | 3,3 |
| Gemma 3 270M-it | 270M | 36,89 | 39,03 | 11,2 | 28,9 | 70,5 | 37,7 | 74,4 | 14,9 | 26,2 | 25,2 | 62,0 | 13,5 | 38,7 | 57,6 | 18,7 |
| SmolLM2 135M | 135M | 26,92 | 29,09 | 0,8 | 33,5 | 52,6 | 6,9 | 45,0 | 0,0 | 44,6 | 20,8 | 43,2 | 10,0 | 23,9 | 51,1 | 17,3 |
| dpp-gpt 2.2 flash (GRPO v4) | 140M | 24,57 | 22,21 | 52,9 | 20,1 | 25,2 | 13,0 | 65,6 | 57,8 | 3,3 | 23,9 | 25,5 | 3,8 | 21,6 | 5,4 | 1,2 |
| dpp-gpt 2.2 Pro | 260M | 24,22 | 21,96 | 51,3 | 30,5 | 25,2 | 12,3 | 53,3 | 59,7 | 3,5 | 24,8 | 22,3 | 4,4 | 19,2 | 6,9 | 1,6 |

Benchmarks publicos independientes (`lm-evaluation-harness` + IFEval / MBPP / GSM8K):

| Modelo | HellaSwag EN | HellaSwag RU | HellaSwag FR | ARC-Easy | PIQA | IFEval (prompt / inst) | MBPP | GSM8K |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **dpp-gpt 2.25 Pro (GRPO v1)** | **31,3** | **29,08** | **30,55** | **46,8** | **62,8** | **22,2 / 34,3** | **8,2** | **3,3** |
| dpp-gpt 2.2 Pro | 28,9 | 27,25 | 28,25 | 39,2 | 57,7 | 14,1 / 24,2 | 0,4 | 1,8 |
| Gemma 3 270M-it | 39,3 | 32,38 | 33,89 | 55,3 | 65,6 | 25,5 / — | 16,3 | 8,6 |
| SmolLM2 135M | 42,9 | — | — | 54,0 | 66,7 | 22,7 / — | 13,6 | 1,7 |

Notas del autor: los valores HellaSwag / ARC-Easy / PIQA son 0-shot y se midieron sobre el base de 43,7B (SFT HellaSwag RU/FR: 28,87% / 30,25%); IFEval / MBPP / GSM8K se midieron en el GRPO v1 final en modo `[NOTHINK]` (con etiquetas think: IFEval 19,8% / 32,4%, MBPP 4,7%, GSM8K 2,5%).

## Requisitos de hardware

- VRAM estimada para inferencia: el dato de VRAM no esta publicado en la informacion disponible; con 259M parametros y pesos safetensors de 494 MB, las cuantizaciones GGUF (f16 hasta Q2_K) permiten inferencia en GPU consumer de gama media y baja.
- GPU recomendadas: no disponible en la informacion proporcionada. El autor indica que el entrenamiento se realizo en una RTX 4060 domestica y en TPUs de Kaggle / Colab.
- Cabe en GPU consumer: si, en funcion de la cuantizacion; el tamano de pesos (494 MB en safetensors) y las cuantizaciones disponibles (hasta Q2_K) indican compatibilidad con GPUs consumer, aunque no se han publicado requisitos minimos concretos.
- Opciones de despliegue: llama.cpp para los formatos GGUF; transformers (Hugging Face) para safetensors; compatible con endpoints (`endpoints_compatible` segun tags). No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Avg suite propia (13) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| dpp-gpt 2.25 Pro | 260M | 8192 | 41,72 | Apache 2.0 | Hugging Face (safetensors, GGUF, .pth) |
| Gemma 3 270M-it | 270M | no disponible | 36,89 | no disponible en esta informacion | Hugging Face |
| Qwen2.5 0.5B | 500M | no disponible | 46,74 | no disponible en esta informacion | Hugging Face |
| SmolLM2 360M | 360M | no disponible | 47,64 | no disponible en esta informacion | Hugging Face |

En benchmarks publicos independientes, Gemma 3 270M-it supera a dpp-gpt 2.25 Pro en HellaSwag (EN/RU/FR), ARC-Easy, PIQA, IFEval, MBPP y GSM8K (ver tabla anterior); en la suite propia del autor el orden se invierte en la media, con dpp-gpt 2.25 Pro por delante de Gemma 3 270M-it (41,72 vs 36,89) y por detras de Qwen3 0.6B (59,20) y SmolLM2 360M (47,64).

## Limitaciones y advertencias

- La suite propia del autor (13 benchmarks) usa formatos nativos de dpp-gpt (ChatML, `<tool_call>`, aritmetica digito a digito) y favorece al modelo; los benchmarks publicos independientes muestran resultados inferiores a Gemma 3 270M-it y SmolLM2 de mayor tamano.
- Capacidad de conocimiento limitada: `know` en la suite propia cae a 11,1%, lo que indica una base de conocimiento factual muy pequena, esperable a 260M parametros.
- Rendimiento bajo en GSM8K (3,3%) y MBPP (8,2%), honesto aviso de que las tareas de razonamiento matematico y codigo complejos estan fuera del alcance fiable del modelo.
- Riesgo de alucinacion alto por el reducido tamano de parametros y los 43,7B tokens totales de preentrenamiento; no estan documentados sesgos especificos en la informacion disponible.
- Cobertura idiomatica limitada a ruso, ingles y frances; no se garantiza comportamiento en castellano u otros idiomas.
- Modo thinking: el autor reporta que con etiquetas think los resultados de IFEval, MBPP y GSM8K empeoran respecto a `[NOTHINK]` (IFEval 19,8/32,4 vs 22,2/34,3; MBPP 4,7 vs 8,2; GSM8K 2,5 vs 3,3), por lo que conviene validar el modo de uso en produccion.
- La model card indica que los GGUF cuantizados Q8_0 a Q2_K fueron evaluados en los 13 benchmarks, pero el detalle no se incluye completo en la informacion proporcionada; la degradacion por cuantizacion debe medirse en el caso de uso concreto.
- Uso comercial permitido por Apache 2.0, sin restricciones adicionales documentadas; no obstante, el autor no ofrece garantias sobre exactitud ni sesgos.
- Entrenado por un autor individual en hardware consumer: la documentacion de hiperparametros y datos puede ser menos exhaustiva que la de modelos de laboratorio, y los benchmarks propios no han sido replicados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dikiyplayerpig/dpp-gpt-V2.25-Pro-260m
- Modelo base: https://huggingface.co/dikiyplayerpig/dpp-gpt-V2.25-base-260m
- Version anterior 2.2 Pro: https://huggingface.co/dikiyplayerpig/dpp-gpt-V2.2-Pro-260m
- Dataset de SFT: https://huggingface.co/datasets/dikiyplayerpig/dpp-gpt-2.25-sft-dataset
- Codigo y bancos de preguntas de benchmarks: https://github.com/dikiyplayerpig-ship-it/dpp-gpt-bench
