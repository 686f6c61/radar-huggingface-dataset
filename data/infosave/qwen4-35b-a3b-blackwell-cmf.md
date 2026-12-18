# infosave/Qwen4-35B-A3B-Blackwell-cmf

## Resumen
Qwen4-35B-A3B-Blackwell-cmf es una cuantizacion en formato CMF (NVFP4) del modelo MoE Qwen4-35B-A3B de Qwen, preparada por el usuario infosave para tarjetas NVIDIA Blackwell (compute capability 12.0: RTX 50 y RTX PRO Blackwell). El archivo almacena los expertos en NVFP4, el formato de 4 bits que los tensor cores de Blackwell multiplican directamente, e incluye dos drafters para decodificacion especulativa (DFlash 2 y la cabeza MTP del propio modelo) ademas del codificador visual (ViT de 27 bloques en f16), lo que permite entrada image-text-to-text.

El modelo base es un MoE de 35.000 millones de parametros totales con 3.000 millones activos, segun la nomenclatura A3B, y la cuantizacion busca ejecutarlo en tarjetas de 16 GB o mas mediante paginacion de expertos a RAM. Se ejecuta con cortiq, un motor en Rust sin dependencias de Python, con API HTTP compatible con OpenAI y soporte de decodificacion especulativa. Su relevancia actual radica en que demuestra inferencia de un MoE de 35B en FP4 nativo sobre hardware Blackwell de consumo o profesional con 16 GB de VRAM, con velocidades de decodificacion de cientos de tokens por segundo.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con cabeza MTP y codificador visual ViT de 27 bloques (f16) |
| Parametros totales | 35B (aproximado, segun nomenclatura Qwen4-35B-A3B) |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | Hasta 131.072 tokens (configurable con `CMF_MAX_SEQ=131072`); mediciones de prompt hasta 33.400 tokens |
| Tipos de cuantizacion | NVFP4 (FP4 nativo para tensor cores Blackwell); archivo de 34,8 GB; existe variante `q4tp` de referencia para comparacion de perplexity |
| Idiomas soportados | Ingles (en), ruso (ru), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (formato propio de cortiq), con archivo de vision separado `qwen4-35b-a3b.vision.cmf` y drafters DFlash 2 y MTP |

## Arquitectura y entrenamiento
La arquitectura subyacente es un transformer de tipo mezcla de expertos (MoE) con 35B parametros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso equivalente. La cuantizacion NVFP4 almacena los expertos en 4 bits para aprovechar los tensor cores FP4 de las GPU Blackwell (compute capability 12.0), mientras que el codificador visual se mantiene en f16 en un archivo independiente. El paquete incluye dos drafters para decodificacion especulativa: DFlash 2 y la cabeza MTP (multi-token prediction) del propio modelo, que aceleran la generacion verificando propuestas en paralelo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base, ya que la model card solo documenta la cuantizacion y el despliegue. La innovacion tecnica destacable es el formato CMF con expertos en NVFP4 y paginacion automatica de expertos a RAM cuando no caben en VRAM, junto con una tabla de n-gramas de 11,4 GB que permanece en memoria del sistema y contribuye a la decodificacion especulativa. La cuantizacion reporta una perplexity de 6,787 en wikitext-2 y 2,947 en codigo fuente, frente a 6,818 y 2,960 del archivo `q4tp`.

## Capacidades
- Generacion de texto en ingles, ruso y chino.
- Razonamiento y modo thinking configurable (`enable_thinking`, `reasoning_effort`).
- Generacion de codigo, con ejemplos de funciones Python en la documentacion.
- Comprension de imagenes (image-text-to-text) mediante el codificador visual ViT de 27 bloques en f16.
- Decodificacion especulativa con DFlash 2 y cabeza MTP para acelerar la inferencia.
- Servidor HTTP compatible con OpenAI (`/v1/chat/completions`, `/v1/completions`, `/v1/models`, `/healthz`) con streaming.
- Soporte de entrada de imagenes via `image_url` (data URL, enlace HTTP o ruta local).
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso
- Asistente de codigo en local: el modelo genera funciones Python (por ejemplo, `merge_intervals`) con decodificacion a 1.130 tok/s en JSON y 371 tok/s en prosa sobre RTX PRO 6000, adecuado para autocompletado y generacion en IDE sin depender de la nube.
- Procesamiento de documentos largos: con contexto configurable de hasta 131.072 tokens y prompts de 33.400 tokens procesados en 1,70 s, sirve para resumir o extraer informacion de contratos y articulos extensos.
- Analisis de imagenes en produccion: el codificador ViT permite responder preguntas sobre imagenes de 1600×1200 en 0,48 s (0,79 s en tarjeta de 16 GB), util para inspeccion de calidad, clasificacion visual o accesibilidad.
- Atencion al cliente multilingue: soporta ingles, ruso y chino, con conversaciones multi-turno y streaming mediante API compatible con OpenAI, integrable en backends existentes.
- Despliegue en estaciones de trabajo con 16 GB de VRAM: la paginacion de expertos a RAM permite ejecutar el modelo en tarjetas como RTX 50 de gama media, con 435 tok/s en conversacion y 15,7 GB de pico de memoria.
- Generacion de JSON estructurado: el rendimiento de 1.130 tok/s en salida JSON lo hace adecuado para extraccion de datos y pipelines de automatizacion que requieren respuestas parseables.
- Prototipado de agentes con razonamiento: el modo thinking y `reasoning_effort` permiten ajustar el esfuerzo de razonamiento segun la tarea, aunque el soporte de tool calling no esta documentado.

## Benchmarks y rendimiento
| Metrica | RTX PRO 6000 (96 GB) | Tarjeta limitada a 16 GB |
|---|---|---|
| Decodificacion en conversacion (greedy) | 480 tok/s | 435 tok/s |
| Decodificacion en JSON | 1.130 tok/s | 1.009 tok/s |
| Decodificacion en prosa | 371 tok/s | 339 tok/s |
| Prompt de 16.700 tokens | 0,84 s | 1,23 s |
| Prompt de 33.400 tokens | 1,70 s | 2,33 s |
| Imagen 1600×1200 (lectura y respuesta) | 0,48 s | 0,79 s |
| Pico de memoria en GPU | no disponible | 15,7 GB |
| Pico de RAM del sistema | no disponible | 36 GB |
| Perplexity wikitext-2 | 6,787 (frente a 6,818 de `q4tp`) | no disponible |
| Perplexity codigo fuente | 2,947 (frente a 2,960 de `q4tp`) | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- GPU: NVIDIA Blackwell con compute capability 12.0 (RTX 50, RTX PRO Blackwell). Solo se midio la RTX PRO 6000, completa y limitada a 16 GB.
- VRAM: 16 GB o mas. Por debajo de 26 GB, los expertos mas usados se mantienen en tarjeta y el resto se lee de RAM; con todos los expertos en tarjeta se requieren 24-25 GB para prompts de hasta 33.000 tokens.
- Memoria del sistema: la tabla de n-gramas de 11,4 GB permanece en RAM; en tarjetas de menos de 26 GB tambien los expertos paginados, con un pico medido de 36 GB de RAM en el caso de 16 GB.
- CUDA: controlador NVIDIA y NVRTC y cuBLAS del CUDA Toolkit 12.8 o superior (12.9 o superior para tensor cores FP4). En Linux, `libnvrtc` y `libcublas` en el library path; en Windows, `nvrtc64_120_0.dll` y `cublas64_12.dll` de un toolkit 12.x en PATH (cortiq 0.9.47 no carga las DLL de 13.x).
- Motor: cortiq 0.9.47 o superior compilado con CUDA (`--features cuda`); 0.9.48 o superior para imagenes. Sin CUDA, cortiq 0.9.47 ejecuta los expertos en CPU a 8-13 tok/s medidos en 16 GB.
- Despliegue: `cortiq serve` expone una API HTTP compatible con OpenAI con pagina web en el mismo puerto. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; la primera ejecucion compila los kernels CUDA (algo mas de un minuto) y los cachea en `~/.cache/cortiq/cuda`.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| infosave/Qwen4-35B-A3B-Blackwell-cmf | 35B totales / 3B activos | hasta 131.072 tokens | NVFP4, CMF | Apache 2.0 | Hugging Face, motor cortiq |
| infosave/Qwen4-35B-A3B-cmf | 35B totales / 3B activos | no disponible | CMF (q4tp) | Apache 2.0 | Hugging Face, motor cortiq (otras tarjetas, Mac, CPU) |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | no disponible | pesos originales del modelo base | Apache 2.0 (segun el derivado) | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base; no se dispone de datos de rendimiento de otros MoE de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias
- Restriccion de hardware: solo funciona en GPU NVIDIA Blackwell (compute capability 12.0) con CUDA 12.8 o superior; en otras tarjetas, Mac o CPU debe usarse la variante `Qwen4-35B-A3B-cmf`.
- En tarjetas de menos de 26 GB, la paginacion de expertos a RAM implica un pico de 36 GB de memoria del sistema y latencias mayores.
- La cuantizacion NVFP4 introduce perdida de precision frente a los pesos originales, aunque la perplexity reportada es ligeramente mejor que la del archivo `q4tp`.
- El servidor no verifica API key por defecto y escucha en todas las interfaces si no se especifica `--host 127.0.0.1`, lo que supone un riesgo de exposicion en red.
- Idiomas limitados a ingles, ruso y chino; no se documenta soporte de castellano.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su uso en pipelines que requieran invocacion de funciones.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se aportan datos especificos de evaluacion de fidelidad.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen4-35B-A3B.
- La model card no documenta sesgos conocidos ni datos de entrenamiento del modelo base.

## Enlaces
- Hugging Face: https://huggingface.co/infosave/Qwen4-35B-A3B-Blackwell-cmf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de cortiq: https://github.com/infosave2007/cmf
- Variante CMF para otras tarjetas, Mac y CPU: https://huggingface.co/infosave/Qwen4-35B-A3B-cmf
