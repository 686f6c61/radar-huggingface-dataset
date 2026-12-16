# jesdga/DeepSeek-V4.1-Flash-1017-Basalt

## Resumen

DeepSeek-V4.1-Flash-1017-Basalt es un empaquetado en formato `.basalt` del modelo fundacional DeepSeek-V4.1-Flash-1017, publicado por el usuario jesdga para su uso con Basalt, un motor de inferencia local orientado a GPU NVIDIA Blackwell (sm_120) con API compatible con OpenAI y Anthropic. La arquitectura es un transformer de tipo Mixture-of-Experts (MoE), segun las etiquetas del repositorio, y el modelo base procede de DeepSeek. El paquete incluye los pesos, la tabla Engram, el proyector de vision, el tokenizador y el borrador DSpark para decodificacion especulativa.

Su relevancia radica en que facilita la ejecucion local de un modelo MoE de gran escala sobre hardware Blackwell de consumo o profesional, mediante tecnicas de offload de expertos a RAM del sistema y a SSD cuando no caben en VRAM. Ofrece tres variantes de cuantizacion (UD-IQ1_M, UD-IQ2_XXS y NVFP4) con tamanos de 260 GB, 285 GB y 428 GB respectivamente, y una ventana de contexto de hasta 1.048.576 tokens.

La licencia es MIT, tanto para el modelo original de DeepSeek como para la cuantizacion de Unsloth y para el propio motor Basalt. El repositorio acumula 583.755 descargas y 39 likes en el momento de la consulta, con ultima actualizacion el 15 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`) |
| Tipos de cuantizacion | UD-IQ1_M, UD-IQ2_XXS (Unsloth Dynamic V3.1) y NVFP4 (checkpoint de NVIDIA); tabla Engram MXFP4 en NVFP4, proyector de vision BF16, borrador DSpark Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.basalt` (packs autocontenidos; el modelo base se publica tambien en GGUF via Unsloth) |
| Tamano del repo | 1232.1 GB |
| Libreria | basalt |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1017 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de DeepSeek (familia V4.1-Flash), segun las etiquetas del repositorio (`moe`, `base_model:deepseek-ai/DeepSeek-V4.1-Flash-1017`). El empaquetado Basalt no reentrena ni recuantiza los pesos: cada tensor se almacena tal y como lo publica el GGUF de Unsloth o el checkpoint NVFP4 de NVIDIA. El pack incorpora componentes auxiliares especificos: la tabla Engram (en MXFP4 para el pack NVFP4), un proyector de vision en BF16 y un borrador DSpark en Q8_0.

La innovacion tecnica mas destacable es el motor Basalt, un fork de Strata (MIT) disenado para GPUs NVIDIA Blackwell (sm_120). Soporta decodificacion especulativa con DSpark: por defecto se lanzan ventanas de 3 tokens manteniendo los 32 expertos mas ruteados de cada etapa (2,4 GB de VRAM), y los tokens redactados se verifican, de modo que la salida es la del propio modelo. El motor puede usar una segunda GPU como nivel peer de expertos y RAM del sistema para los expertos que no caben en VRAM. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en el modelo base DeepSeek-V4.1-Flash-1017.
- Vision: soporte de imagenes mediante `--vision dynamic`, codificadas dentro del motor a partir del proyector incluido en el pack.
- Contexto largo: hasta 1.048.576 tokens configurables con `--max-context`.
- Tool calling y function calling: el motor lee la sintaxis de llamadas a herramientas del formato de chat del modelo.
- Modo de pensamiento (thinking): el motor lee el interruptor de pensamiento del propio archivo del modelo.
- Compatibilidad de API: expone endpoints compatibles con OpenAI y Anthropic.
- Decodificacion especulativa con DSpark (activa por defecto, desactivable con `--spec 0`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Sesiones de programacion agentica de larga duracion: el modelo soporta tool calling y contexto de hasta 1.048.576 tokens, con una media de unos 85 tok/s en sesiones agenticas largas segun el autor, lo que permite mantener estado de repositorio y conversacion extensa en una sola ventana.
- Atencion al cliente automatizada: la ventana de contexto de un millon de tokens permite arrastrar historiales multi-turno largos y documentacion de producto sin truncar, y la API compatible con OpenAI facilita la integracion con frameworks existentes.
- Analisis de documentos extensos con imagenes: el proyector de vision integrado (`--vision dynamic`) permite procesar capturas, diagramas o PDFs renderizados junto a texto en la misma peticion.
- Inferencia local en estacion de trabajo Blackwell: con un pack UD-IQ1_M (260 GB) y una RTX 5090 mas una RTX 5060 Ti como peer, el autor reporta 94 tok/s en prosa y 2.782 tok/s de prefill con prompt de 64K, adecuado para desarrollo y prototipado sin depender de la nube.
- Evaluacion y benchmarking de cuantizaciones: el pack incluye metricas reproducibles con `basalt-bench --quality` (PPL, KLD, same top-1 frente a referencia BF16), util para comparar variantes UD-IQ1_M y UD-IQ2_XXS antes de desplegar.
- Despliegue con requisitos de privacidad: al ejecutarse en local con API compatible con OpenAI/Anthropic, encaja en entornos donde los datos no pueden salir de la infraestructura propia.
- Generacion estructurada de alta velocidad: el pack UD-IQ1_M alcanza 179 tok/s en salida estructurada segun la tabla del autor, adecuado para pipelines de extraccion de datos o generacion de JSON a gran volumen.

## Benchmarks y rendimiento

Calidad medida con `basalt-bench --quality` sobre 100 fragmentos de wikitext-2 (512 tokens cada uno), comparada con una referencia BF16 de llama.cpp del modelo original (PPL de referencia 2,731 en las filas evaluadas):

| Pack | PPL | KLD media | Same top-1 |
|---|---:|---:|---:|
| UD-IQ1_M | 3,033 | 0,278 | 83,88% |
| UD-IQ2_XXS | 3,107 | 0,241 | 85,15% |
| NVFP4 | No evaluado frente a BF16 | No evaluado | No evaluado |

Rendimiento en un solo stream con RTX 5090 a 400 W y RTX 5060 Ti a 180 W como peer (tok/s):

| Pack | Prosa | Estructurado | Chat | Prefill, prompt 64K |
|---|---:|---:|---:|---:|
| UD-IQ1_M | 94 | 179 | 86 | 2.782 |
| UD-IQ2_XXS | 45 | 102 | 40 | 1.363 |

El pack NVFP4, en una maquina con 121 GiB de RAM, decodifica a 2,8 tok/s porque la mayoria de sus expertos se leen desde SSD; el autor indica que necesita unos 320 GB de RAM para funcionar bien. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el pack UD-IQ1_M ocupa 260 GB en disco, UD-IQ2_XXS 285 GB y NVFP4 428 GB. El borrador DSpark consume 2,4 GB de VRAM. El motor usa RAM del sistema y SSD para los expertos que no caben en VRAM.
- GPU soportadas: NVIDIA Blackwell (sm_120), como RTX 5090 y RTX 5060 Ti; el autor reporta configuraciones con una Blackwell y opcionalmente una segunda como peer de expertos.
- Cabe en GPU de consumo: si, en el sentido de que el motor puede ejecutar el modelo con una GPU Blackwell de consumo mas RAM del sistema, aunque el rendimiento depende de cuantos expertos residan en VRAM frente a RAM o SSD.
- RAM recomendada: aproximadamente 320 GB o mas para el pack NVFP4; con 121 GiB el rendimiento cae a 2,8 tok/s.
- Opciones de despliegue: motor Basalt (version 0.3.0 o superior para los packs UD, 0.3.3 o superior para NVFP4), con API compatible con OpenAI y Anthropic. El modelo base tambien esta disponible en GGUF de Unsloth para llama.cpp.
- Latencia y throughput: segun la tabla del autor, 94 tok/s en prosa y 2.782 tok/s de prefill con UD-IQ1_M en RTX 5090 + RTX 5060 Ti; unas 85 tok/s de media en sesiones agenticas largas con DSpark activo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Basalt (UD-IQ1_M) | No disponible (MoE) | 1.048.576 tokens | PPL 3,033; 94 tok/s prosa en 5090+5060 Ti | MIT | Hugging Face, formato `.basalt` |
| DeepSeek-V4.1-Flash-1017 (base) | No disponible | No disponible | Referencia BF16: PPL 2,731 | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1017-GGUF (Unsloth) | No disponible | No disponible | Base de las cuantizaciones UD-IQ1_M y UD-IQ2_XXS | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1017-NVFP4 (NVIDIA) | No disponible | No disponible | No evaluado frente a BF16 | MIT | Hugging Face |

Los datos de parametros y contexto de los modelos comparables no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El pack NVFP4 requiere aproximadamente 320 GB de RAM para rendir; con menos, la mayoria de expertos se leen desde SSD y la decodificacion cae a 2,8 tok/s.
- El pack NVFP4 no ha sido evaluado todavia frente a la referencia BF16, por lo que su calidad relativa no esta cuantificada.
- Las cuantizaciones UD-IQ1_M y UD-IQ2_XXS degradan la perplejidad respecto al BF16 (3,033 y 3,107 frente a 2,731) y la coincidencia top-1 se situa en torno al 84-85%.
- El formato `.basalt` es especifico del motor Basalt y no es portable a otros motores; el modelo base si esta disponible en GGUF.
- Los numeros de velocidad varian con cada version del motor, segun advierte el autor.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion del modelo base en la informacion proporcionada.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base de DeepSeek y de las cuantizaciones de Unsloth y NVIDIA antes de desplegar en produccion.
- El modelo base es de gran tamano (repositorio de 1232,1 GB en total), lo que implica requisitos de almacenamiento y de infraestructura considerables.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jesdga/DeepSeek-V4.1-Flash-1017-Basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Cuantizacion GGUF de Unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
- Checkpoint NVFP4 de NVIDIA: https://huggingface.co/nvidia/DeepSeek-V4.1-Flash-1017-NVFP4
- Motor Basalt: https://github.com/jesdga95/basalt
- Documentacion de DeepSeek-V4.1 en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/deepseek41.md
- Documentacion de precision: https://github.com/jesdga95/basalt/blob/main/docs/precision/deepseek41.md
- Documentacion de modelos y router: https://github.com/jesdga95/basalt/blob/main/docs/configuration/models.md
- Fork Strata: https://github.com/Niko1221/Strata
- Web del proyecto: https://basaltllm.com
