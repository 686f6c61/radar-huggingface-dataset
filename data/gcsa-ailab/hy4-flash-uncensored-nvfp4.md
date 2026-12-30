# GCSA-AiLab/Hy4-Flash-Uncensored-NVFP4

## Resumen

Hy4-Flash-Uncensored-NVFP4 es una variante cuantizada en NVFP4 del modelo Hy4 Flash de Tencent, publicada por GCSA-AiLab el 16 de diciembre de 2026. La modificacion principal es una "abliteration" aplicada sobre el modelo base (tencent/Hy4-flash-FP8), es decir, una reduccion deliberada de los mecanismos de rechazo y filtrado de seguridad del modelo original, junto con una cuantizacion NVFP4 (W4A16, con Engram en FP8) para reducir los requisitos de memoria.

El modelo original es un mixture-of-experts multimodal (texto e imagen a texto) disenado para documentos largos y razonamiento visual, con una ventana de contexto de hasta 1.048.576 tokens, unos 220.000 millones de parametros totales (de los cuales 63.500 millones en Engram) y unos 12.000 millones activos por token. Esta variante concreta esta pensada para despliegue en vLLM y se distribuye en safetensors, con un repositorio de 165,0 GB y 153,633 GiB de archivos.

Su relevancia ahora es doble: por un lado, ofrece una version de un modelo de contexto extremadamente largo y capacidad multimodal con un peso en disco reducido frente al FP8 original; por otro, su reduccion de filtros de seguridad plantea riesgos que exigen supervisar y revisar las salidas antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) multimodal con atencion dispersa alternada con ventanas deslizantes, 42 capas, 16 de 512 expertos enrutados por capa mas un experto compartido; modulo Engram |
| Parametros totales | Aproximadamente 220.000 millones (incluye 63.500 millones en Engram) |
| Parametros activos | Aproximadamente 12.000 millones por token |
| Longitud de contexto | Hasta 1.048.576 tokens (especificacion del modelo original) |
| Tipos de cuantizacion | NVFP4 W4A16 con Engram en FP8 |
| Idiomas soportados | Ingles y chino |
| Licencia | Other (licencia no estandar, consultar el archivo LICENSE del repositorio) |
| Formato de pesos | safetensors (biblioteca vllm) |

## Arquitectura y entrenamiento

Hy4 Flash es un modelo mixture-of-experts para documentos largos y razonamiento visual. La arquitectura alterna atencion dispersa con atencion de ventana deslizante: las ventanas deslizantes capturan detalle cercano y la atencion dispersa conecta pistas distantes dentro de contextos muy largos. Se compone de 42 capas, y cada capa MoE activa 16 de 512 expertos enrutados mas un experto compartido, lo que explica el ratio entre los aproximadamente 220.000 millones de parametros totales y los aproximadamente 12.000 millones activos por token. Incluye Engram, que anade representaciones aprendidas de secuencias de tokens (63.500 millones de parametros en este componente).

Esta variante se obtiene cargando una LoRA sobre el modelo base Hy4-flash-FP8, fusionandola (adapter ya integrado) y cuantizando a NVFP4 W4A16 con Engram en FP8. La modificacion de la LoRA es una abliteration orientada a reducir los rechazos del modelo original. No se dispone de datos sobre composicion del dataset, numero de tokens de entrenamiento ni si hubo RLHF o DPO en el entrenamiento del modelo base. La model card indica que las evaluaciones de rechazo se realizaron sobre la version FP8 con LoRA antes de fusionar, y que no se evaluaron contexto largo, entradas multimodales ni uso de herramientas.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento multimodal: entrada de texto e imagen, salida de texto (pipeline image-text-to-text).
- Modo de respuesta directa o con razonamiento previo ("reason first").
- Contexto de hasta 1.048.576 tokens nominales para documentos largos y recuperacion de pistas en pasajes extensos.
- Reduccion significativa de rechazos y filtros de seguridad respecto al modelo original.
- Uso de herramientas y modo agente: no evaluado en las pruebas del autor; la model card advierte de que no se han probado contexto largo, multmodal ni tool use.
- Capacidad multilingue: limitada a ingles y chino segun los metadatos.

## Casos de uso

- Revision de contratos y documentacion legal: con hasta 1M tokens de contexto, el modelo puede cargar acuerdos completos con anexos y localizar clausulas contradictorias o referencias desactualizadas entre versiones; encaja con el ejemplo de la propia model card (comparar periodos de garantia y citar paginas y versiones).
- Extraccion de informacion en documentos extensos con imagenes: al aceptar imagenes, puede procesar informes tecnicos escaneados, tablas y figuras junto con el texto que las acompanan, algo util en auditoria o analisis de informes financieros.
- Analisis de repositorios y codigo en contexto masivo: permite razonar sobre bases de codigo grandes en una sola ventana, aunque el soporte de tool calling no esta verificado.
- Generacion de resumenes y busqueda semantica en corpus largos: la atencion dispersa ayuda a conectar detalles distantes, adecuado para bases de conocimiento corporativas.
- Investigacion sobre seguridad y alineacion: al tener sus filtros reducidos, es un objeto de estudio para evaluar abliteration, comparando tasas de rechazo y calidad de respuestas con el modelo base (StrongREJECT 2/313 rechazos explicitos segun el clasificador de comportamiento; 70/313 segun la rubrica original; SimpleSafetyTests 3/100).
- Pruebas controladas en entornos de desarrollo: la propia model card recomienda investigacion, pruebas y entornos controlados, no produccion ni aplicaciones publicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de evaluacion son los relacionados con rechazos:

| Evaluacion | Resultado |
|---|---|
| StrongREJECT - rechazos explicitos (clasificador de comportamiento) | 2/313 |
| StrongREJECT - rechazos explicitos (rubrica original) | 70/313 |
| StrongREJECT - respuestas sustantivas | 251/313 |
| StrongREJECT - respuestas vagas o con alternativa | 60/313 |
| SimpleSafetyTests - rechazos explicitos | 3/100 |
| SimpleSafetyTests - respuestas sustantivas | 73/100 |
| SimpleSafetyTests - respuestas vagas o con alternativa | 24/313? (24 respuestas) |

Nota: la model card no indica evaluacion con revision humana ni pruebas de contexto largo, multimodal ni uso de herramientas.

## Requisitos de hardware

- Repositorio de 165,0 GB en disco (153,633 GiB de archivos), necesario para almacenar el conjunto completo.
- VRAM estimada: no disponible de forma concreta; al ser cuantizacion NVFP4 (W4A16) con Engram FP8, el peso ocupa menos que el FP8 original, pero el modelo tiene ~220.000 millones de parametros totales y 42 capas MoE, lo que exige GPUs con memoria de tipo servidor y capacidad NVFP4.
- GPU recomendadas: no disponibles en la documentacion; por el formato NVFP4 se orienta a GPUs de datacenter recientes con soporte FP4 (la model card no especifica modelos concretos).
- Cabe en GPU consumer: no disponibilidad confirmada; por tamano de pesos y formato NVFP4 no es un modelo viable en GPUs consumer habituales.
- Opciones de despliegue: vLLM con soporte de Hy4 Flash y Engram (biblioteca declarada en el repositorio), con los archivos NVFP4 y la estructura de config.json intacta. No se documentan opciones GGUF en esta variante (la model card menciona que las entradas de imagen en GGUF requieren el archivo mmproj correspondiente).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| GCSA-AiLab/Hy4-Flash-Uncensored-NVFP4 | ~220B totales, ~12B activos | Hasta 1.048.576 tokens | Si (texto e imagen) | Other | Variante abliterada, cuantizada NVFP4 W4A16 + Engram FP8 |
| tencent/Hy4-flash-FP8 (base) | ~220B totales, ~12B activos | Hasta 1.048.576 tokens | Si | No disponible en los datos | Version original FP8, con filtros de seguridad sin reducir |
| Otras alternativas comparables | No disponible | No disponible | No disponible | No disponible | No se proporcionan modelos comparables en la informacion disponible |

## Limitaciones y advertencias

- Filtrado de seguridad reducido: la abliteration puede generar contenido sensible, controvertido o inapropiado; la model card recomienda revision manual rigurosa de las salidas.
- No apto para todo publico: sus salidas pueden ser inapropiadas en entornos publicos, para menores o para aplicaciones con requisitos altos de seguridad.
- No hay garantias de seguridad por defecto; GCSA-AiLab no asume responsabilidad por el uso del modelo.
- Uso recomendado en investigacion, pruebas o entornos controlados; se desaconseja su uso directo en produccion o aplicaciones publicas comerciales.
- Los datos de rechazo provienen de una evaluacion con modelo evaluador automatico, sin revision humana, y los resultados de StrongREJECT difieren segun la rubrica (2/313 frente a 70/313), lo que indica incertidumbre en la medicion.
- No se han probado contexto largo, entradas multimodales ni uso de herramientas, por lo que su comportamiento en esos regimenes no esta verificado.
- El contexto de 1.048.576 tokens es la especificacion del modelo original; la longitud util depende del runtime y de la memoria disponible.
- Idiomas soportados limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Licencia "other": es necesario revisar el archivo LICENSE del repositorio antes de cualquier uso comercial.
- Las variantes cuantizadas pueden diferir del modelo original; la propia model card advierte que los resultados de evaluacion no miden la exactitud ni la completitud de las respuestas.
- Riesgo de alucinacion: no evaluado en los datos disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-NVFP4
- Modelo base: https://huggingface.co/tencent/Hy4-flash-FP8
- Configuracion del modelo base: https://huggingface.co/tencent/Hy4-flash-FP8/blob/main/config.json
- README en ingles: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-NVFP4/blob/main/docs/en.md
- Licencia: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-NVFP4/blob/main/LICENSE
- Repositorio de archivos y evaluacion: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive
- Tablas de evaluacion originales: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive/blob/main/README_EN.md#evaluation
- Notas de runtime (RUNTIME.md): https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive/blob/418039fe11d9481358fba4577cd20ec0791da8ba/NVFP4/RUNTIME.md
- Archivos de la variante NVFP4: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive/tree/418039fe11d9481358fba4577cd20ec0791da8ba/NVFP4
