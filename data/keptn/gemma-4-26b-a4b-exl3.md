# keptn/gemma-4-26b-a4b-exl3

## Resumen

keptn/gemma-4-26b-a4b-exl3 es una cuantización EXL3-V3 del modelo google/gemma-4-26B-A4B-it, un transformer de mezcla de expertos (MoE) con capacidades multimodales de texto, imagen y vídeo. La publica el usuario keptn como artefacto optimizado específicamente para el motor de inferencia radiance sobre GPUs AMD RDNA4, no como un modelo nuevo entrenado desde cero. El repositorio distribuye cuatro variantes de cuantización mixta (`m300`, `m350`, `m410` y `m475`) con tamaños de 14,11 a 19,37 GiB, pensadas para tarjetas de 16, 24 y 32 GB.

La relevancia de esta ficha es doble. Por un lado, permite ejecutar un modelo de 26B parámetros totales con 4B activos en hardware de consumo AMD, manteniendo la torre de visión y vídeo en BF16 y empaquetando un drafter especulativo DFlash en int8. Por otro, documenta con métricas de divergencia KL frente a la referencia BF16 el compromiso entre tamaño, calidad y velocidad, algo poco habitual en cuantizaciones publicadas.

El contexto nativo es de 262.144 tokens y el modelo base es de tipo instruct (`-it`). La licencia es Gemma, con las restricciones de uso comercial que esta implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto, imagen, vídeo), cuantizado en EXL3-V3 |
| Parametros totales | 26B (modelo base) |
| Parametros activos | 4B (modelo base, sufijo A4B) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | EXL3-V3 codebook `mad`, precisión mixta asimétrica por capa; expertos enrutados entre 3,00 y 4,74 bpw; trunk K5 o K6; embeddings y torre visión/vídeo en BF16; cabeza atada int8; drafter DFlash int8 |
| Idiomas soportados | no disponible |
| Licencia | Gemma |
| Formato de pesos | `.rad` (EXL3-V3), cuatro ficheros: `m300` 14,11 GiB, `m350` 15,77 GiB, `m410` 17,51 GiB, `m475` 19,37 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 26B parámetros totales y 4B activos por token, con torres de visión y vídeo para entrada image-text-to-text. Esta publicación no entrena el modelo: lo cuantiza. La receta EXL3-V3 aplica precisión mixta asimétrica por capa, con expertos enrutados entre 3,00 y 4,74 bits por peso, un trunk de atención y MLP denso en K5 o K6, embeddings y torre multimodal en BF16, y una cabeza de salida atada en int8.

La innovación principal es el empaquetado del drafter especulativo z-lab/gemma-4-26B-A4B-it-DFlash en int8 dentro de cada fichero `m*`, con `block_size=16` y 15 tokens de borrador por pasada. Según la model card, esto produce una aceleración de 2,30x en una R9700 (280,6 tok/s) y 2,65x en dos R9700 (432,4 tok/s). No se detallan en la información disponible los datos de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en modo thinking activable y desactivable.
- Entrada de imagen y vídeo multi-frame (sin torre de audio en el modelo base 26B-A4B).
- Soporte de tool calling y function calling, verificado en las pruebas de release.
- Rol de sistema y conversaciones multi-turno con contexto de hasta 262.144 tokens.
- Decodificación especulativa integrada mediante DFlash, con paridad verificada activada y desactivada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Ejecución en paralelo de tensor (TP1 y TP2) verificada en radiance 2.4.1.

## Casos de uso

- Asistente multimodal en local sobre GPU AMD: con una R9700 de 32 GB y el fichero `m410`, se puede mantener el contexto completo de 262k tokens con caché KV en int8, adecuado para análisis de documentos largos con imágenes intercaladas.
- Análisis de vídeo multi-frame: la torre de vídeo en BF16 permite resumir o extraer información de secuencias de fotogramas sin degradación por cuantización en la parte visual.
- Generación de código en producción: el desglose por dominio del `m410` muestra KL 0,00414 y top-1 98,97% en `coding`, lo que lo hace viable para autocompletado y refactorización con tool calling.
- Agentes multi-paso: el soporte de function calling y el contexto largo permiten cadenas de razonamiento con llamadas a herramientas y memoria de conversación extensa.
- Extracción estructurada de datos: el dominio `extraction` alcanza top-1 99,29% en el `m410`, útil para pipelines de parsing de documentos con salida JSON.
- Despliegue en estación de trabajo de 24 GB: el fichero `m350` (15,77 GiB, KL 0,01518) equilibra calidad y huella para uso diario en una GPU de gama alta de consumo.
- Servicio con dos GPUs en TP2: el `m475` en dos tarjetas ofrece top-1 97,98% y ratio de perplejidad 0,9918, cercano a la referencia BF16, para entornos donde la fidelidad prima sobre el coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí aporta métricas de fidelidad de cuantización medidas con `radiance --kld-ref` sobre 160 documentos y 42.283 posiciones evaluadas, con contexto de 8.192 y vocabulario completo de 262.144 frente a la referencia BF16 sin padding.

| Fichero | Tier | KV | bpw expertos | Total (GiB) | KL mean | Top-1 | PPL ratio | Score |
|---|---|---|---:|---:|---:|---:|---:|---:|
| `m300` | Compact 16GB | i8 | 3,00 | 14,11 | 0,03181 | 95,22% | 0,9764 | 106,12 |
| `m350` | Daily 24GB | i8 | 3,50 | 15,77 | 0,01518 | 96,83% | 0,9876 | 115,36 |
| `m410` | Peak Efficiency | i8 | 4,10 | 17,51 | 0,00850 | 97,45% | 0,9842 | 118,29 |
| `m410` | Peak Efficiency | bf16 | 4,10 | 17,51 | 0,00767 | 97,56% | 0,9886 | 120,82 |
| `m475` | Near-Lossless | i8 | 4,74 | 19,37 | 0,00582 | 97,98% | 0,9918 | 115,35 |
| `k30` (sin DFlash) | Uniform K3.0 | i8 | 3,00 | 12,60 | 0,05407 | 93,90% | 0,9405 | 100,56 |
| `k4` (sin DFlash) | Uniform K4.0 | i8 | 4,00 | 15,70 | 0,01569 | 96,57% | 0,9890 | 114,92 |
| `k60` (sin DFlash) | Uniform K6.0 | i8 | 6,00 | 21,91 | 0,00352 | 98,52% | 0,9984 | 111,98 |

Desglose por dominio del `m410` con KV int8:

| Dominio | Posiciones | KL mean | Top-1 |
|---|---:|---:|---:|
| coding | 7.271 | 0,00414 | 98,97% |
| extraction | 1.261 | 0,00649 | 99,29% |
| humanities | 10.102 | 0,00988 | 96,87% |
| math | 4.893 | 0,00450 | 98,65% |
| reasoning | 2.035 | 0,01224 | 96,31% |
| roleplay | 4.534 | 0,01202 | 96,25% |
| stem | 7.035 | 0,00851 | 97,24% |
| writing | 5.152 | 0,01161 | 96,64% |

## Requisitos de hardware

- GPU AMD RDNA4 exclusivamente; el motor radiance 2.4.1 con plugins `exl3-2.4.1-r3.1` es requisito y no se menciona soporte CUDA.
- VRAM de pesos: aproximadamente 12,7 GiB en el `m300` con embeddings fijados en memoria host; hasta 19,37 GiB de fichero en el `m475`.
- Tarjetas soportadas: una GPU de 16, 24 o 32 GB, o dos GPUs en TP2.
- El `m410` permite contexto completo de 262k tokens en una sola tarjeta de 32 GB con caché KV en int8, y dos sesiones de 262k en la misma tarjeta según la model card.
- Throughput con DFlash: 288,8 tok/s en TP1 con el `m300`; 280,6 tok/s en TP1 con una R9700 y 432,4 tok/s en TP2 con dos R9700 (aceleraciones de 2,30x y 2,65x respectivamente).
- Verificación realizada con límite de potencia de 230 W por tarjeta y lanzamientos encadenados activados.
- Opciones de despliegue: únicamente radiance 2.4.1 con los plugins indicados; no se mencionan vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| keptn/gemma-4-26b-a4b-exl3 | 26B totales, 4B activos | 262.144 | EXL3-V3 `.rad` | Gemma | Solo AMD RDNA4 vía radiance; DFlash int8 incluido |
| google/gemma-4-26B-A4B-it | 26B totales, 4B activos | 262.144 | safetensors BF16 | Gemma | Referencia sin cuantizar; requiere mucha más VRAM |
| z-lab/gemma-4-26B-A4B-it-DFlash | 26B totales, 4B activos | 262.144 | no disponible | no disponible | Drafter especulativo usado por esta publicación |

No se dispone de datos de benchmarks estándar para comparar el rendimiento absoluto frente a otras cuantizaciones del mismo modelo base.

## Limitaciones y advertencias

- Dependencia dura de hardware AMD RDNA4 y del motor radiance 2.4.1 con plugins concretos; no es portable a CUDA ni a otros runtimes sin reconversión.
- La cuantización introduce divergencia respecto a BF16: incluso el `m475` presenta KL mean 0,00582, y el `m300` llega a 0,03181 con top-1 95,22%.
- El dominio `reasoning` es el más degradado en el `m410` (KL 0,01224, top-1 96,31%), seguido de `roleplay` y `writing`; conviene evitarlos con las variantes más comprimidas.
- No hay información sobre sesgos, idiomas soportados ni evaluación de alucinación en la información proporcionada.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribución; debe revisarse antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-02; es un artefacto reciente y sin validación comunitaria.
- El tamaño del repo es de 71,7 GB, muy superior al de un solo fichero, por lo que la descarga completa incluye las cuatro variantes.
- No hay torre de audio en el modelo base 26B-A4B; las entradas se limitan a texto, imagen y vídeo.

## Enlaces

- Hugging Face: https://huggingface.co/keptn/gemma-4-26b-a4b-exl3
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Drafter especulativo: https://huggingface.co/z-lab/gemma-4-26B-A4B-it-DFlash
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Plugins EXL3: https://codeberg.org/keptn42/radiance-exl3-oot/releases/tag/exl3-2.4.1-r3.1
