# desert-ant-labs/diffusiongemma-26b-a4b

## Resumen

DiffusionGemma 26B-A4B es un modelo de lenguaje de tipo mixture-of-experts (26.000 millones de parametros totales, 4.000 millones activos por pasada) desarrollado por Google DeepMind y convertido a formato `.antk` por Desert Ant Labs para su SDK de inferencia local. A diferencia de los transformers autorregresivos clasicos, emplea un esquema de difusion por bloques con decodificacion paralela de tokens y atencion bidireccional sobre un lienzo (canvas) de 256 tokens.

Su relevancia radica en la combinacion de dos factores: por un lado, el formato de difusion permite generar bloques completos de tokens en paralelo, lo que se traduce en velocidades de decodificacion muy altas (1.354 tokens/s en una RTX 5090 con CUDA); por otro, las cuantizaciones no lineales de 3 y 4 bits reducen el peso a 11,37 GB y 14,23 GB respectivamente, lo que permite ejecutarlo en equipos de escritorio con 16 o 24 GB de memoria.

El modelo esta publicado bajo licencia Apache-2.0, lo que facilita su uso comercial y su integracion en herramientas de desarrollo locales. La version distribuida por Desert Ant Labs es una conversion cuantizada del modelo original `google/diffusiongemma-26B-A4B-it`, orientada a ejecucion on-device en macOS (Apple silicon con Metal), Linux y Windows (CUDA, Vulkan o CPU).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts con difusion por bloques y atencion bidireccional sobre canvas de 256 tokens |
| Parametros totales | 26B |
| Parametros activos | 4B por pasada forward |
| Longitud de contexto | No disponible (el canvas de difusion es de 256 tokens; no se indica la ventana de contexto total) |
| Tipos de cuantizacion | NL3 (3 bits no lineal, Desert Ant Silver, 11,37 GB) y NL4 (4 bits no lineal, Standard, 14,23 GB) |
| Idiomas soportados | Ingles y multilingue (segun metadatos de la model card; lista de idiomas no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.antk` (formato propietario del SDK Desert Ant); tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

DiffusionGemma 26B-A4B es un modelo MoE de 26.000 millones de parametros con 4.000 millones activos por pasada forward. Su rasgo diferencial es el mecanismo de generacion: en lugar de decodificar token a token de forma autorregresiva, aplica un proceso de difusion que desruida bloques de tokens en paralelo mediante atencion bidireccional sobre un lienzo de 256 tokens. Esto implica que el modelo no dispone de un ajuste de "drafting" como en la decodificacion especulativa, ya que escribe un bloque completo cada vez.

Los pesos distribuidos por Desert Ant Labs son una conversion cuantizada del modelo original `google/diffusiongemma-26B-A4B-it` de Google DeepMind. La cuantizacion no lineal se aplica a los expertos MoE, la atencion densa, el MLP, el modulo de self-conditioning y los embeddings atados. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El repositorio se encuentra en estado beta y se actualiza de forma independiente al modelo upstream.

## Capacidades

- Generacion de texto en ingles y otros idiomas (lista concreta no disponible).
- Generacion de codigo: evaluado en LiveCodeBench v6 con un 45,8 % en la cuantizacion NL4.
- Razonamiento matematico: 90,1 % en GSM8K (NL4) y 89,1 % en NL3.
- Conocimiento general y razonamiento: 73,7 % en MMLU-Pro (NL4).
- Seguimiento de instrucciones: 35,7 % en IFBench (NL4) y 37,0 % en NL3.
- Tool calling / function calling: evaluado con BFCL v3 (31,0 % en NL4, 32,3 % en NL3); la model card indica que Gemma 4 incorpora una plantilla nativa de tool-call a partir de la CLI 1.0.6.
- Generacion estructurada: la model card menciona "structured rewrites" y pruebas con prompts de JSON.
- Ejecucion local on-device en macOS, Linux y Windows con retrocesos Metal, CUDA, Vulkan y CPU.
- Control de opciones de difusion mediante `LLMDiffusionOptions` y previsualizacion del desruido en vivo.

## Casos de uso

- Generacion de codigo en local para desarrolladores: el modelo puede generar funciones y fragmentos de codigo en un portatil con Apple silicon o una GPU consumer, sin enviar datos a servicios externos, gracias a las cuantizaciones de 11,37 GB (NL3) y 14,23 GB (NL4).
- Reescritura estructurada de documentos: su capacidad para generar bloques completos de tokens en paralelo encaja con tareas de transformacion de texto (JSON, tablas, plantillas) donde la salida debe seguir un esquema fijo.
- Asistentes conversacionales de escritorio: la model card lo etiqueta como `conversational` y `text-generation`, por lo que puede integrarse en aplicaciones de chat locales mediante el SDK Swift o la CLI.
- Razonamiento matematico asistido: con un 90,1 % en GSM8K, es adecuado para tutoria o resolucion de problemas aritmeticos de nivel escolar en entornos sin conexion.
- Evaluacion y prototipado rapido de agentes: el soporte de tool calling (BFCL v3 ~31 %) permite construir prototipos de agentes multi-paso en local antes de migrar a modelos mayores.
- Inferencia de alta velocidad en servidores con GPU: los 1.354 tokens/s medidos en una RTX 5090 lo hacen viable para tareas batch de generacion o reescritura en pipelines internos.
- Desarrollo de aplicaciones Swift en Apple silicon: el SDK ofrece integracion nativa con el producto `LLM` de Desert Ant Core, lo que facilita incrustar el modelo en apps macOS.

## Benchmarks y rendimiento

Resultados de calidad publicados por Desert Ant Labs (evaluacion greedy, `temperature=0`, Desert Ant SDK 7.0.3):

| Benchmark | Standard 4-bit (NL4, 14,23 GB) | Desert Ant Silver (NL3, 11,37 GB) |
|---|---:|---:|
| GSM8K (1.319) | 90,1 % | 89,1 % |
| MMLU-Pro (2.000) | 73,7 % | 73,4 % |
| BFCL v3 (3.641) | 31,0 % | 32,3 % |
| IFBench (300) | 35,7 % | 37,0 % |
| LiveCodeBench v6 (131) | 45,8 % | 42,0 % |

Velocidad de decodificacion (tokens/s, media de cuatro prompts con 256 tokens generados, semilla 42):

| Dispositivo | Silver (NL3) | Standard (NL4) |
|---|---:|---:|
| NVIDIA RTX 5090 (32 GB, CUDA) | 1.354 | 1.328 |
| NVIDIA RTX 5090 (32 GB, Vulkan) | 95,2 | No disponible |
| Mac Studio M3 Ultra (96 GB) | 77,3 | 145 |
| Mac mini M6 (32 GB) | 62,5 | 103 |
| AMD Radeon 780M (30 GB unificada, Vulkan) | 14,8 | No disponible |

No se han publicado comparaciones directas con modelos similares en la informacion disponible. Tampoco se midieron llama.cpp ni MLX; la model card indica que el llama.cpp principal no soportaba DiffusionGemma en el momento de la medicion.

## Requisitos de hardware

- VRAM/memoria necesaria: 16 GB o mas para Desert Ant Silver (11,37 GB de pesos); 24 GB o mas para Standard 4-bit (14,23 GB).
- GPU recomendadas: NVIDIA RTX 5090 (32 GB) para maximizar throughput con CUDA (1.354 tokens/s); Mac Studio M3 Ultra (96 GB) o Mac mini M6 (32 GB) con Metal; AMD Radeon 780M (30 GB unificada) con Vulkan para uso basico (14,8 tokens/s).
- Cabe en GPU consumer: si, en equipos con al menos 16 GB de memoria (por ejemplo, Mac con Apple silicon y 16 GB o GPU con 16 GB+ para la variante NL3).
- Opciones de despliegue: SDK Desert Ant (Swift, C ABI para CUDA, CLI `da run` y `da bench`); soporte Metal, CUDA, Vulkan y CPU. No hay soporte documentado para vLLM, TGI, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: 1.354 tokens/s en RTX 5090 con CUDA; 145 tokens/s en Mac Studio M3 Ultra con NL4; 14,8 tokens/s en Radeon 780M con Vulkan. La decodificacion es por bloques de 256 tokens, sin opcion de drafting.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (no se incluyen resultados de modelos de la misma categoria ni de tamano similar). La unica referencia disponible es el modelo base upstream `google/diffusiongemma-26B-A4B-it`, del que esta version es una conversion cuantizada; no se han publicado en esta ficha sus metricas para comparar directamente.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| diffusiongemma-26b-a4b (Desert Ant) | 26B totales / 4B activos | No disponible (canvas 256 tokens) | Apache-2.0 | `.antk` | Hugging Face, SDK Desert Ant |
| google/diffusiongemma-26B-A4B-it | 26B totales / 4B activos | No disponible | Apache-2.0 | No disponible en esta ficha | Hugging Face (upstream) |

## Limitaciones y advertencias

- Estado beta: la model card marca la conversion como "Beta", por lo que la estabilidad de la API y de los pesos puede cambiar entre versiones.
- Alucinacion: no se han publicado estudios especificos sobre tasas de alucinacion; como cualquier LLM, existe riesgo en tareas factuales, especialmente con cuantizacion de 3 bits.
- Rendimiento en tool calling e instrucciones: BFCL v3 (~31 %) e IFBench (~36-37 %) son relativamente bajos, lo que limita su fiabilidad en agentes complejos o seguimiento estricto de instrucciones.
- Idioma: la lista concreta de idiomas no esta disponible; aunque se etiqueta como multilingue, el entrenamiento y las evaluaciones publicadas se centran en ingles.
- Contexto: no se especifica la ventana de contexto total; el canvas de difusion de 256 tokens es el mecanismo de generacion por bloque, no necesariamente el limite de contexto del modelo.
- Compatibilidad de herramientas: llama.cpp principal no soportaba el modelo en el momento de las mediciones; no hay soporte documentado para vLLM, TGI u Ollama.
- Licencia: Apache-2.0 permite uso comercial, pero los pesos son una conversion de terceros y el modelo upstream debe verificarse por separado.
- Formato propietario: los pesos `.antk` solo se cargan con el SDK Desert Ant, lo que introduce dependencia de un proveedor concreto.
- Rendimiento en Vulkan: la caida de 1.354 a 95,2 tokens/s en la RTX 5090 con Vulkan frente a CUDA es significativa y debe tenerse en cuenta al elegir backend.

## Enlaces

- Hugging Face: https://huggingface.co/desert-ant-labs/diffusiongemma-26b-a4b
- Modelo base upstream: https://huggingface.co/google/diffusiongemma-26B-A4B-it
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- CLI: https://github.com/Desert-Ant-Labs/desert-ant-cli
- Guia de difusion: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/diffusion.md
- Instalador macOS/Linux: https://desertant.com/install.sh
- Instalador Windows: https://desertant.com/install.ps1
