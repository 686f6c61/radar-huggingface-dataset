# ddalcu/Qwen4-35B-A3B-MLX-Serve-8bit

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal desarrollado por el equipo Qwen (Alibaba), publicado originalmente en BF16 bajo licencia Apache 2.0. Esta ficha concreta, `ddalcu/Qwen4-35B-A3B-MLX-Serve-8bit`, es una cuantización afín de 8 bits empaquetada por el usuario ddalcu para su runtime `mlx-serve`, orientada a ejecución local en Macs con chip Apple Silicon. El modelo combina una arquitectura MoE (mezcla de expertos) con atención dispersa y una tabla de embeddings de n-gramas, lo que le permite mantener un contexto de hasta 1 millón de tokens con un coste de atención casi plano.

El modelo declara 35B de parámetros con 3B activos por token, aunque el recuento real de tensores en safetensors asciende a 55.964.571.376 parámetros (incluyendo la torre de visión y la tabla de n-gramas). Resuelve tareas de generación de texto, razonamiento, código y comprensión de imagen y vídeo en un único checkpoint, con modo de pensamiento activado por defecto y soporte de tool calling en formato XML de Qwen.

Su relevancia actual radica en que es el pack de mayor precisión cuantizada disponible de Qwen4-35B-A3B (8 bits afín, grupo 64) y en que incluye la cabeza MTP (multi-token prediction) del checkpoint original para decodificación especulativa, lo que según las mediciones del autor eleva el throughput de decodificación entre un 44% y un 68% en función del tipo de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated DeltaNet, atención dispersa (QSA), hyper-connections y embedding de n-gramas (Engram) |
| Parametros totales | 35B nominales; 55.964.571.376 reales en safetensors (incluye torre de visión y tabla de n-gramas) |
| Parametros activos | 3B por token (256 expertos, 8 activos) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | 8 bits afín, grupo 64; routers y torre de visión en bf16; cabeza MTP en 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con `model-mtp.safetensors` separado para la cabeza MTP |

## Arquitectura y entrenamiento

El tronco del modelo es un transformer MoE de 40 capas con 256 expertos y 8 activos por token, construido sobre Gated DeltaNet. Sobre esa base, Qwen4 introduce tres innovaciones destacables: hyper-connections (el residual tiene 4 flujos y cada bloque lee una mezcla aprendida de ellos y escribe mediante compuertas por flujo), un embedding de n-gramas llamado Engram (una segunda tabla indexada por bigramas y trigramas hasheados de los ids de token, inyectada antes de la capa 1, que funciona como lookup sin coste de cómputo) y Qwen Sparse Attention (QSA), que a partir de 2.048 tokens hace que cada capa de atención lea solo los bloques que un pequeño indexador selecciona para cada consulta, manteniendo la caché KV completa.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El pack se ha convertido desde la release BF16 con el soporte Qwen4 de mlx-lm (PR #2141) sobre MLX 0.32.5, usando `mlx_lm.convert` con 8 bits y grupo 64. Los nombres, dtypes y formas de los tensores coinciden con el pack de visión de 6 bits de mlx-community salvo en el ancho de bits.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento activado por defecto (se desactiva con `"enable_thinking": false` o `"reasoning_effort": "none"`).
- Generación de código y tareas de ingeniería de software, validada por el autor con el agente de codificación pi en la construcción de una web three.js.
- Comprensión de imagen y vídeo a través de una torre de visión estilo Qwen3-VL en bf16.
- Tool calling y function calling en formato XML de Qwen, con parseo y validación de esquema por parte de mlx-serve.
- Razonamiento multi-paso y uso como agente, con decodificación especulativa opcional mediante la cabeza MTP.
- Procesamiento de contexto largo gracias a la ventana de 1M tokens y a la atención dispersa QSA.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistencia de código en local: el modelo puede generar y revisar código en un Mac de 64 GB sin conexión, con decodificación de 118 a 127 tok/s y picos de 202 a 233 tok/s con `--mtp` en respuestas de código, lo que lo hace viable para agentes de codificación interactivos.
- Análisis de repositorios completos: con 1M de tokens de contexto y atención dispersa, puede ingerir bases de código extensas o documentación técnica completa y responder preguntas transversales sin trocear el material.
- Procesamiento de documentos con imagen: al aceptar entrada image-text-to-text, sirve para extraer información de capturas, diagramas, PDFs escaneados o vídeos de formación y resumirlos en texto estructurado.
- Agentes autónomos con herramientas: el soporte de tool calling en XML y el razonamiento multi-paso permiten construir pipelines donde el modelo consulta APIs, ejecuta comandos y encadena acciones con validación de esquema.
- Atención al cliente con contexto largo: la ventana de 1M tokens y la caché de prefijo permiten mantener historiales de conversación muy extensos y reutilizar el prefijo entre turnos sin recalentar.
- Generación de documentación técnica y prose: con 175 tok/s en prosa usando MTP, es adecuado para redactar guías, changelogs o documentación a partir de especificaciones y código.
- Prototipado multimodal en investigación: la combinación de visión, vídeo, contexto largo y licencia Apache 2.0 facilita experimentos académicos sin restricciones de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí reporta mediciones de serving en un M5 Ultra con mlx-serve compilado desde la rama Qwen4:

| Metrica | Valor |
|---|---|
| Decodificación (2k a 8k tokens de contexto) | 118 a 127 tok/s |
| Prefill en primer turno de 2k tokens | 2.994 tok/s |
| Memoria GPU tras la carga | 34,8 GB |
| Pico de memoria GPU a 8k tokens | 36,0 GB (antes de la cabeza MTP, que añade 0,9 GB) |
| Decodificación con `--mtp`, código (400 tokens greedy) | 202 a 233 tok/s frente a 136 a 141 sin MTP (68% de borradores aceptados) |
| Decodificación con `--mtp`, prosa | 175 tok/s frente a 130 sin MTP (44% de borradores aceptados) |

## Requisitos de hardware

- Memoria libre necesaria para cargar: 42,2 GB según el pre-flight de mlx-serve (pesos, warmup y caché KV base); descarga de 57 GB.
- Mac mínimo recomendado: 64 GB de memoria unificada (el working set de GPU es aproximadamente el 75% de la RAM).
- Caché KV: unos 3,6 GB por cada 64k tokens de contexto; `--kv-quant 8` la reduce a la mitad.
- La tabla de n-gramas (20 GB en este pack) se mapea en memoria y se lee desde CPU; si no cabe en la caché de páginas, se transmite desde el SSD y el prefill de prompts largos en frío se ralentiza unas 3 veces.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el pack es exclusivamente MLX para Apple Silicon. Para CUDA habría que usar los pesos BF16 originales o cuantizaciones GGUF/AWQ no incluidas en esta información.
- Despliegue: `mlx-serve --model ddalcu/Qwen4-35B-A3B-MLX-Serve-8bit --serve`, con `--mtp` para decodificación especulativa; el soporte de Qwen4 llega en la release de mlx-serve posterior a 26.12.1. También carga en mlx-lm (que ignora la cabeza MTP).
- Concurrencia: las peticiones de texto se decodifican en lote y la caché de prefijo evita reprefijar turnos de seguimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Memoria para cargar | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B MLX-Serve 8-bit (este pack) | 35B (3B activos) | 1M | 8 bits afín, grupo 64 | 42,2 GB | Apache 2.0 |
| Qwen4-35B-A3B MLX 6-bit (mlx-community) | 35B (3B activos) | 1M | 6 bits | 32,0 GB | Apache 2.0 |
| Qwen4-35B-A3B MLX oQ6e-mtp (mlx-community) | 35B (3B activos) | 1M | 6 bits optimizada con MTP | 33,5 GB | Apache 2.0 |
| Qwen4-35B-A3B MLX 4-bit (mlx-community) | 35B (3B activos) | 1M | 4 bits | 22,8 GB | Apache 2.0 |
| Qwen4-35B-A3B BF16 (release original) | 35B (3B activos) | 1M | bf16 | 74,9 GB | Apache 2.0 |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo frente a modelos de otras familias con parámetros similares.

## Limitaciones y advertencias

- Exclusivo de Apple Silicon: el formato MLX no se ejecuta en GPU NVIDIA ni en CPU x86 sin conversión previa.
- Requiere un Mac de 64 GB como mínimo; en equipos de 32 o 48 GB hay que recurrir a los packs de 4 o 6 bits.
- La tabla de n-gramas de 20 GB puede degradar el prefill en frío si no cabe en la caché de páginas del sistema.
- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo base de Qwen, es previsible que herede sesgos de sus datos de entrenamiento, no documentados aquí.
- Riesgo de alucinación: no cuantificado en la información disponible; el modo de pensamiento activado por defecto puede aumentar la latencia y el consumo de tokens si no se ajusta `reasoning_effort`.
- Idiomas soportados no documentados; no se puede garantizar calidad fuera de los idiomas principales del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el LICENSE del repositorio y las condiciones del modelo base.
- El soporte de Qwen4 en mlx-serve solo está disponible en releases posteriores a 26.12.1; versiones anteriores no cargarán el modelo.
- La cabeza MTP añade 0,9 GB de memoria y su beneficio depende del contenido: 68% de aceptación en código frente a 44% en prosa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ddalcu/Qwen4-35B-A3B-MLX-Serve-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web de MLXServe: https://mlxserve.com
- Código fuente de mlx-serve: https://github.com/ddalcu/mlx-serve
- Pack de 4 bits de mlx-community: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit
- Pack oQ4e-mtp de mlx-community: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Pack de 6 bits de mlx-community: https://huggingface.co/mlx-community/Qwen4-35B-A3B-6bit
- Pack oQ6e-mtp de mlx-community: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
