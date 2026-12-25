# AegonInfer/Nemotron-Dory2.0-4B-aegon

## Resumen

Nemotron-Dory2.0-4B-aegon es un archivo de pesos preempaquetado en formato `.aegon` v1 del modelo base `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`, publicado por AegonInfer para su motor de inferencia Aegon, un runtime on-device para Android que no requiere SDK propietario y que aprovecha la NPU Hexagon v75 (HMX/HVX) de Qualcomm, la GPU Adreno mediante Vulkan y la CPU. El modelo base es un decoder hibrido de tipo Gated DeltaProduct (GDP) con recurrencia latente elastica, de aproximadamente 4.000 millones de parametros, y esta cuantizado a 4 bits con GPTQ y busqueda de escalas por MSE.

La relevancia de esta ficha reside en que el artefacto distribuye un modelo de 4B listo para ejecutarse en un telefono de gama alta (Snapdragon 8 Gen 3, Galaxy S24 Ultra) con un peso de 2,28 GB y decodificacion de 13,4 a 14,0 tok/s en la NPU con la configuracion por defecto de dos bucles. La arquitectura "looped" permite intercambiar calidad por velocidad configurando entre uno y cuatro bucles por token, lo que da un control fino sobre el compromiso latencia/rendimiento en un dispositivo movil.

Se trata de un repositorio con cero descargas y cero likes en el momento de la consulta, creado el 24 de diciembre de 2026, con licencia OpenMDW-1.1 heredada del modelo base. No se proporciona informacion sobre datos de entrenamiento, idiomas soportados ni resultados de benchmarks de calidad (solo benchmarks de rendimiento en hardware concreto).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder hibrido Gated DeltaProduct (GDP) + Attention con recurrencia latente elastica (1 a 4 bucles configurables por token; 2 por defecto) |
| Parametros totales | ~4B (modelo base NVIDIA-Nemotron-Labs-Dory2.0-4B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_G32: 4 bits simetrico por grupos de 32 con escalas FP16 alineadas a 128 bytes (4,5 bits/peso); RMSNorm en FP32. Calibracion GPTQ + busqueda de escalas MSE (K=2, KL 0,171 -> 0,060) |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | `.aegon` v1 (archivo zero-copy con `mmap`, tensores alineados a 128 bytes, config y tokenizer embebidos); fichero `Nemotron-Dory2.0-4B-q4.aegon` de 2.282.417.792 bytes (2,28 GB / 2,13 GiB) con SHA-256 `956dd20a4c84b59839ef31374ad067167fcfe451e3c9916a3d7b4728e4243e0b` |

## Arquitectura y entrenamiento

El modelo base combina un bloque Gated DeltaProduct (GDP) con atencion en un decoder expandido, y aplica una recurrencia latente elastica: cada token puede procesarse con `K` bucles de computo adicionales (de 1 a 4), con `K=2` como valor por defecto. Esta construccion permite reutilizar los mismos pesos en varias iteraciones del estado recurrente antes de emitir el token, de modo que el coste computacional y la calidad efectiva escalan conjuntamente. El modelo consumidor del repositorio es el archivo calibrativo cuantizado, derivado de los safetensors BF16 oficiales del modelo base de NVIDIA.

Los detalles de preentrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) y cualquier innovacion adicional de entrenamiento no se describen en la model card del repositorio. Lo que si se documenta es el procedimiento de cuantizacion: cuantizacion por grupos de 32 elementos en formato SoA con escalas FP16 alineadas a 128 bytes para permitir cargas directas en Hexagon HMX/HVX, instrucciones DP4A de Vulkan y NEON en CPU; los pesos de normalizacion RMSNorm permanecen en FP32. La calibracion se realizo con GPTQ y busqueda de escalas por MSE, reduciendo la divergencia KL de 0,171 a 0,060 con `K=2`.

## Capacidades

- Generacion de texto autoregresiva en el dispositivo, con pipeline `text-generation`.
- Decodificacion con numero de bucles configurable (`--loops` de 1 a 4) para ajustar latencia y calidad por token.
- Ejecucion en tres backends: NPU Hexagon v75 (HMX/HVX), GPU Adreno 750 mediante Vulkan 1.3 y CPU.
- Arranque zero-copy mediante `mmap` del archivo `.aegon` con config y tokenizer embebidos, sin SDK propietario del fabricante.
- No se documentan capacidades de vision, audio, tool calling, function calling, agentes, modo thinking ni multilingues. La model card no las menciona.

## Casos de uso

- Asistentes locales en Android sin conexion: el archivo de 2,28 GB cabe en memoria y ejecuta en la NPU del Snapdragon 8 Gen 3 con un pico de RSS de 1,93 GiB, lo que permite un asistente de texto residente sin enviar datos a la nube.
- Redaccion y resumen en el dispositivo: con 13,4-14,0 tok/s de decodificacion en Hexagon con `K=2`, es viable generar resumenes y borradores de texto en aplicaciones de notas o correo en un tiempo interactivo.
- Clasificacion y extraccion de informacion offline: para tareas de etiquetado y extraccion estructurada donde la latencia no sea critica, el backend Vulkan ofrece 16,6 tok/s de decodificacion con una decodificacion prefill de 98,0 tok/s para 740 tokens.
- Ajuste de rendimiento segun la bateria: la opcion `K=1` alcanza 19,0 tok/s en NPU (prefill de 301,9 tok/s con 1.159 tokens), util en modo de bajo consumo o en respuestas cortas; `K=3` y `K=4` reducen la velocidad a 10,1 y 8,4 tok/s a cambio de mayor computo por token.
- Prototipado de modelos 4B en movil para investigacion: permite comparar el efecto de 1 a 4 bucles en calidad y velocidad sobre hardware real (S24 Ultra) sin compilar SDKs propietarios.
- Integracion en aplicaciones Android mediante `aegon-cli` o el runtime Aegon: el formato preempaquetado evita conversion en el dispositivo y reduce el tiempo de carga inicial gracias al `mmap` zero-copy.

## Benchmarks y rendimiento

Los unicos datos disponibles son de rendimiento en Samsung Galaxy S24 Ultra (SM-S928U1, Snapdragon 8 Gen 3: Hexagon v75 NPU HMX/HVX + Adreno 750 Vulkan 1.3), con `--temp 0` y sin SDK propietarios del fabricante:

| Bucles (K) | Hexagon HMX prefill (1.159 tok) | Hexagon decode | Vulkan prefill (740 tok) | Vulkan decode | RSS pico (NPU / GPU) |
|---|---|---|---|---|---|
| K=1 | 301,9 tok/s | 19,0 tok/s | 125,6 tok/s | 23,0 tok/s | 1,93 / 2,30 GiB |
| K=2 (por defecto) | 208,4 tok/s | 13,4-14,0 tok/s | 98,0 tok/s | 16,6 tok/s | 1,93 / 2,33 GiB |
| K=3 | 161,5 tok/s | 10,1 tok/s | 64,9 tok/s | 12,8 tok/s | 1,95 / 2,33 GiB |
| K=4 | 132,7 tok/s | 8,4 tok/s | 46,0 tok/s | 9,6 tok/s | 1,95 / 2,33 GiB |

No se han publicado resultados de benchmarks de calidad (MMLU, GSM8K, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM del archivo: 2,28 GB de peso en disco y un pico de RSS medido de 1,93-1,95 GiB en NPU y 2,30-2,33 GiB en GPU.
- Hardware de referencia: Samsung Galaxy S24 Ultra con Snapdragon 8 Gen 3 (Hexagon v75 NPU con HMX/HVX y Adreno 750 con Vulkan 1.3).
- Compatibilidad: requiere el formato `.aegon` v1 y el motor Aegon; la NPU debe ser Hexagon v75 para las rutas HMX/HVX documentadas. No se documenta compatibilidad con otras NPU, GPUs de escritorio ni CUDA.
- Opciones de despliegue: `aegon-cli` con `--backend hexagon`, `--backend vulkan` o CPU, y `--loops` de 1 a 4. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Throughput y latencia: segun la tabla anterior; en NPU el prefill va de 132,7 a 301,9 tok/s y la decodificacion de 8,4 a 19,0 tok/s; en Vulkan el prefill va de 46,0 a 125,6 tok/s y la decodificacion de 9,6 a 23,0 tok/s.
- No hay datos sobre si cabe en GPU de consumo de escritorio (RTX 4090, etc.), porque el artefacto esta pensado para Android.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AegonInfer/Nemotron-Dory2.0-4B-aegon | ~4B, Q4_G32 (4,5 bits/peso) | No disponible | 13,4-14,0 tok/s decode en NPU (K=2); sin benchmarks de calidad | OpenMDW-1.1 | `.aegon` v1 en HF, motor Aegon para Android |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | ~4B en BF16 | No disponible | No disponible en la informacion | OpenMDW-1.1 (heredada) | Safetensors BF16 en HF |
| Otros modelos 4B de texto (Qwen, Llama, Gemma, Phi) | ~4B | No disponible en esta consulta | No disponible en esta consulta | Variables | No comparados en la informacion disponible |

La unica comparativa solida que permite la informacion es frente al modelo base BF16 del que deriva: el archivo `aegon` reduce el peso a 2,28 GB y anade ejecucion on-device, a cambio de una cuantizacion Q4_G32 calibrada con GPTQ. No hay datos de terceros comparables en la informacion disponible.

## Limitaciones y advertencias

- No hay ninguna evaluacion de calidad publicada (MMLU, GSM8K, HumanEval, etc.); la cuantizacion a 4 bits con escalas FP16 introduce degradacion respecto al BF16 original, aunque el autor reporta una reduccion de KL de 0,171 a 0,060.
- El rendimiento medido corresponde exclusivamente a un Galaxy S24 Ultra con Snapdragon 8 Gen 3; no hay garantias para otros SoC, versiones de Android o tamanos de contexto.
- La longitud de contexto no esta especificada en la model card, lo que impide planificar tareas de contexto largo.
- No se documentan idiomas soportados ni capacidades de tool calling, agentes o modo thinking; el modelo no debe asumirse apto para flujos agenticos sin verificacion.
- Riesgo de alucinacion no evaluado; como todo modelo de 4B sin datos de benchmarking publicados, requiere validacion en dominio antes de produccion.
- La licencia OpenMDW-1.1 remite a los terminos completos del modelo base; las condiciones concretas para uso comercial deben consultarse en el enlace de licencia.
- Repositorio recien creado (24 de diciembre de 2026) con cero descargas e interacciones; el soporte y la madurez del ecosistema Aegon no estan contrastados.
- El formato `.aegon` v1 es propietario del motor Aegon: no es portable a otras pilas de inferencia sin conversion a safetensors/GGUF, y no hay evidencia de que exista tal conversion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AegonInfer/Nemotron-Dory2.0-4B-aegon
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Motor Aegon: https://aegoninfer.dev
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Manifest de checksums: https://huggingface.co/AegonInfer/Nemotron-Dory2.0-4B-aegon/blob/main/manifest.json
