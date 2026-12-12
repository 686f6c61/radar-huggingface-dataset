# jesdga/DeepSeek-V4.1-Flash-1017-Basalt

## Resumen

DeepSeek-V4.1-Flash-1017-Basalt es un empaquetado de inferencia local del modelo DeepSeek-V4.1-Flash-1017 de DeepSeek, preparado por el desarrollador jesdga para Basalt, un motor de inferencia local orientado a GPUs NVIDIA Blackwell (sm_120) con API compatible con OpenAI y Anthropic. No se trata de un modelo nuevo entrenado desde cero, sino de una distribución empaquetada que integra pesos cuantizados, la tabla Engram, el proyector de visión, el tokenizador y el drafter DSpark en un único fichero autocontenido.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales y una ventana de contexto de hasta 1.048.576 tokens. La propuesta de valor de este paquete es ejecutar un modelo de gran escala en hardware de consumo o estaciones de trabajo con una sola GPU Blackwell, apoyándose en la RAM del sistema para los expertos que no caben en VRAM. Incluye decodificación especulativa mediante el drafter DSpark y soporte de visión dinámica.

El repositorio acumula 664.445 descargas y 36 likes, con un tamaño total de 1.232,1 GB repartido en tres packs. La licencia es MIT tanto para el modelo como para la cuantización de Unsloth y el motor Basalt. Es relevante ahora porque demuestra la viabilidad de servir modelos MoE de escala frontier en una sola tarjeta Blackwell con rendimiento interactivo, algo que hasta hace poco requería clústeres multi-GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), multimodal con vision |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens (`--max-context`) |
| Tipos de cuantizacion | UD-IQ1_M (Unsloth Dynamic V3.1), UD-IQ2_XXS (Unsloth Dynamic V3.1), NVFP4 (checkpoint de NVIDIA); proyector de vision en BF16, drafter DSpark en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.basalt` (fichero autocontenido: pesos, tabla Engram, proyector de vision, tokenizador y drafter) |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1017 |
| Motor de inferencia | Basalt (fork de Strata, MIT) |
| Hardware objetivo | NVIDIA Blackwell (sm_120), una o dos tarjetas + RAM del sistema |
| Tamano de los packs | 260 GB (UD-IQ1_M), 285 GB (UD-IQ2_XXS), 428 GB (NVFP4) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1017 es un transformer de mezcla de expertos con capacidades multimodales (vision) y una ventana de contexto de hasta 1.048.576 tokens. El empaquetado de Basalt preserva la arquitectura original: no se reentrena ni se modifica el modelo, sino que se cuantizan los pesos y se integran todos los componentes necesarios para la inferencia en un único fichero. La tabla Engram, el proyector de vision (BF16) y el drafter DSpark (Q8_0) provienen de la misma release de Unsloth que las cuantizaciones UD-IQ1_M y UD-IQ2_XXS.

La innovacion tecnica principal del paquete es el motor Basalt, que distribuye los expertos del MoE entre VRAM (una o dos GPUs Blackwell) y la RAM del sistema, e incorpora decodificacion especulativa mediante el drafter DSpark. DSpark genera borradores en ventanas de 3 tokens manteniendo los 32 expertos mas enrutados de cada etapa (2,4 GB de VRAM); los tokens borrador se verifican, de modo que la salida final es la del propio modelo. El motor lee del fichero el formato de chat, la sintaxis de tool calling y el interruptor de modo thinking. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento general en conversaciones multi-turno.
- Procesamiento de imagenes mediante vision dinamica (`--vision dynamic`), codificadas dentro del motor desde el proyector del fichero.
- Soporte de tool calling / function calling: el motor lee la sintaxis de llamada a herramientas del propio fichero.
- Modo thinking conmutable, gestionado por el motor a partir de la configuracion del modelo.
- Razonamiento agéntico multi-paso: la model card menciona sesiones largas de programacion agéntica con un rendimiento medio de unos 85 tok/s.
- Contexto muy largo de hasta 1.048.576 tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Decodificacion especulativa integrada (DSpark) activada por defecto, con salida verificada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Programacion agéntica de larga duracion: el modelo mantiene sesiones extensas con tool calling y contexto de hasta 1M de tokens, con un rendimiento medio medido de unos 85 tok/s en el pack UD-IQ1_M, lo que lo hace adecuado para tareas de refactorizacion o desarrollo iterativo con el agente.
- Analisis de documentos extensos: gracias a la ventana de 1.048.576 tokens puede procesar libros, expedientes o bases de codigo completas en una sola pasada sin trocear el contexto.
- Asistente local con privacidad: al ejecutarse en una sola GPU Blackwell con API compatible con OpenAI y Anthropic, permite desplegar un asistente sin enviar datos a servicios externos, util en entornos con requisitos de confidencialidad.
- Procesamiento de imagenes y documentos escaneados: la vision dinamica permite extraer informacion de capturas, diagramas o formularios dentro del mismo flujo conversacional.
- Automatizacion de atencion al cliente: la ventana de contexto larga y el soporte de tool calling permiten gestionar conversaciones multi-turno con historial extenso e integracion con sistemas internos mediante llamadas a funciones.
- Sustitucion local de APIs en prototipado: la compatibilidad con las APIs de OpenAI y Anthropic facilita migrar prototipos existentes a inferencia local sin reescribir el codigo cliente.
- Investigacion y evaluacion de cuantizaciones: los tres packs (UD-IQ1_M, UD-IQ2_XXS, NVFP4) con metricas de perplejidad y KLD publicadas permiten estudiar el compromiso entre calidad y velocidad en hardware de consumo.

## Benchmarks y rendimiento

Calidad medida con `basalt-bench --quality` sobre 100 fragmentos de wikitext-2 (512 tokens cada uno), comparada con una referencia BF16 de llama.cpp del modelo original (perplejidad de referencia 2,731). Hardware: RTX 5090 a 400 W + RTX 5060 Ti a 180 W como peer.

| Pack | PPL | KLD media | mismo top-1 |
|---|---:|---:|---:|
| UD-IQ1_M | 3,033 | 0,278 | 83,88% |
| UD-IQ2_XXS | 3,107 | 0,241 | 85,15% |
| NVFP4 | no evaluado contra BF16 | no disponible | no disponible |

Velocidad en un solo stream (tokens/s), RTX 5090 a 400 W + RTX 5060 Ti a 180 W como peer, con DSpark activado:

| Pack | prosa | estructurado | chat | prefill, prompt de 64K |
|---|---:|---:|---:|---:|
| UD-IQ1_M | 94 | 179 | 86 | 2.782 |
| UD-IQ2_XXS | 45 | 102 | 40 | 1.363 |
| NVFP4 | 2,8 (con expertos en SSD, 121 GiB de RAM) | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: el drafter DSpark consume 2,4 GB de VRAM; el resto depende del reparto de expertos entre VRAM y RAM. El pack UD-IQ1_M (260 GB) prioriza que mas parte del modelo quepa en RAM; el UD-IQ2_XXS (285 GB) queda mas cerca de BF16 pero es mas lento cuando los expertos desbordan a disco.
- GPU recomendadas: NVIDIA Blackwell (sm_120), como RTX 5090 o RTX 5060 Ti. La model card documenta una configuracion de RTX 5090 a 400 W mas una RTX 5060 Ti a 180 W como peer.
- RAM del sistema: el pack NVFP4 (428 GB) requiere aproximadamente 320 GB de RAM o mas para funcionar bien; con 121 GiB decae a 2,8 tok/s por lectura de expertos desde SSD.
- Cabe en GPU de consumo: si, en Blackwell, con una o dos tarjetas y apoyo de RAM del sistema.
- Opciones de despliegue: motor Basalt (version 0.3.0 o superior para los packs UD; 0.3.3 o superior para el NVFP4), con API compatible con OpenAI y Anthropic. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para estos ficheros `.basalt`.
- Throughput y latencia: ver tabla de velocidad; el prefill de un prompt de 64K alcanza 2.782 tok/s en UD-IQ1_M. Las cifras varian con cada release del motor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Basalt (este) | no disponible (MoE) | 1.048.576 | MIT | Hugging Face, motor Basalt | Empaquetado para inferencia local en Blackwell |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (base) | no disponible (MoE) | no disponible | MIT | Hugging Face | Pesos originales sin cuantizar |
| nvidia/DeepSeek-V4.1-Flash-1017-NVFP4 | no disponible (MoE) | no disponible | MIT | Hugging Face | Checkpoint NVFP4 de NVIDIA |
| unsloth/DeepSeek-V4.1-Flash-1017-GGUF | no disponible (MoE) | no disponible | MIT | Hugging Face | Cuantizaciones UD-IQ1_M y UD-IQ2_XXS en GGUF |

No se dispone de datos de parametros ni de benchmarks comparativos frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El pack NVFP4 no ha sido evaluado contra BF16 en calidad; su rendimiento depende criticamente de disponer de unos 320 GB de RAM, y con menos decae a 2,8 tok/s.
- El pack UD-IQ1_M presenta una perplejidad de 3,033 frente a la referencia BF16 de 2,731 y solo un 83,88% de coincidencia en top-1, por lo que hay perdida de calidad medible respecto al modelo original.
- La cuantizacion agresiva (UD-IQ1_M) puede degradar tareas sensibles a precision, como matematicas o generacion de codigo complejo.
- El rendimiento depende de la version del motor Basalt; la model card advierte que las cifras cambian con cada release.
- La decodificacion especulativa DSpark esta activada por defecto y consume 2,4 GB de VRAM adicionales; puede desactivarse con `--spec 0`.
- No se dispone de informacion sobre sesgos, idiomas soportados ni tasas de alucinacion en la informacion proporcionada.
- Requiere hardware NVIDIA Blackwell (sm_120); no es compatible con generaciones anteriores segun la documentacion del motor.
- Aunque la licencia es MIT, conviene verificar las condiciones del modelo base y de las cuantizaciones de terceros antes de un despliegue comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jesdga/DeepSeek-V4.1-Flash-1017-Basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Checkpoint NVFP4 de NVIDIA: https://huggingface.co/nvidia/DeepSeek-V4.1-Flash-1017-NVFP4
- Cuantizaciones de Unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
- Motor Basalt (GitHub): https://github.com/jesdga95/basalt
- Documentacion del modelo en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/deepseek41.md
- Pagina de precision: https://github.com/jesdga95/basalt/blob/main/docs/precision/deepseek41.md
- Configuracion de modelos y router: https://github.com/jesdga95/basalt/blob/main/docs/configuration/models.md
- Fork Strata: https://github.com/Niko1221/Strata
- Referencia BF16 de llama.cpp: https://github.com/giveen
- Sitio web de Basalt: https://basaltllm.com
