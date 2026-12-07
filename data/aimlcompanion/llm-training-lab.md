# aimlcompanion/llm-training-lab

## Resumen

`aimlcompanion/llm-training-lab` no es un modelo unico, sino una coleccion de checkpoints didacticos publicados por AI-ML Companion para acompanar una serie de laboratorios de entrenamiento de LLM. Cada subcarpeta del repositorio corresponde a una pagina del curso y contiene los pesos necesarios para que el alumno pueda "arrancar desde nuestro checkpoint" cuando un entrenamiento completo no cabe en hardware gratuito como las GPU T4 de Kaggle.

El repositorio agrupa cuatro artefactos de naturaleza muy distinta: un GPT minimo de 11,5 millones de parametros entrenado desde cero sobre TinyStories, un Qwen3-0.6B-Base sometido a preentrenamiento continuado en hindi, un adaptador LoRA de rango 16 para Qwen3.5-9B-Base entrenado con QLoRA sobre Banking77, y un modelo de recompensa Bradley-Terry basado en SmolLM2-360M. El peso principal en safetensors (596.049.920 parametros) corresponde precisamente al checkpoint de preentrenamiento continuado en hindi.

Su relevancia es formativa mas que de produccion: ilustra de forma reproducible y con cifras concretas cuatro etapas clasicas del ciclo de vida de un LLM (preentrenamiento, adaptacion de dominio, ajuste supervisado con cuantizacion y modelado de recompensas), incluyendo la medicion honesta de donde falla cada artefacto. La licencia es Apache 2.0 para los pesos publicados, con las licencias de los datasets de entrenamiento documentadas por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cuatro artefactos: GPT decoder-only (lltTinyStories); Qwen3-0.6B-Base preentrenado (lltDomainAdaptation); adaptador LoRA sobre Qwen3.5-9B-Base (lltQLoRA); SmolLM2-360M con cabeza de clasificacion de secuencia (lltRewardModels) |
| Parametros totales | 596.049.920 (checkpoint principal en safetensors, lltDomainAdaptation); GPT de 11.474.240; adaptador LoRA de 43.278.336; reward model derivado de SmolLM2-360M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el reward model se entreno con chats de hasta 1.024 tokens |
| Tipos de cuantizacion | NF4 con doble cuantizacion (usada durante el entrenamiento QLoRA); fp16 en los pesos publicados; tag gguf presente en el repositorio |
| Idiomas soportados | en, hi |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (fp16), PyTorch `.pt` (lltTinyStories), adaptador PEFT en safetensors, JSON auxiliares |

## Arquitectura y entrenamiento

El artefacto principal, `lltDomainAdaptation/cpt-r5-lr3e-5/`, es Qwen3-0.6B-Base tras un preentrenamiento continuado de parametros completos sobre texto web en hindi (FineWeb2, subconjunto `hin_Deva`), con un 5 % de filas en ingles de FineWeb-Edu como replay para mitigar el olvido catastrofico. El entrenamiento consistio en 320 pasos (unos 2,6 millones de tokens) con learning rate pico de 3e-5 sobre una unica T4 de Kaggle en fp16. El tokenizer Qwen3 se mantiene sin cambios. En los textos de validacion del laboratorio, los bits por byte en hindi cayeron un 2,1 % mientras que en ingles subieron un 2,7 % respecto al modelo base, un compromiso clasico del ajuste de dominio.

El resto de artefactos cubre otras etapas. `lltTinyStories` es un GPT de 11.474.240 parametros (ancho 320, 8 capas, 8 cabezas, capa de salida atada) entrenado 2.000 de 3.000 pasos sobre TinyStories en fp16 con GradScaler. `lltQLoRA/qlora-9b-final` es un adaptador de rango 16 sobre las 248 capas lineales de Qwen3.5-9B-Base (43.278.336 parametros), entrenado con base NF4 y doble cuantizacion, 1 epoch y 188 pasos sobre 3.000 mensajes de Banking77 como pares prompt-etiqueta de intencion. `lltRewardModels/rm-s0` convierte SmolLM2-360M en un `LlamaForSequenceClassification` con `num_labels=1` y lo entrena con perdida Bradley-Terry sobre 3.000 pares de UltraFeedback `train_prefs`, leyendo la recompensa en el ultimo token no de padding.

## Capacidades

- Generacion de texto autoregresiva en ingles e hindi con el checkpoint de preentrenamiento continuado (llmDomainAdaptation).
- Generacion de cuentos infantiles simples en ingles con el GPT minimo de lltTinyStories.
- Clasificacion de intenciones de banca conversacional (77 clases de Banking77) mediante el adaptador QLoRA sobre Qwen3.5-9B-Base.
- Puntuacion de respuestas de asistente con un modelo de recompensa Bradley-Terry (un escalar por par prompt-respuesta).
- Evaluacion best-of-n: el repositorio incluye `bon_pool.json` con 64 prompts de UltraFeedback, 64 respuestas muestreadas por prompt y las puntuaciones de Skywork-Reward-V2-Qwen3-1.7B.
- Material didactico reproducible: scripts de carga documentados para cada checkpoint.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Docencia de preentrenamiento desde cero: el checkpoint `step2000.pt` permite a un alumno retomar los ultimos 1.000 pasos de entrenamiento de un GPT sobre TinyStories en una T4 gratuita y comparar su curva de perdida con la del curso.
- Adaptacion de dominio a lenguas de bajos recursos: el checkpoint en hindi sirve como punto de partida para experimentos de preentrenamiento continuado sobre otros idiomas o dominios, con la receta de replay en ingles ya validada.
- Investigacion sobre olvido catastrofico: la pareja base/adaptado permite medir la degradacion en ingles (+2,7 % de bits por byte) frente a la mejora en hindi (-2,1 %) con un panel de evaluacion reproducible.
- Clasificacion de tickets bancarios: el adaptador QLoRA alcanza un 89,09 % de exactitud en las 3.080 frases de test de Banking77, suficiente para prototipos de enrutamiento de intenciones sin desplegar un modelo de 9B en precision completa.
- Estudio de reward models y sus sesgos: `rm-s0` y `bon_pool.json` permiten analizar como un modelo de recompensa pequeno depende de la longitud de la respuesta (0,723 de exactitud cuando la elegida es mas larga, 0,496 cuando es mas corta).
- Construccion de pipelines de RLHF simplificados: el reward model y el pool de respuestas puntuadas sirven para ensenar o prototipar seleccion best-of-n y optimizacion de politica sin infraestructura industrial.
- Benchmarking de tecnicas de eficiencia: comparar QLoRA con NF4 frente a ajuste completo en el mismo modelo base, usando las cifras publicadas como referencia.

## Benchmarks y rendimiento

| Artefacto | Metrica | Resultado |
|---|---|---|
| lltDomainAdaptation | Bits por byte en hindi (validacion del laboratorio) | -2,1 % frente a Qwen3-0.6B-Base |
| lltDomainAdaptation | Bits por byte en ingles (validacion del laboratorio) | +2,7 % frente a Qwen3-0.6B-Base |
| lltQLoRA | Exactitud de intencion en Banking77 test (3.080 frases) | 89,09 % |
| lltQLoRA | Exactitud del base con lista de intenciones en el prompt (primeras 500 frases) | 29,6 % |
| lltRewardModels | Exactitud por pares en `test_prefs` (primeros 1.000 pares <= 1.024 tokens) | 0,628 |
| lltRewardModels | Exactitud por pares cuando la respuesta elegida es mas larga | 0,723 |
| lltRewardModels | Exactitud por pares cuando la respuesta elegida es mas corta | 0,496 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- lltTinyStories: inferencia en CPU o cualquier GPU consumer; el entrenamiento de referencia se hizo en una T4 de 16 GB en fp16.
- lltDomainAdaptation (596 M parametros, fp16): aproximadamente 1,2 GB de VRAM para los pesos, mas overhead de activaciones; cabe en GPUs de 4 GB o superiores, incluidas GTX 1650, RTX 3050 y adelante.
- lltQLoRA: requiere cargar Qwen3.5-9B-Base en 4 bits (NF4 con doble cuantizacion), lo que ronda los 5-6 GB de VRAM; el adaptador en si ocupa unos 86 MB. Entrenamiento validado en una T4 de 16 GB de Kaggle.
- lltRewardModels (SmolLM2-360M en fp16): menos de 1 GB de VRAM; ejecutable en CPU para evaluaciones por lotes.
- Opciones de despliegue: transformers con `AutoModelForCausalLM` y subcarpetas, PEFT para el adaptador, llama.cpp u Ollama para los pesos en GGUF (el tag gguf esta presente, aunque la model card no detalla los ficheros), y vLLM o TGI para el checkpoint de 596 M en produccion ligera.
- No se publican cifras de latencia ni throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aimlcompanion/llm-training-lab (lltDomainAdaptation) | 596 M | no disponible | Preentrenamiento continuado en hindi sobre Qwen3-0.6B-Base | Apache 2.0 | Hugging Face, 60 descargas |
| Qwen/Qwen3-0.6B-Base | 596 M | no disponible en la informacion | Modelo base multilingue original | Apache 2.0 | Hugging Face |
| HuggingFaceTB/SmolLM2-360M | 360 M | no disponible en la informacion | Modelo pequeno para experimentacion y edge | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B-Base | 9 B | no disponible en la informacion | Modelo base de gran tamano para ajuste | no disponible en la informacion | Hugging Face |

La comparacion directa de rendimiento con alternativas no es posible porque el repositorio no publica evaluaciones estandar; las unicas cifras son las internas del laboratorio descritas arriba.

## Limitaciones y advertencias

- El checkpoint en hindi ha visto solo unos 2,6 millones de tokens: la mejora de 2,1 % en bits por byte es modesta y no convierte al modelo en un LLM hindi de proposito general.
- El preentrenamiento continuado degrada el ingles un 2,7 % en bits por byte; no es adecuado como sustituto del modelo base en tareas en ingles.
- El adaptador QLoRA esta especializado en las 77 intenciones de Banking77 y no generaliza a otras taxonomias sin reentrenamiento.
- El reward model muestra un sesgo de longitud severo: su exactitud cae al 0,496 (nivel de azar) cuando la respuesta preferida es mas corta, por lo que usarlo como filtro en produccion favoreceria respuestas largas.
- El GPT de TinyStories solo genera cuentos muy simples en ingles y no tiene utilidad fuera del laboratorio.
- Riesgo de alucinacion presente en todos los artefactos generativos; ninguno incorpora alineamiento RLHF ni filtros de seguridad.
- La model card esta truncada en la seccion de licencias de datos; se documentan CDLA-Sharing-1.0 para TinyStories y ODC-By 1.0 para FineWeb-2 y FineWeb-Edu, pero la licencia del modelo base Qwen3-0.6B-Base aparece cortada ("Ap...").
- El repositorio pesa 13,7 GB y mezcla artefactos de distinta naturaleza; conviene descargar solo la subcarpeta necesaria.
- No hay garantia de mantenimiento ni soporte: es material didactico con 0 likes y 60 descargas en el momento de la consulta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aimlcompanion/llm-training-lab
- Plataforma del curso: https://aimlcompanion.ai
- Modelo base del checkpoint hindi: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Modelo base del adaptador QLoRA: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Modelo base del reward model: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Reward model de referencia del pool: https://huggingface.co/Skywork/Skywork-Reward-V2-Qwen3-1.7B
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Dataset UltraFeedback binarized: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
