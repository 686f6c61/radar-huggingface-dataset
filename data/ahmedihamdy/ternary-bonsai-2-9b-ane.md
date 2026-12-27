# ahmedihamdy/Ternary-Bonsai-2-9B-ANE

## Resumen

Ternary-Bonsai-2-9B-ANE es un modelo multimodal de 9.000 millones de parametros derivado de Qwen/Qwen3.5-9B, compilado especificamente para ejecutarse al 100 % en la Apple Neural Engine (ANE) de los Mac con Apple Silicon mediante Core ML. Lo publica el usuario ahmedihamdy como parte de la coleccion Astronomical, un estudio de IA local para macOS, y toma como base el checkpoint ternario en formato MLX de 2 bits de Prism ML (prism-ml/Ternary-Bonsai-2-9B-mlx-2bit) junto con el drafter especulativo DFlash2 de SpaceB-Lab.

El modelo resuelve un problema muy concreto: ejecutar un LLM multimodal de 9B con ventana de 128.000 tokens sin consumir VRAM ni memoria de GPU (0,00 GB), delegando toda la inferencia en el motor neuronal de Apple. Para ello compila las 32 capas del decodificador (24 Gated DeltaNet agrupadas y 8 de atencion GQA), la torre de vision de 27 bloques, la cabeza de vocabulario de 248.320 tokens y un drafter especulativo de 6 capas en 88 funciones de ML Program, con estado persistente (MLState) y encadenado de IOSurface sin copia.

Es relevante ahora porque demuestra que es viable compilar integramente un transformer hibrido cuantizado en ternario para ANE usando solo API publica de Apple, logrando entre 17 y 29 tok/s en conversacion, tool calling y codigo con decodificacion especulativa activa, y liberando por completo la GPU del Mac para otras tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 24 capas Gated DeltaNet agrupadas + 8 capas Grouped-Query Attention, con torre de vision ViT de 27 bloques y drafter especulativo DFlash2 de 6 capas |
| Parametros totales | 9.000 millones (modelo base Qwen/Qwen3.5-9B) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | 128.000 tokens (131.072), con cinco niveles: 8K, 16K, 32K, 64K y 128K |
| Tipos de cuantizacion | Ternaria (base prism-ml/Ternary-Bonsai-2-9B-mlx-2bit, 2 bits en MLX); en ANE los pesos LUT se expanden a bancos densos FP16; escalado residual FP16 1/16 en el drafter |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML ML Program multifuncion (mlprogram, mlmodelc, MLState, IOSurface); 88 funciones compiladas; tamano del repo 19,4 GB, bundle en disco 10,45 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-9B: un decodificador hibrido de 32 capas en el que 24 son Gated DeltaNet agrupadas (una variante de atencion lineal con estado recurrente que reduce el coste cuadratico en contextos largos) y 8 son de Grouped-Query Attention clasica. La cabeza de vocabulario, no atada (untied), tiene 248.320 tokens y se compila en tres funciones: `main`, `verify_8` y `draft_7`. Ademas incorpora una torre de Vision Transformer de 27 bloques para entrada image-text-to-text y un drafter DFlash2 de 6 capas con funciones `draft_round_8` e `ingest_context_64` para decodificacion especulativa con bloques de tamano 8.

La cuantizacion proviene del checkpoint ternario de Prism ML en formato MLX de 2 bits, al que se anaden la vision de Qwen3.5 y el drafter de SpaceB-Lab. La innovacion principal es la compilacion completa a ANE: todas las funciones usan MLState persistente y encadenado zero-copy de IOSurface, con verificacion mediante MLComputePlan que confirma 0 operaciones fuera del motor neuronal en las 88 funciones. Segun la model card, el compilador de Core ML expande los pesos LUT a FP16 densos que se transmiten desde la memoria unificada a unos 205 GB/s, de modo que un pase de verificacion especulativa de 8 o 16 tokens reutiliza los mismos pesos con una latencia similar a un paso de un token. No se publican detalles sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo thinking opcional; la model card menciona las etiquetas think para activarlo y la opcion `/no_think` para respuestas directas.
- Generacion de codigo en Python, con mediciones especificas sobre tareas de codigo y relato.
- Tool calling y function calling en conversaciones multiturno de 5.300 a 5.900 tokens.
- Razonamiento multimodal: entrada de imagen y texto (pipeline image-text-to-text) mediante la torre ViT de 27 bloques.
- Contexto largo nativo de hasta 128.000 tokens con cinco niveles de ventana.
- Decodificacion especulativa DFlash2 integrada con bloques de 8 tokens, incluida verificacion `verify_8` a nivel de 128K.
- Soporte de agentes y razonamiento de varios pasos mediante tool calling y modo thinking.
- Capacidades multilingues: no disponible.
- Streaming y cache de prompt en SSD (`astro_ssd_prompt_cache`) a traves de la aplicacion Astronomical, con rewind de prefijo del drafter en 0 ms.

## Casos de uso

- Asistencia de codigo local en macOS: el modelo mantiene las 24 capas DeltaNet y el drafter especulativo en ANE con 0,00 GB de GPU, de modo que un desarrollador puede generar codigo Python a 25-29 tok/s mientras usa la GPU para compilaciones o renders sin competir por memoria.
- Agente de tool calling multiturno: con 128K de contexto y cache de prompt en SSD, puede sostener conversaciones de 5,3-5,9K tokens con llamadas a funciones repetidas a 17,2-25,1 tok/s y recuperar el prefijo en 1,45 s en el siguiente turno (TTFT 11,2 veces menor).
- Analisis de documentos e imagenes en local: la torre ViT de 27 bloques permite preguntas sobre capturas de pantalla o diagramas sin enviar datos a la nube, gracias al pipeline image-text-to-text.
- Resumen y razonamiento sobre repositorios o contratos largos: los niveles de 64K y 128K permiten procesar documentos extensos en un solo pase, algo relevante para equipos con requisitos de privacidad.
- Copiloto de escritorio integrado en aplicaciones nativas: al ejecutarse como ML Program con MLState, puede insertarse en apps macOS mediante Core ML publico, sin dependencias de CUDA ni de motores externos de GPU.
- Prototipado de investigacion sobre cuantizacion ternaria: sirve como referencia reproducible para evaluar el impacto de expandir pesos ternarios a FP16 en el silicio ANE y validar decodificacion especulativa en hardware de consumo.
- Despliegue en flotas de Mac corporativas: un unico bundle de 10,45 GB en disco, licencia Apache 2.0 y cero uso de GPU facilitan la distribucion gestionada en equipos con memoria unificada de 48 GB o superior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento son de inferencia en Apple M5 Pro con 48 GB de memoria unificada, temperatura 0,7, top_p 0,90 y top_k 20:

| Carga de trabajo | SIN cache de prompt | ANE sin DFlash2 | Con DFlash2 (bloque 8) | Mejora |
|---|---:|---:|---:|---|
| Codigo Python y relato (thinking activado) | Desactivada | 12,8-13,2 tok/s | 25,7-28,9 tok/s | 2,0x-2,2x |
| Chat y tool calling multiturno de 5,3-5,9K | Activada | 12,7 tok/s | 17,2-25,1 tok/s | 1,35x-1,98x |
| Razonamiento abierto de alta entropia | Variable | 12,7 tok/s | ~13-18 tok/s | Se degrada a velocidad simple |
| Respuestas directas sin thinking (`/no_think`) | Desactivada | 12,8 tok/s | 32,4-51,0 tok/s | 3,6-6,1 tokens aceptados por ronda |
| Prefill de prompt de 5,3K (`prompt_32`) | Activada | ~325 tok/s (16,3 s) | 1,45 s en el turno siguiente | 11,2x en TTFT |

## Requisitos de hardware

- Memoria: el bundle residente ocupa 10,45 GB en disco; las pruebas se hicieron en un Mac con 48 GB de memoria unificada. No se especifica el minimo oficial, pero el tamano del bundle y el repo de 19,4 GB sugieren al menos 16-32 GB de memoria unificada.
- GPU: no se requiere VRAM dedicada; el modelo usa 0,00 GB de memoria GPU y 0 operaciones fuera de la Apple Neural Engine.
- Hardware medido: Apple M5 Pro (48 GB). No hay datos publicados para M1, M2, M3 o M4.
- Despliegue: Core ML con ML Program y MLState, integrado en la aplicacion Astronomical para macOS (ultima release en GitHub) y exponible mediante su API local. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que no soportan motores ANE.
- Latencia y throughput: 17-29 tok/s en chat y codigo con thinking y DFlash2; 32,4-51,0 tok/s en respuestas directas sin thinking; prefill de 325 tok/s para 5,3K tokens; TTFT de 1,45 s con cache de prompt en SSD.
- Existe un paquete companion en MLX de 2 bits para GPU (ahmedihamdy/Ternary-Bonsai-2-9B-MLX-2bit-vision-DFLASH2) para quien priorice velocidad sobre el 0,00 GB de GPU.
- Segun la model card, los tieres de 2B (43-48 tok/s) y 4B (34-41 tok/s) de la misma coleccion son mas fluidos para uso diario en ANE.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ejecucion | Licencia | Notas |
|---|---|---:|---|---|---|
| Ternary-Bonsai-2-9B-ANE | 9B | 128K | 100 % Apple Neural Engine, 0,00 GB GPU | Apache 2.0 | 17-29 tok/s con DFlash2; multimodal |
| Ternary-Bonsai-2-9B (MLX 2 bits) | 9B | No disponible en la informacion | GPU de Apple Silicon via MLX | Apache 2.0 | Paquete companion; mas rapido en GPU pero consume memoria de GPU |
| Ternary-Bonsai-2-4B-ANE | ~4B | No disponible en la informacion | 100 % Apple Neural Engine | Apache 2.0 (coleccion) | 34-41 tok/s; menos capaz y mas fluido |
| Ternary-Bonsai-2-2B-ANE | ~2B | No disponible en la informacion | 100 % Apple Neural Engine | Apache 2.0 (coleccion) | 43-48 tok/s; tier mas ligero |
| Qwen3.5-9B | 9B | No disponible | Original sin cuantizar ternaria | No disponible en la informacion | Modelo base del que derivan todos los anteriores |

No hay datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al derivar de Qwen3.5-9B hereda los sesgos del modelo base, que no se documentan en la ficha.
- Riesgo de alucinacion: no se cuantifica; el modo thinking puede producir razonamiento extenso y, segun la model card, en tramos de alta entropia el drafter especulativo apenas aporta y la velocidad cae a 13-18 tok/s.
- La expansion de pesos ternarios LUT a FP16 en ANE hace que el modelo lea 8 veces mas bytes por paso que MLX de 2 bits en GPU, por lo que el rendimiento en ANE es inferior al del paquete MLX; la model card lo reconoce explicitamente.
- Dependencia de plataforma: requiere macOS con Apple Silicon y Core ML; no puede ejecutarse en Linux, Windows ni GPUs NVIDIA o AMD.
- Idiomas soportados no especificados; la calidad multilingue del modelo base puede degradarse tras la cuantizacion ternaria y no hay evaluacion publicada.
- Aunque la licencia es Apache 2.0, los modelos base (Qwen3.5-9B, Ternary-Bonsai-2-9B-mlx-2bit y Qwen3.5-9B-DFlash2) pueden tener condiciones adicionales que conviene revisar antes de uso comercial.
- Los datos de rendimiento proceden de un unico perfil de hardware (M5 Pro, 48 GB) y una unica configuracion de muestreo, con solo 109 descargas y 0 likes en el momento de la consulta.
- El modelo base DFlash2 de terceros (SpaceB-Lab) y el checkpoint de Prism ML son dependencias externas; la reproducibilidad del proceso de compilacion Core ML no esta documentada en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ahmedihamdy/Ternary-Bonsai-2-9B-ANE
- Modelo base ternario: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-mlx-2bit
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-9B
- Drafter DFlash2: https://huggingface.co/SpaceB-Lab/Qwen3.5-9B-DFlash2
- Paquete companion MLX 2 bits: https://huggingface.co/ahmedihamdy/Ternary-Bonsai-2-9B-MLX-2bit-vision-DFLASH2
- Coleccion Apple Neural Engine (2B/4B/9B): https://huggingface.co/collections/ahmedihamdy/ternary-bonsai-2-apple-neural-engine-vision-dflash2-6b2e9afc6769c17fe3c54969
- Sitio de Astronomical: https://getastronomical.com/
- Repositorio GitHub: https://github.com/aosama/astronomical
- Ultima release macOS: https://github.com/aosama/astronomical/releases/latest
- Documentacion de la API local: https://getastronomical.com/local-api.html
- Discord: https://discord.gg/E8a5qmhRhr
