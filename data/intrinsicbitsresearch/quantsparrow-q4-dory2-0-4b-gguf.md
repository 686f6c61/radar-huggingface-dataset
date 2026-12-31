# IntrinsicBitsResearch/QuantSparrow-Q4-Dory2.0-4B-GGUF

## Resumen

QuantSparrow-Q4-Dory2.0-4B-GGUF es una compilación de pesos cuantizados en formato GGUF derivada del modelo NVIDIA Nemotron Labs Dory2.0-4B (4.116.202.816 parámetros). La publica el usuario IntrinsicBitsResearch bajo el proyecto QuantSparrow (麻雀), que distribuye variantes de cuantización del modelo base de NVIDIA en dos perfiles: Q4_K_M (archivo D4.gguf) y Q8_0 (archivo D8.gguf). El problema que resuelve es el despliegue de un modelo de ~4.000 millones de parámetros en GPU de consumo de 8 a 16 GB de VRAM, manteniendo tensores seleccionados en BF16.

El repositorio está orientado a la generación de texto conversacional en chino e inglés, con una evaluación específica sobre extracción estructurada de pedidos en chino (identificador, estado, cantidad, precio unitario, importe y fecha de entrega). Es relevante porque incluye mediciones reproducibles de exactitud, latencia y memoria en tarjetas de gama media (RTX 3070, RTX 4070, RTX 4060 Ti 16 GB), además de comparativas frente al modelo BF16 original y a una cuantización de terceros.

La información disponible no detalla la arquitectura interna del modelo base, la composición del dataset de entrenamiento ni la longitud de contexto nominal; solo se documentan pruebas empíricas con ventanas de 32K y 128K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: NVIDIA Nemotron Labs Dory2.0-4B) |
| Parametros totales | 4.116.202.816 |
| Parametros activos | no aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como especificación; se han realizado pruebas con 32.768 y 131.072 tokens |
| Tipos de cuantizacion | Q4_K_M (D4.gguf) y Q8_0 (D8.gguf), con tensores seleccionados retenidos en BF16 |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | OpenMDW-1.1 (campo `license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | GGUF (llama.cpp) |

Datos adicionales del repositorio: tamaño total del repo 7,5 GB; D4.gguf ocupa 2.930.687.008 bytes y D8.gguf 4.540.660.768 bytes. Registro en el Hub creado el 2026-12-28 y actualizado el 2026-12-29. Descargas acumuladas: 2.453; likes: 1. Revisión upstream del modelo base: `a08b6fd522cfca5b2a5d63cb075073da944125c9`.

## Arquitectura y entrenamiento

La información disponible no documenta la arquitectura del modelo base (tipo de transformer, mecanismo de atención, datos de entrenamiento, número de tokens ni si hubo RLHF o DPO). Lo que sí se especifica es el proceso de cuantización: Intrinsic Bits Research tomó el GGUF oficial en BF16 de NVIDIA (`nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF`) y lo cuantizó con `llama-quantize` a Q4_K_M y Q8_0, conservando determinados tensores en BF16 para preservar precisión.

Las pruebas publicadas indican un flujo de inferencia con «cuatro bucles y caché por bucle», una configuración de decodificación asociada al runtime QuantAll, cuyo backend es un componente separado del paquete. La variante D8 ha sido validada con ese lanzador; D4 se evaluó de forma independiente y no se ha validado con él. No se aportan detalles sobre innovaciones arquitectónicas del modelo original.

## Capacidades

- Generación de texto conversacional en chino e inglés (pipeline `text-generation`, etiqueta `conversational`).
- Extracción de campos estructurados de documentos de pedido en chino: identificador de pedido, estado, cantidad, precio unitario, importe y fecha de entrega.
- Razonamiento aritmético y resolución de problemas matemáticos de primaria (evaluado con GSM8K).
- Seguimiento de instrucciones con formato estricto (evaluado con IFEval en modo prompt-level strict).
- Recuperación de registros en contextos largos: 25/30 aciertos con 32K tokens y 11/30 con 128K tokens en una prueba de localización de registros de libro mayor.
- Compatibilidad declarada con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento explícito.

## Casos de uso

- Procesamiento de pedidos en chino: extraer seis campos (ID, estado, cantidad, precio unitario, importe, fecha de entrega) de borradores de pedido. En pruebas internas con 100 casos, D4 obtiene 65/100 y D8 obtiene 72/100 con los seis campos exactos; en pedidos simples ambas variantes logran 20/20. Adecuado para entornos con revisión humana obligatoria.
- Búsqueda en documentos extensos: localizar registros concretos en contextos de 32K tokens con 25/30 de acierto documentados; para 128K el acierto cae a 11/30, por lo que el uso realista se limita a ventanas de 32K.
- Clasificación y resumen conversacional en chino e inglés: el modelo solo soporta esos dos idiomas, lo que lo hace apto para backends bilingües pero no para despliegues multilingües.
- Evaluación de cadenas de cuantización: el repositorio aporta comparativas Q4_K_M frente a Q8_0 y frente al BF16 original, útil para decidir el compromiso memoria/exactitud en un pipeline de despliegue.
- Despliegue en estaciones de trabajo con GPU de 8-12 GB: D4 cabe y se ha probado en una RTX 3070 de 8 GB; D8 se ha probado en una RTX 4070 de 12 GB y una RTX 4060 Ti de 16 GB, con 9,166 GiB de pico de memoria.
- Generación de borradores asistidos con validación posterior: la arquitectura de referencia incluye un verificador independiente de siete campos que en prueba ciega aceptó 12/100 borradores correctos y 0/300 incorrectos, lo que sirve como esquema de control de calidad en producción.
- Tareas de aritmética y seguimiento de instrucciones en tamaño 4B: resultados de 186/200 en GSM8K y 155/200 en IFEval para la variante Q8_0 en 200 ítems por tarea.

## Benchmarks y rendimiento

Resultados publicados en la model card (mismas 200 preguntas por tarea, ejecución en una sola H100; IFEval con puntuación estricta a nivel de prompt y límite de 1.024 tokens; GSM8K con verificación numérica exacta y límite de 512 tokens; las respuestas truncadas se puntúan tal cual):

| Perfil | IFEval | GSM8K |
|---|---:|---:|
| BF16 (modelo base) | 152/200 | 183/200 |
| QuantSparrow Q8_0 (D8) | 155/200 | 186/200 |
| AI Labs Q8_0 (cuantización de terceros) | 152/200 | 186/200 |

Pruebas de extracción de pedidos en chino (seis campos exactos, 100 casos):

| Variante | GGUF | GPU de prueba | Pedidos exactos |
|---|---|---|---:|
| D4 | Q4_K_M | RTX 3070 · 8 GB | 65/100 |
| D8 | Q8_0 | RTX 4070 · 12 GB | 72/100 |

Ambas variantes obtuvieron 20/20 en pedidos simples y 8/20 en los casos con una modificación de cantidad revocada. El autor advierte de que las dos pruebas usaron GPU distintas, por lo que la diferencia no puede atribuirse solo a la precisión de la cuantización.

Prueba de contexto largo con D8 (Q8_0) en RTX 4060 Ti de 16 GB, 131.072 tokens de entrada y 256 tokens generados, cinco ejecuciones cronometradas:

| Metrica | Valor |
|---|---:|
| Espera mediana hasta el primer token | 126,26 s |
| Decodificación mediana | 16,61 tokens/s |
| Pico de memoria GPU | 9,166 GiB |

Verificador independiente de siete campos en prueba ciega: aceptó 12/100 borradores correctos y 0/300 incorrectos; con estados contradictorios en el origen, 3/32 errores pasaron una segunda revisión.

No se han publicado otros resultados de benchmarks (MMLU, HumanEval u otros) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: D4.gguf (Q4_K_M) ocupa 2,73 GiB en disco; probado en RTX 3070 de 8 GB. D8.gguf (Q8_0) ocupa 4,23 GiB en disco; con 131.072 tokens de entrada alcanzó un pico de 9,166 GiB en una RTX 4060 Ti de 16 GB, por lo que en contextos largos necesita más de 12 GB.
- GPU recomendadas: RTX 3070 (8 GB) para D4; RTX 4070 (12 GB) para D8 en contextos moderados; RTX 4060 Ti 16 GB para D8 con ventanas de 128K. Los benchmarks comparativos se ejecutaron en una H100.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más con la variante Q4_K_M; la variante Q8_0 requiere al menos 12 GB para ventanas cortas.
- Opciones de despliegue: llama.cpp y formatos GGUF; la model card recomienda el runtime QuantAll (preview) para D8, cuyo backend de inferencia es un componente aparte. No se documenta compatibilidad explícita con vLLM, TGI ni Ollama.
- Latencia y throughput: con 128K tokens de entrada en RTX 4060 Ti 16 GB, mediana de 126,26 s hasta el primer token y 16,61 tokens/s en decodificación. No hay mediciones publicadas para contextos cortos.
- Caché de inferencia: el flujo documentado usa cuatro bucles con caché por bucle, lo que afecta a la planificación de memoria en contextos largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuantSparrow Q4 Dory2.0-4B (D8, Q8_0) | 4,12 B | 131.072 tokens probados (no especificado como límite) | IFEval 155/200; GSM8K 186/200 | OpenMDW-1.1 | Hugging Face, GGUF |
| NVIDIA Nemotron Labs Dory2.0-4B (BF16, base) | 4,12 B | no disponible | IFEval 152/200; GSM8K 183/200 | no disponible | Hugging Face, GGUF BF16 |
| AI Labs Q8_0 (cuantización de terceros del mismo base) | 4,12 B | no disponible | IFEval 152/200; GSM8K 186/200 | no disponible | no disponible |
| QuantSparrow Q4 Dory2.0-4B (D4, Q4_K_M) | 4,12 B | 131.072 tokens probados | 65/100 pedidos exactos; sin IFEval ni GSM8K publicados | OpenMDW-1.1 | Hugging Face, GGUF |

No se dispone de datos de modelos comparables de otros desarrolladores ajenos a la familia Dory2.0-4B en la información proporcionada.

## Limitaciones y advertencias

- Idioma: solo chino e inglés. Cualquier uso en castellano u otros idiomas carece de soporte declarado.
- Extracción de pedidos: 100 casos de prueba arrojan 65/100 (D4) y 72/100 (D8) de exactitud en los seis campos; en casos con modificación de cantidad revocada, ambas variantes bajan a 8/20. El autor exige revisión humana antes de introducir datos en un sistema de negocio.
- Verificación automática insuficiente: el verificador de siete campos solo aceptó 12/100 borradores correctos y, en presencia de estados contradictorios en el documento fuente, dejó pasar 3/32 errores tras una segunda comprobación.
- Contexto largo degradado: el acierto de localización de registros cae de 25/30 a 32K tokens a 11/30 a 128K. Los 126,26 s de espera hasta el primer token a 128K hacen impractical el uso interactivo con contextos muy largos.
- Riesgo de alucinación: no se publican evaluaciones de fidelidad factual fuera de los conjuntos IFEval y GSM8K; los resultados de 186/200 en GSM8K no son extrapolables a tareas abiertas.
- Comparabilidad de mediciones: D4 y D8 se evaluaron en GPU distintas (RTX 3070 y RTX 4070), por lo que las diferencias de 65/100 frente a 72/100 no aíslan el efecto de la cuantización.
- Compatibilidad de runtime: D4 no se ha validado con el lanzador QuantAll recomendado para D8; el backend personalizado de ese runtime es un componente independiente que hay que suministrar aparte.
- Licencia: OpenMDW-1.1 con copyright de NVIDIA Corporation. El campo `license` del Hub figura como `other`; conviene revisar `LICENSE` y `NOTICE` en el repositorio antes de cualquier uso comercial.
- Los archivos incluyen tensores en BF16 retenidos, de modo que el tamaño real en disco (2,93 GB para D4 y 4,54 GB para D8) es superior al que cabría esperar de una cuantización pura de 4 y 8 bits.
- El repo apenas tiene tracción comunitaria (2.453 descargas y 1 like en dos días), por lo que no hay validación externa independiente de los resultados publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IntrinsicBitsResearch/QuantSparrow-Q4-Dory2.0-4B-GGUF
- Archivo D4.gguf (Q4_K_M): https://huggingface.co/IntrinsicBitsResearch/QuantSparrow-Q4-Dory2.0-4B-GGUF/blob/main/D4.gguf
- Archivo D8.gguf (Q8_0): https://huggingface.co/IntrinsicBitsResearch/QuantSparrow-Q4-Dory2.0-4B-GGUF/blob/main/D8.gguf
- Modelo base (NVIDIA, GGUF BF16): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Serie completa QuantSparrow: https://huggingface.co/IntrinsicBitsResearch/QuantSparrow
- Sitio web (chino): https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantSparrow/?lang=zh
- Sitio web (inglés): https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantSparrow/?lang=en
- Informe bilingüe (PDF): https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantSparrow/QuantSparrow-Report.pdf?v=20261229
- QuantAll Runtime (chino): https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantAll-Runtime/?lang=zh#sparrow
- QuantAll Runtime (inglés): https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantAll-Runtime/?lang=en#sparrow
- Informe de backends de QuantAll Runtime (PDF): https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantAll-Runtime/QuantAll-Runtime-Report.pdf?v=20261229
- Vídeo bilingüe de 60 segundos: https://kelvinfkr.github.io/IntrinsicBitsResearch/?cut=bi#quantall
