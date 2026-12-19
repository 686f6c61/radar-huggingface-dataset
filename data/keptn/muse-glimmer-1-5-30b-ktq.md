# keptn/muse-glimmer-1.5-30b-ktq

## Resumen

Muse-Glimmer-1.5-30B KTQ es una cuantización de precisión mixta del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario keptn bajo el formato propietario KTQ-v1 (Knapsack Trellis Quant, variante EXL3-V3 `mad`) y empaquetada en contenedores `.rad` para el motor de inferencia Radiance. No es un modelo nuevo, sino una redistribución optimizada del modelo base que preserva íntegramente la torre de visión y vídeo en BF16 (50 capas) y embebe el asistente oficial DFlash-2 para decodificación especulativa.

La relevancia de esta publicación radica en que permite ejecutar un modelo multimodal de 30B parámetros en GPUs de consumo con 32 GiB de VRAM (configuración TP1) o 64 GiB (TP2), manteniendo una divergencia KL media frente a BF16 entre 0.001 y 0.023 según el nivel de cuantización elegido, y con un contexto declarado de hasta 1M tokens. El repositorio ocupa 121.6 GB porque incluye múltiples variantes de cuantización (h650, m600, m550, m500) más el baseline IQ8R.

El proyecto está orientado específicamente a hardware AMD ROCm con arquitectura RDNA 4 (validado en una R9700), lo que lo convierte en una opción poco habitual para despliegue local de modelos multimodales fuera del ecosistema NVIDIA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con torre de visión/vídeo de 50 capas; no se detalla el tipo exacto de atención |
| Parámetros totales | 30B (según el nombre del modelo base) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 1M tokens en la configuración TP2; más de 1.6M tokens de KV `i8` en TP1 |
| Tipos de cuantización | KTQ-v1 (EXL3-V3 `mad`), precisión mixta; variantes h650, m600, m550, m500; baseline IQ8R; torre de visión en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedores `.rad` (formato de Radiance); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un modelo multimodal de 30B parámetros con torre de visión y vídeo de 50 capas. Esta publicación no entrena el modelo desde cero: aplica una cuantización de precisión mixta denominada KTQ-v1 (Knapsack Trellis Quant con EXL3-V3 `mad`) que asigna bits de forma no uniforme según la importancia de cada capa o tensor, optimizando el compromiso entre tamaño y divergencia respecto al BF16 original.

La torre de visión y vídeo se mantiene íntegramente en BF16 en todas las variantes, de modo que las capacidades visuales no se degradan por la cuantización. Además, cada contenedor incluye el asistente DFlash-2 oficial (cabezal de borrador `IQ8R` + `u2`) para decodificación especulativa, lo que acelera la generación sin sacrificar paridad funcional con el modelo original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto multimodal: entrada de imagen y texto, salida de texto (pipeline `image-text-to-text`).
- Procesamiento de vídeo: la torre de visión/vídeo de 50 capas en BF16 sugiere soporte de entradas de vídeo, aunque no se detallan las capacidades exactas.
- Modo de razonamiento con niveles alto y bajo (verificado en los gates funcionales: "thinking high/low").
- Soporte de rol de sistema en el chat template embebido.
- Tool calling / function calling (verificado en los gates funcionales).
- Contexto largo: validado con pruebas de aguja en 25.8K tokens y configuraciones de hasta 1M tokens.
- Decodificación especulativa mediante el asistente DFlash-2 incluido, con paridad exacta verificada frente al modelo base.
- Multilingüismo: no disponible (no se especifican idiomas).

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imágenes adjuntas (capturas de pantalla, fotos de productos) gracias a su torre de visión en BF16 y a un contexto de hasta 1M tokens en TP2, lo que permite mantener historiales largos sin truncar.
- Análisis de documentos e imágenes en local: con 25-30 GiB de VRAM en una GPU de consumo de 32 GiB (configuración TP1), se puede desplegar un asistente de extracción de información de documentos escaneados sin depender de APIs externas.
- Generación de código asistida por capturas: el soporte de tool calling y el modo de razonamiento permiten integrar el modelo en flujos donde el usuario aporta una imagen de un error o una interfaz y el modelo genera código o comandos de corrección.
- Agentes multi-paso con contexto largo: la ventana de 1M tokens y el soporte de rol de sistema facilitan tareas de agente que requieren acumular estado de muchas interacciones, como automatización de navegación o gestión de incidencias.
- Evaluación de calidad de cuantizaciones: el repositorio incluye métricas KLD por variante frente a BF16, lo que lo convierte en un caso de estudio práctico para investigadores que quieran medir el impacto real de la cuantización en tareas multimodales.
- Despliegue en hardware AMD ROCm: es una de las pocas opciones documentadas para ejecutar un modelo multimodal de 30B en GPUs RDNA 4 (R9700), útil en entornos con infraestructura AMD donde las alternativas NVIDIA no están disponibles.
- Procesamiento de vídeo con decodificación especulativa: el asistente DFlash-2 incluido reduce la latencia en generaciones largas, adecuado para resúmenes o descripciones de vídeo en tiempo casi real.

## Benchmarks y rendimiento

Los benchmarks publicados son métricas de fidelidad de cuantización (KLD y Top-1 frente a BF16) sobre dos conjuntos de evaluación, no benchmarks de tareas estándar como MMLU o HumanEval.

`wikitext-2-raw-v1` (287.883 tokens, PPL de referencia BF16: 7.7910):

| Archivo / Baseline | GiB exactos | KLD media | Delta vs BF16 | Top-1 | Delta Top-1 |
|---|---:|---:|---:|---:|---:|
| BF16 (referencia) | 55.47 | 0.000000 | +0.000000 | 100.00% | 0.00 pp |
| IQ8R (baseline 8 bits) | 35.30 | 0.000943 | +0.000943 | 98.75% | -1.25 pp |
| ktq-v1-h650-tp2.rad | 30.82 | 0.001045 | +0.001045 | 98.75% | -1.25 pp |
| ktq-v1-m600-tp2.rad | 29.36 | 0.001679 | +0.001679 | 98.39% | -1.61 pp |
| ktq-v1-m550-tp2.rad | 27.89 | 0.003058 | +0.003058 | 97.85% | -2.15 pp |
| ktq-v1-m500-tp1.rad | 25.19 | 0.004692 | +0.004692 | 97.31% | -2.69 pp |

`eval160_v2` 4K (263.514 tokens, PPL de referencia BF16: 6.6707):

| Archivo / Baseline | GiB exactos | KLD media | Delta vs BF16 | Top-1 | Delta Top-1 |
|---|---:|---:|---:|---:|---:|
| BF16 (referencia) | 55.47 | 0.000000 | +0.000000 | 100.00% | 0.00 pp |
| IQ8R (baseline 8 bits) | 35.30 | 0.016497 | +0.016497 | 97.89% | -2.11 pp |
| ktq-v1-h650-tp2.rad | 30.82 | 0.013745 | +0.013745 | 98.07% | -1.93 pp |
| ktq-v1-m600-tp2.rad | 29.36 | 0.015440 | +0.015440 | 97.83% | -2.17 pp |
| ktq-v1-m550-tp2.rad | 27.89 | 0.018239 | +0.018239 | 97.37% | -2.63 pp |
| ktq-v1-m500-tp1.rad | 25.19 | 0.023877 | +0.023877 | 96.85% | -3.15 pp |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 25.19 GiB (variante m500, TP1) y 30.82 GiB (variante h650, TP2). El modelo BF16 de referencia ocupa 55.47 GiB.
- GPU recomendadas: AMD Radeon AI PRO R9700 (RDNA 4, 32 GiB), validada por el autor. Configuración TP2 con 2x 32 GiB para las variantes h650, m600 y m550 con KV en BF16.
- Cabe en GPU de consumo: sí, en GPUs con 32 GiB o más (por ejemplo, la R9700). La variante m500 en TP1 está pensada para una sola GPU de 32 GiB, con la torre de visión ubicada en RAM (`vision-tower-placement: ram`).
- Opciones de despliegue: motor Radiance (https://codeberg.org/StillDeadcode/radiance) con el plugin `radiance-ktq` (versión `ktq-2.10.1-r0.6.16` o superior). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se menciona la decodificación especulativa DFlash-2 con paridad exacta, pero sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B BF16 | 30B | Hasta 1M (según configs) | Apache 2.0 | Pesos BF16, 55.47 GiB | Referencia sin cuantizar |
| Muse-Glimmer-1.5-30B IQ8R | 30B | Hasta 1M | Apache 2.0 | IQ8R, 35.30 GiB | Baseline 8 bits |
| Muse-Glimmer-1.5-30B KTQ h650 | 30B | Hasta 1M | Apache 2.0 | `.rad`, 30.82 GiB | Mejor fidelidad de la familia KTQ |
| Muse-Glimmer-1.5-30B KTQ m500 | 30B | Hasta 1M | Apache 2.0 | `.rad`, 25.19 GiB | Menor huella, mayor KLD |

No se dispone de información sobre modelos comparables de otros autores en la documentación proporcionada. La comparativa se limita a las variantes del mismo modelo base publicadas en este repositorio.

## Limitaciones y advertencias

- La información sobre sesgos, idiomas y datos de entrenamiento no está disponible en la model card; no se puede evaluar el comportamiento multilingüe ni la composición del corpus.
- Riesgo de alucinación: no se publican evaluaciones de veracidad ni de tasas de alucinación; la cuantización agresiva (m500) incrementa la divergencia KL hasta 0.0239 en `eval160_v2`, lo que puede degradar la calidad en tareas sensibles.
- La variante m500 en TP1 requiere colocar la torre de visión en RAM (`vision-tower-placement: ram`), lo que aumenta la latencia en entradas visuales y exige suficiente memoria del sistema.
- Dependencia de un motor y un formato propietarios: los pesos solo son utilizables con Radiance y el plugin `radiance-ktq`, lo que limita la portabilidad frente a safetensors o GGUF.
- Compatibilidad de plugins: en TP2 con `p2p: off` es necesario `radiance-ktq` `r0.7.0+` (Radiance `v2.11.0`) o configurar `kernels: "libr4d,libavx,ktqi,spechub"` con `r0.6.16`.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del modelo base `meta-models/Muse-Glimmer-1.5-30B` por si impone restricciones adicionales.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que no ha sido validado de forma independiente por la comunidad.
- La fecha de creación (2026-12-19) y el tamaño del repo (121.6 GB) sugieren un artefacto reciente y pesado; verificar los checksums (`SHA256SUMS`) antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/keptn/muse-glimmer-1.5-30b-ktq
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin radiance-ktq: https://codeberg.org/keptn42/radiance-ktq
- Configuración TP2: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/museglimmer-1.5-30b-tp2.yaml
- Configuración TP1: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/museglimmer-1.5-30b-tp1.yaml
