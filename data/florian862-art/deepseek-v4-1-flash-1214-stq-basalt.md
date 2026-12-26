# florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-STQ-Basalt es una cuantización de tercera generación del modelo multimodal DeepSeek-V4.1-Flash-1214 (desarrollado por DeepSeek), empaquetada por el usuario florian862-art en formato `.basalt` v2 para el motor de inferencia Basalt. La arquitectura del modelo base es un transformer de mezcla de expertos (MoE) multimodal con 40 capas MoE y 15.360 expertos enrutados, entrenado para tareas de imagen-texto a texto. Esta versión aplica cuantización estructurada de trellis (STQ `PAIR1` v8) con asignación de precisión mixta por experto, una técnica que opera cerca del límite de compresión de Shannon y permite reducir el uso de memoria activa a 122–217 GiB de RAM+VRAM.

El problema que resuelve esta ficha es concreto: ejecutar un modelo MoE multimodal de gran escala en estaciones de trabajo con GPU consumer o semi-profesional (patrones de memoria DDR5/PCIe) que de otro modo no podrían cargar el modelo en BF16/MXFP8. La cuantización STQ reduce el peso en disco a 279–374 GiB (con flujos Engram de 150,2 GiB que se leen directamente desde NVMe sin ocupar RAM) y mantiene en memoria solo lo necesario para la decodificación.

Es relevante ahora porque el 22 de diciembre de 2026 se publicó la revisión `1.750bpw-v2`, que mejora un 3,9% el KLD multi-dominio, añade 0,68 pp en WikiText-2 Top-1 y reduce los bucles de generación, con el mismo presupuesto de 122 GiB de RAM activa. El modelo base fue creado el 16 de diciembre de 2026 y ha acumulado 1.154.556 descargas y 34 likes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (imagen-texto-a-texto); 40 capas MoE, 15.360 expertos enrutados más expertos compartidos |
| Parámetros totales | No disponible (el modelo base es MoE; los parámetros activos por token no se indican en la model card) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | STQ `PAIR1` v8 (trellis estructurado sobre bloques rotados por Hadamard, precisión mixta por experto, tasa `1.750bpw-v2`); backbone nativo `1214` MXFP8/BF16; proyector de visión BF16; drafter especulativo DSpark Q8_0; tabla Engram en Q6_K (cos > 0,9997 respecto a MXFP8) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | `.basalt` v2 (archivo único autocontenido); requiere Basalt v0.8.0+ |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) multimodal con 40 capas MoE y 15.360 expertos enrutados. La cuantización STQ `PAIR1` v8 se aplica exclusivamente a los expertos enrutados, que se cuantizan desde los pesos oficiales de `deepseek-ai/DeepSeek-V4.1-Flash-1214` mediante un pipeline de calibración propietario y asignación de precisión mixta por experto: los expertos de mayor impacto reciben mayor precisión y los expertos "fríos" se compactan. Se conservan en formato nativo `1214` MXFP8/BF16 la atención, los expertos compartidos, los embeddings y el `lm_head`; el proyector de visión se mantiene en BF16 y un drafter especulativo DSpark Q8_0 se incluye para decodificación especulativa.

La innovación técnica principal es la compresión por trellis estructurado sobre bloques de pesos rotados por Hadamard, con compensación de error sensible a las activaciones. Según la model card, el cuello de botella en estos modelos MoE es el ancho de banda de memoria (DDR5/PCIe), no el cómputo, por lo que reducir el tamaño de los expertos permite mantener más expertos residentes en VRAM y evita el desbordamiento a SSD (0,0% de spill declarado en sistemas con 192 GiB de RAM). El motor Basalt incluye kernels de decodificación ancha optimizados manualmente para CUDA y AVX2, y un modo `--ple-io direct` que lee los flujos Engram Q6_K de 150,2 GiB directamente desde NVMe sin ocupar RAM.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento (pipeline `image-text-to-text`).
- Procesamiento multimodal de imagen y texto; el proyector de visión BF16 se carga con `--vision dynamic`.
- Decodificación especulativa mediante el drafter DSpark Q8_0, que acelera la generación y reduce la latencia.
- Soporte multilingüe limitado a inglés y chino.
- Capacidad de ejecución en múltiples GPU con `--gpu-mode peer` y slots de peer compactos.
- Streaming de capas Engram desde NVMe con `--ple-io direct`, lo que permite operar con 0 GiB de RAM dedicados a esa tabla.
- No se documenta en la información disponible soporte de tool calling, function calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Inferencia multimodal en estación de trabajo con RAM limitada: el pack `1.750bpw-v2` reduce la huella activa a 122 GiB de RAM+VRAM y evita el swap a SSD, lo que permite ejecutar el modelo en máquinas con 192 GiB de RAM sin degradación por paginación.
- Despliegue de un MoE multimodal en infraestructura con GPU consumer o semi-profesional: al mantener los expertos compactados y usar kernels AVX2/CUDA, se puede servir generación de texto e imagen-texto con presupuesto de memoria inferior al de un modelo cuantizado convencional.
- Evaluación de calidad de cuantizaciones MoE: el pack está pensado para comparar métricas end-to-end multi-dominio (KLD, Top-1 en codificación, estabilidad de bucles) frente a otros `bpw`, útil en investigación de compresión de modelos.
- Análisis de documentos en inglés y chino con contexto de imagen: el pipeline `image-text-to-text` admite entrada de imagen y texto, lo que sirve para extracción de información de capturas y documentos.
- Servicio de generación de chat con decodificación especulativa: el drafter DSpark Q8_0 reduce la latencia por token en escenarios de streaming, adecuado para interfaces interactivas.
- Investigación de arquitecturas de cuantización trellis: el repositorio documenta el detalle de la calibración y la asignación mixta por experto, lo que lo convierte en una referencia reproducible para estudiar códecs de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. La model card reporta únicamente métricas de compresión: la revisión `1.750bpw-v2` mejora un 3,9% el KLD multi-dominio en 6 de 6 grupos de dominio, añade 0,68 pp en WikiText-2 Top-1, una mayor tasa de aceptación del drafter DSpark y 0 bucles; la tabla Engram Q6_K alcanza una similitud coseno > 0,9997 respecto a MXFP8 con un ahorro de 38,6 GiB en disco.

## Requisitos de hardware

- RAM+VRAM activa: 122–217 GiB según configuración y tier de cuantización; los flujos Engram de 150,2 GiB se leen desde NVMe con `--ple-io direct` (0 GiB de RAM).
- Tamaño en disco: 279–374 GiB por pack; el repositorio completo ocupa 1704,3 GB.
- Spill a SSD: 0,0% declarado en sistemas con 192 GiB de RAM.
- GPU: la model card menciona GPU NVIDIA y estaciones de trabajo PC, pero no detalla modelos concretos (A100, H100, RTX 4090) ni cifras de VRAM por GPU.
- Ejecución multi-GPU con `--gpu-mode peer`.
- Motor: Basalt v0.8.0+ obligatorio, con soporte nativo de DeepSeek-V4.1-Flash-1214 y STQ `PAIR1` v8.
- Latencia y throughput: no disponibles; la model card indica que la decodificación se acelera con kernels AVX2/CUDA optimizados y decodificación especulativa, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Disponibilidad | Relación con esta ficha |
|---|---|---|---|---|---|
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` (base, sin cuantizar) | MoE multimodal, 40 capas MoE, 15.360 expertos | No disponible | No disponible en esta información | Hugging Face | Modelo base en MXFP8/BF16; mayor huella de memoria que esta cuantización STQ |
| `florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Basalt` (esta ficha) | MoE multimodal cuantizado STQ `PAIR1` v8 | No disponible | MIT | Hugging Face, 1.154.556 descargas | Versión cuantizada con 122–217 GiB activos y decodificación especulativa |
| Otros cuantizadores (GGUF/repacks) | No disponible | No disponible | No disponible | No disponible | La model card indica que no se usaron pesos GGUF ni repacks de terceros, pero no identifica alternativas concretas |

No hay modelos comparables con datos cuantitativos suficientes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card.
- Riesgo de alucinación: no cuantificado; la revisión `1.750bpw-v2` reporta 0 bucles y mejoras de aceptación del drafter, pero no incluye evaluaciones de veracidad.
- Idiomas: soporte declarado solo para inglés y chino; el rendimiento en castellano u otros idiomas no está garantizado.
- Licencia MIT, por lo que no hay restricciones de uso comercial en la ficha del pack; la licencia del modelo base no se indica en esta información y debe verificarse en su repositorio antes de uso comercial.
- Requiere Basalt v0.8.0+ y soporte específico de PRs upstream; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- El campo de cuantización `1.750bpw` es un objetivo de tasa de bits por peso; la model card advierte de que el mismo `bpw` no garantiza la misma calidad y recomienda medir KLD, Top-1 y estabilidad de bucles en lugar de fijarse solo en la etiqueta.
- La descarga es masiva (279–374 GiB por pack; 1704,3 GB de repositorio), lo que exige planificación de almacenamiento y ancho de banda de NVMe.
- La model card indica explícitamente que si ya se dispone de la versión `v1`, no es necesario volver a descargar 280 GiB para `v2`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Basalt
- Autor en Hugging Face: https://huggingface.co/florian862-art
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor Basalt: https://github.com/jesdga95/basalt
- PR #2694 (soporte nativo DeepSeek-V4.1-Flash-1214): https://github.com/jesdga95/basalt/pull/2694
- PR #1793 (STQ PAIR1 v8 / expertos v8): https://github.com/jesdga95/basalt/pull/1793
- PR #1887 (motor STQ): https://github.com/jesdga95/basalt/pull/1887
- PR #2215 (modo peer multi-GPU): https://github.com/jesdga95/basalt/pull/2215
- PR #2422 (kernels AVX2 y enrutado de VRAM): https://github.com/jesdga95/basalt/pull/2422
- Contribuciones del autor en Basalt: https://github.com/jesdga95/basalt/pulls?q=is%3Apr+is%3Amerged+author%3Aflorian862-art
- Licencia del pack: https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Basalt/blob/main/LICENSE
- Ko-fi del autor: https://ko-fi.com/florian862art
