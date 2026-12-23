# ahrazzle/SiliQwen-2.0

## Resumen

SiliQwen-2.0 es una reedición cuantizada y empaquetada de Qwen2.5-1.5B-Instruct, el modelo conversacional de 1.500 millones de parámetros de Qwen, preparada por Moissanite Labs (publicada bajo el usuario ahrazzle). Su objetivo no es ofrecer un asistente alojado de propósito general, sino servir como banco de pruebas para evaluar calidad de cuantización y ejecución «bare-metal» sobre GPU NVIDIA de arquitectura Ampere (`sm_86`).

La propuesta técnica se apoya en un formato propietario de cuantización en celosía (`U-1`, con rotación de Hadamard Sloane `Had.16.3` y realimentación de error basada en la grama de activaciones) a 4,500 bits por peso en las capas `L1..L26` y `lm_head`, mientras que las capas de borde `L0` y `L27` se almacenan en MXFP8 a 8,25 bits para proteger los valores atípicos. El archivo `.slqw` ocupa 912.714.688 bytes (870,43 MiB) e incluye comprobación de integridad Hamming(72,64) SECDED y digests IRIS.

El modelo requiere un motor propio en C++20/CUDA con 49 kernels sin derrame de registros, por lo que no funciona con `transformers` estándar. Su relevancia actual es acotada pero concreta: documenta de forma reproducible cuánta degradación introduce una cuantización agresiva a ~4,5 bits y cómo mitigarla sin salir de GPUs de consumo con 8 GiB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (28 capas, vocabulario de 151.936 tokens, embeddings atados) |
| Parametros totales | 1.500 millones (base Qwen2.5-1.5B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (el motor reserva arena para `B=1 @ 128K` o `B=16 @ 8K`) |
| Tipos de cuantizacion | `U-1` a 4,500 bpw en `L1..L26` y `lm_head`; MXFP8 a 8,25 bpw en `L0` y `L27`; archivo completo a 4,7304 bpw |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 (heredada de Qwen2.5-1.5B-Instruct) |
| Formato de pesos | `.slqw` (archivo propietario de 912.714.688 bytes), no safetensors ni GGUF |

## Arquitectura y entrenamiento

SiliQwen-2.0 no entrena un modelo nuevo: parte de los pesos de Qwen2.5-1.5B-Instruct, un transformer denso de 28 capas con vocabulario de 151.936 tokens y embeddings atados, y aplica un proceso de compresión. Cada bloque de 16 pesos se rota a una base equilibrada mediante la matriz de Hadamard Sloane `Had.16.3` (16x16 con entradas racionales exactas), se redondea y el error de redondeo se propaga al bloque siguiente ponderado por la intensidad real de cada canal de entrada (realimentación de error por grama de activaciones). Las capas primera y última se mantienen en MXFP8 para evitar la pérdida de calidad asociada a los valores extremos.

El empaquetado añade Hamming(72,64) SECDED sobre cada palabra de 64 bits con rollback de doble error a nivel de `(B, t)`, restauración de la instantánea de caché KV y digests Murmur3-fmix32 IRIS que cubren las 255.950.400 palabras de peso y 251.456 palabras por paso. El motor de inferencia consta de 49 kernels con un límite de 48 registros, 0 bytes de pila y 0 bytes de derrame, verificado a nivel de SASS (sin instrucciones LDL/STL). No consta información sobre datos de entrenamiento adicionales, RLHF, DPO ni procesos de ajuste posteriores al modelo base.

## Capacidades

- Generación de texto conversacional en inglés, heredada de Qwen2.5-1.5B-Instruct.
- Razonamiento de varios pasos y respuesta a instrucciones, con calidad degradada respecto a BF16 denso (ver benchmarks).
- Generación de código y matemáticas básicas; el autor reporta que la cuantización elimina el 96,1% de la pérdida de NLL en GSM8K respecto al modelo denso.
- No se documenta soporte de tool calling, function calling ni de agentes en la información disponible.
- Capacidad multilingüe limitada al inglés según la etiqueta de idioma del repositorio.
- Ejecución en GPU `sm_86` mediante motor CUDA Graph propio; no compatible con `transformers`, `llama.cpp` ni `vLLM`.
- Integridad de pesos verificada en tiempo de ejecución con corrección de errores de un bit y rollback ante doble error.

## Casos de uso

- Evaluación de calidad de cuantización: investigadores que comparan esquemas de cuantización a ~4,5 bpw pueden usar este release como referencia reproducible, con métricas de SQNR y NLL publicadas frente a BF16 denso.
- Investigación de rotaciones Hadamard en cuantización: el esquema Sloane `Had.16.3` con realimentación de error por grama de activaciones sirve como implementación de referencia para estudiar el efecto de la rotación en la preservación de señal.
- Prototipado de motores CUDA de bajo nivel: el conjunto de 49 kernels sin derrame y el formato `.slqw` son un caso de estudio para quienes diseñan runtimes de inferencia «bare-metal» sobre Ampere.
- Despliegue en GPU de consumo con 8 GiB: el modelo cabe en una RTX 3080 Laptop con una arena estática de 4.584,44 MiB, lo que permite experimentar con un chat de 1,5B en hardware modesto.
- Pruebas de tolerancia a fallos en memoria: los mecanismos SECDED con rollback de caché KV permiten validar estrategias de recuperación ante errores de bit en pesos cuantizados.
- Análisis de rendimiento en lote: con 203,89 tok/s a `B=1` y 1.430,17 tok/s a `B=16`, es adecuado para medir escalado de throughput en un motor CUDA Graph propio.
- Verificación de integridad de artefactos: los digests IRIS y el verificador `.slqw` sirven para auditar la cadena de custodia de pesos comprimidos en pipelines internos.

## Benchmarks y rendimiento

| Metrica | SiliQwen-2.0 (U-1, 4,5 bpw) | Qwen2.5-1.5B-Instruct BF16 denso |
|---|---|---|
| GSM8K NLL | 1,3276 | 1,3222 |
| WikiText-2 NLL | 2,8495 | 2,8024 |
| SQNR medio de salida | 44,055 dB (+4,893 dB frente a la rotación anterior) | No aplica |
| Capas con mejora de SQNR | 28/28 positivas (p = 0,00025) | No aplica |
| Throughput `B=1` | 203,89 tok/s (2,55x sobre Moissanite Qwen 1.0) | No disponible |
| Throughput `B=16` | 1.430,17 tok/s | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K accuracy) en la información disponible; las cifras anteriores son pérdidas de verosimilitud y métricas de señal, no exactitud de tarea.

## Requisitos de hardware

- VRAM estimada: arena estática de 4.584,44 MiB para `B=1 @ 128K` o `B=16 @ 8K`; el archivo de pesos ocupa 870,43 MiB en disco.
- GPU requerida: NVIDIA con arquitectura Ampere `sm_86` (medido en una RTX 3080 Laptop con 8 GiB). No se documenta soporte para otras arquitecturas.
- Cabe en GPU de consumo: sí, en el hardware medido (RTX 3080 Laptop, 8 GiB); no hay datos para RTX 4090, A100 ni H100.
- Opciones de despliegue: exclusivamente el motor propio de Moissanite-Labs/qwen (C++20/CUDA, 49 kernels, CUDA Graph). No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 203,89 tok/s a `B=1` y 1.430,17 tok/s a `B=16` en la RTX 3080 Laptop; no se publica latencia por token ni tiempo a primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliQwen-2.0 | 1,5B | No disponible | `.slqw`, 4,5 bpw `U-1` + MXFP8 en bordes | Apache 2.0 | Hugging Face, motor CUDA propio |
| Qwen2.5-1.5B-Instruct | 1,5B | No disponible en la información | Safetensors BF16 | Apache 2.0 | Hugging Face, `transformers`, vLLM, llama.cpp |
| Moissanite Qwen 1.0 | 1,5B | No disponible | `.slqw`, rotación Block-H4 | Apache 2.0 | Hugging Face, motor CUDA propio |

Frente al modelo base, SiliQwen-2.0 reduce el tamaño en disco a 870,43 MiB y mejora el throughput en hardware de consumo, a costa de una pérdida pequeña pero medible de calidad (GSM8K NLL 1,3276 frente a 1,3222; WikiText-2 2,8495 frente a 2,8024) y de perder compatibilidad con todo el ecosistema estándar de inferencia. Frente a Moissanite Qwen 1.0, el autor reporta +4,893 dB de SQNR y 2,55x de velocidad a `B=1`.

## Limitaciones y advertencias

- Solo funciona con GPU NVIDIA `sm_86` y un motor CUDA propietario; no es desplegable en `transformers`, vLLM, llama.cpp ni Ollama, lo que invalida su uso en la mayoría de infraestructuras estándar.
- El modelo está orientado a investigación en cuantización, no a uso como asistente alojado de propósito general, según advierte el propio autor.
- Idioma limitado al inglés; no se documenta rendimiento en castellano ni en otros idiomas.
- La cuantización a 4,5 bpw introduce degradación medible frente a BF16 denso, aunque se haya mitigado en un 96,1% en GSM8K.
- Riesgo de alucinación inherente a un modelo de 1,5B parámetros; no se han publicado evaluaciones de fiabilidad factual.
- La licencia Apache 2.0 se hereda del modelo base; conviene verificar las condiciones del repositorio de Qwen para uso comercial.
- El formato `.slqw`, los digests IRIS y el mecanismo SECDED son específicos de este proyecto y no cuentan con soporte de terceros.
- No se documenta soporte de tool calling, agentes ni visión, lo que limita su uso en pipelines de automatización.
- El repositorio tiene 216 descargas y 0 «likes», sin evidencia de adopción ni validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SiliQwen-2.0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Licencia: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct/blob/main/LICENSE
- Repositorio GitHub del motor: https://github.com/Moissanite-Labs/qwen
- Release anterior (Moissanite Qwen 1.0): https://huggingface.co/ahrazzle/Qwen2.5-1.5B-A16-BlockH4-MXFP8-ZeroBackpropES-mlabs
- Colección Moissanite Quant Flagships: https://huggingface.co/collections/ahrazzle/best-in-class-custom-stack-6b09fd348ec8b911eb469008
- Perfil del autor: https://huggingface.co/ahrazzle
