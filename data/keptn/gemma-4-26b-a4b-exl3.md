# keptn/gemma-4-26b-a4b-exl3

## Resumen

`keptn/gemma-4-26b-a4b-exl3` es una cuantizacion del modelo multimodal `google/gemma-4-26B-A4B-it` (familia Gemma 4, arquitectura MoE) publicada por el usuario keptn. El modelo base es un transformer condicional de 30 capas con 128 expertos enrutados y top-8 activos, atencion hibrida 5:1 entre ventana deslizante y atencion global con `K=V`, y una longitud de contexto nativa de 262.144 tokens. La cuantizacion esta etiquetada como EXL3 v3, con pesos en formato KTQ-v1 (Knapsack Trellis Quant) y empaquetado en contenedores `.rad` para el runtime Radiance sobre GPUs AMD RDNA 4 (RX 9070 de 16 GiB y Radeon AI PRO R9700 de 32 GiB).

El interes practico de esta ficha es que demuestra que un MoE multimodal de 26B parametros totales puede ejecutarse en tarjetas de consumo AMD con cuantizacion agresiva (entre 3,125 y 5,000 bits por peso), manteniendo una torre de vision y video en BF16 y un drafter especulativo DFlash embebido. El repositorio ocupa 93,6 GB e incluye varios niveles de cuantizacion seleccionables segun el presupuesto de VRAM disponible.

La relevancia actual radica en que el ecosistema de cuantizacion para RDNA 4 y ROCm sigue siendo escaso frente a CUDA, y este paquete cubre ese hueco con metricas de divergencia KL publicadas y una receta reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (`Gemma4ForConditionalGeneration`), 30 capas, 128 expertos enrutados con top-8 activos, atencion hibrida 5:1 ventana deslizante/global con `K=V` |
| Parametros totales | 26B (segun el identificador del modelo base `gemma-4-26B-A4B-it`) |
| Parametros activos | A4B, aproximadamente 4B activos por token |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | EXL3 v3 / KTQ-v1 con asignacion asimetrica MoE de 17 niveles en pasos de 1/8; niveles publicados: `m312` (3,125 bpw), `m325` (3,250 bpw), `m425` (4,250 bpw), `m475` (4,750 bpw), `m500` (5,000 bpw). Torre de vision y video en BF16. KV cache en `i8` o `bf16` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `.rad` (runtime Radiance); drafter DFlash en `i8`; `token_embd.weight` en BF16 y `output.weight` en `i8` |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de tipo MoE con 30 capas, 128 expertos enrutados y 8 expertos activos por token. Combina atencion de ventana deslizante con atencion global en una proporcion 5:1 y emplea una variante de atencion global con `K=V`, lo que reduce el coste de memoria de la cache KV. La torre de vision y video se mantiene integra en BF16 en todos los contenedores, con `image_token_id` y `video_token_id` para entrada de imagenes y video.

La cuantizacion aplicada es KTQ-v1 (Knapsack Trellis Quant), que asigna presupuesto de bits de forma asimetrica: el tronco denso y de atencion recibe `K6.0` en todos los niveles, mientras que los expertos enrutados reciben entre `K2.5` y `K5.5`, con prioridad en las proyecciones de bajada. Los contenedores incluyen ademas un drafter de bloques DFlash (`z-lab/gemma-4-26B-A4B-it-DFlash`, `i8`, profundidad 15) para decodificacion especulativa, con una aceleracion declarada de 2,3x a 2,6x en decodificacion. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline declarado es `image-text-to-text`, con soporte explicito de imagenes y video mediante torre de vision en BF16.
- Razonamiento de multiples pasos y modo de pensamiento: el modelo base es la variante `-it` (instruction tuned); no se detalla en la informacion disponible si expone etiquetas think.
- Codigo y matematicas: capacidades propias de la familia Gemma 4, sin datos especificos de benchmarks en esta ficha.
- Tool calling y function calling: no disponible como dato explicito en la informacion proporcionada.
- Soporte de agentes: no disponible como dato explicito.
- Capacidades multilingues: no disponible; el campo de idiomas del repositorio no esta poblado.
- Decodificacion especulativa integrada mediante el drafter DFlash embebido en cada contenedor.
- Contexto largo de 262.144 tokens, con atencion hibrida que reduce el coste de la cache KV.

## Casos de uso

- Analisis de video en local sobre GPU de consumo: la torre de vision y video en BF16 permite procesar fotogramas y video con `video_token_id` en una RX 9070 de 16 GiB usando el nivel `m325`, con la torre de vision colocada en RAM (`vision-tower-placement: ram`) para ahorrar 1,08 GiB de VRAM.
- Asistente multimodal de contexto largo: con 262.144 tokens nativos se pueden cargar documentos extensos, transcripciones o registros de conversacion completos y hacer preguntas sobre ellos; en una R9700 de 32 GiB el nivel `m475` con KV en `bf16` admite 281.200 tokens de cache KV segun la model card.
- Servicio de generacion con throughput alto en produccion: el drafter DFlash embebido ofrece entre 2,3x y 2,6x de aceleracion en decodificacion, con 230,1 t/s en TP1 y 374,3 t/s en TP2 para el nivel `m475` en RDNA 4.
- Despliegue en infraestructura AMD/ROCm: el paquete esta pensado para entornos ROCm sobre RDNA 4 (RX 9070 y Radeon AI PRO R9700), cubriendo un nicho donde las alternativas cuantizadas para CUDA no son directamente portables.
- Evaluacion de calidad de cuantizacion en pipelines de investigacion: los niveles `m312` a `m500` publican metricas de KL, Top-1 y PPL frente a referencia `fp32`, lo que permite elegir el nivel segun tolerancia a perdida de calidad.
- Procesamiento por lotes de imagenes y video con memoria limitada: el nivel `m312` (14,68 GiB) deja margen para multiples secuencias concurrentes en una tarjeta de 16 GiB.

## Benchmarks y rendimiento

Los datos publicados en la model card son metricas de fidelidad de cuantizacion (divergencia KL de vocabulario completo, `kl-mtb4`, 42.283 posiciones, vocabulario de 262.144, referencia `fp32` con PPL 3,1305) y rendimiento de decodificacion, no benchmarks de tarea como MMLU o HumanEval.

| Nivel | Tamano `.rad` | KV recomendada | Delta KL vs BF16 (misma KV) | Top-1 | Decodificacion (300 W) |
|---|---|---|---|---|---|
| `m500` | 20,12 GiB | `bf16` | +0,00209 | 98,60% | 362,0 t/s (TP2) |
| `m475` | 19,39 GiB | `bf16` | +0,00256 | 98,45% | 230,1 t/s (TP1) / 374,3 t/s (TP2) |
| `m425` | 17,94 GiB | `bf16` | +0,00418 | 98,08% | no disponible |
| `m325` | 15,04 GiB | `i8` | +0,01566 | 96,62% | 236,5 t/s (TP1) |
| `m312` | 14,68 GiB | `i8` | no disponible | no disponible | no disponible |

Referencia sin cuantizar: Radiance BF16 con KL 0,00126 y Top-1 99,17% en KV `bf16`. Con KV `i8`, la KL de referencia sube a 0,00237. El nivel `m475` con KV `bf16` reduce la KL un 21% respecto a KV `i8` y rinde ligeramente mas rapido (230,1 frente a 225,3 t/s; prefill 64k de 5.113 frente a 5.004 t/s).

## Requisitos de hardware

- VRAM estatica en inferencia (con DFlash activo y torre de vision en RAM): 12,23 GiB (`m312`, TP1), 12,57 GiB (`m325`, TP1), 16,33 GiB (`m425`, TP1), 17,78 GiB (`m475`, TP1) y 18,50 GiB (`m500`, TP1); en TP2 bajan a 8,53 GiB (`m475`) y 8,89 GiB (`m500`).
- GPUs objetivo: AMD RDNA 4, concretamente RX 9070 de 16 GiB y Radeon AI PRO R9700 de 32 GiB. No se indica compatibilidad con NVIDIA/CUDA en la informacion disponible.
- Cabe en GPU de consumo: si, en RX 9070 de 16 GiB con los niveles `m312` y `m325` y KV en `i8`.
- Opciones de despliegue: runtime Radiance (libreria declarada `radiance`) con el plugin `radiance-ktq` (version `ktq-2.7.0-r0.6.3` en las mediciones) sobre ROCm. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 236,5 t/s en `m325` (TP1), 230,1 t/s en `m475` (TP1) y 374,3 t/s en `m475` (TP2); prefill de 64k a 5.113 t/s con `m475` y KV `bf16`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `keptn/gemma-4-26b-a4b-exl3` (esta ficha) | 26B totales, ~4B activos (MoE) | 262.144 | `.rad` KTQ-v1 / EXL3 v3, 3,125 a 5,000 bpw | Apache 2.0 | Hugging Face, 30 descargas |
| `google/gemma-4-26B-A4B-it` (base) | 26B totales, ~4B activos (MoE) | 262.144 | BF16 original (52,15 GiB en Radiance) | Apache 2.0 | Hugging Face |
| `z-lab/gemma-4-26B-A4B-it-DFlash` | drafter especulativo | no disponible | `i8`, profundidad 15 | no disponible | Hugging Face |

No se dispone de datos de benchmarks de tarea para comparar directamente con alternativas de la misma categoria.

## Limitaciones y advertencias

- Dependencia de un runtime especifico: los contenedores `.rad` solo funcionan con Radiance y el plugin `radiance-ktq` sobre ROCm/RDNA 4; no son portables a llama.cpp, vLLM ni a GPUs NVIDIA.
- Perdida de calidad medible: incluso el nivel mas preciso (`m500`) presenta un delta de KL de +0,00209 y un Top-1 de 98,60% frente al 99,17% del BF16; el nivel `m325` baja al 96,62% de Top-1, lo que puede degradar tareas sensibles a precision.
- La cuantizacion de la cache KV en `i8` incrementa la divergencia (KL de referencia 0,00237 frente a 0,00126 en `bf16`); en configuraciones de 16 GiB es una concesion obligada.
- El repositorio pesa 93,6 GB porque agrupa todos los niveles; la descarga debe hacerse seleccionando un unico archivo `.rad`.
- No hay informacion sobre idiomas soportados ni sobre sesgos conocidos del modelo base.
- Riesgo de alucinacion propio de los modelos generativos multimodales: no se han publicado evaluaciones de fidelidad factual en la informacion disponible.
- La licencia Apache 2.0 del repositorio de cuantizacion no sustituye a las condiciones de uso del modelo base `google/gemma-4-26B-A4B-it`; conviene verificar la licencia y los terminos de uso de Gemma 4 antes de un despliegue comercial.
- Repositorio con muy poca adopcion (30 descargas, 0 likes) y creado en diciembre de 2026: el soporte y el mantenimiento no estan garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/keptn/gemma-4-26b-a4b-exl3
- Repositorio de contenedores KTQ: https://huggingface.co/keptn/gemma-4-26b-a4b-ktq
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin radiance-ktq: https://codeberg.org/keptn42/radiance-ktq
- Ejemplos y configuraciones de serving: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples
- Releases del plugin: https://codeberg.org/keptn42/radiance-ktq/releases
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Drafter DFlash: https://huggingface.co/z-lab/gemma-4-26B-A4B-it-DFlash
