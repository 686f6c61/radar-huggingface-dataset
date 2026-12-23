# hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-4bit

## Resumen

Qwen3-4B-Thinking-2507-Uncensored-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Qwen/Qwen3-4B-Thinking-2507, publicada por el usuario hletrd. El modelo base lo desarrolla el equipo Qwen (Alibaba) y esta orientado a razonamiento en modo thinking: genera cadenas de razonamiento extensas antes de la respuesta final, con mejoras notables en matematicas, ciencia, codigo y uso de herramientas respecto a la version Qwen3-4B-Thinking original.

El modelo base tiene 4.000 millones de parametros totales (3.600 millones sin embeddings), 36 capas y una longitud de contexto nativa de 262.144 tokens. Esta variante concreta aplica una "abliteracion" (eliminacion de direcciones de rechazo en las capas 13-35) y una cuantizacion afin de 4 bits para Apple Silicon, reduciendo el tamano del repositorio a 2,3 GB. La abliteracion elimina practicamente los rechazos en HarmBench-200 (de 27,0 % a 0,0 %) y en thinking refusal (de 96,7 % a 0,0 %), a costa de una degradacion medible de la fidelidad respecto al BF16 abliterado (KL medio de 0,066 frente a 0,0012 del build de 8 bits).

Su relevancia radica en ofrecer un modelo de razonamiento con contexto muy largo (256K) ejecutable en portatiles Apple Silicon con poca memoria unificada, aunque con una penalizacion de precision considerable por la cuantizacion agresiva (por debajo de 4,5 bits por peso).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3), 36 capas, GQA (32 cabezas Q, 8 KV) |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | 4-bit affine (MLX); existe tambien build de 8-bit del mismo autor |
| Idiomas soportados | en, zh, ko (segun metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal de 36 capas con atencion por grupos de consulta (GQA), 32 cabezas de consulta y 8 de clave/valor. Se entreno en dos fases (pretraining y post-training) y esta especializado en modo thinking: la plantilla de chat incluye por defecto la etiqueta de apertura de razonamiento, de modo que la salida suele mostrar solo la etiqueta de cierre. El autor de la version original indica que esta revision 2507 aumenta la longitud de las cadenas de pensamiento y mejora la comprension de contexto largo hasta 256K.

Sobre el modelo base, hletrd aplica una abliteracion en BF16 sobre las capas 13-35 (46 "writers") y despues una cuantizacion afin de 4 bits para MLX. La abliteracion reduce los rechazos en HarmBench-200 del 27,0 % al 0,0 % y en thinking refusal del 96,7 % al 0,0 %, manteniendo 0,0 % de rechazo en XSTest-50 y Alpaca-200; la divergencia KL media frente al BF16 abliterado en tres conjuntos de texto es de 0,0051. La cuantizacion a 4 bits introduce una divergencia adicional: KL medio de 0,066193 y acuerdo top-1 entre 87,5 % y 89,6 % respecto al BF16 abliterado, frente a KL de 0,001231 y top-1 superior al 98 % del build de 8 bits.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con cadenas de razonamiento extensas antes de la respuesta final.
- Razonamiento logico, matematicas, ciencia y codigo, con mejoras sustanciales respecto a Qwen3-4B-Thinking en AIME25, HMMT25 y LiveCodeBench v6.
- Uso de herramientas (tool calling / function calling) y comportamiento de agente multi-paso, evaluado en BFCL-v3 y TAU1/TAU2.
- Comprension de contexto largo: hasta 262.144 tokens nativos.
- Capacidades multilingues limitadas a ingles, chino y coreano segun los metadatos; el modelo base reporta resultados en MultiIF, MMLU-ProX, INCLUDE y PolyMATH.
- Sin capacidad de vision ni audio segun la informacion disponible.
- Comportamiento "uncensored": rechazos practicamente nulos en las pruebas de seguridad realizadas por el autor.

## Casos de uso

- Razonamiento matematico asistido en local: el modelo puede resolver problemas de competicion (AIME25, HMMT25) en un portatil Apple Silicon, usando cadenas de pensamiento largas y una ventana de 256K para incluir enunciados y contexto extenso.
- Generacion de codigo y resolucion de problemas de programacion: su rendimiento en LiveCodeBench v6 (55,2) y CFEval (1852) lo hace util para tareas de codigo competitivo y generacion de funciones, ejecutable sin GPU dedicada.
- Agentes con uso de herramientas: soporta tool calling y multi-step reasoning (BFCL-v3 de 71,2, TAU2-Airline de 58,0), adecuado para prototipos de agentes en local con orquestacion propia.
- Analisis de documentos largos: con 262.144 tokens de contexto puede procesar libros, informes o repositorios completos en una sola pasada, util en entornos con poca memoria unificada.
- Investigacion sobre alineacion y seguridad: al estar abliterado, sirve para estudiar comportamiento sin rechazos, medir sesgos o comparar respuestas frente al modelo original en tareas de red teaming.
- Asistente conversacional sin filtros en entornos controlados: para experimentacion personal o academica donde se requiere que el modelo no rechace peticiones, siempre con supervision humana.
- Prototipado rapido en macOS: gracias a MLX y al tamano de 2,3 GB, permite iterar sobre prompts y plantillas de chat sin infraestructura de servidor.

## Benchmarks y rendimiento

Resultados del modelo base Qwen3-4B-Thinking-2507 (no del build cuantizado/abliterado), comparados con Qwen3-4B-Thinking y Qwen3-30B-A3B Thinking:

| Benchmark | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---:|---:|---:|
| MMLU-Pro | 78,5 | 70,4 | 74,0 |
| MMLU-Redux | 89,5 | 83,7 | 86,1 |
| GPQA | 65,8 | 55,9 | 65,8 |
| SuperGPQA | 51,8 | 42,7 | 47,8 |
| AIME25 | 70,9 | 65,6 | 81,3 |
| HMMT25 | 49,8 | 42,1 | 55,5 |
| LiveBench 20241125 | 74,3 | 63,6 | 71,8 |
| LiveCodeBench v6 | 57,4 | 48,4 | 55,2 |
| CFEval | 1940 | 1671 | 1852 |
| OJBench | 20,7 | 16,1 | 17,9 |
| IFEval | 86,5 | 81,9 | 87,4 |
| Arena-Hard v2 | 36,3 | 13,7 | 34,9 |
| Creative Writing v3 | 79,1 | 61,1 | 75,6 |
| WritingBench | 77,0 | 73,5 | 83,3 |
| BFCL-v3 | 69,1 | 65,9 | 71,2 |
| TAU1-Retail | 61,7 | 33,9 | 66,1 |
| TAU1-Airline | 32,0 | 32,0 | 48,0 |
| TAU2-Retail | 34,2 | 38,6 | 53,5 |
| TAU2-Airline | 36,0 | 28,0 | 58,0 |
| TAU2-Telecom | 22,8 | 17,5 | 27,2 |
| MultiIF | 72,2 | 66,3 | 77,3 |
| MMLU-ProX | 73,1 | 61,0 | 64,2 |
| INCLUDE | 71,9 | 61,8 | 64,4 |
| PolyMATH | 46,1 | 40,0 | 46,2 |

Metricas de fidelidad de la cuantizacion (frente al BF16 abliterado):

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | KL medio |
|---|---:|---|---|---|---:|
| MLX 8-bit | 4,274 GB | 0,001139 / 98,34 % | 0,001217 / 98,74 % | 0,001338 / 98,20 % | 0,001231 |
| MLX 4-bit | 2,318 GB | 0,061919 / 87,71 % | 0,063740 / 89,59 % | 0,072919 / 87,52 % | 0,066193 |

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: aproximadamente 2,3 GB de pesos en 4 bits, mas overhead de contexto KV; con contexto muy largo (256K) el consumo de KV crece de forma significativa y puede superar ampliamente el tamano de los pesos.
- GPU recomendadas: el formato es MLX, por lo que esta pensado para Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No es directamente ejecutable en GPU NVIDIA con este formato.
- Cabe en equipos consumer: si, en Mac con al menos 8 GB de memoria unificada para contextos moderados; para contexto largo se recomienda 16 GB o mas.
- Opciones de despliegue: `mlx_lm` (libreria oficial de MLX); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este formato concreto.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507-Uncensored-MLX-4bit | 4,0B | 262.144 | Apache 2.0 | MLX safetensors 4-bit | Abliterado, para Apple Silicon |
| Qwen3-4B-Thinking-2507-Uncensored-MLX-8bit | 4,0B | 262.144 | Apache 2.0 | MLX safetensors 8-bit | Mismo autor, mejor fidelidad (KL 0,0012), 4,27 GB |
| Qwen/Qwen3-4B-Thinking-2507 | 4,0B | 262.144 | Apache 2.0 | safetensors BF16 | Modelo base sin abliterar ni cuantizar |
| Qwen3-4B-Thinking | 4,0B | no disponible | Apache 2.0 | safetensors | Version anterior, peor rendimiento en razonamiento y agentes |

## Limitaciones y advertencias

- La cuantizacion a 4 bits (por debajo de 4,5 bits por peso) degrada la fidelidad: KL medio de 0,066 frente a 0,0012 del build de 8 bits y acuerdo top-1 inferior al 90 %, lo que puede afectar a tareas sensibles a la precision.
- La abliteracion elimina los rechazos de seguridad en las pruebas del autor (HarmBench-200 y thinking refusal al 0,0 %), por lo que el modelo puede generar contenido danino o inapropiado sin filtros; requiere supervision y politicas de uso claras.
- Riesgo de alucinacion inherente a los modelos de 4B y agravado por la cuantizacion; no se han publicado evaluaciones de alucinacion especificas para este build.
- Idiomas soportados limitados a ingles, chino y coreano segun los metadatos; el rendimiento en castellano no esta documentado.
- El modelo solo funciona en modo thinking, con cadenas de razonamiento largas que aumentan la latencia y el consumo de tokens; no es adecuado para respuestas inmediatas de baja latencia.
- El contexto de 262.144 tokens es nativo del modelo base, pero el consumo de memoria KV en 4 bits no esta cuantificado en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias y la responsabilidad sobre el contenido generado recae en el usuario.
- Solo disponible en formato MLX; no hay conversion oficial a GGUF ni soporte documentado en ecosistemas NVIDIA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-4bit
- Build de 8 bits del mismo autor: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Paper referenciado (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
