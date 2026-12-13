# keptn/gemma-4-26b-a4b-ktq

## Resumen

Gemma 4 26B-A4B KTQ-v1 es una cuantización del modelo multimodal `google/gemma-4-26B-A4B-it` de Google, publicada por el usuario keptn bajo licencia Apache 2.0. Se trata de una compilación de pesos en formato propietario `.rad` pensada específicamente para el runtime Radiance sobre GPUs AMD RDNA 4 (RX 9070 de 16 GiB y Radeon AI PRO R9700 de 32 GiB), usando la técnica de cuantización KTQ-v1 (Knapsack Trellis Quant) desarrollada por el propio autor.

El modelo base es un transformer MoE con 30 capas, 128 expertos enrutados con top-8 activos, atención híbrida 5:1 con ventana deslizante y atención global con `K=V`, y una longitud de contexto nativa de 262.144 tokens. Incluye torre de visión y vídeo en BF16 completa, además de un borrador especulativo DFlash empaquetado que acelera la decodificación entre 2,3x y 2,6x.

La relevancia de esta ficha es doble: por un lado, documenta una de las pocas cuantizaciones optimizadas para el ecosistema AMD ROCm/RDNA 4 en lugar de NVIDIA; por otro, ilustra el estado del arte en cuantización extrema con múltiples niveles de precisión (desde 3,125 hasta 5,0 bits por peso) manteniendo una fidelidad muy alta respecto a la referencia BF16 (KL de 0,00209 en el nivel más preciso frente a 0,00126 del BF16 sin cuantizar).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Gemma4ForConditionalGeneration), 30 capas, atencion hibrida 5:1 sliding/global con `K=V` |
| Parametros totales | 26B (segun el nombre del modelo base) |
| Parametros activos | 4B (A4B, top-8 de 128 expertos enrutados) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | KTQ-v1 (Knapsack Trellis Quant) en 5 niveles: m312 (3,125 bpw), m325 (3,25 bpw), m425 (4,25 bpw), m475 (4,75 bpw), m500 (5,0 bpw); KV cache en i8 o bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rad` (formato propietario del runtime Radiance) |

## Arquitectura y entrenamiento

El modelo base Gemma 4 26B-A4B es un transformer de tipo mezcla de expertos con 30 capas y 128 expertos enrutados, de los cuales se activan 8 por token (top-8), lo que da lugar a unos 4B parámetros activos sobre 26B totales. La atención es híbrida: cinco capas con ventana deslizante por cada capa de atención global, y las capas globales usan una configuración `K=V` que reduce el coste de memoria del KV cache. Esta combinación permite sostener 262.144 tokens de contexto nativo con un consumo de KV cache contenido.

Sobre el entrenamiento del modelo base no se proporciona información en la documentación disponible (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí detalla la model card es el proceso de cuantización: KTQ-v1 aplica una asignación asimétrica de precisión por bloques con pasos de 1/8 y 17 niveles, con el tronco denso y de atención fijado en K6.0 en todos los niveles y los expertos enrutados escalonados entre K2.5 y K5.5, priorizando la proyección descendente. El paquete incluye además un borrador especulativo DFlash (`z-lab/gemma-4-26B-A4B-it-DFlash`) en i8 con profundidad 15, que acelera la decodificación entre 2,3x y 2,6x.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 262.144 tokens.
- Procesamiento de imagen mediante torre de visión en BF16 completa (`image_token_id`).
- Procesamiento de vídeo mediante torre de vídeo en BF16 (`video_token_id`).
- Decodificación especulativa integrada mediante el borrador DFlash empaquetado, con aceleración de 2,3x a 2,6x en decodificación.
- Soporte de atención con ventana deslizante y atención global `K=V`, que reduce el coste de KV cache en contextos largos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Modo thinking o agentes multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un modelo multimodal de 26B en una única GPU AMD de 16 GiB: el nivel m325 (15,04 GiB) permite ejecutar el modelo completo con contexto de 262k usando KV cache en i8, lo que hace viable la inferencia local en una RX 9070 sin renunciar al contexto largo.
- Servicio de atención al cliente con contexto largo: gracias a los 262.144 tokens de ventana, el modelo puede mantener conversaciones multi-turno con historial extenso y documentos adjuntos sin truncar, y la torre de visión permite procesar capturas o documentos escaneados enviados por el usuario.
- Análisis de vídeo y documentos visuales: la torre de visión y vídeo en BF16 completa permite tareas de descripción, resumen o extracción de información de secuencias de vídeo, con la ventaja de que la torre puede colocarse en RAM (`vision-tower-placement: ram`) para ahorrar 1,08 GiB de VRAM.
- Inferencia de alta concurrencia en una R9700 de 32 GiB: con el nivel m475 y KV cache en bf16, una sola tarjeta aloja 281.200 tokens de KV, lo que permite atender varias sesiones de 262k simultáneas con una latencia de decodificación de 230,1 t/s.
- Escalado horizontal con tensor parallelism: el nivel m500 en configuración TP2 alcanza 362,0 t/s de decodificación y reduce el uso estático de VRAM a 8,89 GiB por tarjeta, lo que permite servir el modelo en dos RX 9070 de 16 GiB.
- Investigación en cuantización: los cinco niveles publicados con métricas KL completas (media, mediana, p99, p99.9, máximo y Top-1) sobre 42.283 posiciones y vocabulario completo de 262.144 tokens sirven como referencia para estudiar el compromiso entre bits por peso y fidelidad en modelos MoE multimodales.
- Prototipado de pipelines de razonamiento con contexto masivo: la combinación de 262k de contexto, decodificación especulativa y soporte de visión permite construir prototipos de agentes que ingieren repositorios de código, documentación o grabaciones largas en una sola pasada.

## Benchmarks y rendimiento

La model card no incluye benchmarks de tareas estándar (MMLU, HumanEval, GSM8K, etc.). Sí publica métricas de fidelidad de cuantización (KL divergence) y de throughput de decodificación, que se recogen a continuación.

| Nivel | Tamano `.rad` | KV recomendado | Delta KL vs BF16 | Top-1 | Decodificacion (300 W) |
|---|---|---:|---:|---:|---:|
| m500 | 20,12 GiB | bf16 | +0,00209 | 98,60% | 362,0 t/s (TP2) |
| m475 | 19,39 GiB | bf16 | +0,00256 | 98,45% | 230,1 t/s (TP1) / 374,3 t/s (TP2) |
| m425 | 17,94 GiB | bf16 | +0,00418 | 98,08% | no medido (TP1) |
| m325 | 15,04 GiB | i8 | +0,01566 | 96,62% | 236,5 t/s (TP1) |
| m312 | 14,68 GiB | i8 | no disponible | no disponible | no disponible |

Referencia BF16 sin cuantizar (Radiance BF16, TP2): KL media 0,00126, Top-1 99,17%, PPL de referencia 3,1305. Las métricas KL se midieron con `kl-mtb4` sobre 42.283 posiciones y vocabulario completo de 262.144 tokens contra referencia fp32.

## Requisitos de hardware

- VRAM estática en inferencia (con DFlash activo y torre de visión en RAM): 12,23 GiB (m312, TP1), 12,57 GiB (m325, TP1), 16,33 GiB (m425, TP1), 17,78 GiB (m475, TP1), 18,50 GiB (m500, TP1), 8,53 GiB por tarjeta (m475, TP2), 8,89 GiB por tarjeta (m500, TP2).
- GPUs objetivo: AMD RDNA 4, concretamente RX 9070 de 16 GiB y Radeon AI PRO R9700 de 32 GiB. No se documenta soporte para NVIDIA ni para generaciones anteriores de AMD.
- Cabe en GPU de consumo: sí, en una RX 9070 de 16 GiB con los niveles m312 o m325 y KV cache en i8.
- Opciones de despliegue: exclusivamente el runtime Radiance con el plugin `radiance-ktq` (versión `ktq-2.7.0-r0.6.3` sobre `Radiance 2.7.0`). No hay soporte para vLLM, llama.cpp, Ollama ni TGI, dado el formato propietario `.rad`.
- Throughput medido: 236,5 t/s (m325, TP1), 230,1 t/s (m475, TP1), 374,3 t/s (m475, TP2), 362,0 t/s (m500, TP2). Prefill a 64k: 5.113 t/s (m475 con KV bf16) frente a 5.004 t/s con KV i8.
- El KV cache en bf16 ofrece en la R9700 una capacidad de 281.200 tokens con m475 y DFlash activo, además de un 21% menos de KL y mayor velocidad que i8 en las pruebas del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| keptn/gemma-4-26b-a4b-ktq (este) | 26B totales / 4B activos | 262.144 | `.rad` / Radiance + radiance-ktq | Apache 2.0 | Hugging Face, 17 descargas |
| google/gemma-4-26B-A4B-it (base) | 26B totales / 4B activos | 262.144 | safetensors / transformers | Apache 2.0 (segun este repo) | Hugging Face |
| Cuantizaciones GGUF del mismo base | 26B totales / 4B activos | 262.144 | GGUF / llama.cpp | Apache 2.0 | no disponible en la informacion proporcionada |

La comparación directa con cuantizaciones GGUF o con otros runtimes no está documentada en la información disponible; las métricas KL publicadas solo son comparables dentro del ecosistema Radiance.

## Limitaciones y advertencias

- El formato `.rad` es propietario del runtime Radiance: no es convertible a safetensors ni a GGUF con las herramientas estándar, lo que limita la portabilidad y crea dependencia de un único proyecto.
- Soporte exclusivo para GPUs AMD RDNA 4 (RX 9070 y R9700). No funciona en NVIDIA, en generaciones anteriores de AMD ni en CPU.
- El nivel m325, el único que cabe con holgura en 16 GiB, presenta un delta KL de +0,01566 frente a BF16 y un Top-1 del 96,62%, con una degradación notablemente mayor que los niveles m425 y superiores.
- La licencia Apache 2.0 se declara en el repo de cuantización, pero conviene verificar los términos del modelo base `google/gemma-4-26B-A4B-it` antes de uso comercial, ya que la model card no detalla restricciones adicionales.
- No se documentan sesgos conocidos, comportamiento multilingüe ni tasas de alucinación en la información disponible.
- El repo tiene 17 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- El rendimiento medido (t/s, KL) corresponde a un único entorno de pruebas (R9700, Radiance 2.7.0) y puede no reproducirse en otras configuraciones.
- La torre de visión en RAM requiere configuración explícita (`vision-tower-placement: ram`); sin ella, el consumo de VRAM aumenta en 1,08 GiB.
- El uso de KV cache en i8 reduce la fidelidad (KL 0,00237 frente a 0,00126 en bf16 para el BF16 sin cuantizar) y la velocidad de prefill en comparación con bf16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/keptn/gemma-4-26b-a4b-ktq
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin radiance-ktq: https://codeberg.org/keptn42/radiance-ktq
- Ejemplos y configuraciones de serving: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples
- Releases del plugin: https://codeberg.org/keptn42/radiance-ktq/releases
- Borrador especulativo DFlash: https://huggingface.co/z-lab/gemma-4-26B-A4B-it-DFlash
- Mediciones KL completas: https://huggingface.co/keptn/gemma-4-26b-a4b-ktq/blob/main/measurements/kl.csv
