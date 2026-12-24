# jnjn/Swift-Qwen4-35B-A3B-AWQ-RTX2080Ti

## Resumen

Swift-Qwen4-35B-A3B-AWQ-RTX2080Ti es una derivación cuantizada del fine-tune Swift-Qwen4-35B-A3B, publicada por el usuario jnjn, con el objetivo explícito de hacer correr un modelo MoE de la familia Qwen4 (35B de parámetros totales y 3B activos, según la nomenclatura del identificador, no verificado) sobre GPUs Turing (SM75), en concreto dos NVIDIA RTX 2080 Ti de 22 GB en tensor parallel de 2. El autor mantiene intacto el backbone de lenguaje del cuantizado previo de Michael6789 (AWQ W4A16 int4, gs128) y sustituye o recuantiza el resto de componentes (lm_head, torre de visión, expertos MTP, tabla PLE/Engram) para que cada pieza tenga un kernel viable en SM75 en vLLM nativo, sin servicios externos de pesos ni plugins de modelo draft.

Es relevante ahora porque el modelo publica una receta de serving reproducible y unas métricas medidas por el autor en hardware antiguo: contexto de hasta 1M tokens con caché KV en fp8_per_token_head, más de 70 tok/s en decodificación single-stream y unos 600 tok/s agregados con 16 hilos concurrentes. También documenta con detalle las restricciones reales de los kernels en SM75 (group sizes rechazados por Humming o Marlin, ausencia de FP8 nativo en Turing), lo que lo convierte en una referencia práctica para cuantizar y desplegar arquitecturas MoE recientes en GPUs sin soporte de FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con torre de visión y módulo MTP; familia Qwen4 (tag `qwen4_moe`), detalles de capas y expertos no disponibles |
| Parametros totales | 35B (según el identificador del modelo; recuento sin verificar por el autor, no se infiere del tamaño de los pesos) |
| Parametros activos | 3B (según el identificador del modelo; recuento sin verificar) |
| Longitud de contexto | Hasta 1M tokens declarados por el autor (validado con `--max_model_len auto` y KV en `fp8_per_token_head`) |
| Tipos de cuantizacion | AWQ W4A16 int4 gs128 (backbone de lenguaje); int4 RTN gs32 (expertos MTP); MXFP8 E4M3 gs32 (lm_head, atención de visión); int4 RTN gs16 y per-channel (MLP y merger de visión); FP8-E4M3 con descarga a disco (tabla PLE/Engram); BF16 en embeddings, gate, hyper-connection y normas |
| Idiomas soportados | Inglés y chino (`en`, `zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con esquema compressed-tensors (96.656 claves, aproximadamente 38,2 GiB / 41.024.399.228 bytes); carga con librería vLLM |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE de la familia Qwen4 con torre de visión (pipeline `image-text-to-text`) y un módulo MTP (multi-token prediction) destinado a decodificación especulativa. El modelo es una derivación cuantizada en dos pasos: parte del fine-tune Swift de ukisai sobre Qwen4-35B-A3B en BF16, pasa por la cuantización completa AWQ W4A16 int4 con group size 128 de Michael6789 y, en esta versión v0.1, se reconfigura para SM75. El backbone de lenguaje (expertos MoE, atención y shared_expert) se conserva tal cual del cuantizado upstream y se ejecuta en kernels Marlin int4.

Los cambios propios de esta derivación afectan a los componentes que el autor necesitaba adaptar a los kernels disponibles en CUDA Capability 7.5: la tabla PLE/Engram se reemplaza por la tabla FP8-E4M3 del modelo dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4 y se sirve mediante descarga a disco (mmap) para liberar VRAM destinada a la caché KV; el lm_head pasa a MXFP8 con group size 32 sobre kernel de emulación; los expertos MTP se cuantizan a int4 RTN gs32 porque Marlin MoE en SM75 solo admite group sizes de -1, 32, 64 y 128; y la torre de visión, originalmente en BF16, se cuantiza con MXFP8 en atención, int4 gs16 en fc1 y merger (kernel Humming) e int4 per-channel forzado en fc2, ya que con TP2 el K por rango es 2152 = 8 × 269 y ningún group size 16 o 32 lo divide, mientras que Humming en SM75 rechaza uint4 con group size menor que 16. No hay información en la model card sobre número de tokens de entrenamiento, composición del dataset, ni uso de RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto y conversación multirrondo en inglés y chino.
- Comprensión de imágenes verificada de extremo a extremo por el autor (texto e imagen como entrada, salida de texto).
- Razonamiento en modo explícito: se sirve con `--reasoning-parser qwen4`, que gestiona las etiquetas think en las respuestas.
- Tool calling y function calling: soporte con `--tool-call-parser qwen4` y `--enable-auto-tool-choice`.
- Decodificación especulativa mediante MTP: carga y draftea correctamente con una tasa de aceptación de aproximadamente el 60 %, aunque en SM75 no produce aceleración neta y se deja desactivada por defecto.
- Contexto largo de hasta 1M tokens, con caché KV en fp8_per_token_head y soporte de prefix caching y chunked prefill en vLLM.
- Capacidades multilingües limitadas a los idiomas declarados: inglés y chino.

## Casos de uso

- Atención al cliente sobre documentos largos: el modelo atiende conversaciones multirrondo con hasta 1M tokens de contexto, de modo que un operador puede cargar manuales, contratos o historiales completos sin trocear, y mantener el diálogo con streaming mediante vLLM.
- Automatización con agentes y herramientas: la combinación de parser de tool calling qwen4, auto tool choice y modo de razonamiento permiten construir bucles multi-paso (consulta a APIs, lectura de ficheros, cálculo intermedio) sobre el endpoint OpenAI-compatible que expone vLLM en el puerto 8002.
- Procesamiento de documentos escaneados y formularios: al admitir imagen y texto como entrada, sirve para extraer campos de facturas o tickets con la torre de visión junto a preguntas de seguimiento sobre el resultado.
- Análisis de imágenes técnicas con razonamiento posterior: para casos como diagnóstico de capturas de pantalla, gráficos o diagramas, el modo de razonamiento permite justificar el resultado a partir de lo que ve el modelo.
- Despliegue en infraestructura heredada: el caso de uso central de esta derivación es ejecutar un MoE de 35B con visión en máquinas con dos RTX 2080 Ti de 22 GB, con unos 600 tok/s agregados en 16 hilos concurrentes, adecuado para laboratorios o equipos que no renovarán GPU a corto plazo.
- Generación y revisión de código asistida en local: con el contexto de 1M tokens se puede alimentar el modelo con árboles de proyecto enteros o repositorios medianos y hacer preguntas de refactorización, siempre que el rendimiento multiconsulta sea suficiente para el flujo de trabajo.
- Investigación sobre cuantización en Turing: la ficha documenta una configuración reproducible de compressed-tensors con kernels Marlin, Humming y emulación MXFP8, útil como plantilla para adaptar otros MoE recientes a SM75.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor sí reporta medidas de rendimiento de serving en 2× RTX 2080 Ti 22G con vLLM `0.36.0rc1.dev802`:

| Metrica | Valor medido |
|---|---|
| Decodificación single-stream | Más de 70 tok/s (sin MTP ni DFlash) |
| Throughput agregado | Aproximadamente 600 tok/s con 16 hilos concurrentes |
| Aceptación de MTP (decodificación especulativa) | Aproximadamente 60 %, sin aceleración neta en SM75 |
| Contexto verificado | 1M tokens (`--max_model_len auto`, KV `fp8_per_token_head`) |
| Visión | Verificada de extremo a extremo, `finish=stop` |

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa aproximadamente 38,2 GiB en disco. El autor lo ejecuta con `--gpu_memory_utilization 0.97` sobre 2× RTX 2080 Ti 22G (44 GB de VRAM total) con tensor parallel de 2; no se documenta un mínimo de VRAM por debajo de esa configuración. La tabla PLE/Engram en FP8 se descarga a disco mediante mmap, por lo que no ocupa VRAM de forma permanente.
- GPU verificadas: 2× NVIDIA RTX 2080 Ti 22G, arquitectura Turing, SM75 (CUDA Capability 7.5). Es la única configuración validada en la model card.
- Compatibilidad consumer: sí, en RTX 2080 Ti. Las rutas de kernel (Marlin int4, Humming int4, emulación MXFP8) dependen de SM75, por lo que en GPUs más modernas no está validado por el autor.
- Software de despliegue: vLLM en la build nativa de sunshinejnjn/qwen4-sm75-sm121a-native (SM75), versión `0.36.0rc1.dev802`. No se menciona soporte para llama.cpp, Ollama ni TGI.
- Ajustes clave documentados: `--tensor-parallel-size 2`, `--kv-cache-dtype fp8_per_token_head`, `--moe-backend marlin`, `--kernel-config '{"linear_backend_per_quant": {"mxfp8": "emulation"}}'`, `--engram-config '{"disk_offload": true, "cpu_offload": false}'`, `--dtype float16`, `--max-num-seqs 32`, `--max-num-batched-tokens 8192`, `--enable-prefix-caching`, `--enable-chunked-prefill`, `--async-scheduling`.
- Latencia y throughput estimados: los valores medidos arriba son la única referencia; no hay datos de latencia p95 ni de tiempo a primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disposicion |
|---|---|---|---|---|---|
| jnjn/Swift-Qwen4-35B-A3B-AWQ-RTX2080Ti | 35B totales / 3B activos (sin verificar) | 1M declarado | en, zh | Apache 2.0 | Derivación cuantizada para SM75, 0 descargas y 0 likes en el momento de la ficha |
| Michael6789/Swift-Qwen4-35B-A3B-AWQ-W4A16-GS128 | 35B totales / 3B activos (sin verificar) | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha (deriva de ukisai/Swift-Qwen4-35B-A3B) | Predecesor directo del que se conserva el backbone de lenguaje |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales / 3B activos (sin verificar) | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Modelo base en BF16; requiere VRAM muy superior a la de esta derivación |
| dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4 | 35B totales / 3B activos (sin verificar) | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Fuente de la tabla PLE/Engram FP8-E4M3 utilizada en esta derivación |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Ámbito de cuantización: el autor advierte explícitamente de que el recuento de parámetros del identificador no está verificado; no se debe inferir el tamaño real de los pesos ni la VRAM a partir de él.
- Compatibilidad de hardware: los kernels seleccionados (Marlin int4, Humming int4, emulación MXFP8) y los ajustes de serving están validados únicamente en 2× RTX 2080 Ti 22G (SM75) con una build concreta de vLLM, no en GPUs Ampere, Ada u Hopper.
- Cuantización agresiva: el backbone de lenguaje corre en int4 W4A16 y el lm_head y la atención de visión en MXFP8 emulado sobre Turing; cabe esperar degradación de calidad frente al modelo BF16 original, aunque no se publican evaluaciones que la cuantifiquen.
- Visión parcialmente reconstruida: la torre de visión pasa de BF16 a MXFP8 e int4, con fc2 forzado a per-channel por restricciones de divisibilidad de group size. La verificación del autor se limita a una prueba cualitativa ("image understanding accurate"), sin benchmark de visión.
- Decodificación especulativa: el módulo MTP solo se carga porque el autor puede draftear, pero en SM75 no ofrece aceleración neta (60 % de aceptación). Debe dejarse desactivada; no debe contarse con ese rendimiento extra.
- Idiomas: solo inglés y chino. No hay evidencia de calidad en castellano ni en otros idiomas.
- Sesgos y alucinación: no se han publicado análisis de sesgos, evaluaciones de seguridad ni tasas de alucinación para esta derivación.
- Descarga a disco de la tabla PLE/Engram: el despliegue asume `disk_offload` con mmap; su rendimiento dependerá del almacenamiento local y no está cuantificado.
- Estado del modelo: versión v0.1, publicada el 2026-12-25, con 0 descargas y 0 likes; no es un modelo validado por la comunidad y conviene probarlo antes de usarlo en producción.
- Licencia: Apache 2.0 según la model card, pero conviene verificar las condiciones del modelo base ukisai/Swift-Qwen4-35B-A3B y de los artefactos reutilizados (tabla FP8 de dealignai) antes de un uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jnjn/Swift-Qwen4-35B-A3B-AWQ-RTX2080Ti
- Modelo base BF16: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Cuantización AWQ W4A16 GS128 de referencia: https://huggingface.co/Michael6789/Swift-Qwen4-35B-A3B-AWQ-W4A16-GS128
- Repositorio de la build nativa de vLLM para SM75: https://github.com/sunshinejnjn/qwen4-sm75-sm121a-native
