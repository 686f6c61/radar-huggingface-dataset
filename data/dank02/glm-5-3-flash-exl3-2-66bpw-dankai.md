# dank02/GLM-5.3-Flash-EXL3-2.66bpw-DankAI

## Resumen

GLM-5.3-Flash-EXL3-2.66bpw-DankAI es una cuantización EXL3 del modelo GLM-5.3-Flash desarrollado por Z.ai (zai-org), publicada por el laboratorio independiente Dank AI. Se trata de un modelo híbrido MoE de 321.300 millones de parámetros totales con 288 expertos (8 activos por token), comprimido desde el checkpoint original en FP8 hasta 2,66 bits por peso mediante el formato EXL3 de ExLlamaV3. El objetivo declarado es que el modelo completo —pesos, caché KV y sistema operativo— quepa en los 121 GB de memoria unificada de una única NVIDIA DGX Spark (GB10).

La relevancia de esta ficha es doble. Por un lado, demuestra que un modelo de escala 300B+ puede servirse en hardware de escritorio de gama alta con memoria unificada, algo impensable hace pocos años. Por otro, documenta con mediciones reproducibles dos motores de inferencia distintos (ExLlamaV3 estándar y TensorFold) sobre el mismo checkpoint, con mejoras de throughput y latencia de primer token (TTFT) cuantificadas.

El repositorio ocupa 222,9 GB e incluye la torre de visión sin cuantizar (verificada por OCR y lectura de formas) y una cabeza MTP (multi-token prediction) para decodificación especulativa. La licencia es MIT, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (288 expertos, 8 activos) |
| Parametros totales | 55.790.370.910 (según safetensors del repo cuantizado); 321.300 millones en el modelo base |
| Parametros activos | 8 de 288 expertos por token (número exacto de parámetros activos no disponible) |
| Longitud de contexto | 262.144 tokens probados; 786.432 cargan pero no se han benchmarkeado |
| Tipos de cuantizacion | EXL3 a 2,66 bpw; torre de visión en 6 bits; cabeza MTP en 4 bits |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3, 16 shards) |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash es un transformer híbrido de mezcla de expertos con 288 expertos y 8 activos por token, lo que sitúa el cómputo efectivo por token muy por debajo de los 321.300 millones de parámetros totales. La cuantización EXL3 utiliza un esquema de trellis que permite bits por peso fraccionarios (2,66 bpw en este caso), algo que el validador de configuración de Transformers marca como advertencia cosmética porque espera un entero. El autor documenta que ExLlamaV3 y TensorFold derivan el layout de los propios tensores trellis y de las claves `head_bits` y `mtp_bits`, no del campo `quantization_config.bits`.

Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO) no están disponibles en la información proporcionada. La innovación técnica destacable de esta ficha es la cabeza MTP: el checkpoint la incluye y, al habilitarla con un overlay de 64 MiB en bf16 para `eh_proj.weight`, la decodificación especulativa eleva el throughput de 21,6 a 31,4 tok/s (+45%) a costa de crecer de 103,22 a 107,39 GiB de memoria residente, lo que reduce la concurrencia de 4 streams a 1. También destaca el motor TensorFold (Zig/CUDA) con el recetario GB10 de Mia-AiLab, que mejora prefill entre un 25% y un 60% y reduce el TTFT a la mitad en contextos profundos.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento matemático: GSM8K con precisión de 0,975 ± 0,011 (5-shot, n=200) y 0,980 ± 0,010 a temperatura 0.
- Generación de código: HumanEval pass@1 de 0,945 ± 0,018 sobre 164 problemas en sandbox Docker.
- Visión: la torre de imagen se carga sin cuantizar (347 de 347 tensores) y el modelo lee texto en imágenes (OCR verificado con nonces como V5N655, VISION-OK-42 y K7QW2M) y describe formas y colores.
- Decodificación especulativa mediante cabeza MTP, con overlay opcional de 64 MiB.
- Contexto largo: soporta hasta 262.144 tokens con rendimiento estable en decodificación (plano hasta 261k con TensorFold).
- No hay información disponible sobre soporte de tool calling, function calling ni razonamiento multi-paso agéntico en la documentación proporcionada.

## Casos de uso

- Inferencia local en hardware de escritorio de gama alta: el modelo cabe completo en una DGX Spark (GB10) con 121 GB de memoria unificada, lo que permite desplegar un 300B+ MoE sin clúster ni GPU de datacenter. Es adecuado para laboratorios que quieren privacidad total de datos.
- Procesamiento de documentos largos: con 262.144 tokens de contexto y decodificación plana a esa profundidad, se puede usar para resumir o extraer información de contratos, informes o bases de código extensas en una sola pasada.
- Análisis de imágenes con texto: la torre de visión sin cuantizar permite OCR y descripción de formas, útil para digitalizar facturas, tickets o capturas de pantalla en pipelines locales.
- Generación de código asistida: HumanEval de 0,945 pass@1 lo hace apto para autocompletar funciones y resolver problemas algorítmicos en entornos de desarrollo con requisitos de soberanía de datos.
- Razonamiento matemático en entornos educativos o de auditoría: GSM8K cercano a 0,98 permite resolver problemas aritméticos de varios pasos con trazabilidad local.
- Servicio conversacional bilingüe inglés-chino: para atención al cliente o soporte interno en organizaciones que operan en ambos idiomas, con la ventaja de que los datos no salen del equipo.
- Investigación en cuantización extrema: el checkpoint sirve como referencia reproducible para estudiar el impacto de 2,66 bpw en calidad (comparativa documentada entre el pack anterior a 0,920 y el actual a 0,975 en GSM8K).

## Benchmarks y rendimiento

| Benchmark | Resultado | Protocolo |
|---|---|---|
| GSM8K | 0,975 ± 0,011 | Inspect AI, n=200, 5-shot, max_tokens 2500, sampling por defecto |
| GSM8K (temp 0) | 0,980 ± 0,010 | Mismo harness, temperatura 0 |
| GSM8K (con drafter MTP) | 0,980 ± 0,010 | Sin cambios respecto a la ejecución sin drafter |
| HumanEval pass@1 | 0,945 ± 0,018 | 164 problemas, Inspect AI, sandbox Docker |

Rendimiento de inferencia en una DGX Spark (GB10), mismo checkpoint de 104 GB:

| Prompt (tokens) | ExLlama TTFT | ExLlama prefill | ExLlama decode | TF TTFT | TF prefill | TF decode |
|---|---|---|---|---|---|---|
| 8,2k | 12,4 s | 665 tok/s | 19,0 tok/s | 2,7 s | 1.171 tok/s | 21,6 tok/s |
| 32,9k | 34,0 s | 970 tok/s | 16,2 tok/s | 20,9 s | 1.262 tok/s | 21,6 tok/s |
| 127k | 168,9 s | 752 tok/s | 17,2 tok/s | 84,7 s | 1.247 tok/s | 21,5 tok/s |
| 261k | 361,0 s | 723 tok/s | 15,3 tok/s | 176,0 s | 1.212 tok/s | 21,5 tok/s |

Con la cabeza MTP activada en TensorFold: 31,4 tok/s de decodificación (+45% sobre 21,6). Tiempo de carga: 58 s con TensorFold frente a ~60 s con ExLlamaV3.

## Requisitos de hardware

- VRAM/memoria unificada: ~104 GB de pesos en 16 shards; ~114 GB residentes con ExLlamaV3 y 102 GB con TensorFold. Con overlay MTP, 107,39 GiB.
- Hardware validado: una NVIDIA DGX Spark (GB10) con 121 GB de memoria unificada. El modelo está dimensionado específicamente para ese equipo.
- GPU de datacenter: no hay datos publicados sobre A100, H100 u otras GPU discretas; el formato EXL3 y el recetario GB10 están orientados a sm_121.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en ninguna consumer GPU convencional por el tamaño del checkpoint.
- Opciones de despliegue: ExLlamaV3 ≥ 1.7.0 (carga el pack tal cual) y TensorFold (servidor nativo Zig/CUDA con recetario Mia-AiLab, 93 parches de motor, Apache-2.0).
- Concurrencia: 4 streams sin overlay MTP; 1 stream con overlay MTP activado.
- Latencia y throughput: ver tabla de benchmarks. Decodificación plana de 21,5-21,6 tok/s hasta 261k tokens con TensorFold; TTFT de 0,24-0,27 s a ~40 tokens de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GLM-5.3-Flash-EXL3-2.66bpw (este) | 321,3B totales (MoE 288/8) | 262.144 probados | MIT | Hugging Face | Cuantizado a 2,66 bpw para DGX Spark |
| GLM-5.3-Flash (base, FP8) | 321,3B totales | no disponible | no disponible | Hugging Face (zai-org) | Checkpoint original sin cuantizar |
| Mia-AiLab/GLM-5.3-Flash-1210-DGX-Spark | Mismo base | no disponible | Apache-2.0 (recetario) | GitHub / Hugging Face | Recetario de motor y parches GB10, no un checkpoint distinto |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada, por lo que no se incluyen cifras cruzadas.

## Limitaciones y advertencias

- Idiomas: solo inglés y chino; no hay soporte declarado de castellano ni de otros idiomas.
- Contexto: 262.144 tokens verificados; 786.432 cargan pero no se han benchmarkeado, por lo que su rendimiento real es desconocido.
- Visión: la torre se almacena en 6 bits y el recetario TensorFold recomienda `VISION=0` para este pack; la carga sin cuantizar requiere el flujo TensorFold con `-vb 16`.
- Cabeza MTP: cuantizada a 4 bits, el camino de drafter de TensorFold necesita `eh_proj.weight` como overlay en bf16; sin él, `DRAFTER=none` y se pierde el +45% de throughput.
- Advertencia cosmética de Transformers: el validador de configuración espera un entero en `quantization_config.bits` y el valor real es 2,66; Transformers no puede cargar el checkpoint de todos modos.
- Concurrencia limitada: con MTP activo solo cabe 1 stream en una DGX Spark.
- Sesgos y alucinaciones: no hay información publicada sobre evaluación de sesgos o tasas de alucinación en la documentación proporcionada.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo cuantizado frente al original.
- Madurez: el repositorio tiene 453 descargas y 1 like, y las mediciones de calidad se hicieron con n=200, lo que el propio autor califica de "sugerente más que concluyente".

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dank02/GLM-5.3-Flash-EXL3-2.66bpw-DankAI
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Discusión técnica del autor (engine A/B y caveats): https://huggingface.co/dank02/GLM-5.3-Flash-EXL3-2.66bpw-DankAI/discussions/1
- Repositorio del laboratorio: https://github.com/dank0296/spark-quant-lab
- Perfil del autor en X: https://x.com/dank0296
- Motor TensorFold: https://github.com/ashhart/TensorFold
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Recetario GB10 de Mia-AiLab: https://github.com/MiaAI-Lab/GLM-5.3-Flash-1210-DGX-Spark
- Perfil de Mia-AiLab: https://huggingface.co/Mia-AiLab
