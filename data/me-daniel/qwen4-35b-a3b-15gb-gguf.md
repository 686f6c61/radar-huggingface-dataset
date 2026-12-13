# Me-Daniel/Qwen4-35B-A3B-15GB-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por el equipo Qwen (Alibaba). Cuenta con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, lo que lo situa en la categoria de modelos MoE eficientes en inferencia. El repositorio aqui descrito es una cuantizacion GGUF realizada por el usuario Me-Daniel, orientada a ejecucion en GPUs de consumo y Macs con Apple Silicon mediante llama.cpp.

La innovacion principal de esta ficha es el esquema de cuantizacion propietario denominado DMix, que redistribuye los bits de cuantizacion hacia las capas donde el autor midio que aportan mas fidelidad respecto al modelo original en BF16. Segun la model card, cada tamano de archivo se mantiene un 2,7-3,6% mas cerca del original que la alternativa equivalente de Unsloth al mismo consumo de memoria de GPU. Se ofrecen cuatro tamanos: 9,7 GB, 12,9 GB, 15 GB y 20 GB.

Una particularidad arquitectonica relevante es la presencia de una tabla de n-gramas de 20.000 millones de parametros (11,5 GB) que llama.cpp lee desde el SSD mediante memory mapping, mientras que las 40 capas del transformer residen en la GPU. Esto permite ejecutar un modelo de 35B en GPUs de 16 GB o Macs de 24 GB. El modelo se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) tipo transformer, con mezcla de atencion lineal y atencion dispersa (cada 4ª capa dispersa, las otras 30 lineales) |
| Parametros totales | 56.376.690.560 (segun safetensors del modelo base) |
| Parametros activos | 3B (aproximadamente) |
| Longitud de contexto | 32K recomendado; hasta 64K segun configuracion de memoria |
| Tipos de cuantizacion | GGUF DMix: IQ1_S (9,7 GB), IQ2_XS (12,9 GB), IQ2_M (15 GB), IQ4_XS (20 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B de parametros totales y 3B activos. La arquitectura combina capas de atencion lineal con capas de atencion dispersa: de las 40 capas, 30 usan atencion lineal y cada cuarta capa emplea atencion dispersa. Adicionalmente incorpora una tabla de n-gramas de 20B de parametros (11,5 GB en el archivo GGUF) que se consulta desde disco, un mecanismo poco habitual que reduce la huella en VRAM a costa de latencia de lectura.

Sobre el entrenamiento del modelo base no se proporciona informacion en la documentacion disponible (numero de tokens, composicion del dataset, uso de RLHF/DPO). La model card de esta cuantizacion se centra exclusivamente en el proceso de cuantizacion: los tensores de partida son los de Unsloth, y el autor redistribuye los bits segun mediciones de divergencia KL sobre texto reservado no empleado en la construccion de los archivos. El resultado es el esquema DMix, que mejora la fidelidad al original en comparacion con las cuantizaciones UD de Unsloth al mismo consumo de memoria.

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline text-generation).
- Razonamiento en modo thinking activado por defecto, con sampling recomendado (temp 1.0, top-p 0.95, top-k 20).
- Generacion de codigo: en la model card se reporta un 67% de resolucion en problemas medios de LiveCodeBench con el archivo de 15 GB.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no confirmado explicitamente en la model card.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente.
- Compatibilidad con endpoints (tag endpoints_compatible) y uso via llama-server.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente conversacional local en Mac de 24 GB: con el archivo DMix-IQ2_M (15 GB) y llama-server a 32K de contexto, el modelo gestiona conversaciones multi-turno sin conexion a la nube, aprovechando la tabla de n-gramas leida desde SSD.
- Generacion de codigo en estaciones de trabajo con GPU de 16 GB: el archivo DMix-IQ2_XS (12,9 GB) permite autocompletado y resolucion de problemas de programacion (64-67% en LiveCodeBench medio segun tamano), integrable en editores o pipelines locales.
- Prototipado de agentes en hardware de consumo: al ser compatible con llama.cpp y endpoints, puede conectarse a frameworks de agentes que consuman API compatible con OpenAI, aunque el soporte de tool calling no esta documentado.
- Evaluacion e investigacion de tecnicas de cuantizacion: el esquema DMix y sus mediciones de divergencia KL frente a Unsloth sirven como referencia para estudiar el impacto de la redistribucion de bits en modelos MoE.
- Despliegue en portatiles Apple Silicon: los archivos de 9,7 GB y 12,9 GB caben en Macs de 16 GB, habilitando inferencia local de un modelo de 35B en equipos sin GPU dedicada.
- Servicio de texto en GPUs de 24 GB (RTX 3090/4090): el archivo DMix-IQ4_XS (20 GB) ofrece la mayor fidelidad de la familia a 32K de contexto para tareas de generacion y razonamiento.
- Procesamiento de documentos largos: con contexto de 64K en GPUs de 16 GB (archivo de 12,9 GB) o Macs de 24 GB, adecuado para resumen y analisis de textos extensos.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son de LiveCodeBench (problemas medios) y de divergencia KL respecto al modelo BF16 original:

| Metrica | Original BF16 | DMix 15 GB | DMix 9,7 GB |
|---|---|---|---|
| LiveCodeBench (problemas medios) | 64% | 67% | 51% |
| Deriva KL relativa (referencia: 15 GB) | - | 1x | ~2,6x |

| Tamano DMix | Mejora de fidelidad vs. Unsloth equivalente |
|---|---|
| 9,7 GB (IQ1_S) | +3,2% vs. UD-IQ1_S |
| 12,9 GB (IQ2_XS) | +3,2% vs. UD-IQ2_XS |
| 15 GB (IQ2_M) | +3,6% vs. UD-IQ2_M |
| 20 GB (IQ4_XS) | +2,7% vs. UD-IQ4_XS |

No se han publicado resultados de MMLU, GSM8K, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (pesos + KV cache + buffers a 32K de contexto):
  - DMix-IQ1_S (9,7 GB): ~9,9 GiB en GPU de 10 GB; ~9,4 de 10,7 GiB en Mac de 16 GB.
  - DMix-IQ2_XS (12,9 GB): ~13,1 de 16 GiB en GPU de 16 GB; ~12,4 de 16 GiB en Mac de 24 GB.
  - DMix-IQ2_M (15 GB): ~15,1 de 16 GiB en GPU de 16 GB sin display; ~14,4 de 16 GiB en Mac de 24 GB.
  - DMix-IQ4_XS (20 GB): ~20,0 de 24 GiB en GPU de 24 GB; ~19,3 de 21,3 GiB en Mac de 32 GB.
- GPUs recomendadas: RTX 3080 (10 GB) con IQ1_S y capas expertas en CPU; RTX 4080/4090 (16-24 GB) con IQ2_XS, IQ2_M o IQ4_XS.
- Cabe en GPU de consumo: si, desde 10 GB con el archivo de 9,7 GB (con limitaciones) y de forma holgada en 16-24 GB.
- Apple Silicon: Mac de 16 GB (IQ1_S), 24 GB (IQ2_M o IQ2_XS) y 32 GB (IQ4_XS).
- Opciones de despliegue: llama.cpp (llama-server, requiere build b12973 o posterior con soporte Qwen4); compatible con endpoints.
- Ajustes de memoria: flag `-ot` para mover expertos de las ultimas cuatro capas a CPU (ahorra 0,8-1,2 GiB); KV cache q8_0 ahorra ~340 MiB a 32K; en Mac, `sysctl iogpu.wired_limit_mb=19456` amplia la memoria de GPU a 19 GiB.
- Latencia y throughput: no disponibles; el autor indica que mover capas a CPU ralentiza el modelo en una cantidad no medida, y que los primeros prompts son mas lentos mientras se cachean filas de la tabla desde el SSD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (DMix, este repo) | 35B totales / 3B activos | 32K-64K | Apache 2.0 | GGUF en HF | Cuantizacion DMix, 4 tamanos |
| Qwen4-35B-A3B (Unsloth GGUF) | 35B totales / 3B activos | 32K-64K | Apache 2.0 | GGUF en HF | Cuantizaciones UD; 2,7-3,6% menos fiel que DMix al mismo consumo |
| MiniCPM5-15B-A2.5B (Me-Daniel) | 15B totales / 2,5B activos | no disponible | no disponible | GGUF en HF | Alternativa sugerida para GPU de 10 GB y Mac de 16 GB (8,1 GB) |
| Inkling 2 Mini (Me-Daniel) | no disponible | no disponible | no disponible | GGUF en HF | Alternativa sugerida para Mac de 16 GB (8,9 GB) |

## Limitaciones y advertencias

- El archivo de 9,7 GB tiene la mayoria de pesos expertos a 1-2 bits y se aleja ~2,6 veces mas del original que el de 15 GB; en LiveCodeBench cae al 51% frente al 64% del original.
- La tabla de n-gramas (11,5 GB) debe residir en SSD y se lee mediante memory mapping; `--no-mmap` la cargaria entera en RAM. Los primeros prompts son mas lentos hasta que el sistema cachea filas.
- Mover capas expertas a CPU con `-ot` reduce la VRAM pero ralentiza el modelo en una magnitud no medida por el autor.
- En Macs, macOS asigna por defecto solo parte de la memoria a la GPU; es necesario ajustar `iogpu.wired_limit_mb` para contextos largos.
- Requiere llama.cpp b12973 o posterior; versiones anteriores no soportan Qwen4.
- No se documentan sesgos, riesgos de alucinacion especificos ni limitaciones de idioma en la informacion disponible.
- El soporte de tool calling y de agentes multi-paso no esta confirmado en la model card.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben verificarse en su propia model card.
- Las comparaciones con MiniCPM5 e Inkling 2 Mini se basan en el numero de bits por peso, no en pruebas cara a cara, segun admite el propio autor.
- El repositorio tiene solo 3 likes y 12.722 descargas; es una cuantizacion de terceros, no oficial de Qwen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Me-Daniel/Qwen4-35B-A3B-15GB-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones Unsloth de referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- MiniCPM5-15B-A2.5B (mismo autor): https://huggingface.co/Me-Daniel/MiniCPM5-15B-A2.5B-8GB-GGUF
- Inkling 2 Mini (mismo autor): https://huggingface.co/Me-Daniel/Inkling-2-Mini-Metal-GGUF
