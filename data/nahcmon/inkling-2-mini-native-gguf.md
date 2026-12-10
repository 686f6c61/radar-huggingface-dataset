# nahcmon/Inkling-2-Mini-native-GGUF

## Resumen

Inkling-2-Mini-native-GGUF es una conversión a formato GGUF de los pesos originales del modelo thinkingmachines/Inkling-2-Mini, publicada por el usuario nahcmon. El modelo base es una arquitectura Mixture-of-Experts (MoE) de aproximadamente 26.070 millones de parámetros totales, distribuida originalmente con los pesos de sus expertos ya cuantizados en NVFP4 (capas 0-19) y FP8 (capas 20-23). Esta conversión preserva esos expertos byte a byte, sin una segunda cuantización, y empaqueta el resto de tensores en Q8_0 (variante lossless) o BF16 (variante exact).

La relevancia de esta ficha radica en su enfoque de despliegue: los ficheros están diseñados para ejecutarse en una única GPU NVIDIA de 12 GB de VRAM con 32 GB de RAM, gracias a un motor derivado de llama.cpp (inkling-fast-llama.cpp) que mantiene los expertos en RAM paginada y cachea en VRAM los más usados, recuperando los ausentes por PCIe. No cargan en llama.cpp estándar.

El contexto soportado es de 64 000 tokens en las configuraciones documentadas, con salida solo de texto y una conversación simultánea. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer con capas core reutilizadas tres veces por token |
| Parametros totales | 26.070.390.272 (~26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 64 000 tokens (configuración documentada); el quant alternativo de 9,2 GB anuncia 128k |
| Tipos de cuantizacion | Expertos NVFP4 (capas 0-19) y FP8 almacenados como Q8_0 (capas 20-23); resto en Q8_0 (lossless) o BF16 (exact); KV cache q8_0 o F16 |
| Idiomas soportados | no disponible (la model card indica "text only") |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos ficheros: native-q8 de 17,5 GB y native-mix de 19,0 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts. Un detalle arquitectónico destacable es que sus capas core se ejecutan tres veces por token, y las tres visitas de una misma capa comparten un único conjunto de expertos cacheados en VRAM, lo que permite mantener más expertos distintos en la misma memoria. Los pesos se distribuyen con los expertos en NVFP4 (capas 0-19) y FP8 (capas 20-23), y esta conversión los conserva sin recuantizar; los expertos FP8 de las capas 20-23 se almacenan como Q8_0 (mismos 8 bits por peso, KLD de 0,00002 frente a la versión almacenada en float).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card de esta conversión no documenta el proceso de entrenamiento del modelo base, solo el proceso de empaquetado y optimización de inferencia. Las innovaciones técnicas documentadas son de inferencia: caché de expertos compartida entre las capas reutilizadas, expertos en RAM paginada con subida a plena tasa PCIe 4.0 (24 GiB/s), dos planos de activación de 8 bits para aproximar unos 15 bits de precisión a velocidad entera, matmuls estrictos en F32 para las capas no expertas y lotes de prompt grandes (-ub 2048) para amortizar las subidas de expertos.

## Capacidades

- Generación de texto conversacional (el tag del repo incluye "conversational").
- Razonamiento y procesamiento de prompts largos, con contexto documentado de 64 000 tokens.
- Inferencia solo de texto: la model card indica explícitamente "Text only, one chat at a time" para estos ficheros.
- Una única conversación simultánea (-np 1 en las configuraciones de ejemplo).
- Soporte de plantilla de chat vía --jinja en llama-server.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en esta conversión.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Procesamiento de documentos largos en local: con 64 000 tokens de contexto, el modelo puede ingerir informes, contratos o transcripciones extensas en una sola pasada sobre una GPU de 12 GB, sin depender de servicios en la nube.
- Asistente conversacional de escritorio: un único chat simultáneo con decodificación de 40-43 tok/s en modo lossless ofrece una experiencia interactiva fluida en hardware de consumo.
- Análisis y resumen de código o texto técnico: el contexto largo permite cargar ficheros completos o varios módulos y pedir resúmenes o explicaciones, manteniendo el modelo en local por motivos de confidencialidad.
- Investigación en cuantización e inferencia MoE: los dos ficheros (lossless y exact) con métricas de KLD y acuerdo top-1 frente a la referencia en float sirven como banco de pruebas reproducible para estudiar el impacto de la precisión en modelos MoE.
- Despliegue en entornos con VRAM limitada: equipos con RTX 3080 Ti, 4070 Ti o similares de 12 GB pueden servir el modelo gracias al esquema de caché de expertos en RAM, sin necesidad de GPUs de datacenter.
- Evaluación de calidad frente a velocidad: la variante exact (31,6 tok/s, KLD 0,0009) y la lossless (43,5 tok/s, KLD 0,0030) permiten escoger el compromiso adecuado según si prima la fidelidad de las respuestas o la latencia.
- Prototipado de pipelines de razonamiento multi-paso en local: con prompts de hasta 29k tokens y velocidades de preprocesamiento de 833-1 076 tok/s, es viable iterar sobre cadenas de razonamiento largas sin coste de API.

## Benchmarks y rendimiento

Los datos publicados corresponden a la inferencia de esta conversión en una RTX 3080 Ti de 12 GB, Ryzen 5 5600X, 32 GB de RAM, Windows 11 y contexto de 64k, comparando ambas variantes con una referencia en matemática float (todos los tensores no expertos en BF16, matmuls float para expertos, cuBLAS IEEE F32, lotes de 512 tokens, 10 200 tokens puntuados).

| Metrica | Lossless (native-q8) | Exact (native-mix) |
|---|---:|---:|
| Acuerdo top-1 con la referencia (decode) | 98,34 % | 98,96 % |
| Acuerdo top-1 (prompt processing, 512 / 256 tokens) | 98,15 % | 98,98 % / 99,11 % |
| KLD media (prompt processing) | 0,0030 | 0,0009 |
| Decode con prompt corto | 43,5 tok/s | 31,6 tok/s |
| Decode tras prompt de 29k tokens | 40,7 tok/s (prompt 5,7k) | 30,1 tok/s |
| Prompt processing 5,7k / 29k tokens | 1 076 tok/s (5,7k) | 833 / 889 tok/s |
| VRAM | 11,3 GB | 11,2 GB |
| KV cache | q8_0 | F16 |

El techo de acuerdo top-1 es del 99,15 %: la propia referencia, reejecutada con lotes de 256 tokens, coincide consigo misma en ese porcentaje (KLD 0,0010) por el reordenamiento de sumas en float. El modo exact cae dentro de ese ruido. A 32k de contexto, el modo exact alcanza 37 tok/s porque el menor KV cache libera memoria para la caché de expertos. No se han publicado resultados de benchmarks de calidad del modelo base (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: 11,2-11,3 GB en las configuraciones documentadas; GPU NVIDIA de 12 GB como mínimo.
- RAM del sistema: 32 GB (unos 17 GB libres), ya que los expertos (15 GB) residen en RAM paginada.
- GPU recomendadas: RTX 3080 Ti 12 GB (medida en la model card); cualquier GPU NVIDIA de 12 GB compatible con el motor, como RTX 4070 Ti o RTX 4080 en su variante de 12 GB.
- Cabe en GPU de consumo de 12 GB; no cabe en GPUs de 8 GB.
- Despliegue: exclusivamente con el motor inkling-fast-llama.cpp (nahcmon/inkling-fast-llama.cpp); no carga en llama.cpp estándar. Incluye lanzador de Windows run-inkling-native.ps1 y servidor llama-server.
- Throughput: 43,5 tok/s (lossless) y 31,6 tok/s (exact) en decode con prompt corto; hasta 1 076 tok/s de prompt processing.
- Parámetros de ejecución relevantes: -ot "_exps\.weight=CUDA_Host", --moe-cache-mib 5600 (lossless) o 3400 (exact), -ub 2048, -np 1, --fit off, -fa on.
- El límite de decode lo marca el coste por visita de capa: unos 0,31 ms más 0,19 ms por experto ausente, con el enlace PCIe saturado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-native-GGUF (esta ficha) | ~26,07 mil M (MoE) | 64k | GGUF sin recuantizar, expertos en RAM + caché VRAM, 12 GB | Apache-2.0 | Hugging Face (nahcmon) |
| Inkling-2-Mini-Uncensored-fast-GGUF | no disponible | 128k | Quant de 9,2 GB, ~82 tok/s, imágenes, 8 chats | no disponible | Hugging Face (nahcmon) |
| thinkingmachines/Inkling-2-Mini (base) | ~26,07 mil M (MoE) | no disponible | Pesos originales NVFP4/FP8 | Apache-2.0 | Hugging Face (Thinking Machines) |

No se dispone de datos de benchmarks del modelo base que permitan comparar su calidad con otras familias de modelos del mismo tamaño; la comparativa disponible se limita a las variantes del propio modelo.

## Limitaciones y advertencias

- Solo texto y una única conversación simultánea en estos ficheros; no hay soporte documentado de visión, audio ni tool calling.
- No carga en llama.cpp estándar: requiere compilar el motor inkling-fast-llama.cpp, lo que añade fricción de despliegue y mantenimiento.
- Dependencia crítica de la VRAM: si se supera, Windows derrama a memoria compartida y la velocidad se desploma; hay que cerrar otras aplicaciones que usen GPU.
- El rendimiento depende del ancho de banda PCIe y de la tasa de aciertos de la caché de expertos (81 % en modo exact); en placas con PCIe 3.0 o inferior el throughput será menor.
- El contexto máximo práctico está acotado por la VRAM disponible para KV cache (31 MiB por 1 000 tokens en exact, 17 MiB en lossless); con 64k apenas quedan ~3,4 GB para caché de expertos.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser una conversión de pesos, hereda los del modelo base, sobre los que esta ficha no aporta datos.
- Idiomas soportados no especificados; no se puede garantizar calidad multilingüe.
- Licencia Apache-2.0 permite uso comercial, pero se debe mantener la atribución a Thinking Machines y verificar las condiciones del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente (diciembre de 2026) sin validación comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nahcmon/Inkling-2-Mini-native-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor de inferencia: https://github.com/nahcmon/inkling-fast-llama.cpp
- Quant alternativo rápido: https://huggingface.co/nahcmon/Inkling-2-Mini-Uncensored-fast-GGUF
