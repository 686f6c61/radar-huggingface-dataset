# litert-community/Qwen3-4B

## Resumen

Qwen3-4B es un modelo de lenguaje de 4.000 millones de parámetros desarrollado por el equipo Qwen de Alibaba. Esta ficha concreta corresponde a la variante publicada por la comunidad litert-community, que distribuye el modelo original convertido al formato LiteRT-LM para inferencia en dispositivo (on-device), tanto en Android como en escritorio. El repositorio contiene dos artefactos cuantizados: uno con pesos INT8 por canal y caché KV en float32, y otro con pesos INT4 dinámicos en bloques de 32 con activaciones FP32 y operaciones compuestas para GPU.

El modelo base es un transformer decoder-only denso de la familia Qwen3, con 4.000 millones de parámetros y una ventana de contexto nativa mucho mayor que la que exponen estos artefactos LiteRT-LM, limitados a 4.096 tokens por defecto. La relevancia de esta variante es que permite ejecutar un modelo de 4B con modo de razonamiento y soporte de tool calling directamente en smartphones y equipos de escritorio, sin necesidad de servidores GPU, con velocidades de decodificación de entre 10 y 19 tok/s en dispositivos móviles de gama alta y hasta 87 tok/s en GPU de escritorio vía WebGPU.

La licencia Apache 2.0 del modelo base facilita su uso comercial. El repositorio tiene 9.435 descargas y 12 likes en el momento de la consulta, y fue creado en abril de 2026 con actualizaciones posteriores en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen3) |
| Parametros totales | 4.000 millones (aproximado, modelo base Qwen3-4B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens por defecto en los artefactos LiteRT-LM; caché exportada de 32.768 tokens en el artefacto INT4 dinámico |
| Tipos de cuantizacion | INT8 por canal con KV float32; INT4 dinámico en bloques de 32 con escalas FP y activaciones FP32; embeddings en INT8 weight-only en la variante mixta |
| Idiomas soportados | en (inglés, según metadatos del repo); el modelo base Qwen3 soporta multilingüismo amplio, pero esta ficha solo declara inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | .litertlm (LiteRT-LM); no se distribuyen safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B es un transformer decoder-only denso con atención multi-cabeza con QK-norm, RoPE y SwiGLU en las capas feed-forward. Incorpora un modo de razonamiento (thinking) que emite trazas de razonamiento en un canal separado antes de la respuesta final, y soporta tool calling parseado por el runtime. Los artefactos de este repositorio no reentrenan el modelo: son exportaciones cuantizadas del checkpoint original de Hugging Face mediante LiteRT Torch.

La conversión más reciente (`qwen3_4b_mixed_int4.litertlm`) se generó con `export_hf` en el commit `0a81bf6f3` con `--apply_gpu_composites=True`, aplicando cuantización dinámica INT4 en bloques de 32 con escalas en coma flotante y activaciones FP32. Las proyecciones lineales elegibles usan INT4 blockwise, los embeddings de tokens usan INT8 weight-only, y las rutas de normalización, reducción y la caché KV permanecen en coma flotante. Se aplican operaciones compuestas StableHLO de LiteRT-LM para RMSNorm, QK-norm, RoPE, atención, SwiGLU y actualización de caché KV, y se fusionan las proyecciones QKV y Gate/Up. La exportación usó longitudes de prefill de 128 y 1024 y una caché de 32.768 tokens, aunque el contexto por defecto en metadatos es de 4.096. No se dispone de información sobre el número de tokens de entrenamiento ni la composición del dataset del modelo base en la información proporcionada.

## Capacidades

- Generación de texto en inglés con modo de razonamiento activado por defecto (desactivable con `enable_thinking=false`); las trazas de razonamiento se emiten en el canal de pensamiento mediante etiquetas think.
- Razonamiento multi-paso y aritmética, verificado en pruebas con preguntas cortas y una pregunta aritmética en CPU y GPU.
- Tool calling y function calling: el runtime de LiteRT-LM parsea las llamadas a herramientas con la plantilla de chat oficial de Qwen3.
- Soporte de agentes con razonamiento multi-paso, limitado por la ventana de contexto de 4.096 tokens.
- Capacidades multilingües del modelo base Qwen3 (no declaradas explícitamente en este repo, que solo lista inglés).
- Ejecución on-device en Android (GPU OpenCL y CPU) y escritorio (GPU WebGPU y CPU) mediante LiteRT-LM.
- No se declaran capacidades de visión ni audio en esta variante.

## Casos de uso

- Asistentes conversacionales en smartphone sin conexión: el artefacto INT4 dinámico ocupa 2.167,64 MiB y decodifica a 19,5 tok/s en una Galaxy S26 con GPU OpenCL, lo que permite respuestas fluidas en conversaciones multi-turno dentro de los 4.096 tokens de contexto.
- Automatización de tareas en el dispositivo con tool calling: el runtime parsea llamadas a funciones, de modo que el modelo puede invocar APIs locales (calendario, contactos, ajustes) en aplicaciones Android sin enviar datos a la nube.
- Razonamiento aritmético y resolución de problemas en entornos sin conectividad: el modo thinking permite trazas de razonamiento paso a paso, útil en aplicaciones educativas o de cálculo en campo.
- Procesamiento de documentos cortos en el borde: con 4.096 tokens de contexto se pueden resumir correos, notas o fragmentos de contratos directamente en el dispositivo, manteniendo los datos localmente.
- Prototipado de agentes en escritorio con WebGPU: en una AMD Radeon AI PRO R9700 el modelo prellena a 1.327 tok/s y decodifica a 87,5 tok/s con 1.697 MB de huella, adecuado para demos y desarrollo de flujos agénticos sin infraestructura de servidor.
- Despliegue en dispositivos de gama media y entrada: en el TECNO LJ9 el modelo decodifica a 10,86 tok/s con 4.906 MB de huella, suficiente para asistentes de texto en aplicaciones de campo, logística o atención al cliente embebida.
- Evaluación comparativa de runtimes on-device: los dos artefactos (INT8 y INT4) permiten medir el compromiso entre precisión, tamaño y velocidad en distintos backends (OpenCL, WebGPU, CPU).

## Benchmarks y rendimiento

Datos de rendimiento medidos por el autor en dispositivos comerciales. Benchmark de escritorio: AMD Radeon AI PRO R9700 con LiteRT-LM WebGPU, 256 tokens de prefill y 32 de decode. Filas Android: LiteRT-LM v0.13.1 con GPU OpenCL, 256 tokens de prefill y 64 de decode.

| Dispositivo / backend | Prefill (tok/s) | Decode (tok/s) | TTFT (s) | Huella privada pico |
|---|---:|---:|---:|---:|
| GPU de escritorio WebGPU | 1327,33 | 87,52 | 0,20 | 1697 MB |
| Samsung SM-S937U1 GPU OpenCL | 357,57 | 19,14 | 0,77 | 1609 MB |
| vivo V2502A GPU OpenCL | 170,66 | 12,67 | 1,58 | 4722 MB |
| TECNO LJ9 GPU OpenCL | 104,37 | 10,86 | 2,54 | 4906 MB |

Medición específica del artefacto INT4 dinámico en Galaxy S26 con LiteRT-LM 0.19.0 (GPU OpenCL): 526 tok/s de prefill y 19,5 tok/s de decode con 1.024 tokens de prefill, frente a 369 y 18,9 tok/s del artefacto mixto anterior. No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 5,28 GB para el artefacto INT8 con KV float32; 2.167,64 MiB (unos 2,12 GiB) para el artefacto INT4 dinámico. La huella privada pico medida oscila entre 1.609 MB y 4.906 MB según dispositivo.
- GPU recomendadas: cualquier GPU móvil con soporte OpenCL (Adreno, Mali) o GPU de escritorio con WebGPU. En escritorio se midió con AMD Radeon AI PRO R9700; no se especifican modelos NVIDIA o Apple en la información disponible.
- Cabe en GPU de consumo: sí, el artefacto INT4 cabe en la mayoría de smartphones de gama alta y media-alta; el INT8 requiere al menos 5,3 GB de memoria disponible.
- Opciones de despliegue: LiteRT-LM 0.18.0 o superior para el artefacto INT8 y para la ruta CPU del INT4; LiteRT-LM 0.19.0 o superior para la ruta GPU del INT4 dinámico. El artefacto INT8 funciona con LiteRT-LM 0.18.1 en GPU (Mac) y 0.19.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI para estos artefactos.
- Latencia y throughput: TTFT de 0,20 s en escritorio WebGPU y entre 0,77 y 2,54 s en Android; decode de 10,86 a 87,52 tok/s según dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Qwen3-4B (litert-community, esta ficha) | 4B denso | 4.096 tokens | Apache 2.0 | .litertlm, LiteRT-LM on-device | Modo thinking y tool calling; 19,5 tok/s en Galaxy S26 |
| Qwen/Qwen3-4B (original) | 4B denso | mayor que 4.096 (no especificado aquí) | Apache 2.0 | safetensors, servidor GPU | Checkpoint completo; requiere infraestructura de servidor |
| Artefacto INT8 del mismo repo | 4B denso | 4.096 tokens | Apache 2.0 | .litertlm, LiteRT-LM | 5,28 GB; mayor precisión, mayor huella |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento de esta variante con alternativas de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Contexto efectivo de 4.096 tokens: con el modo thinking activado y sin presupuesto de razonamiento, las trazas de pensamiento pueden consumir el contexto antes de emitir la respuesta final. El artefacto anterior tenía solo 2.048 tokens, lo que agravaba este problema.
- La ruta GPU del artefacto INT4 dinámico requiere LiteRT-LM 0.19.0 o superior; en LiteRT-LM 0.18.1 falla en Mac porque algunos shaders WebGPU no compilan y una prompt corta devolvió un error en lugar de una respuesta.
- Idioma declarado: solo inglés en los metadatos del repositorio, aunque el modelo base Qwen3 es multilingüe; el rendimiento en castellano no está verificado en esta variante.
- Riesgo de alucinación inherente a modelos de 4B, especialmente en tareas de conocimiento factual y razonamiento largo.
- Sesgos del modelo base Qwen3 no documentados en esta ficha; se recomienda evaluar en el dominio de despliegue.
- El repositorio ocupa 23,9 GB, aunque los artefactos individuales son mucho menores; conviene descargar solo el archivo necesario con `hf download` y la revisión concreta.
- Los resultados de rendimiento dependen del SKU del dispositivo, la versión del sistema operativo, el estado térmico, el modo de batería, el backend, la cuantización y la versión del runtime; no están verificados por Samsung, vivo, Qualcomm, MediaTek, Google, MLCommons ni Hugging Face.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y la atribución correspondiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/Qwen3-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-4B/blob/main/LICENSE
- Paper de Qwen3 (referenciado en los tags): https://arxiv.org/abs/2505.09388
- Revisión del artefacto INT4 anterior: `a45912eb8a7b33d6cb92aac6a08524b9463faec0` (descarga con `hf download litert-community/Qwen3-4B qwen3_4b_mixed_int4.litertlm --revision a45912eb8a7b33d6cb92aac6a08524b9463faec0`)
