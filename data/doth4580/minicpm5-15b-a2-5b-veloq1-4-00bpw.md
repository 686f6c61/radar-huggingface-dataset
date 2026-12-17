# doth4580/MiniCPM5-15B-A2.5B-VeloQ1-4.00bpw

## Resumen

MiniCPM5-15B-A2.5B-VeloQ1-4.00bpw es un paquete de cuantizacion de alta fidelidad del modelo MoE openbmb/MiniCPM5-15B-A2.5B, publicado por el usuario doth4580. El modelo base tiene 15.000 millones de parametros totales y 2.500 millones activos por token, con 28 capas (1 densa SwiGLU y 27 capas MoE de 160 expertos con top-16) y una ventana de contexto de 512.000 tokens. Esta variante cuantiza las 12.960 matrices MoE enrutadas a 4,00 bits por peso (bpw) mediante trellis con ventana L=16, mientras mantiene 309 tensores criticos no enrutados en BF16/FP32 sin perdida.

El paquete reduce el peso en disco 3,09 veces, de 30,01 GB en BF16 a 9,70 GB, con una perdida de calidad muy contenida: KL de 0,02374 nats frente a BF16 en temperatura 1,0 y una coincidencia top-1 del 95,114 % sobre un conjunto de evaluacion de 65.472 predicciones. Es relevante porque permite ejecutar un MoE de 15B con contexto de 512K en GPUs consumer y en el chip GB10 (Blackwell) sin renunciar practicamente a la calidad del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con SwiGLU y Gated Attention por cabeza (sigmoid), 28 capas (1 densa + 27 MoE) |
| Parametros totales | 15.000 millones (metadatos Hub: 1.413.011.680 tensores de pesos; repo 9,7 GB) |
| Parametros activos | 2.500 millones (top-16 de 160 expertos por capa) |
| Longitud de contexto | 512.000 tokens (512K) |
| Tipos de cuantizacion | 4,00 bpw uniforme en matrices MoE (TFP5 v5 / PWV5-2048, trellis L=16); columna densa en BF16/FP32 o BF12 sin perdida; KV cache BF16 o SealKV K4V2 |
| Idiomas soportados | Ingles, chino y codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, formato custom TFP5/PWV5) |

## Arquitectura y entrenamiento

El modelo base combina una capa densa SwiGLU inicial con 27 capas de mezcla de expertos (MoE) de 160 expertos y top-16, con atencion con compuerta sigmoide por cabeza (32 cabezas de consulta y 2 de clave/valor, head_dim=128) y enrutadores sigmoideos con sesgo de correccion FP32. La cuantizacion se aplica exclusivamente a las 12.960 matrices enrutadas (gate_proj, up_proj y down_proj de los 4.320 expertos) mediante el stack VeloQ1: escalado de superbloques por minimos cuadrados en dos pasadas, compensacion secuencial de error CMPQ (lambda=0,05), reajuste acoplado JointQ (aceptado en el 99,96 % de las matrices), alineacion de signos Hadamard codiciosa GHA (arXiv:2612.01389) y rotacion FWHT-128. La calibracion se hizo sobre 393.216 tokens en cuatro dominios (FragCal-DC), sin solapamiento de 32-gramas con el conjunto de evaluacion.

No se dispone de informacion sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF o DPO) en la informacion proporcionada. La innovacion tecnica destacada del paquete es el formato TFP5/PWV5 con ventana trellis de 16, disenado para los kernels de decodificacion con warp-shuffle y prefill con Tensor Cores FP8 de veloGB10 (GB10, Blackwell), manteniendo la columna densa en BF12 sin perdida (0,0000 nats de penalizacion KL frente a BF16).

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento con modo de pensamiento (etiquetas think) y resolucion de problemas matematicos.
- Generacion de codigo y llamadas a funciones con formato XML de MiniCPM5.
- Soporte de tool calling y function calling.
- Razonamiento multi-paso y uso en agentes.
- Contexto largo de hasta 512.000 tokens, con cache KV opcional SealKV K4V2.
- Capacidades multilingues limitadas a ingles y chino.
- Compatibilidad con decodificacion especulativa mediante los taps DWarp-v1 (capas 1, 7, 13, 19 y 25).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 512K tokens de contexto, lo que permite mantener historiales largos y documentos de referencia sin truncar; la cuantizacion a 4,00 bpw reduce el coste de servir el MoE en produccion.
- Generacion de codigo en produccion: soporta tool calling con formato XML y puede integrarse en pipelines de CI/CD para revision de codigo o generacion de parches; la coincidencia top-1 del 96,62 % en el dominio code_tools indica una degradacion minima frente a BF16.
- Asistente de razonamiento matematico: el modo think con etiquetas think permite resolver problemas de GSM8K con una coincidencia top-1 del 95,99 % en el dominio math_think, adecuado para tutoria o verificacion de calculos.
- Analisis de documentos extensos: con 512K de contexto, el modelo puede resumir o responder preguntas sobre contratos, informes o bases de codigo completas en una sola pasada.
- Agentes autonomos multi-paso: el soporte de tool calling y razonamiento multi-paso permite construir agentes que planifican, invocan herramientas y verifican resultados; el contexto largo evita perder el estado de la tarea.
- Despliegue en estaciones de trabajo con GPU consumer: al ocupar 9,70 GB en disco, cabe en GPUs de 16-24 GB (RTX 4090, RTX 5090) y en el chip GB10, lo que facilita prototipado local de un MoE de 15B.
- Servicio de chat bilingue ingles-chino: el modelo cubre ambos idiomas de forma nativa, util para plataformas con usuarios en esas dos comunidades.

## Benchmarks y rendimiento

Los datos disponibles son de fidelidad frente al modelo BF16 de referencia sobre un conjunto held-out de 65.472 predicciones (64 secuencias de 1.024 tokens en cuatro dominios), no de benchmarks estandar como MMLU o HumanEval.

| Paquete y modo de servicio | Dtype denso | KV cache | KL (T=1,0) | KL (T=0,7) | Top-1 | PPL held-out (ΔPPL) | Tap cos DWarp-v1 |
|---|---|---|---|---|---|---|---|
| Gold BF16 (30,01 GB) | BF16 | BF16 | 0 | 0 | 100,00 % | 7,68414 (0) | 1,00000 |
| VeloQ1-4.00bpw (recomendado) | BF12/BF16 | BF16 | 0,02374 | 0,03231 | 95,114 % | 7,73063 (+0,04649) | 0,99756 |
| VeloQ1-4.00bpw + SealKV K4V2 | BF12/BF16 | SealKV K4V2 | 0,03093 | 0,04239 | 94,527 % | 7,71029 (+0,02616) | 0,99670 |
| VeloQ1-4.00bpw + denso FP8 | FP8 E4M3 | BF16 | 0,04590 | 0,06240 | 92,919 % | 7,65199 (-0,03215) | ~0,99 |

Desglose de KL a T=0,7 por dominio: prosa 0,02642, math_think 0,03329, code_tools 0,03464 y chat 0,03489. Top-1 por dominio: code_tools 96,62 %, math_think 95,99 %, chat 94,27 % y prosa 93,59 %. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9,70 GB de pesos en disco mas cache KV; con BF16 y contexto de 512K el consumo de KV crece de forma notable, por lo que en contextos largos conviene SealKV K4V2 o reducir la ventana.
- GPU recomendadas: GB10 (Blackwell, veloGB10) para los kernels nativos; A100, H100 o H200 para despliegue en servidor; RTX 4090 o RTX 5090 (16-24 GB) para uso local con contexto moderado.
- Cabe en GPU consumer: si, en tarjetas de 16 GB o mas con contexto corto o medio; con 512K de contexto completo se necesita memoria adicional para la cache KV.
- Opciones de despliegue: el formato es custom (TFP5/PWV5) y requiere los kernels veloGB10 (gb10_inference) para decodificacion y prefill; no se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL vs BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-VeloQ1-4.00bpw | 15B totales / 2,5B activos | 512K | 0,02374 nats (T=1,0) | Apache 2.0 | Hugging Face (9,70 GB) |
| MiniCPM5-15B-A2.5B-Asym-TFQ5-3.00bpw | 15B totales / 2,5B activos | 512K | 0,05976 nats (T=1,0) | Apache 2.0 | Hugging Face |
| openbmb/MiniCPM5-15B-A2.5B (BF16) | 15B totales / 2,5B activos | 512K | 0 (referencia) | Apache 2.0 | Hugging Face (30,01 GB) |

El paquete VeloQ1-4.00bpw ofrece un KL 2,52 veces menor (-60,3 %) que la variante Asym-TFQ5-3.00bpw, a costa de un mayor tamano en disco, y se mantiene dentro de 0,046 de PPL respecto al modelo BF16 completo.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la cuantizacion anade una pequena deriva (KL 0,02374 nats, top-1 95,114 %).
- La evaluacion de fidelidad se hizo sobre cuatro dominios y 65.472 predicciones; no sustituye a benchmarks estandar ni a evaluaciones de seguridad.
- El formato TFP5/PWV5 es custom y depende de los kernels veloGB10; la portabilidad a otros motores de inferencia no esta garantizada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los kernels asociados deben verificarse por separado.
- El uso de contexto de 512K exige memoria KV considerable; sin SealKV K4V2 el consumo puede ser prohibitivo en GPU consumer.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente sin validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/doth4580/MiniCPM5-15B-A2.5B-VeloQ1-4.00bpw
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Variante Asym-TFQ5-3.00bpw: https://huggingface.co/doth4580/MiniCPM5-15B-A2.5B-Asym-TFQ5-3.00bpw
- Drafter DWarp-v1: https://huggingface.co/doth4580/MiniCPM5-15B-A2.5B-DotH-DWarp-v1
- Paper GHA: arXiv:2612.01389
