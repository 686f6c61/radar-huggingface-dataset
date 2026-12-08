# eniga/qwen4-35b-a3b-iq8r-gptq

## Resumen

Qwen4-35B-A3B IQ8R GPTQ es una cuantizacion en int8 del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario eniga. Se distribuye en formato Radiance, un contenedor de inferencia especifico para GPUs AMD que no es compatible con transformers, vLLM ni llama.cpp. El modelo base es un transformer con mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos, con capacidades de imagen-texto y una ventana de contexto de hasta 1 millon de tokens.

La relevancia de esta ficha radica en que demuestra un flujo de cuantizacion de 8 bits calibrado con GPTQ sobre un modelo MoE multimodal, con perdida de calidad medida inferior al 0,05 % en perplejidad respecto al BF16. Ademas, incluye decodificacion especulativa mediante un drafter nativo MTP o un drafter DFlash2, lo que acelera la generacion en produccion.

El contenedor pesa 54,5 GiB, de los cuales 19,1 GiB corresponden a la tabla n-gram del PLE, y esta pensado para servirse con Radiance 2.6.0 sobre GPUs AMD (RDNA o CDNA). La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con delta net y hyper-connections |
| Parametros totales | 35.000 millones (aproximado, segun nombre del modelo) |
| Parametros activos | 3.000 millones (aproximado, segun nombre del modelo) |
| Longitud de contexto | Hasta 1.000.000 de tokens en el modelo base; el contenedor se planifica para 500.000 en el ejemplo de serving |
| Tipos de cuantizacion | int8 (IQ8R rotado con GPTQ) para lineales del tronco y expertos enrutados; bf16 para hyper-connections y torre de vision; E4M3 para tabla n-gram y matrices de entrada MTP; 2 bits para cabeza de borrador MTP |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor Radiance (.rad), no compatible con safetensors, GGUF ni formatos estandar |
| Tamano del contenedor | 54,5 GiB de pesos (58,5 GB el archivo con drafter DFlash2; 58,9 GB con MTP) |
| Drafter incluido | DFlash2 (recomendado) o cabeza MTP nativa de Qwen |
| Servidor de inferencia | Radiance 2.6.0 (solo GPUs AMD) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos que combina atencion estandar con una capa delta net, ademas de hyper-connections que mezclan representaciones entre capas. La torre de vision esta en bf16 y el modelo procesa entradas de imagen y texto. La cuantizacion IQ8R aplica una rotacion Walsh-Hadamard de 128 puntos antes de la cuantizacion int8, con una escala bf16 por fila y por cada 128 elementos de la dimension K. Todos los lineales int8 se ajustaron con GPTQ usando hessianos registrados del modelo BF16.

La calibracion se realizo con un corpus de 384 secuencias de chat de 512 tokens: 40 % chat de instrucciones (no_robots), 25 % codigo Python escrito por el asistente, 20 % chat multilingue (Aya, con mayor peso del chino) y 15 % conjunto de entrenamiento de GSM8K. El proceso se ejecuto en PyTorch 2.13 y transformers 5.26 sobre una GPU R9700 en 7,5 minutos. La conversion tomo 11 minutos en dos R9700. Los expertos enrutados usan el hessiano agrupado de la capa para gate_up y el hessiano propio del experto para down cuando este vio al menos 2.048 filas enrutadas (8.169 de las 10.496 proyecciones down). Las hyper-connections se mantuvieron en bf16 en lugar de E4M3, lo que reduce la KL de 0,0268 a 0,0245.

## Capacidades

- Generacion de texto y razonamiento multilingue en ingles y chino.
- Procesamiento de imagenes y texto (pipeline image-text-to-text), incluyendo descripcion de imagenes y respuesta a preguntas visuales.
- Generacion de codigo, con calibracion especifica sobre codigo Python.
- Razonamiento matematico, con calibracion sobre GSM8K.
- Decodificacion especulativa mediante drafter DFlash2 o cabeza MTP nativa, que acelera la generacion.
- Soporte de contexto largo: el modelo base admite hasta 1 millon de tokens; el ejemplo de serving configura 500.000.
- Capacidad de mezcla de expertos con 3.000 millones de parametros activos, lo que reduce el coste computacional por token.
- No se dispone de informacion sobre tool calling, function calling ni modo thinking en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imagenes adjuntas (capturas, fotos de producto) y contexto de hasta 500.000 tokens, adecuado para historiales largos de cliente.
- Generacion de codigo en produccion: la calibracion incluye un 25 % de codigo Python, lo que lo hace util para autocompletado y generacion de scripts en pipelines de CI/CD, siempre que se sirva con Radiance sobre AMD.
- Analisis de documentos tecnicos extensos: con contexto de hasta 1 millon de tokens en el modelo base, puede resumir manuales o informes largos combinando texto e imagenes de figuras.
- Razonamiento matematico asistido: la calibracion sobre GSM8K y el rendimiento medido (99 sobre 100 en GSM8K a temperatura 0) lo hacen adecuado para tutoria o resolucion de problemas paso a paso.
- Procesamiento de imagenes medicas o tecnicas: la torre de vision en bf16 permite extraer descripciones de imagenes en entornos con GPUs AMD, como laboratorios con infraestructura ROCm.
- Despliegue en infraestructura AMD: al ser un contenedor Radiance, encaja en clústeres con GPUs AMD Radeon o Instinct donde no se puede usar CUDA, con tensor parallelism de 2 GPUs y kv-cache en i6r.
- Traduccion y chat bilingue ingles-chino: el modelo soporta ambos idiomas y la calibracion multilingue incluye Aya con mayor peso del chino.

## Benchmarks y rendimiento

Los datos de calidad comparan el contenedor con el BF16 y otras cuantizaciones, medidos sobre 248 documentos y 102.296 posiciones de codigo, GSM8K y prosa tecnica.

| Metrica | Este modelo (GPTQ, hc bf16) | GPTQ con hc E4M3 | IQ8R RTN sin calibracion | BF16 con hc E4M3 al cargar |
|---|---:|---:|---:|---:|
| KL media | 0,0245 | 0,0268 | 0,0271 | 0,0253 |
| KL p99 | 0,325 | 0,359 | 0,351 | 0,331 |
| Top-1 | 95,00 % | 94,77 % | 94,74 % | 94,93 % |
| Perplejidad (BF16: 4,0081) | 4,0099 (x1,0005) | 4,0174 (x1,0023) | 4,0172 (x1,0022) | 4,0115 (x1,0008) |
| GSM8K (100, temp 0) | 99 | 98-100 | 98 | no disponible |

El autor indica que existe un suelo de aproximadamente 0,025 KL para cualquier cambio pequeno en 8 bits, atribuido a decisiones de enrutamiento de expertos casi empatadas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el contenedor pesa 54,5 GiB, por lo que se necesitan al menos 56-60 GB de VRAM para los pesos, mas la cache KV (configurable en i6r) y el drafter. Con tensor parallelism de 2 GPUs, cada una debe tener al menos 32 GB.
- GPUs recomendadas: AMD Radeon R9700 (usada en la calibracion y conversion), AMD Instinct MI series con soporte ROCm. No es compatible con GPUs NVIDIA porque Radiance es un servidor para AMD.
- No cabe en GPUs de consumo con menos de 24 GB; se requiere al menos una GPU de 32 GB o dos GPUs de 24 GB con tensor parallelism.
- Opciones de despliegue: exclusivamente Radiance 2.6.0 (servidor para AMD). No carga en transformers, vLLM ni llama.cpp.
- Latencia y throughput: no se han publicado datos concretos. El uso de decodificacion especulativa con DFlash2 (profundidad adaptativa) y la comunicacion tp-wire en 6 bits sugieren optimizaciones para prefill y pasos ocupados, pero no hay cifras disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B IQ8R GPTQ) | 35B totales / 3B activos | Hasta 1M (base) | Radiance .rad | Apache 2.0 | Hugging Face, solo AMD |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | Hasta 1M | safetensors | Apache 2.0 | Hugging Face, multiplataforma |
| StillDeadcode/qwen4-35b-a3b-iq8r-rtn | 35B totales / 3B activos | Hasta 1M | Radiance .rad | Apache 2.0 | Hugging Face, solo AMD |
| eniga/qwen4-35b-a3b-bf16 | 35B totales / 3B activos | Hasta 1M | safetensors | Apache 2.0 | Hugging Face, multiplataforma |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de informacion sobre modelos alternativos de otros desarrolladores en la informacion proporcionada. Este contenedor ofrece mejor KL y perplejidad que la version RTN sin calibracion, a costa de un formato propietario y dependencia de Radiance.

## Limitaciones y advertencias

- El formato Radiance no es compatible con transformers, vLLM ni llama.cpp, lo que limita su uso a infraestructura AMD con Radiance 2.6.0.
- Solo soporta ingles y chino; no se ha validado para otros idiomas.
- Existe un suelo de calidad de aproximadamente 0,025 KL atribuido a enrutamiento de expertos casi empatado; ninguna cuantizacion de 8 bits baja de ese umbral.
- La calibracion incluye GSM8K de entrenamiento, lo que puede inflar el rendimiento reportado en esa tarea respecto a una evaluacion independiente.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- Sesgos conocidos: no se han documentado en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener terminos adicionales que no se detallan aqui.
- El contenedor requiere al menos 56 GB de VRAM o tensor parallelism en 2 GPUs, lo que excluye GPUs de consumo de gama media.
- No se dispone de informacion sobre tool calling, function calling ni modo thinking, por lo que no se debe asumir su soporte en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eniga/qwen4-35b-a3b-iq8r-gptq
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Repositorio de Radiance: https://codeberg.org/StillDeadcode/radiance
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Version BF16 del mismo autor: https://huggingface.co/eniga/qwen4-35b-a3b-bf16
- Version IQ8R RTN sin calibracion: https://huggingface.co/StillDeadcode/qwen4-35b-a3b-iq8r-rtn
