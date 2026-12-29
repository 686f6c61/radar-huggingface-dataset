# magiccodingman/Muse-Glimmer-1.5-30B-INT4-QAD-IQ4R-V4

## Resumen

Muse Glimmer 1.5 30B INT4 QAD IQ4R V4 es una conversión cuantizada en formato RAD2 del modelo base `meta-models/Muse-Glimmer-1.5-30B-INT4`, publicada por el usuario de la comunidad `magiccodingman` el 22 de diciembre de 2026. Se trata de una variante de 30.000 millones de parámetros cuantizada en INT4 con un esquema de cuantización adaptativa por calidad (QAD) que preserva el vocabulario empaquetado del modelo original y añade pesos de cinco bits a 20 proyecciones feed-forward adicionales. El resultado es un checkpoint de aproximadamente 14,37 GiB de pesos residentes en GPU (incluyendo el módulo de decodificación especulativa DFlash2), frente a los 18,97 GiB del paquete completo con visión.

El modelo está pensado para inferencia sobre hardware AMD con stack ROCm y arquitectura RDNA4 (gfx1201), y requiere la versión standalone de Radiance (runtime derivado de vLLM) con soporte del vocabulario QAD empaquetado de Muse. No es cargable directamente con Transformers estándar, llama.cpp ni los loaders habituales de vLLM. Su relevancia radica en que ofrece una alternativa de bajo consumo de VRAM (23,03 GiB medidos en una Radeon AI PRO R9700 antes de la primera petición, con contexto de 262.144 tokens por petición y KV cache INT8) para servir un modelo de 30B en hardware de gama profesional AMD, con una fidelidad al maestro INT4 medida mediante KL de 0,010917 nats sobre 65.536 posiciones de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (conversión cuantizada de `meta-models/Muse-Glimmer-1.5-30B-INT4`, transformer presuntamente; no se detalla en la información) |
| Parametros totales | 30B (según denominación del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens por petición (límite configurado en el perfil de referencia de Radiance 2.14) |
| Tipos de cuantizacion | INT4 QAD con proyecciones adicionales a 5 bits (IQ4R); variantes disponibles: IQ4R, IQ3R-L, IQ3R, IQ3R-S, IQ2R-L, IQ2R |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | RAD2 (requiere Radiance standalone; no compatible con Transformers, llama.cpp ni vLLM estándar) |

## Arquitectura y entrenamiento

No se detalla en la información disponible la arquitectura interna del modelo base (capas, atención, si es denso o MoE) ni sus datos de entrenamiento. Lo que sí se describe son las características de la conversión cuantizada: se mantiene el vocabulario empaquetado y entrenado del maestro INT4, se aplican pesos de cinco bits a 20 proyecciones feed-forward adicionales y se incluye un módulo de decodificación especulativa DFlash2 y una torre de visión de 3,58 GiB que puede cargarse desde disco bajo demanda (`vision-tower-placement: disk`) con retención configurable en RAM fijada (`RADIANCE_TOWER_DISK_HOLD_MS=300000`).

La evaluación de fidelidad se realizó decodificando los pesos a BF16 y midiendo la divergencia KL desde el maestro INT4 QAD hacia cada variante sobre 65.536 posiciones congeladas que cubren C#, Python, documentación, tareas de agente, libros, matemáticas, JSON, texto multilingüe y contextos largos. Para IQ4R, la KL media bajó de 0,012979 a 0,010917 nats (reducción del 15,9%), con una KL p99 de 0,1544, 66 cambios de token ganador con margen alto y una perplejidad de 3,4748 frente a 3,4582 del maestro. La concordancia top-1 es del 96,95%.

## Capacidades

- Generación de texto y modelos de lenguaje de propósito general (se infiere de la tarea declarada y del perfil de evaluación del autor).
- Decodificación especulativa nativa mediante DFlash2 adaptativo.
- Procesamiento de visión multimodelo a través de una torre de visión de 3,58 GiB cargada bajo demanda desde NVMe.
- Evaluación documentada en C#, Python, JSON, matemáticas y texto multilingüe (según la composición del conjunto de calibración).
- Soporte de tool calling, agentes y modo de razonamiento: no disponible, no se menciona explícitamente en la información.
- Soporte de audio: no disponible.

## Casos de uso

- Inferencia local y on-premise sobre RDNA4: despliegue de un modelo de 30B en una o dos Radeon AI PRO R9700 con 23,03 GiB de VRAM inicial para cuatro slots concurrentes y techo de 262.144 tokens por petición.
- Atención al cliente con contexto largo: la ventana de 262.144 tokens por petición permite mantener sesiones extensas de diálogo con historial y base documental sin truncado agresivo.
- Análisis de documentos y código: el conjunto de evaluación del autor cubre C#, Python, JSON y documentación, lo que lo hace apto para asistencia de generación y revisión de código en repositorios internos.
- Visión bajo demanda en entornos con memoria limitada: la colocación en disco de la torre de visión evita mantener 3,58 GiB residentes en GPU cuando no se procesan imágenes; la primera carga requiere unos 0,63 s de lectura en un servidor con NVMe dual-R9700.
- Razonamiento matemático y tareas estructuradas: la perplejidad de 3,4748 en IQ4R y la concordancia top-1 del 96,95% con el maestro lo respaldan para tareas de extracción y generación de JSON.
- Prototipado de agentes multi-paso mediante Rad2 y vLLM-Radiance: el runtime expone 32 slots de texto en los benchmarks del autor, útil para cargas de alto paralelismo.
- Investigación en cuantización: sirve de punto de referencia reproducible (KL media, p99, cambios de margen alto y perplejidad) para estudiar el efecto de la cuantización INT4/INT2 en modelos de 30B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros).

Los datos de fidelidad frente al maestro publicados por el autor son los siguientes:

| Variante | Pesos en GPU con DFlash2 (GiB) | Descarga total (GiB) | KL media (nats) ↓ | Perplejidad | Concordancia top-1 |
|---|---:|---:|---:|---:|---:|
| IQ4R | 14,37 | 18,97 | 0,010917 | 3,4748 | 96,95% |
| IQ3R-L | 13,34 | 17,94 | 0,016425 | 3,4799 | 96,20% |
| IQ3R | 12,26 | 16,86 | 0,026670 | 3,5032 | 95,15% |
| IQ3R-S | 11,25 | 15,84 | 0,040735 | 3,5446 | 93,90% |
| IQ2R-L | 10,08 | 14,68 | 0,069978 | 3,6117 | 92,07% |
| IQ2R | 9,02 | 13,61 | 0,117438 | 3,7723 | 89,65% |

Maestro INT4 QAD de referencia: perplejidad 3,4582.

## Requisitos de hardware

- VRAM inicial medida en una Radeon AI PRO R9700 (perfil de referencia con 4 slots concurrentes, techo de 262.144 tokens por petición, KV cache INT8, DFlash2 adaptativo y visión en disco): 23,03 GiB para IQ4R; 22,00 GiB para IQ3R-L; 20,92 GiB para IQ3R; 19,90 GiB para IQ3R-S; 18,73 GiB para IQ2R-L; 17,67 GiB para IQ2R.
- Los pesos residentes en GPU excluyen la KV cache, el workspace del runtime y la torre de visión; además, el runtime mantiene los embeddings de tokens en RAM del host.
- GPU objetivo: familia AMD RDNA4 (gfx1201), validada en Radeon AI PRO R9700. No se han publicado pruebas en GPU NVIDIA.
- RTX 4090 / consumer: no se indica soporte; el stack requiere ROCm y Radiance, por lo que no hay datos para tarjetas NVIDIA de gama consumidor.
- Despliegue: Radiance standalone (runtime basado en vLLM con soporte de vocabulario QAD empaquetado de Muse); no compatible con llama.cpp, Ollama, TGI ni vLLM estándar.
- La torre de visión puede descartarse del archivo RAD2 para reducir el paquete a 13,685 GiB (solo texto) o a 15,392 GiB (texto + DFlash2).
- Latencia y throughput: el README del autor enlaza a una sección de rendimiento medida, pero los datos concretos de tokens por segundo no aparecen en la información disponible.

## Comparativa con modelos similares

| Modelo / variante | Parámetros | Contexto | Calidad vs maestro (KL media) | Formato | Licencia | Runtime requerido |
|---|---|---:|---:|---|---|---|
| Muse-Glimmer-1.5-30B-INT4-QAD-IQ4R-V4 (este) | 30B | 262.144 | 0,010917 | RAD2 | Apache 2.0 | Radiance standalone |
| Muse-Glimmer-1.5-30B-INT4-QAD-IQ3R-V4 | 30B | no disponible | 0,026670 | RAD2 | Apache 2.0 | Radiance standalone |
| Muse-Glimmer-1.5-30B-INT4-QAD-IQ2R-V4 | 30B | no disponible | 0,117438 | RAD2 | Apache 2.0 | Radiance standalone |
| Muse-Glimmer-1.5-30B-INT4-assistant (base) | 30B | no disponible | maestro | formato nativo | Apache 2.0 | según distribución de origen |

Las variantes comparadas son distintas cuantizaciones del mismo modelo base; no se dispone de información sobre modelos de terceros comparables de 30B con soporte RDNA4.

## Limitaciones y advertencias

- Formato propietario RAD2: no se puede cargar con Transformers, llama.cpp, Ollama, TGI ni vLLM estándar; requiere la versión standalone de Radiance del autor.
- Dependencia de un runtime mantenido por una sola persona: el repositorio vllm-radiance es de la comunidad, no oficial de AMD ni de Meta.
- La variante IQ4R introduce cuantización de cinco bits en 20 proyecciones extra; respecto al maestro, provoca 66 cambios de token ganador con margen alto (frente a 1.574 en IQ2R) y una KL p99 de 0,1544.
- Los datos de fidelidad y perplejidad provienen del propio autor y no han sido replicados por terceros.
- Solo se ha validado en RDNA4 (gfx1201); hardware AMD anterior, NVIDIA y Apple Silicon no tienen soporte documentado.
- Riesgo de alucinación y sesgos: no se han publicado evaluaciones de seguridad, sesgo o tasas de alucinación para este checkpoint.
- Idiomas soportados: no declarados en la model card; aunque la calibración incluye texto multilingüe, no hay lista oficial de idiomas.
- La torre de visión exige lectura de 3,58 GiB desde NVMe (0,63 s en el servidor de referencia) en el primer uso; en sistemas sin NVMe rápido la latencia subirá notablemente.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base original antes de desplegarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/magiccodingman/Muse-Glimmer-1.5-30B-INT4-QAD-IQ4R-V4
- Repositorio de Radiance: https://github.com/magiccodingman/vllm-radiance
- Perfil de rendimiento de Radiance para Muse IQ4R V4: https://github.com/magiccodingman/vllm-radiance/blob/main/performance/README.md#refreshed-muse-iqr-v4
- Archivo IQ4R con visión y DFlash2: https://huggingface.co/magiccodingman/Muse-Glimmer-1.5-30B-INT4-QAD-IQ4R-V4/blob/main/Muse-Glimmer-1.5-30B-INT4-QAD-IQ4R-V4-DFlash2-Vision.rad
- Checksums SHA256: https://huggingface.co/magiccodingman/Muse-Glimmer-1.5-30B-INT4-QAD-IQ4R-V4/blob/main/SHA256SUMS
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Modelo base auxiliar: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
