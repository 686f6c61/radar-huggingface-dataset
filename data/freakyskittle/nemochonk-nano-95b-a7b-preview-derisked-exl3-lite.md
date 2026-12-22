# freakyskittle/NemoChonk-Nano-95B-A7B-Preview-Derisked-EXL3-Lite

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Derisked-EXL3-Lite es una cuantización mixta en formato EXL3 (ExLlamaV3) del checkpoint Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked, un modelo de mezcla de expertos (MoE) de la familia NemoChonk con arquitectura derivada de Mistral. Lo publica el usuario freakyskittle en Hugging Face y su propósito es servir el modelo Derisked en ExLlamaV3 con una huella de memoria reducida: 29,12 GB de pesos en total, con un tronco cuantizado a 2,12 bits por peso, una cabeza de salida a 4 bits y una cabeza de predicción multi-token (MTP) a 3 bits.

La relevancia de esta release es práctica: permite ejecutar un MoE de gran tamaño con contexto muy largo (se ha probado una ventana de 1.048.576 tokens) en una única GPU de 48 GB como la NVIDIA A40, manteniendo las 68 matrices editadas del checkpoint Derisked en BF16 o MXFP8 en lugar de someterlas a la cuantización de menor precisión. No es una recalibración completa del modelo, sino un derivado de precisión mixta que reutiliza las codificaciones EXL3 estándar de turboderp para las matrices no modificadas.

Los metadatos del Hub indican 14.725.681.119 parámetros de pesos completos, aunque el nombre del modelo hace referencia a 95B totales y A7B (7B activos); esta discrepancia no se aclara en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con cabeza de predicción multi-token (MTP); derivada de Mistral |
| Parámetros totales | 14.725.681.119 según metadatos del Hub (el nombre indica 95B; discrepancia no aclarada) |
| Parámetros activos | 7B (según el sufijo A7B del nombre) |
| Longitud de contexto | Hasta 1.048.576 tokens (probado con caché de 1.048.576 tokens y KV a 4 bits) |
| Tipos de cuantización | EXL3: tronco a 2,12 bits por peso, cabeza de salida a 4 bits, cabeza MTP a 3 bits; 68 matrices editadas en BF16 o MXFP8 |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license: other) |
| Formato de pesos | Safetensors EXL3 (ExLlamaV3), cuatro shards más índice, tokenizer y configuración |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con cabeza de predicción multi-token (MTP), lo que permite decodificación especulativa con borradores generados por la propia cabeza MTP (en las pruebas se usaron tres tokens borrador). La arquitectura base procede de Mistral y el checkpoint Derisked fue producido por Blackfrost Research; no se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica de esta release es la construcción de precisión mixta: las matrices no modificadas reutilizan la codificación EXL3 estándar de 2,12 bits por peso de turboderp; las cabezas de salida y borrador provienen de la release estándar de 3,12 bits; y las 68 matrices editadas del checkpoint Derisked se sustituyen por sus valores originales en BF16 o MXFP8, cargados mediante la ruta FP16 de ExLlamaV3. Los tensores de visión estándar se conservan. El autor advierte de que proyecciones de salida de mayor precisión pueden desactivar la ruta GDP fusionada de ExLlamaV3 en algunos bloques.

## Capacidades

- Generación de texto conversacional (pipeline text-generation).
- Razonamiento de largo alcance: se ha validado la recuperación exacta de una frase colocada a mitad de un prompt de más de un millón de tokens.
- Decodificación especulativa mediante cabeza MTP con tres tokens borrador.
- Capacidad multimodal potencial: se conservan los tensores de visión del modelo base, aunque el autor no ha validado visión.
- Soporte de tool calling: no validado por el autor.
- Capacidades multilingües: no disponible.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos: el modelo puede procesar prompts de hasta 1.048.576 tokens, lo que permite cargar libros completos, expedientes o bases de código enteras en una sola ventana y hacer preguntas sobre cualquier parte del contenido, como demuestra la prueba de recuperación a mitad de prompt.
- Servicio de chat en una sola GPU de 48 GB: con 29,12 GB de pesos y KV a 4 bits, cabe en una NVIDIA A40 y permite atender conversaciones multi-turno sin infraestructura multi-GPU.
- Generación de código asistida en entornos con VRAM limitada: el formato EXL3 y ExLlamaV3 ofrecen una alternativa a vLLM cuando no hay GPUs de 80 GB disponibles, con 88,1 tok/s de decodificación en A40 para contextos de 8K.
- Resumen y extracción de información sobre corpus largos: la ventana de un millón de tokens evita técnicas de chunking y recuperación, útil para resúmenes de contratos, informes o historiales.
- Investigación sobre cuantización de MoE: el modelo sirve como caso de estudio de precisión mixta con matrices críticas preservadas en BF16/MXFP8 frente a tronco a 2,12 bits.
- Evaluación de decodificación especulativa con MTP: los datos de rendimiento publicados (88,1 tok/s con tres tokens borrador en A40) permiten comparar configuraciones de draft tokens y caché KV.
- Despliegue experimental en entornos de investigación: la licencia y el carácter de preview lo orientan a pruebas, no a producción sin validación adicional.

## Benchmarks y rendimiento

Pruebas de un solo flujo en una NVIDIA A40 con ExLlamaV3 v1.7.5, KV a 4 bits, tres tokens MTP y 128 tokens generados por ejecución (ejecuciones individuales, no medias):

| Entrada | Prefill | Decodificación | Tiempo al primer token |
|---|---|---|---|
| 8.192 tokens | 2.555 tok/s | 88,1 tok/s | 3,21 s |
| 1.048.064 tokens | 1.554 tok/s | 24,65 tok/s | 674,43 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM para pesos: 29,12 GB de descarga; el autor indica explícitamente que el tamaño de descarga no es el requisito de VRAM, ya que el runtime necesita además caché KV, estado recurrente y búferes temporales.
- GPU recomendadas: NVIDIA A40 (48 GB) validada por el autor; GPUs de 48 GB o más son el objetivo razonable para contexto largo. Para contextos cortos, GPUs de 32-40 GB podrían ser suficientes según el tamaño de caché, aunque no hay datos publicados.
- Cabe en GPU de consumo: no disponible; con 29,12 GB de pesos, las RTX 4090 (24 GB) no pueden cargar el modelo completo sin offloading.
- Opciones de despliegue: ExLlamaV3 v1.7.5 o superior con soporte NemoChonk (tokenizers==0.23.3 probado; tokenizers==1.0.0 no carga en el motor sin modificar). No validado en vLLM, SGLang ni Oxidize C.
- Latencia y throughput: ver tabla de benchmarks; el autor recomienda empezar con una caché de 8K y aumentarla según la VRAM disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Derisked-EXL3-Lite (este) | 95B / 7B activos (14,7B según Hub) | 1.048.576 tokens | EXL3, 2,12 bpw tronco | Mistral 5 Ecosystem Open-Weight |
| turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3 (2,12 bpw) | 95B / 7B activos | No disponible | EXL3 | No disponible |
| turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3 (3,12 bpw) | 95B / 7B activos | No disponible | EXL3 | No disponible |
| Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked | 95B / 7B activos | No disponible | Safetensors (BF16) | No disponible |

La diferencia clave de esta release frente a las codificaciones EXL3 estándar es la preservación de las 68 matrices editadas del checkpoint Derisked en BF16/MXFP8 y la cabeza de salida a 4 bits, con un tamaño total de 29,12 GB.

## Limitaciones y advertencias

- Es un derivado de precisión mixta, no una recalibración completa del modelo con los pesos Derisked; la calidad puede diferir del checkpoint original.
- El autor solo ha validado generación de texto y un caso de recuperación en contexto largo; no ha validado visión, tool calling ni paridad de calidad general con el checkpoint fuente.
- La prueba de recuperación con un millón de tokens verifica una única búsqueda de largo alcance, no la calidad general en toda la ventana.
- Los benchmarks son ejecuciones individuales sin repetición ni promediado, en una sola A40.
- Proyecciones de salida de mayor precisión pueden desactivar la ruta GDP fusionada de ExLlamaV3 en algunos bloques, con impacto en rendimiento.
- Requiere ExLlamaV3 v1.7.5 o superior; con tokenizers==1.0.0 el motor sin modificar no carga el modelo.
- Licencia Mistral 5 Ecosystem Open-Weight License: es necesario revisar LICENSE.md para condiciones de uso comercial.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.
- Discrepancia entre los 14,7B de parámetros de los metadatos del Hub y los 95B del nombre del modelo, sin aclaración en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/freakyskittle/NemoChonk-Nano-95B-A7B-Preview-Derisked-EXL3-Lite
- Modelo base Derisked: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Codificación EXL3 estándar 2,12 bpw (turboderp): https://huggingface.co/turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3
- Codificación EXL3 estándar 3,12 bpw (turboderp): https://huggingface.co/turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3
- ExLlamaV3 v1.7.5: https://github.com/turboderp-org/exllamav3/releases/tag/v1.7.5
- Manifiesto de procedencia: oxidize_derisked_provenance.json (en el repositorio del modelo)
- Licencia: LICENSE.md (en el repositorio del modelo)
