# karwin7664/XQ-Muse-Glimmer-1.5-30B-Uncensored-BXQ-MXFP4

## Resumen

XQ-Muse-Glimmer-1.5-30B-Uncensored-BXQ-MXFP4 es un checkpoint cuantizado en formato GGUF v3 de arquitectura XQ v4.0, derivado del modelo denso OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored. Lo publica el usuario karwin7664 y está pensado para ejecutarse con el ecosistema CUDAXceed y su herramienta de cuantización XQ. El objetivo es ofrecer el modelo base de aproximadamente 27,85 mil millones de parámetros en una representación MXFP4 (bloques de 32 elementos con escala UE8M0 y datos E2M1, identificador GGUF 39) que aprovecha los Tensor Cores nativos MXFP4 de Blackwell (sm_100a/103a/120a) y también funciona en Hopper.

El interés del checkpoint reside en la combinación de un modelo "uncensored" (sin las restricciones de contenido habituales) con una cuantización especializada por arquitectura de GPU que reduce el peso del fichero a unos 15,13 GiB, manteniendo los embeddings de tokens en formato Q8_0 (~1,33 GiB) en RAM del host mediante un row gather O(1). Está orientado a generación de texto conversacional en inglés, coreano, chino y japonés.

Es un modelo recién publicado (1 de enero de 2027) sin descargas ni valoraciones en el momento de redactar esta ficha, por lo que los datos de rendimiento empírico son escasos y conviene tratarlo como material experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (etiqueta "dense" en la model card); cuantización XQ v4.0 con formato OCP MXFP4 (blk32 UE8M0 + E2M1, GGUF id=39) |
| Parametros totales | 27.854.794.240 (~27,85 mil millones, según metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 (bloques de 32, escala UE8M0 + E2M1); embeddings de tokens en Q8_0 |
| Idiomas soportados | Inglés (en), coreano (ko), chino (zh), japonés (ja) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | GGUF v3 (cuantización BXQ-MXFP4); librería declarada: cudaxceed |

## Arquitectura y entrenamiento

La model card identifica el modelo subyacente como denso (etiqueta "dense"), pero no detalla el número de capas, dimensiones ocultas, cabezas de atención ni el mecanismo de atención empleado. Lo único documentado con precisión es la cuantización: XQ v4.0 con bloques de 32 elementos, escala compartida UE8M0 y mantisa E2M1 (MXFP4 de OCP), codificado como GGUF v3 con identificador de tipo 39. Los pesos de embeddings (`token_embd.weight`) permanecen en Q8_0 (~1,33 GiB) y se cargan en RAM del host en lugar de VRAM, con un recolector de filas en tiempo O(1).

No se proporciona información sobre el corpus de entrenamiento del modelo base (número de tokens, composición del dataset), ni sobre métodos de alineación como RLHF o DPO. El origen del término "uncensored" en el nombre y las etiquetas indica que el modelo base ha sido ajustado o derivado para eliminar negativas de contenido, pero la model card no describe la metodología concreta. No hay datos publicados sobre innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional (pipeline declarado: `text-generation`, etiqueta `conversational`).
- Capacidad multilingüe declarada en inglés, coreano, chino y japonés.
- Comportamiento "uncensored", orientado a respuestas sin las restricciones de contenido típicas de modelos alineados.
- Compatibilidad con endpoints (`endpoints_compatible` según las etiquetas del Hub).
- Motor de inferencia especializado: CUDAXceed y sus forks por arquitectura (Blackwell, Hopper, Ada, Ampere, Turing, Volta).
- No hay documentación sobre soporte de tool calling, agentes, razonamiento multi-paso, modo de pensamiento, visión o audio; se considera no disponible.

## Casos de uso

- Atención al cliente multilingüe: el modelo declara soporte de inglés, coreano, chino y japonés, lo que permite gestionar conversaciones en cuatro idiomas en una única instancia; la longitud de contexto no está documentada, por lo que conviene validar empíricamente el tamaño de ventana antes de producción.
- Generación de contenido creativo sin filtros: el ajuste "uncensored" lo hace adecuado para aplicaciones de escritura creativa o guiones donde los modelos alineados rechazan temáticas sensibles, siempre con las advertencias legales que correspondan.
- Despliegue en GPU Blackwell con Tensor Cores MXFP4: el formato nativo MXFP4 (UE8M0 + E2M1) habilitado en sm_100a/103a/120a permite ejecutar el modelo a velocidad de Tensor Core, un caso claro para prototipado en B200, B300 o RTX PRO 6000.
- Ejecución en Hopper con cuantización reducida: el fichero de 15,13 GiB cabe en una H100/H200, sirviendo como alternativa de bajo coste frente al modelo en precisión completa.
- Investigación sobre cuantización especializada: útil como referencia para estudiar el impacto de MXFP4 con bloques de 32 en calidad de generación frente a formatos convencionales como Q4_K_M o Q5_K_M.
- Experimentación con la cadena de herramientas XQ/VTQ: el checkpoint es un ejemplo publicado del formato GGUF v3 con identificador 39, relevante para quienes desarrollan o validan cuantizadores compatibles.
- Chat local con embeddings en RAM: el diseño de mantener `token_embd.weight` en Q8_0 en RAM del host libera ~1,33 GiB de VRAM, ventaja concreta en GPUs consumer con memoria justa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 15,13 GiB; con overhead de runtime, se puede estimar en torno a 16-18 GiB de VRAM, excluyendo los embeddings de tokens (~1,33 GiB) que permanecen en RAM del host.
- GPU recomendadas: Blackwell (B200, B300 Ultra, RTX PRO 6000, RTX 50, DGX Spark con sm_100a/103a/120a) para ejecución MXFP4 nativa; Hopper (H100 SXM5, H100 PCIe, H100 NVL, H200, GH200) como destino compatible; Ada (RTX 40, L40S, RTX 6000 Ada), Ampere (A100, RTX 30) y arquitecturas más antiguas solo mediante ejecución CUDA portable según los forks disponibles.
- GPU consumer: no cabe en GPUs de 16 GB (RTX 4080/4090) si se reserva margen de runtime; una RTX 4090 de 24 GB puede ejecutarlo con cierta holgura, mientras que tarjetas de 16 GB requerirían cuantizaciones adicionales no disponibles aquí.
- Opciones de despliegue: CUDAXceed y sus forks (BlackwellXceed-Dense, HopperXceed-Dense, AdaXceed-Dense, AmpereXceed-Dense, TuringXceed-Dense, VoltaXceed-Dense); no se indica soporte en vLLM, llama.cpp, Ollama o TGI, aunque el formato GGUF podría en principio ser compatible con llama.cpp si la cuantización MXFP4 (id=39) está soportada por el runtime.
- Latencia y throughput: no disponibles.
- También se ofrece despliegue en un clic en Vast.ai y RunPod mediante plantillas enlazadas en la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| XQ-Muse-Glimmer-1.5-30B-Uncensored-BXQ-MXFP4 | ~27,85B (denso) | No disponible | Apache-2.0 | GGUF v3 (MXFP4) | Hub, 0 descargas |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (modelo base) | ~27,85B | No disponible | Apache-2.0 | Pesos originales (presumible safetensors) | Hub, modelo base del anterior |
| Alternativas de 30B con cuantización GGUF estándar (Q4_K_M, Q5_K_M) | ~27-32B | Variable | Variable | GGUF | Amplia disponibilidad, pero sin MXFP4 nativo |

La comparación con modelos concretos de terceros no está disponible en la información proporcionada; el único punto de referencia documentado es el modelo base sin cuantizar y el formato de cuantización distinto respecto a las variantes GGUF convencionales.

## Limitaciones y advertencias

- Riesgo de alucinación: no hay evaluaciones publicadas que cuantifiquen la calidad tras la cuantización MXFP4; el modelo base tampoco tiene benchmarks públicos en la información disponible.
- Sesgos: la model card no documenta evaluación de sesgos; el ajuste "uncensored" puede incrementar la probabilidad de contenidos ofensivos o inapropiados, lo cual es relevante si se despliega en productos de cara al público.
- "Uncensored" implica ausencia de salvaguardas: conviene aplicar filtros propios en producción y revisar la responsabilidad legal según la jurisdicción.
- Longitud de contexto no documentada: hay que validar empíricamente la ventana real antes de usarlo en tareas que requieran contexto largo.
- Cobertura idiomática: no se menciona castellano entre los idiomas soportados (en, ko, zh, ja); el rendimiento en español no está evaluado.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución; sin embargo, el contenido "uncensored" no está cubierto por la licencia y su uso es responsabilidad del usuario.
- Compatibilidad de runtime: la cuantización MXFP4 (GGUF id=39) es poco común; podría no ser cargable en runtimes estándar como llama.cpp o vLLM sin soporte específico.
- Modelo recién publicado (0 descargas, 0 likes): sin evidencia de comunidad ni validación independiente; se recomienda precaución antes de adoptarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/XQ-Muse-Glimmer-1.5-30B-Uncensored-BXQ-MXFP4
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Repositorio CUDAXceed (unified hub): https://github.com/wjsghk7664/CUDAXceed
- Configurador y simulador de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Herramienta de cuantización XQ/VTQ: https://github.com/wjsghk7664/XQ
- Fork BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Fork HopperXceed-Dense: https://github.com/wjsghk7664/HopperXceed-Dense
- Fork AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- Fork AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- Fork TuringXceed-Dense: https://github.com/wjsghk7664/TuringXceed-Dense
- Fork VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- Plantilla de despliegue en la nube: https://github.com/wjsghk7664/cudaxceed-cloud
- Perfil en X: https://x.com/CudaXceed
