# florian862-art/DeepSeek-V4.1-Flash-1017-STQ-Basalt

## Resumen

DeepSeek-V4.1-Flash-1017-STQ-Basalt es un checkpoint cuantizado del modelo multimodal DeepSeek-V4.1-Flash-1017 (de DeepSeek), publicado por el usuario florian862-art y empaquetado para el motor de inferencia Basalt. Emplea una arquitectura Mixture of Experts (MoE) multimodal con capacidad image-text-to-text, y ha sido comprimido mediante la técnica STQ (Structured Trellis Quantization) con codificación trellis sobre bloques rotados con Hadamard, asignación mixta de bits por experto y compensación de error consciente de activaciones.

El paquete está pensado para estaciones de trabajo con entre 128 GB y 256 GB de memoria, y se distribuye con el runtime Basalt (requiere v0.7.2 o superior). Su relevancia radica en que permite ejecutar un MoE masivo en hardware de consumo o semiprofesional con muy poco spill a SSD: la variante STQ-1.75bpw-Q8Trunk ocupa 121 GiB activos y, según el autor, supera a UD-IQ2_XXS (161,4 GiB) con un 10,6% menos de KLD y un 45% más de throughput.

El contexto y el número de parámetros exactos no están disponibles en la información proporcionada. El repositorio ocupa 912,9 GB e incluye varios niveles de cuantización; la licencia es MIT y el modelo base es deepseek-ai/DeepSeek-V4.1-Flash-1017.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal; transformer multimodal (image-text-to-text). Detalle de capas y atención no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ PAIR1 (v8): STQ-2.750bpw (cuantización directa), STQ-1.75bpw-Q8Trunk, STQ-FullLoopCoda; contenedor Q8_0 para tronco en PC/CUDA; empaquetado con soporte de expertos en formato STQ |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | Basalt (library_name: basalt), con contenedor Q8_0 en tronco y pesos STQ para expertos |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE multimodal de DeepSeek (deepseek-ai/DeepSeek-V4.1-Flash-1017) con capacidades image-text-to-text. La cuantización STQ PAIR1 utiliza codificación trellis estructurada sobre bloques de pesos rotados mediante transformada de Hadamard, asignación de bits mixta por experto (más precisión para expertos de alto impacto) y compensación de error consciente de activaciones, lo que permite operar cerca del límite de Shannon.

El paquete combina dos orígenes: STQ-2.750bpw se cuantiza directamente desde los pesos oficiales del modelo base mediante un conversor STQ calibrado y acelerado por GPU; STQ-1.75bpw-Q8Trunk y STQ-FullLoopCoda trasplantan sin pérdida expertos STQ calibrados con licencia MIT creados por beamster (proyecto beamivalice/sushi) en el orden canónico de routers BF16 (0..383) dentro del contenedor Q8_0 de alta precisión, sin recuantización. El proyecto incluye kernels de decodificación ampliados en CUDA y AVX2, control adaptativo del bus, dimensionado y enrutado por niveles de VRAM, y modo multi-GPU con --gpu-mode peer, integrados en Basalt por el autor.

## Capacidades

- Generación de texto multimodal (image-text-to-text): entiende imágenes y texto para producir texto.
- Modelo MoE con enrutado de expertos, orientado a tareas de razonamiento y generación.
- Multilingüe limitado a inglés y chino (en, zh).
- Inferencia de alto throughput en estaciones de trabajo con GPU consumidoras y DDR5.
- Ejecución con el runtime Basalt v0.7.2 o superior (multi-GPU con --gpu-mode peer, KV en fp8, decodificación especulativa DSpark).
- Soporte de tool calling, agentes o modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Asistentes de visión por computador en local: el pipeline image-text-to-text permite describir imágenes, responder preguntas sobre capturas o documentos escaneados en estaciones de trabajo sin depender de la nube.
- Investigación sobre cuantización de MoE: sirve para reproducir comparativas de KLD, perplexidad y throughput frente a formats como GGUF UD-IQ2_XXS o UD-Q2_K_XL, con paquetes ya empaquetados para Basalt.
- Inferencia en estaciones de trabajo de gran memoria (128-256 GB): la variante STQ-1.75bpw-Q8Trunk (121 GiB activos) se ejecuta con 0% de spill en equipos tipo 2x RTX 5070 Ti 16 GiB + 192 GiB DDR5.
- Aplicaciones de generación de texto y razonamiento en inglés y chino: adecuado para pipelines bilingües internos donde se necesite un MoE grande pero con un empaquetado compacto.
- Servicios de chat o procesamiento batch con requisitos altos de throughput: el autor reporta 134,9 tok/s en prefills struct y ~1.979 tok/s de pp16384, lo que lo hace apto para cargas por lotes.
- Pruebas de despliegue en entornos Basalt multi-GPU: permite evaluar el modo --gpu-mode peer y las optimizaciones AVX2/CUDA enrutadas por niveles de VRAM.
- Evaluación de formatos de compresión STQ frente a GGUF: útil para equipos que ordenan benchmarks internos de calidad (KLD/PPL) frente a tamaño en disco y velocidad.

## Benchmarks y rendimiento

Datos medidos por el autor en 2x RTX 5070 Ti 16 GiB + Intel Core Ultra 7 270K Plus + 192 GiB DDR5, en modo Split, --kv fp8 y DSpark activado:

| Variante | Memoria activa | KLD / PPL | Throughput | Comparación |
|---|---|---|---|---|
| STQ-1.75bpw-Q8Trunk | 121,0 GiB (0% spill) | KLD 0,2153 | 134,9 tok/s struct; 1.979 tok/s pp16384 | vs. UD-IQ2_XXS (161,4 GiB, KLD 0,2408): −10,6% KLD, −40,4 GiB RAM, +45% tok/s |
| STQ-FullLoopCoda | 145,6 GiB (0% spill) | PPL 2,733 | no disponible | vs. UD-Q2_K_XL (~193 GiB, PPL no disponible): empate en PPL según el autor |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM / memoria activa: 121,0 GiB para STQ-1.75bpw-Q8Trunk y 145,6 GiB para STQ-FullLoopCoda, según las mediciones del autor; el rango de ediciones indicado es de 128 GB, 192 GB y 256 GB para estaciones de trabajo PC.
- Configuración de referencia: 2x RTX 5070 Ti 16 GiB (32 GiB de VRAM total) + 192 GiB DDR5; el cuello de botella es el ancho de banda de memoria (DDR5/PCIe), no el cómputo.
- GPU recomendadas: el autor no publica una lista oficial; la configuración medida usa RTX 5070 Ti 16 GiB en modo split. No hay datos para A100, H100, RTX 4090 u otras.
- Cabe en GPU de consumo: sí, en el sentido de que se ejecuta con VRAM reducida y memoria del sistema amplia (32 GiB de VRAM + 192 GiB DDR5 en la configuración medida), no como modelo de una sola GPU.
- Despliegue: motor Basalt v0.7.2 o superior (incluye modo peer multi-GPU, KV fp8, DSpark y optimizaciones AVX2/CUDA). Basalt <= v0.7.1 no carga estos ficheros.
- Latencia y throughput: 134,9 tok/s en modo struct y 1.979 tok/s de prefill (pp16384) en la configuración indicada; latencia individual no disponible.

## Comparativa con modelos similares

| Modelo / formato | Memoria / tamaño | Calidad | Throughput | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STQ-1.75bpw-Q8Trunk (Basalt) | 121,0 GiB activos | KLD 0,2153 | 134,9 tok/s struct | MIT | Hugging Face (Basalt v0.7.2+) |
| UD-IQ2_XXS (GGUF) | 161,4 GiB | KLD 0,2408 | no disponible | no disponible | no disponible |
| STQ-FullLoopCoda (Basalt) | 145,6 GiB activos | PPL 2,733 | no disponible | MIT | Hugging Face |
| UD-Q2_K_XL (GGUF) | ~193 GiB | PPL no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El checkpoint está marcado como legacy (1017); el autor recomienda migrar a la línea DeepSeek-V4.1-Flash-1214 para STQ directo (1.750-v2 / 2.250 / 2.750 / 3.250 bpw) y soporte Basalt v0.8.0+.
- Requiere Basalt v0.7.2 o superior; versiones anteriores no pueden cargar estos ficheros.
- Idiomas limitados a inglés y chino (en, zh): no se garantiza un rendimiento correcto en castellano u otros idiomas.
- Los datos de calidad (KLD/PPL) y velocidad proceden de una única configuración hardware y del autor; no hay validación externa ni benchmarks estándar (MMLU, HumanEval, GSM8K).
- Riesgo de alucinación y sesgos: no disponible, pero aplicables a cualquier modelo generativo; el modelo base no publica información de alineación en esta ficha.
- Licencia MIT declarada por el autor, pero conviene verificar las condiciones de la licencia del modelo base (DeepSeek-V4.1-Flash-1017) antes de uso comercial.
- El repositorio ocupa 912,9 GB: requiere planificar almacenamiento y seleccionar la variante concreta del pack.
- Repositorio creado por un autor individual (florian862-art); soporte y mantenimiento no garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1017-STQ-Basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Motor Basalt: https://github.com/jesdga95/basalt
- Release Basalt v0.7.3: https://github.com/jesdga95/basalt/releases/tag/v0.7.3
- Pull request STQ PAIR1/# experts v8: https://github.com/jesdga95/basalt/pull/1793
- Pull request STQ PAIR1/# experts v8 (segundo): https://github.com/jesdga95/basalt/pull/1887
- Pull request multi-GPU peer mode: https://github.com/jesdga95/basalt/pull/2215
- Pull request kernels AVX2 y tiers VRAM: https://github.com/jesdga95/basalt/pull/2422
- Contribuciones del autor a Basalt: https://github.com/jesdga95/basalt/pulls?q=is%3Apr+is%3Amerged+author%3Aflorian862-art
- Línea 1214: https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Basalt
- Versión compacta DGX Spark: https://huggingface.co/florian862-art/DGX-Spark-DeepSeek-V4.1-1214-STQ-Exp
- Perfil del autor: https://huggingface.co/florian862-art
- Proyecto sushi de beamster: https://github.com/beamivalice/sushi
- Ko-fi del autor: https://ko-fi.com/florian862art
