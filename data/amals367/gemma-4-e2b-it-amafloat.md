# AmaLS367/gemma-4-E2B-it-AmaFloat

## Resumen

Gemma-4-E2B-it · AmaFloat es una redistribución del modelo instructivo google/gemma-4-E2B-it en la que los pesos BF16 originales se han empaquetado en un contenedor propietario (`.amaf`) mediante compresión sin pérdidas basada en codificación Huffman canónica del byte alto de cada valor BF16. El autor es AmaLS367, que publica el formato y el runtime AmaFloat (escrito en Rust, con kernels CUDA para sm_86 o superior). No es un ajuste fino ni una cuantización: los 2011 tensores se reconstruyen bit a bit idénticos a los del checkpoint original.

El problema que resuelve es de encaje en memoria: el decodificador de texto de Gemma-4-E2B-it ocupa unos 4,7 B de parámetros efectivos y, en BF16, requiere leer 4384 MiB de pesos GEMV por token, lo que no cabe en una GPU de 4 GB. Con AmaFloat esos mismos pesos ocupan 2959 MiB y el modelo completo se ejecuta en 3174 MiB de VRAM, a 40,8 tok/s sobre una RTX 3050 Laptop de 4 GB.

Es relevante ahora porque demuestra una vía intermedia entre cuantización (con pérdida) y BF16 completo (costoso): compresión sin pérdida acoplada al kernel de decodificación, con verificación byte a byte. La contrapartida es que exige el runtime propio: `transformers` no puede cargar `.amaf` directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), pesos BF16 comprimidos sin pérdidas en contenedor AmaFloat |
| Parametros totales | ~4,7 B en el decodificador de texto (denominación "E2B" = parámetros efectivos) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens en la configuración de ejecución reportada (KV cache dimensionada para 4096) |
| Tipos de cuantizacion | Ninguna: BF16 bit-exacto; compresión Huffman sin pérdida (`.amaf`, block size 4096) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | `.amaf` (contenedor AmaFloat); `model.safetensors` original no incluido, reconstruible con `amafloat decompress` |
| Tamano en disco | 6,869 GB (67,0 % del BF16 original de 10,247 GB) |
| Tamano del repo | 6,9 GB |
| Libreria | `amafloat` |
| Hardware CUDA | sm_86 o superior |

## Arquitectura y entrenamiento

El modelo subyacente es google/gemma-4-E2B-it, un transformer decoder-only con 35 capas, dimensión de embedding 1536 y embedding de 262144 entradas con `lm_head` atado (~0,4 B de parámetros). Cada capa incorpora una proyección de entrada de ~14 M de parámetros y una tabla de embedding por capa de la que se lee una fila de 17,5 KB por token (~2,35 B en total, mantenidos en RAM de host fijada). No se ha realizado ningún entrenamiento ni ajuste adicional: el autor declara explícitamente que no es un finetune.

La innovación está en el formato de pesos y en el kernel. Cada valor BF16 se descompone en byte alto (signo, exponente y bit superior de mantisa), que presenta una distribución muy sesgada (~2,6 bits de entropía) y se codifica con Huffman canónico con longitud limitada y decodificación por LUT, y byte bajo (cola de mantisa), que se almacena en crudo. La decodificación ocurre en registros dentro del GEMV, con el mismo orden de evaluación FMA que el kernel BF16 plano, de modo que la salida es idéntica. El megakernel persistente (`amafloat-run --hz`) mantiene los pesos codificados en VRAM y ejecuta el paso de decodificación completo en un único lanzamiento CUDA. La verificación (`amafloat verify`) reconstruye los 2011 tensores a los bytes originales.

## Capacidades

- Generación de texto conversacional e instructiva, heredada del checkpoint `gemma-4-E2B-it`.
- Razonamiento multi-turno dentro de la ventana de contexto configurada (4096 tokens en las pruebas del autor).
- Ejecución bit-exacta respecto al modelo BF16 original: no hay degradación de perplejidad ni de logits atribuible al formato.
- Decodificación en un único lanzamiento CUDA mediante megakernel persistente, con pesos comprimidos residentes en VRAM.
- Compresión y descompresión sin pérdida de pesos (`amafloat decompress` reconstruye `model.safetensors` byte a byte).
- Soporte de tool calling, agentes, visión, audio o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia de un modelo de ~4,7 B en GPUs consumer de 4 GB: el caso central del proyecto; permite ejecutar Gemma-4-E2B-it en una RTX 3050 Laptop donde BF16 provoca out-of-memory, con 3174 MiB de VRAM totales.
- Despliegue en portátiles y estaciones de trabajo modestas: con 40,8 tok/s en una GPU de 40 W de límite de potencia, es viable para asistentes locales interactivos sin depender de la nube.
- Prototipado de pipelines de texto que requieren fidelidad numérica: al ser bit-exacto, sirve para reproducir resultados obtenidos con el checkpoint BF16 en máquinas con más VRAM, sin divergencias por cuantización.
- Evaluación comparativa de formatos de compresión: el contenedor `.amaf` y el runtime permiten medir ratio de compresión, latencia de carga (10,95 s) y throughput frente a BF16 o cuantizaciones con pérdida.
- Investigación sobre decodificación acoplada a compresión: el esquema Huffman + GEMV con LUT en registros es un banco de pruebas para técnicas de compresión que se resuelven dentro del kernel.
- Servicio de generación de texto en entornos con VRAM muy limitada y contexto moderado (hasta 4096 tokens), donde el coste de una GPU mayor no está justificado.
- Reconstrucción y auditoría de pesos: `amafloat decompress` y `amafloat verify` permiten recuperar y validar el `model.safetensors` original para pipelines que exigen safetensors.

## Benchmarks y rendimiento

Datos publicados por el autor. Entorno: NVIDIA GeForce RTX 3050 Laptop GPU, 4 GB, sm_86, ~172 GB/s de ancho de banda medido, límite de 40 W.

| Metrica | Valor |
|---|---|
| Tamano BF16 original (`.safetensors`) | 10,247 GB |
| Tamano `.amaf` | 6,869 GB (67,0 %) |
| Roundtrip de compresión | Bit-idéntico, 2011 tensores |
| Pesos GEMV por token, BF16 | 4384 MiB (no cabe en 4 GB) |
| Pesos GEMV por token, AmaFloat `--hz` | 2959 MiB |
| VRAM total del modelo (AmaFloat `--hz`) | 3174 MiB |
| Decodificación (400 tokens, 3 ejecuciones intercaladas, GPU a 55 °C) | 40,8 tok/s (rango 40,6–41,1) |
| RAM de host | 4,7 GB de tabla fijada durante la ejecución; ~10 GB de pico en la carga |
| Tiempo de carga (`.amaf` a disposición en GPU) | 10,95 s |
| Perplejidad WikiText-2 (1023 tokens) | 69,94 |
| Perplejidad WikiText-2 (primeros 64 tokens, kernel vs NumPy f32) | 93,6 vs 93,2 |

El propio autor señala que la perplejidad alta en WikiText-2 se debe a que el checkpoint está ajustado para instrucciones y se evalúa sobre texto crudo, no al kernel. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: 3174 MiB para el modelo completo con KV cache de 4096 tokens, activaciones y contexto, en el runtime AmaFloat `--hz`.
- VRAM sin compresión: 4384 MiB solo de pesos GEMV en BF16, lo que excede una GPU de 4 GB.
- GPU recomendadas: el autor valida RTX 3050 Laptop 4 GB (sm_86); cualquier GPU NVIDIA con compute capability sm_86 o superior es compatible con los kernels CUDA.
- Cabe en GPU consumer: sí, en el límite, con aproximadamente 600 MiB libres en una GPU de 4 GB; en GPUs de 6-8 GB (RTX 3060, RTX 4060, etc.) hay margen holgado.
- RAM de host: 4,7 GB de tabla fijada durante la ejecución y ~10 GB de pico durante la carga.
- Opciones de despliegue: runtime propio `amafloat-run` (megakernel persistente con `--hz`) y `amafloat decompress` para regenerar safetensors. vLLM, llama.cpp, Ollama y TGI no soportan `.amaf`; `transformers` no puede cargar el contenedor directamente.
- Latencia y throughput: 40,8 tok/s de decodificación en RTX 3050 Laptop 4 GB; carga del `.amaf` a la GPU en 10,95 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / compresion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E2B-it · AmaFloat | ~4,7 B (decoder de texto) | 4096 (config. de ejecución reportada) | `.amaf`, BF16 sin pérdida, 67,0 % del tamano | Apache 2.0 | Hugging Face, runtime AmaFloat |
| google/gemma-4-E2B-it (BF16) | ~4,7 B (decoder de texto) | no disponible | safetensors BF16 | Licencia Gemma 4 | Hugging Face |
| Cuantizaciones con pérdida del mismo checkpoint (p. ej. GGUF Q4) | ~4,7 B | depende del runtime | GGUF cuantizado | según checkpoint base | habituales en llama.cpp/Ollama |

La comparación relevante es frente al checkpoint BF16 original: mismos pesos y mismas salidas, con un 33 % menos de bytes y encaje en 4 GB. Frente a una cuantización de 4 bits, AmaFloat ofrece fidelidad bit-exacta a cambio de un mayor tamano en disco y VRAM y de requerir un runtime específico. No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El formato `.amaf` no es estándar: requiere el runtime AmaFloat; `transformers`, vLLM, llama.cpp, Ollama y TGI no lo cargan.
- El `model.safetensors` original no está incluido en el repositorio; hay que regenerarlo con `amafloat decompress` para usarlo con herramientas convencionales.
- El contexto validado en las pruebas es de 4096 tokens; no se documenta soporte para ventanas mayores en esta configuración.
- Consumo de RAM de host elevado: 4,7 GB de tabla fijada y ~10 GB de pico en la carga, lo que puede ser limitante en equipos con poca memoria.
- La perplejidad reportada en WikiText-2 (69,94) es alta por evaluar un checkpoint instructivo sobre texto crudo; no debe interpretarse como una métrica de calidad del modelo.
- La validación de corrección se hizo contra una implementación NumPy en f32, no contra una ejecución BF16 real (no cabía en la GPU de prueba); las diferencias de perplejidad observadas (93,6 vs 93,2) están dentro del redondeo bf16.
- Sesgos conocidos, riesgo de alucinación y limitaciones idiomáticas: no disponible en la información proporcionada; deben evaluarse sobre el checkpoint base google/gemma-4-E2B-it.
- Licencia: el repositorio declara Apache 2.0, pero enlaza a la licencia de Gemma 4 de Google; conviene revisar los términos del modelo base antes de un uso comercial en producción.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y sin validación independiente por parte de la comunidad.
- El rendimiento medido (40,8 tok/s) corresponde a una GPU concreta con límite de 40 W; en otros hardware las cifras variarán.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmaLS367/gemma-4-E2B-it-AmaFloat
- Repositorio del proyecto AmaFloat: https://github.com/AmaLS367/AmaFloat
- Benchmarks de los seis modelos comparados: https://github.com/AmaLS367/AmaFloat/blob/master/docs/model-benchmarks.md
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
