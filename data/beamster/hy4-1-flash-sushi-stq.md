# beamster/Hy4.1-Flash-Sushi-STQ

## Resumen

Hy4.1-Flash-Sushi-STQ es una cuantización del modelo multimodal tencent/Hy4.1-flash, desarrollada por el usuario beamster, diseñada específicamente para ejecutarse íntegramente en memoria en Macs con Apple Silicon de 96 GB o más mediante el motor de inferencia nativo sushi. El modelo base es un transformer MoE multimodal (image-text-to-text) de Tencent que combina una torre de visión, un trunk con expertos enrutados (48 capas × 512 expertos, top-16) y tablas Engram para memoria de largo plazo.

La relevancia de esta ficha reside en su enfoque de cuantización agresiva por partes: los expertos enrutados se almacenan en STQ `pair1` a 4,00 bpw uniformes, el trunk y el `lm_head` en STQ `spec1` a 6 bits, el embedding en 8-bit affine (g=64) y las tablas Engram en FAST8 (60,24 GiB) con streaming desde SSD. El resultado es un repo de 146,0 GB (75,70 GiB de pesos + 60,24 GiB de tablas Engram) con una ventana de contexto de hasta 1.048.576 tokens y decodificación especulativa nativa mediante el drafter DFly2.1 incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con tablas Engram y torre de vision |
| Parametros totales | no disponible |
| Parametros activos | no disponible (top-16 de 512 expertos enrutados por capa, 48 capas) |
| Longitud de contexto | hasta 1.048.576 tokens |
| Tipos de cuantizacion | STQ pair1 (4,00 bpw uniforme) en expertos; STQ spec1 (6 bits) en trunk y `lm_head`; 8-bit affine (g=64) en embedding; FAST8 en tablas Engram y torre de vision |
| Idiomas soportados | no disponible (la model card menciona una categoria "multilingual" en la evaluacion KLD) |
| Licencia | tencent-hy-license (otra, con enlace a LICENSE del modelo base) |
| Formato de pesos | safetensors (STQ, formato propio del motor sushi) |

## Arquitectura y entrenamiento

El modelo es una cuantización del base tencent/Hy4.1-flash, que es un transformer MoE multimodal. La arquitectura conserva los componentes originales: 48 capas con 512 expertos enrutados y top-16, un trunk compartido, tablas Engram (memoria externa de largo alcance) y una torre de visión. La cuantización no modifica la topología, solo la precisión de cada bloque: los expertos enrutados usan STQ `pair1` (`pair1-w16-v1`) a 4,00 bpw uniformes, el trunk y el `lm_head` usan STQ `spec1` (`spec1-w15`) a 6 bits, el embedding usa 8-bit affine con grupo 64 y las tablas Engram y la torre de visión usan FAST8.

No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens, la composición de datos ni si hubo RLHF o DPO. La model card no documenta el procedimiento de entrenamiento del modelo original; solo documenta la cuantización. Como innovación técnica destacable, la cuantización incluye un drafter DFly2.1 para decodificación especulativa con streaming nativo, y las tablas Engram (60,24 GiB) se transmiten desde SSD con caché de filas en RAM, lo que permite mantener residente el resto de pesos en una máquina de 96 GB.

## Capacidades

- Generación de texto multimodal con entrada de imagen y texto (pipeline `image-text-to-text`).
- Razonamiento de múltiples pasos y modo de pensamiento, según la categoría "reasoning" evaluada en la model card.
- Generación de código y matemáticas, con categorías específicas evaluadas ("code", "math").
- Capacidad multilingüe, con una categoría "multilingual" en la evaluación KLD.
- Procesamiento de contexto largo de hasta 1.048.576 tokens, adecuado para tareas que requieren ventanas extensas.
- Decodificación especulativa mediante el drafter DFly2.1 incluido para acelerar la generación.
- Visión integrada mediante la torre de visión cuantizada en FAST8.
- No se documenta soporte explícito de tool calling, function calling ni agentes en la información disponible.

## Casos de uso

- Inferencia local en Mac de 96 GB o más: el modelo se ejecuta completamente residente con el motor sushi, lo que permite usar un modelo multimodal MoE de contexto largo sin servidores GPU dedicados.
- Análisis de documentos e imágenes en local: la combinación de torre de visión y contexto de 1.048.576 tokens permite procesar documentos extensos con imágenes asociadas en un entorno de privacidad local.
- Generación de código asistida en Apple Silicon: la categoría "code" con KLD de 0,00424 y top-1 del 98,24% frente al profesor BF16 indica una fidelidad alta en tareas de código, adecuada para asistentes de programación locales.
- Razonamiento matemático y STEM en local: las categorías "math" (KLD 0,00384, top-1 98,14%) y "stem" (KLD 0,00690, top-1 97,75%) respaldan su uso para resolución de problemas técnicos y científicos en máquinas con Apple Silicon.
- Procesamiento de contexto largo para resúmenes y análisis de corpus: la ventana de hasta 1.048.576 tokens permite resumir o consultar documentos muy extensos sin fragmentación.
- Evaluación e investigación de cuantización MoE: el modelo sirve como caso de estudio de cuantización por bloques (STQ, FAST8) y de streaming de tablas Engram desde SSD para investigadores que estudian compresión de modelos MoE multimodales.
- Generación de historias y contenido creativo multilingüe: las categorías "story" y "multilingual" de la evaluación KLD miden el rendimiento en estas tareas, aunque la categoría "story" presenta la KLD más alta (0,04533), por lo que conviene validar calidad en ese dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card proporciona una evaluación de fidelidad de cuantización mediante divergencia KL (KLD) de 8 categorías, con 16 muestras de 512 tokens frente al profesor BF16 con KV en BF16:

| Categoria | KLD hasta primer EOS | Top-1 | Posiciones |
|---|---:|---:|---:|
| code | 0,00424 | 98,24% | 1.024 |
| math | 0,00384 | 98,14% | 1.024 |
| reasoning | 0,01269 | 95,21% | 1.024 |
| design | 0,01264 | 95,70% | 1.024 |
| wikitext | 0,02290 | 99,51% | 1.024 |
| multilingual | 0,01285 | 97,91% | 813 |
| story | 0,04533 | 93,85% | 1.024 |
| stem | 0,00690 | 97,75% | 1.024 |
| all | 0,01523 | 97,02% | 7.981 |

## Requisitos de hardware

- VRAM/RAM estimada: el modelo está dimensionado para ejecutarse completamente residente en un Mac con 96 GB o más de memoria unificada; las tablas Engram (60,24 GiB) se transmiten desde SSD con caché de filas en RAM.
- Almacenamiento en disco: 135,94 GiB (146,0 GB), compuesto por 75,70 GiB de pesos y 60,24 GiB de tablas Engram.
- GPU recomendadas: exclusivamente Apple Silicon con macOS 26.2 o posterior, según la model card; no se documenta soporte para GPUs NVIDIA o AMD.
- Compatibilidad con GPU de consumo: no aplica en el sentido habitual; requiere Mac con 96 GB o más de memoria unificada.
- Opciones de despliegue: solo el motor sushi (inferencia nativa en Apple Silicon). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. La model card menciona créditos a mlx-serve de ddalcu.
- Latencia y throughput: no disponibles. La decodificación especulativa con el drafter DFly2.1 incluido está orientada a acelerar la generación, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-Flash-Sushi-STQ (esta ficha) | no disponible (MoE top-16/512, 48 capas) | 1.048.576 tokens | KLD 0,01523 vs BF16; top-1 97,02% | tencent-hy-license | Hugging Face, solo motor sushi en Apple Silicon |
| tencent/Hy4.1-flash (modelo base) | no disponible | no disponible | Profesor BF16 de referencia | tencent-hy-license | Hugging Face |
| No disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables con datos suficientes para una comparativa cuantitativa.

## Limitaciones y advertencias

- Exclusivo para Apple Silicon con macOS 26.2 o posterior y motor sushi; no funciona en GPUs NVIDIA/AMD ni con los runners habituales (vLLM, llama.cpp, Ollama, TGI).
- Requiere al menos 96 GB de memoria unificada y 135,94 GiB de disco; el streaming de las tablas Engram desde SSD puede introducir latencia dependiente del almacenamiento.
- La cuantización introduce degradación medible frente al profesor BF16: KLD global de 0,01523 y top-1 de 97,02%, con la categoría "story" como la más afectada (KLD 0,04533, top-1 93,85%).
- La licencia tencent-hy-license ("other") no es una licencia permisiva estándar; es necesario revisar el enlace de la licencia del modelo base antes de cualquier uso comercial.
- No se documentan sesgos conocidos, riesgos de alucinación ni idiomas soportados de forma explícita; los idiomas figuran como "no disponibles" en los metadatos.
- No se documenta soporte de tool calling, function calling ni agentes.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-24; es una publicación reciente y sin validación comunitaria.
- El recuento de parámetros no está verificado; no deben inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- [Hugging Face: beamster/Hy4.1-Flash-Sushi-STQ](https://huggingface.co/beamster/Hy4.1-Flash-Sushi-STQ)
- [Modelo base: tencent/Hy4.1-flash](https://huggingface.co/tencent/Hy4.1-flash)
- [Licencia del modelo base](https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE)
- [Repositorio del motor sushi](https://github.com/beamivalice/sushi)
- [Documentación de uso de sushi](https://github.com/beamivalice/sushi/blob/main/docs/usage.md)
- [Repositorio mlx-serve](https://github.com/ddalcu/mlx-serve)
