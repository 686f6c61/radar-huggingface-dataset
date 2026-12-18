# FahadAlAlawi/Qwen4-35B-A3B-Unbound-Basalt-RTX40

## Resumen

Qwen4-35B-A3B-Unbound-Basalt-RTX40 es una cuantizacion en formato NVFP4 del modelo Qwen4-35B-A3B-Unbound v1.4, una variante "abliterated" y sin censura del Qwen4-35B-A3B original. La publica el usuario FahadAlAlawi como pack listo para Basalt-RTX40, un runtime de inferencia adaptado a GPUs NVIDIA RTX 40-Series (arquitectura Ada). El modelo base lo desarrolla nokeep labs y se distribuye bajo licencia Apache 2.0.

El modelo es un Mixture-of-Experts (MoE) de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token (de ahi el sufijo A3B), con capacidades multimodales de imagen-texto a texto. La version Unbound elimina los mecanismos de rechazo del modelo original y corrige problemas de la version stock: respuestas en idioma incorrecto, llamadas a herramientas inestables y falta de espacio para responder tras el razonamiento.

Es relevante porque demuestra la viabilidad de ejecutar un MoE multimodal de 35B en GPUs de consumo de la generacion Ada mediante cuantizacion NVFP4 (4 bits), con dos packs disponibles de 34,38 GB y 44,62 GB que incluyen la torre de vision, MTP de 1207 y DFlash 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, transformer |
| Parametros totales | 35B (aproximado, segun nomenclatura) |
| Parametros activos | ~3B (sufijo A3B) |
| Longitud de contexto | No disponible (la configuracion de ejemplo usa 8.192 tokens) |
| Tipos de cuantizacion | NVFP4 (4 bits) con tabla de embeddings IQ4_NL o Q8_0; tambien disponibles BF16, FP8, GGUF, MLX 4/6/8-bit |
| Idiomas soportados | Multilingue (no se detalla la lista; se verifico aleman y ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | .basalt (formato propietario de Basalt-RTX40); otros formatos en repos hermanos |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, lo que reduce el coste computacional por token respecto a un modelo denso del mismo tamano. Incluye una torre de vision para entrada imagen-texto a texto, un modulo MTP (multi-token prediction) de 1207 y DFlash 2 para decodificacion especulativa. La variante Unbound v1.4 parte del Qwen4-35B-A3B base y aplica tecnicas de "abliteration" (eliminacion de direcciones de rechazo en los pesos) junto con ajustes que reducen respuestas en idioma incorrecto y estabilizan las llamadas a herramientas.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. La cuantizacion NVFP4 se genero a partir de la revision BF16 de Unbound 1.4, con 20 secciones por pack verificadas mediante checksums internos y una lista SHA-256 publicada.

## Capacidades

- Generacion de texto en modo chat, con soporte de razonamiento y parametro `reasoning_effort`.
- Generacion de codigo y matematicas (se verifico aritmetica simple: 17 * 23 = 391).
- Capacidades multimodales: entrada de imagen y texto (pipeline image-text-to-text).
- Soporte de tool calling / function calling, con mejoras especificas en Unbound 1.4 (Tool-Eval-Bench paso de 87,0% a 91,7% en BF16).
- Capacidades multilingues; se verificaron respuestas correctas en aleman ("Berlin") y ruso ("Париж").
- Escritura creativa (tag creative-writing).
- Modo sin censura ("uncensored", "abliterated"): el modelo puede responder a peticiones que el modelo original rechazaria.
- Decodificacion especulativa mediante MTP y DFlash 2 incluidos en el pack.

## Casos de uso

- Asistente de codigo en local: el modelo soporta tool calling y generacion de codigo, y al ejecutarse en una RTX 40-Series con NVFP4 permite integrarlo en flujos de desarrollo sin depender de APIs externas.
- Atencion al cliente multilingue: las capacidades multilingues verificadas (aleman, ruso) y la ventana de contexto configurable lo hacen apto para conversaciones multi-turno, aunque la longitud maxima de contexto no esta documentada.
- Analisis de imagenes y documentos: al ser image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con instrucciones de texto.
- Generacion de contenido creativo sin restricciones: el caracter "uncensored" lo hace adecuado para escritura creativa donde el modelo stock aplicaria rechazos, siempre con moderacion independiente.
- Agentes multi-paso: el soporte de tool calling y reasoning_effort permite construir agentes que encadenan llamadas a herramientas, con la advertencia de que Unbound puede ejecutar acciones dañinas si no se supervisa.
- Investigacion sobre alineacion y seguridad: la variante abliterated sirve para estudiar el efecto de eliminar direcciones de rechazo en modelos MoE, comparando con el Qwen4-35B-A3B original.
- Prototipado de pipelines multimodales en estaciones de trabajo con GPU Ada: los packs de 34,38 GB y 44,62 GB permiten desplegar un modelo de 35B en una sola GPU consumer de gama alta.

## Benchmarks y rendimiento

Los datos disponibles corresponden al checkpoint BF16 de referencia de Unbound 1.4, no al pack NVFP4 en RTX 40:

| Benchmark | Resultado |
|---|---|
| Tool-Eval-Bench | 91,7% (subida desde 87,0% en v1.3, tres ejecuciones emparejadas) |
| MMLU | 244/300 correctas (subida desde 233 en v1.3) |
| Verificacion de chat (aritmetica, aleman, ruso) | 391, Berlin, Париж correctos en RTX PRO 6000 Blackwell |

No se han publicado resultados de benchmarks del pack NVFP4 en GPUs RTX 40-Series en la informacion disponible. La model card advierte explicitamente que las verificaciones se realizaron en una RTX PRO 6000 Blackwell Server Edition y no constituyen benchmarks de la serie RTX 40.

## Requisitos de hardware

- VRAM estimada: el pack IQ4_NL ocupa 34,38 GB en disco y el pack Q8_0 44,62 GB; la VRAM necesaria sera al menos esa cifra mas overhead de KV cache y runtime.
- GPU recomendadas: el runtime Basalt-RTX40 esta adaptado a NVIDIA RTX 40-Series (Ada), por lo que se orienta a RTX 4090 (24 GB) y RTX 6000 Ada (48 GB). El pack Q8_0 de 44,62 GB no cabe en una RTX 4090.
- Cabe en consumer GPU: si, en GPUs Ada de gama alta; el pack IQ4_NL de 34,38 GB requiere mas de 24 GB, por lo que en una RTX 4090 habria que valorar offload o configuraciones reducidas (no documentado).
- Opciones de despliegue: Basalt-RTX40 (runtime propio, servidor HTTP en el puerto 8090 con endpoint compatible con /v1/chat/completions); existen formatos GGUF, MLX y FP8 en repos hermanos para otros runtimes.
- Latencia y throughput: no disponibles. La model card indica que no se midio la velocidad de drafting ni el contexto maximo utilizable.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-Basalt-RTX40 | 35B totales / ~3B activos (MoE) | No disponible | Apache 2.0 | Pack NVFP4 para Basalt-RTX40 |
| Qwen4-35B-A3B-Unbound (BF16) | 35B totales / ~3B activos (MoE) | No disponible | Apache 2.0 | Hugging Face, BF16 |
| Qwen4-35B-A3B-Unbound-GGUF | 35B totales / ~3B activos (MoE) | No disponible | Apache 2.0 | Hugging Face, GGUF |
| Qwen4-35B-A3B-Unbound-FP8 | 35B totales / ~3B activos (MoE) | No disponible | Apache 2.0 | Hugging Face, FP8 |

No se dispone de datos de benchmarks comparativos frente a modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es "uncensored" y "abliterated": puede responder a peticiones dañinas. La model card recomienda moderacion independiente y aprobacion obligatoria para efectos secundarios fuera del modelo.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La longitud maxima de contexto no esta documentada; la configuracion de ejemplo usa 8.192 tokens.
- Las verificaciones se hicieron en una RTX PRO 6000 Blackwell, no en RTX 40-Series; el rendimiento real en Ada puede diferir.
- No se midio vision, velocidad de drafting ni contexto maximo utilizable.
- El pack Q8_0 (44,62 GB) excede la VRAM de GPUs consumer como la RTX 4090.
- El formato .basalt es propietario del runtime Basalt-RTX40; para otros entornos hay que usar los repos GGUF, FP8 o MLX.
- La licencia Apache 2.0 incluye un termino de atribucion para uso alojado (ver NOTICE del modelo base).
- No se detalla la lista completa de idiomas soportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FahadAlAlawi/Qwen4-35B-A3B-Unbound-Basalt-RTX40
- Modelo base (BF16): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Repositorio Basalt-RTX40: https://github.com/FahadAlAlawi/basalt-RTX40
- Pagina de nokeep labs: https://nokeep.ai/labs/models/qwen4-unbound/
- GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- FP8: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-FP8
- NVFP4: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-NVFP4
- MLX-4bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-4bit
- MLX-6bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-6bit
- MLX-8bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-8bit
- LoRA: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-LoRA
- Informe de benchmarks: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/blob/v1.4/docs/BENCHMARKS.md
- Changelog: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/blob/v1.4/docs/CHANGELOG.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
