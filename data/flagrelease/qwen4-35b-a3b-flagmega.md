# FlagRelease/Qwen4-35B-A3B-FlagMega

## Resumen

Qwen4-35B-A3B-FlagMega es un repositorio de artefactos precompilados específicos por hardware para el modelo Qwen4-35B-A3B, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Qwen y empaquetado por FlagRelease para su despliegue con el runtime FlagMega. El modelo base tiene 35.000 millones de parámetros totales con 3.000 millones activos por token y una arquitectura híbrida de 40 capas que combina atención lineal GDN (30 capas) con atención dispersa QSA (10 capas), además de 256 expertos enrutados más uno compartido por capa, hyper-conexiones de 4 flujos y una tabla de embeddings n-gram por capa (PLE) de 20.000 millones de parámetros.

El valor diferencial de este repositorio no es el modelo en sí, sino la compilación previa de variantes optimizadas para seis plataformas de hardware distintas: NVIDIA RTX 5060 Ti (NVFP4), AMD Ryzen AI Max+ 395 (INT4-gs32), SpacemiT K3 (Q4_K_M), Iluvatar MR100 (W4A16), Qualcomm Snapdragon X2 Elite Extreme (Q4_K_M sobre NPU Hexagon) y ARMv9 CIX P1 (Q4_0). Cada variante se distribuye en una rama independiente del repositorio y se sirve mediante `flagmega serve`, un servidor local compatible con las APIs de Ollama, OpenAI y Anthropic.

Su relevancia actual radica en que resuelve el problema de llevar un modelo MoE de 35.000 millones de parámetros a hardware muy diverso (desde una NPU de portátil hasta aceleradores no-NVIDIA) sin requerir compilación JIT en tiempo de ejecución, gracias a cubins precompilados y backends específicos (Triton-TLE, C++ HIP, Hexagon-GGML, CoreX). El modelo está publicado bajo licencia Apache 2.0 y tiene 143 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 40 capas (30 GDN linear attention + 10 QSA sparse attention), 4-stream hyper-connections |
| Parametros totales | 35B (mas tabla PLE de 20B por capa) |
| Parametros activos | 3B |
| Longitud de contexto | Variable por variante: hasta 256K (RTX 5060 Ti), 64K (SpacemiT K3), 2.048 tokens (Snapdragon X2 Elite Extreme) |
| Tipos de cuantizacion | nvfp4, int4-gs32, q4_k_m, w4a16, q4_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Safetensors / artefactos precompilados FlagMega (cubins, rdata.bin, GGUF en variantes q4_k_m) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE de 40 capas con dos mecanismos de atención diferenciados: 30 capas de GDN (atención lineal) y 10 capas de QSA (atención dispersa). Cada capa dispone de 256 expertos enrutados más un experto compartido, y la red incorpora hyper-conexiones de 4 flujos. Adicionalmente, el modelo cuenta con una tabla de embeddings n-gram por capa (PLE) de 20.000 millones de parámetros, lo que explica el tamaño del repositorio (360,9 GB) pese a que el backbone textual activo sea de 35B con 3B activos.

Los artefactos FlagMega sirven el backbone textual de lenguaje con razonamiento estructurado y tool calling, sin codificador de visión ni MTP habilitado por defecto. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. Las innovaciones técnicas destacables provienen del runtime FlagMega: decodificación especulativa DFlash2 (variante RTX 5060 Ti), KV cache paginada elástica VMM con cuantización INT8-g64, y empaquetado Q4_0X8 con Engram residente en GPU para dispositivos HIP.

## Capacidades

- Generación de texto en el backbone de lenguaje del modelo Qwen4-35B-A3B.
- Razonamiento estructurado (thinking mode mediante etiquetas think) según indica el autor.
- Tool calling / function calling compatible con las APIs de OpenAI, Anthropic y Ollama expuestas por `flagmega serve`.
- Integración directa con Claude Code mediante las variables de entorno `ANTHROPIC_BASE_URL`, `ANTHROPIC_API_KEY` y `ANTHROPIC_MODEL`.
- Capacidades multilingües: no disponible (el campo de idiomas del repositorio está vacío).
- Visión: no incluida en estos artefactos (el codificador de visión no está habilitado por defecto).
- MTP (multi-token prediction): no habilitado por defecto.
- Ejecución en hardware heterogéneo con detección automática mediante `flagmega serve`.

## Casos de uso

- Asistente de código en local: sirviendo el modelo con `flagmega serve` y conectando Claude Code mediante las variables de entorno compatibles con la API de Anthropic, un desarrollador puede tener un agente de programación con tool calling en su propia máquina sin salida a la nube.
- Atención al cliente multi-turno en portátil con NPU: la variante `qualcomm-x2-elite-extreme` ejecuta el modelo sobre la NPU Hexagon v81 con 2.048 tokens de contexto, adecuada para asistentes conversacionales en Windows 11 ARM64 con privacidad total.
- Despliegue en GPU de consumo: la variante `nvidia-rtx5060ti` con NVFP4 y hasta 256K de contexto permite contexto largo (análisis de documentos extensos, revisión de repositorios) en una GPU de 16 GB con decodificación especulativa DFlash2.
- Razonamiento y agentes en equipos de escritorio AMD: la variante `amd-ryzen-ai-max-395` con INT4-gs32 y Engram residente en GPU permite ejecutar el modelo completo en dispositivos HIP de 64+ GiB con backends C++ nativos.
- Inferencia en hardware acelerador no-NVIDIA (Iluvatar MR100): la variante W4A16 con cubins CoreX precompilados facilita pruebas de evaluación de modelos Qwen4 en aceleradores de centros de datos alternativos.
- Evaluación en placas de desarrollo embebidas (SpacemiT K3, 32 GiB): la variante Q4_K_M con contexto 64K y staging NVMe permite desplegar razonamiento con tool calling en hardware RISC-V/ARM de bajo consumo.
- Servidor multi-plataforma en CPU ARMv9 (CIX P1): la variante Q4_0 en C++ permite servir el modelo en servidores ARM sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: variable según variante. La RTX 5060 Ti de 16 GB ejecuta el NVFP4 con KV cache INT8-g64 hasta 256K de contexto; SpacemiT K3 lo ejecuta en 32 GiB de RAM con staging NVMe para partes del modelo; Iluvatar MR100 requiere ~65 GB de disco y RAM de host para la tabla de embeddings de 41 GB.
- GPU recomendadas: NVIDIA GeForce RTX 5060 Ti 16 GB (nvfp4), AMD Ryzen AI Max+ 395 (int4-gs32, HIP gfx1151), Iluvatar MR100 (w4a16), Qualcomm Snapdragon X2 Elite Extreme (q4_k_m sobre NPU), SpacemiT K3 (q4_k_m), ARMv9 CIX P1 (q4_0).
- Consumer GPU: sí, la RTX 5060 Ti de 16 GB cuenta con packing específico. No se indica soporte para otras GPUs de consumo.
- Opciones de despliegue: `flagmega serve` con detección automática de hardware, selección mediante `--hardware` o tag de rama; backends triton, cpp, hexagon-ggml, hip, CoreX. Compatible con servidor local estilo Ollama/OpenAI/Anthropic.
- Latencia y throughput: no disponible.
- Requisitos específicos por variante: la armv9-cix-p1 necesita FlagMega PR #53 o posterior; la qualcomm usa una librería NPU con firmado de pruebas para máquinas de desarrollo; la iluvatar recomienda `export FLAGMEGA_QKV_PIPELINE=0 FLAGMEGA_QWEN4_MAX_CONTEXT=5120`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-FlagMega | 35B (3B activos) | 2K-256K según variante | apache-2.0 | Hugging Face, ModelScope |
| Qwen4-35B-A3B-NVFP4 (RadixArk) | 35B (3B activos) | no disponible | no disponible | Hugging Face |

No se dispone de información suficiente para comparar con alternativas de otros fabricantes (Llama, Mistral, DeepSeek) en parámetros, contexto o rendimiento, ya que no se han proporcionado benchmark ni fichas de modelos competidores en el material disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no cuantificado; el autor no publica evaluaciones de fidelidad.
- Idioma: el campo de idiomas del repositorio está vacío, por lo que no se garantiza cobertura multilingüe; verificar antes de producción.
- La variante Snapdragon X2 Elite Extreme usa una librería NPU con firmado de pruebas orientada a máquinas de desarrollo; no es apropiada para despliegue en producción sin sustituirla por una firmada.
- La variante armv9-cix-p1 requiere FlagMega PR #53 o una versión posterior; versiones anteriores fallarán.
- Los artefactos son específicos por hardware: usar el comando `flagmega serve` con el tag correcto; intentar servir una variante en hardware no coincidente puede fallar o degradar el rendimiento.
- El modelo se sirve sin codificador de visión ni MTP por defecto; quienes necesiten multimodalidad deben recurrir al modelo base Qwen/Qwen4-35B-A3B.
- El repositorio ocupa 360,9 GB, pero cada rama por variante es más ligera; clonar la rama adecuada evita descargar el total.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B por si añade cláusulas propias de uso aceptable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FlagRelease/Qwen4-35B-A3B-FlagMega
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF Q4_K_M: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Variante NVFP4 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Variante INT4-gs32 (AMD): https://huggingface.co/amd/Qwen4-35B-A3B-fp16-ve-fp16-int4-rtn-gs32
- Runtime y compilador FlagMega: https://github.com/flagos-ai/FlagMega
- PR #53 de FlagMega: https://github.com/flagos-ai/FlagMega/pull/53
- Ejemplo SpacemiT K3: https://github.com/flagos-ai/FlagMega/tree/main/examples/04-qwen4-35b-a3b/spacemit-k3-q4_k_m
- Ejemplo RTX 5060 Ti: https://github.com/flagos-ai/FlagMega/tree/main/examples/04-qwen4-35b-a3b/nvidia-rtx5060ti-nvfp4
- Ejemplo Ryzen AI Max+ 395: https://github.com/flagos-ai/FlagMega/tree/main/examples/04-qwen4-35b-a3b/amd-ryzen-ai-max-395-int4-gs32
- Ejemplo Iluvatar MR100: https://github.com/flagos-ai/FlagMega/tree/main/examples/04-qwen4-35b-a3b/iluvatar-mr100-w4a16
- Ejemplo Qualcomm X2 Elite Extreme: https://github.com/flagos-ai/FlagMega/tree/main/examples/04-qwen4-35b-a3b/qualcomm-x2-elite-extreme-q4_k_m
- Mirror en ModelScope: https://modelscope.cn/models/FlagRelease/Qwen4-35B-A3B-FlagMega
