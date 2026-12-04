# Me-Daniel/Qwen4-35B-A3B-15GB-GGUF

## Resumen

Qwen4-35B-A3B-15GB-GGUF es una cuantización GGUF en formato IQ2_M del modelo Qwen4-35B-A3B, publicada por el usuario Me-Daniel. El objetivo es permitir la ejecución del modelo base en equipos con 24 GB de memoria unificada (Macs con Apple Silicon) o GPUs de 24 GB de VRAM, manteniendo el peso en GPU en torno a 14,3 GB. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35B parámetros totales y 3B activos, desarrollado por Alibaba Qwen, que incorpora una innovación notable: una tabla de embeddings de n-gramas de 20,5B parámetros que se consulta en la capa 1.

La aportación principal de esta ficha no es el modelo en sí, sino la estrategia de cuantización: el autor redistribuye los bits entre componentes según su impacto medido en la divergencia KL respecto al original en BF16. La tabla de n-gramas se mantiene a 4 bits (IQ4_NL, 11,5 GB) y se lee desde disco bajo demanda, de modo que ocupa espacio de almacenamiento pero no de VRAM. El resto de pesos se comprime a IQ2_M (14,3 GB en GPU) partiendo de los expertos ya cuantizados por Unsloth.

El resultado, según el autor, es un archivo que ocupa la misma memoria de GPU que el UD-IQ2_M de Unsloth (14,30 GB frente a 14,31 GB) pero queda un 5,1% más cerca del original en divergencia KL sobre texto reservado, con mejoras del 9,4% en conversaciones con tool calling y del 6,1% en código. Es relevante para desarrolladores que quieran desplegar un MoE de 35B en hardware de consumo sin renunciar a la fidelidad del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (30 capas de atención lineal, 10 de atención dispersa cada 4 capas) y tabla de embeddings de n-gramas de 20,5B parámetros |
| Parametros totales | 56.376.690.560 (según safetensors del modelo base) |
| Parametros activos | 3B (aproximado, según nombre del modelo) |
| Longitud de contexto | 32K (usado en las pruebas de CUDA); contexto largo evaluado a 16K |
| Tipos de cuantizacion | IQ2_M para pesos en GPU; IQ4_NL para la tabla de n-gramas; MTP layer incluida pero no usada por defecto |
| Idiomas soportados | No disponible (la model card no los detalla; las pruebas incluyen Wikipedia en inglés y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos archivos: 00001-of-00002 de 15,3 GB y 00002-of-00002 de 11,5 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos. La arquitectura combina atención lineal en 30 de las 40 capas con atención dispersa cada cuatro capas (capas 3, 7, ..., 39), lo que reduce el coste computacional del contexto largo. La innovación más destacable es la tabla de embeddings de n-gramas de 20,5B parámetros: 160 millones de filas de pares y tripletas de tokens hasheados que el modelo consulta para cada token y que alimentan la capa 1. Esta tabla se mantiene en BF16 en el modelo original (41,0 GB) y aquí se comprime a 4 bits (11,5 GB) con un coste en divergencia KL de solo el 0,5%, dentro del ruido.

El proceso de cuantización parte de los archivos de Unsloth, que incluyen escalas de bloque ajustadas más allá de lo que produce el cuantizador de llama.cpp. El autor redistribuye los bits según mediciones de impacto: la tabla de n-gramas a 4 bits IQ4_NL, los pesos del modelo a IQ2_M, y el token embedding (0,5 GB) se mantiene en memoria de CPU. La capa MTP (multi-token prediction) se incluye en el archivo pero no se usa por defecto. No se detalla en la información disponible el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de plantilla de chat propia de Qwen4.
- Razonamiento y resolución de problemas, con un esfuerzo de razonamiento por defecto configurable.
- Generación de código: en HumanEval obtiene 96,3% pass@1 en la cuantización, frente al 94,5% del original (diferencia dentro del ruido estadístico con 164 problemas).
- Tool calling / function calling: las conversaciones con tool calling son el área donde la cuantización conserva mejor la fidelidad (9,4% menos de divergencia KL que UD-IQ2_M).
- Capacidades multilingües: las pruebas incluyen Wikipedia en inglés y chino, con resultados de divergencia KL específicos para cada idioma.
- Capacidad de contexto largo: evaluado a 16K tokens con divergencia KL de 0,105 frente al original.
- No se mencionan capacidades de visión, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Despliegue de un MoE de 35B en Macs de 24 GB: el archivo permite ejecutar el modelo con 14,3 GB de pesos en GPU y unos 2,9 GB para caché KV y buffers, usando llama.cpp con Metal. Adecuado para desarrolladores que quieran probar el modelo sin hardware de datacenter.
- Inferencia en GPU de 24 GB (RTX 4090, A10G, L4): con 32K de contexto, llama.cpp en CUDA usa 15,0 GiB de VRAM total, dejando unos 9 GiB libres en una tarjeta de 24 GB. Útil para prototipado y despliegue en estaciones de trabajo.
- Asistentes de código en local: la cuantización conserva el rendimiento en HumanEval (96,3% pass@1) y la divergencia KL en código es solo un 6,1% peor que UD-IQ2_M, lo que la hace adecuada para autocompletado y generación de funciones en entornos sin conexión.
- Agentes con tool calling: al ser el área con mejor fidelidad relativa (9,4% menos de divergencia que la alternativa de Unsloth), es adecuada para pipelines de agentes que encadenan llamadas a funciones y requieren consistencia en el formato de chat.
- Procesamiento de documentos largos: con contexto de 32K y atención híbrida (lineal + dispersa), puede resumir o extraer información de documentos extensos en una sola pasada, aunque la tabla de n-gramas se leerá con más frecuencia desde el SSD.
- Evaluación comparativa de cuantizaciones: el repositorio incluye datos de divergencia KL por área (tool calling, código, libros, Wikipedia, contexto largo) que sirven como referencia para quien quiera comparar estrategias de cuantización en modelos MoE con tablas de n-gramas.

## Benchmarks y rendimiento

| Benchmark | Esta cuantización (IQ2_M) | Unsloth UD-IQ2_M | Original BF16 |
|---|---:|---:|---:|
| HumanEval pass@1 (164 problemas Python) | 96,3% | 93,3% | 94,5% |
| KL tool-calling chats | 0,537 | 0,587 | 0 (referencia) |
| KL código | 0,046 | 0,049 | 0 (referencia) |
| KL libros | 0,120 | 0,123 | 0 (referencia) |
| KL Wikipedia (inglés + chino) | 0,147 | 0,150 | 0 (referencia) |
| KL contexto largo (16K) | 0,105 | 0,107 | 0 (referencia) |

La divergencia KL global ponderada por área es un 5,1% menor que UD-IQ2_M (intervalo de confianza del 95%: 3,6% a 6,5%), y la cuantización es más cercana al original en 66 de 80 ventanas de texto evaluadas. No se han publicado resultados de MMLU, GSM8K u otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 14,3 GB de pesos en GPU, más caché KV y buffers. En Mac de 24 GB, el límite por defecto de GPU es 16 GiB (17,2 GB), dejando unos 2,9 GB para caché y buffers.
- En Mac con 24 GB se puede ampliar el límite con `sudo sysctl iogpu.wired_limit_mb=19456` (19 GiB) para obtener unos 6 GB de caché KV y buffers, a costa de que macOS y las aplicaciones compartan los 5 GiB restantes.
- En GPU NVIDIA de 24 GB: con contexto de 32K, llama.cpp en CUDA usa 15,0 GiB de VRAM total, dejando unos 9 GiB libres.
- GPU recomendadas: RTX 4090 (24 GB), A10G (24 GB), L4 (24 GB), o cualquier GPU con al menos 16 GB de VRAM para contextos cortos. No se especifican requisitos para A100/H100, aunque por memoria cabría en cualquiera de ellas.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) y en Macs con Apple Silicon de 24 GB o más.
- Opciones de despliegue: llama.cpp (biblioteca principal), con soporte de endpoints compatibles. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles. El autor indica que añadirá números medidos en un equipo de 24 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Memoria GPU | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-15GB-GGUF (esta ficha) | 35B totales / 3B activos | 32K | Apache 2.0 | 14,30 GB | IQ2_M con tabla n-gramas a 4 bits |
| Unsloth UD-IQ2_M (Qwen4-35B-A3B) | 35B totales / 3B activos | 32K | Apache 2.0 | 14,31 GB | Referencia directa; 5,1% peor en KL |
| Unsloth UD-Q2_K_XL (Qwen4-35B-A3B) | 35B totales / 3B activos | 32K | Apache 2.0 | ~15,4 GB | Un 14% más cercano al original, pero puede no caber en Mac de 24 GB con el límite por defecto |
| Modelo original Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | 32K | Apache 2.0 | No aplica (BF16, ~70 GB) | Referencia de fidelidad; no ejecutable en hardware de consumo |

## Limitaciones y advertencias

- La cuantización IQ2_M introduce pérdida de fidelidad respecto al original: la divergencia KL es de 0,537 en tool calling y 0,147 en Wikipedia, lo que puede traducirse en respuestas menos precisas en tareas que requieren matices.
- La tabla de n-gramas se lee desde el SSD bajo demanda; en contextos largos o con uso intensivo, el rendimiento puede degradarse por la latencia de disco, especialmente si se comparte con otras aplicaciones.
- En Macs de 24 GB, ampliar el límite de memoria wired requiere reiniciar y cerrar aplicaciones grandes; de lo contrario, el sistema puede recurrir a swap y ralentizar la inferencia.
- El autor advierte que la capa MTP incluida en el archivo no se usa por defecto; no se detalla si su activación mejora el rendimiento.
- La model card no detalla sesgos conocidos ni riesgos de alucinación específicos del modelo base; se recomienda evaluar en el dominio de aplicación antes de producción.
- La licencia Apache 2.0 permite uso comercial, pero al ser una cuantización de un modelo base de terceros, conviene verificar los términos del modelo original Qwen4-35B-A3B.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que es una publicación reciente y sin validación comunitaria amplia.
- No se dispone de información sobre idiomas soportados más allá de las pruebas en inglés y chino; el rendimiento en castellano no está documentado.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/Me-Daniel/Qwen4-35B-A3B-15GB-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de Unsloth para Qwen4-35B-A3B (referencia UD-IQ2_M y UD-Q2_K_XL): no disponible en la información proporcionada
- Paper o blog técnico del modelo base: no disponible en la información proporcionada
- Repositorio de llama.cpp: no disponible en la información proporcionada
