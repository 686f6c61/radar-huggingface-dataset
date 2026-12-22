# jakeatx/Mistral-5-Nano-95B-A7B-ATX-AI4-GGUF

## Resumen

Mistral 5 Nano (95B-A7B) es un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado por Mistral AI, con 98.492.754.063 parámetros totales y aproximadamente 7.000 millones activos por token (denominación A7B). El modelo base es `mistralai/NemoChonk-Nano-95B-A7B-Preview`, una versión de vista previa de la familia Mistral 5 orientada a despliegue eficiente en hardware de consumo. Esta ficha describe la cuantización GGUF publicada por el usuario jakeatx bajo el layout híbrido AmpInt+/MXFP4 de llamAmpere, orientada a ejecutarse en una única RTX 3090 de 24 GB o en dos RTX 3090 en modo all-VRAM.

La relevancia de esta publicación radica en que comprime un modelo MoE de ~98B parámetros a 3,56 bits por peso (bpw) en tarjeta, con un tamaño total de 44,34 GB (41,30 GiB totales, 40,50 GiB excluyendo embeddings), permitiendo inferencia con expertos en CPU y caché dinámica en GPU. Incluye además un vector de "decensoring" proyectivo de 793,7 KiB que se carga en 3,0 ms sin modificar los pesos en disco, pensado para reducir el exceso de rechazos (over-refusal) en tiempo de ejecución.

El modelo tiene pipeline `image-text-to-text`, lo que indica capacidades multimodales de entrada de imagen y texto, y está etiquetado como conversacional. La licencia es la Mistral 5 Ecosystem Open Weight License, una licencia "other" con restricciones que deben revisarse antes de uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; incluye capa MTP (multi-token prediction) de lookahead integrada |
| Parámetros totales | 98.492.754.063 (~98,49B) |
| Parámetros activos | ~7B (denominación A7B; cifra exacta no disponible) |
| Longitud de contexto | 106.496 tokens (según configuración `-c 106496` en los ejemplos de ejecución; valor máximo oficial no disponible) |
| Tipos de cuantización | GGUF híbrido AmpInt+ / MXFP4, 3,56 bpw en tarjeta (3,60 bpw archivo completo, 3,53 bpw solo tronco) |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open Weight License (`license: other`) |
| Formato de pesos | GGUF (llama.cpp / llamAmpere) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts (MoE) con ~98,49B parámetros totales y ~7B activos por token, lo que permite un coste de cómputo por token comparable a un modelo denso de 7B mientras se dispone de la capacidad representacional de un modelo de ~98B. Incorpora una capa MTP (multi-token prediction) de lookahead integrada, que actúa como borrador (drafter) para decodificación especulativa y acelera la generación. El pipeline `image-text-to-text` confirma soporte multimodal de entrada (imagen y texto).

Los datos concretos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. La publicación es una cuantización del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`; todo el crédito del entrenamiento corresponde a Mistral AI. La innovación técnica destacable de esta publicación es el layout de cuantización híbrido AmpInt+/MXFP4 de llamAmpere, específico para GPUs Ampere (RTX 30-series), junto con el vector de decensoring proyectivo en espacio de activaciones residuales que se transfiere entre cuantizaciones del mismo modelo base.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y resolución de problemas (capacidad esperada de la familia Mistral 5; sin benchmarks publicados en esta ficha).
- Generación de código y matemáticas (capacidad esperada; sin datos de benchmarks en la información disponible).
- Procesamiento multimodal de entrada imagen-texto (pipeline `image-text-to-text`).
- Decodificación especulativa mediante capa MTP integrada (lookahead drafting).
- Ejecución con expertos en CPU y caché dinámica de expertos en GPU (`--cpu-moe`, `--moe-cache-prior`).
- Reducción de over-refusal en tiempo de ejecución mediante vector de decensoring proyectivo (`--decensor`, `--decensor-strength`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no especificados).

## Casos de uso

- Inferencia local en una RTX 3090 (24 GB): el modelo cabe en una única GPU de consumo con expertos en CPU y caché dinámica en GPU, lo que permite ejecutar un MoE de ~98B en hardware de gama alta de consumo sin servidor dedicado.
- Servicio all-VRAM en dos RTX 3090 (48 GB): con P2P entre tarjetas y 0% de sesgo de caché, todos los expertos residen en VRAM, eliminando el streaming desde RAM de host y reduciendo la latencia en decodificación de contexto largo (hasta 106.496 tokens).
- Asistente conversacional de contexto largo: la ventana de 106.496 tokens permite gestionar conversaciones multi-turno extensas o documentos largos sin truncar el historial.
- Procesamiento de documentos con imagen y texto: el pipeline `image-text-to-text` habilita tareas de descripción, extracción o preguntas sobre imágenes combinadas con texto.
- Reducción de rechazos excesivos en producción: el vector de decensoring (`--decensor`, con fuerza ajustable `--decensor-strength`) permite afinar el comportamiento de over-refusal sin reentrenar ni modificar pesos en disco, cargando en 3,0 ms.
- Prototipado e investigación en GPUs Ampere: el layout AmpInt+/MXFP4 está optimizado para RTX 30-series, útil para experimentación con cuantizaciones de muy baja precisión (3,56 bpw) en modelos MoE grandes.
- Despliegue con `llama-server` en Linux y Windows: los ejemplos de ejecución documentados permiten montar un endpoint compatible con API de llama.cpp en entornos de desarrollo locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 41,30 GiB totales en tarjeta (40,50 GiB excluyendo embeddings) según el archivo de 44,34 GB; el modo de una RTX 3090 (24 GB) requiere mantener parte de los expertos en RAM de host (`--cpu-moe`).
- GPU recomendadas: 1× RTX 3090 / 3090 Ti (24 GB) con expertos en CPU; 2× RTX 3090 (48 GB) en modo all-VRAM P2P con 0% de sesgo de caché.
- Compatibilidad con GPU de consumo: sí, en RTX 3090 / 3090 Ti (arquitectura Ampere); no se documenta soporte para otras series.
- Opciones de despliegue: exclusivamente llamAmpere v0.9.2 o superior (v0.9.2.1+ recomendado); el archivo **no carga en llama.cpp estándar** por usar el layout de cuantización personalizado de llamAmpere. Se ejecuta con `llama-server` en Linux y Windows.
- Caché KV: 4-bit `SJ-KVaRN 4/4` habilitada automáticamente en llamAmpere v0.9.2.1+.
- Latencia y throughput: no disponibles cifras concretas; se documenta que el vector de decensoring carga en 3,0 ms y que la capa MTP integrada actúa como drafter para decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral 5 Nano 95B-A7B (esta cuantización, jakeatx) | ~98,49B / ~7B | 106.496 tokens (configuración documentada) | Mistral 5 Ecosystem Open Weight License | GGUF en HF, requiere llamAmpere |
| Mistral 5 Nano 95B-A7B Preview (modelo base, Mistral AI) | ~98,49B / ~7B | no disponible | Mistral 5 Ecosystem Open Weight License | Pesos originales en HF (`mistralai/NemoChonk-Nano-95B-A7B-Preview`) |
| Alternativas de la misma categoría (MoE ~100B) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos comparables en la información proporcionada; la comparativa se limita al modelo base frente a su cuantización.

## Limitaciones y advertencias

- **Compatibilidad restringida**: el archivo GGUF usa el layout AmpInt+/MXFP4 de llamAmpere y **no carga en llama.cpp estándar**; requiere llamAmpere v0.9.2+ (v0.9.2.1+ recomendado).
- **Hardware específico**: la cuantización está optimizada para GPUs Ampere (RTX 30-series); no se documenta funcionamiento en otras arquitecturas.
- **Licencia**: Mistral 5 Ecosystem Open Weight License (`license: other`); deben revisarse las restricciones de uso comercial en el enlace de licencia del modelo base antes de desplegar en producción.
- **Modelo en vista previa**: el modelo base es `NemoChonk-Nano-95B-A7B-Preview`, una versión preview; su comportamiento puede cambiar en versiones posteriores.
- **Idiomas no especificados**: no se documenta la cobertura multilingüe.
- **Riesgo de alucinación**: no se han publicado evaluaciones de benchmarks ni tasas de alucinación en la información disponible.
- **Sesgos**: no se documentan sesgos conocidos en la información proporcionada.
- **Cuantización agresiva**: 3,56 bpw en tarjeta implica pérdida de precisión frente a los pesos originales; el autor prevé una actualización de calibración orientada a código para mejorar la precisión en contexto largo.
- **Vector de decensoring**: su uso modifica el comportamiento de rechazo del modelo en tiempo de ejecución; debe validarse en el caso de uso concreto antes de producción.
- **Contexto**: la cifra de 106.496 tokens proviene de la configuración de ejemplo (`-c 106496`); el máximo oficial del modelo base no está disponible.

## Enlaces

- Repositorio Hugging Face (esta cuantización): https://huggingface.co/jakeatx/Mistral-5-Nano-95B-A7B-ATX-AI4-GGUF
- Modelo base en Hugging Face: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Repositorio llamAmpere: https://github.com/JakeATX/llamAmpere
- Releases de llamAmpere: https://github.com/JakeATX/llamAmpere/releases
