# kapitoshkina-ai/DeepSeek-V4.1-Flash-1214-RAREBAL-HLUT4

## Resumen

DeepSeek-V4.1-Flash-1214-RAREBAL-HLUT4 es un fine-tune cuantizado del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el autor kapitoshkina-ai. Se trata de una edición orientada a despliegue en instalaciones reguladas y aisladas de red ("air-gapped"), con inferencia ejecutada íntegramente en binarios C++17 compilados para arquitecturas x86-64 (ELF64) y sin dependencias de Python en tiempo de ejecución. El modelo base es una arquitectura MoE (mixture of experts) con una ventana de contexto declarada de 1.048.576 tokens y caché KV en BF16 sin pérdida.

La propuesta técnica del repositorio es una cuantización "HLUT4" combinada con técnicas de codificación entrópica rANS sobre la retícula E8 de Gosset, con el objetivo declarado de preservar la precisión de las rutas raras de razonamiento y de las cabezas de salida críticas mientras se reduce el espacio de pesos. El repositorio ocupa 503,2 GB e incluye documentación de conformidad con normativas como ISO 13485, IEC 62304, ISO 27001 e ISO 42001, además de sellos post-cuánticos NIST FIPS 205.

Es relevante ahora porque plantea un patrón de despliegue alternativo para equipos regulados (hospitales, laboratorios clínicos, diseño de semiconductores) que necesitan ejecutar modelos de gran tamaño en hardware propio sin salida de red. Conviene señalar que la mayor parte de las afirmaciones de la model card (concordancia clínica 8/8 con FDA BLA 125433, verificación en Lean 4, sellos post-cuánticos) no viene acompañada de evidencia reproducible en la información disponible y debe tratarse con cautela.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sobre transformer, según etiquetas del repositorio; detalles de capas y configuración no disponibles |
| Parámetros totales | 782B (según el título de la model card; recuento sin verificar) |
| Parámetros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantización | 4 bits (WHT128-HLUT4); variantes E8-RANS4 (~4,0 bpw) y E8-RANS3 (~3,0 bpw) |
| Idiomas soportados | inglés (en) y chino (zh) según metadatos; la model card solo declara inglés |
| Licencia | MIT |
| Formato de pesos | safetensors (librería bespoke-dsv41-cpp17) |

## Arquitectura y entrenamiento

El modelo deriva de deepseek-ai/DeepSeek-V4.1-Flash-1214 mediante fine-tune, según la relación de modelo base declarada en los metadatos. La arquitectura subyacente es MoE, con atención de contexto largo que soporta hasta 1.048.576 tokens y caché KV en BF16 sin pérdida según la model card. El repositorio aplica una cuantización a 4 bits basada en transformada de Walsh-Hadamard de 128 elementos (WHT128) y tablas de búsqueda jerárquicas (HLUT4), con variantes que añaden codificación entrópica rANS sobre la retícula E8 de Gosset (E8-RANS4 y E8-RANS3) para las filas de la cabeza de salida.

La model card describe además un conjunto extenso de componentes de ingeniería: binarios C++17 estáticos con enlazado seguro (Full RELRO, PIE, NX), ausencia de librerías de red (libcurl, libssl, getaddrinfo), enlace exclusivo a 127.0.0.1, montajes de pesos en solo lectura, y soporte para aceleradores AMD Instinct MI50 (ROCm gfx906), Tenstorrent Blackhole P150A, Google Cloud TPU v6e y NVIDIA Blackwell SM120/SM121a. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO en el fine-tune. Las afirmaciones de verificación formal en Lean 4 y de sellado post-cuántico no son verificables con la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés (y chino según metadatos del repositorio).
- Razonamiento de contexto largo: ventana declarada de 1.048.576 tokens con caché KV en BF16.
- Inferencia en modo aislado de red (air-gapped) mediante binarios C++17 sin dependencias de Python.
- Ejecución en hardware heterogéneo: GPU AMD (ROCm gfx906), NVIDIA Blackwell, TPU v6e y aceleradores Tenstorrent.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión: la model card menciona "vision towers" preservadas en BF16, pero no se detalla el soporte multimodal.
- Capacidades especiales: cuantización HLUT4 con variantes E8-RANS; no se menciona modo de pensamiento explícito ni capacidades de audio.

## Casos de uso

- Despliegue en hospitales y laboratorios con requisito de aislamiento de red: el modelo se ejecuta en hardware propio con binarios que no abren conexiones salientes, lo que permite procesar registros clínicos sin enviar datos a APIs de terceros.
- Análisis de documentación clínica de contexto largo: con 1.048.576 tokens de ventana, permite procesar historiales completos o protocolos extensos en una sola pasada sin troceado agresivo.
- Verificación de avisos farmacológicos en entornos regulados: la model card declara pruebas de polaridad de seguridad de fármacos sobre un modelo biomédico asociado; aplicable a revisión asistida de prospectos, siempre con validación humana.
- Procesamiento de documentos técnicos en diseño de semiconductores: el soporte para aceleradores Tenstorrent y AMD permite integrar el modelo en infraestructura de diseño existente sin salida a internet.
- Investigación con datos sensibles bajo cumplimiento normativo: instalaciones con requisitos ISO 27001 o ISO 42001 pueden auditar el stack completo al ser binarios compilados con trazabilidad documentada.
- Evaluación comparativa de técnicas de cuantización: las variantes HLUT4, E8-RANS4 y E8-RANS3 sirven como banco de pruebas para medir el impacto de la codificación entrópica E8 en la calidad de salida de un MoE de gran escala.
- Inferencia en nodos de memoria masiva: la variante E8-RANS3 (~276 GiB) está pensada para nodos de 384 GB (4x 96 GB) o configuraciones de 192 GB más DDR5 ECC, útil en clústeres privados de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona pruebas internas de concordancia clínica (8/8 en FDA BLA 125433) y verificación en Lean 4, pero no se incluyen cifras de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas reproducibles.

## Requisitos de hardware

- VRAM estimada: la model card indica ~375 GiB para la variante E8-RANS4 (~4,0 bpw) y ~276 GiB para E8-RANS3 (~3,0 bpw). El tamaño del repositorio es de 503,2 GB. No se infiere VRAM a partir del recuento de parámetros sin verificar.
- GPU recomendadas: AMD Instinct MI50 (ROCm gfx906, configuración de 5x MI50 con 3x Tenstorrent Blackhole P150A), NVIDIA Blackwell SM120 (192-768 GB GDDR7 ECC), DGX Spark SM121a, Google Cloud TPU v6e.
- GPU de consumo: no cabe en GPU de consumo; requiere nodos de memoria masiva (384 GB en 4x 96 GB o 192 GB más DDR5 ECC para la variante de 3 bpw).
- Opciones de despliegue: runtime propio bespoke-dsv41-cpp17 con binarios ELF64 compilados; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-RAREBAL-HLUT4 (este) | 782B (sin verificar) | 1.048.576 | 4 bits HLUT4 / E8-RANS | MIT | Hugging Face, 237 descargas |
| DeepSeek-V4.1-Flash-1214-RAREBAL-E8-RANS4 | no disponible | 1.048.576 | ~4,0 bpw E8-RANS4 | no disponible | Hugging Face (variante activa recomendada) |
| DeepSeek-V4.1-Flash-1214-RAREBAL-E8-RANS3 | no disponible | 1.048.576 | ~3,0 bpw E8-RANS3 | no disponible | Hugging Face (variante de alta densidad) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | 1.048.576 | BF16 (implícito) | no disponible | Hugging Face (modelo base) |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a modelos de otros proveedores de la misma categoría.

## Limitaciones y advertencias

- El repositorio está marcado como "archival wave 10/11 baseline" y "superseded": la model card recomienda usar las variantes E8-RANS4 y E8-RANS3 en su lugar; este repositorio se mantiene congelado en solo lectura para continuidad de citas.
- Las afirmaciones de la model card (concordancia clínica 8/8 con FDA BLA 125433, verificación en Lean 4, sellos NIST FIPS 205, cumplimiento ISO/IEC) no van acompañadas de evidencia reproducible en la información disponible; deben verificarse antes de cualquier uso en producción regulada.
- El recuento de parámetros (782B) procede del título de la model card y está marcado como sin verificar.
- Idiomas limitados: la model card solo declara inglés; los metadatos añaden chino. No hay soporte declarado de castellano.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni tasas de alucinación.
- La cuantización a 4 bits, aunque se presente como "lossless-class" para las cabezas de salida, implica pérdida de precisión en el resto de los pesos; no hay benchmarks públicos que cuantifiquen el impacto.
- El despliegue requiere el runtime propietario bespoke-dsv41-cpp17 y hardware específico (AMD MI50, Tenstorrent, Blackwell SM120); no es portable a stacks estándar como vLLM o llama.cpp.
- La licencia MIT aplica al repositorio, pero la model card menciona también Apache-2.0 del modelo base y del trabajo de ingeniería; conviene revisar la compatibilidad para uso comercial.
- El tamaño del repositorio (503,2 GB) y los requisitos de memoria (~276-375 GiB) hacen inviable el despliegue en infraestructura convencional.

## Enlaces

- Hugging Face: https://huggingface.co/kapitoshkina-ai/DeepSeek-V4.1-Flash-1214-RAREBAL-HLUT4
- Variante E8-RANS4: https://huggingface.co/kapitoshkina-ai/DeepSeek-V4.1-Flash-1214-E8-RANS4
- Variante E8-RANS3: https://huggingface.co/kapitoshkina-ai/DeepSeek-V4.1-Flash-1214-E8-RANS3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Autor y licenciante: https://bespokeontology.com
- ORCID del autor: https://orcid.org/0009-0008-1719-5277
