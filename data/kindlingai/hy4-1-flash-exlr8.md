# kindlingai/hy4.1-flash-exlr8

## Resumen

hy4.1-flash-exlr8 es una cuantización multi-ancho en formato EXLR8-v4 de tencent/Hy4.1-flash, publicada por kindlingai para su runtime Tessera. El modelo base es un modelo multimodal de arquitectura MoE con 42 capas de decodificador (L0 densa y L1-L41 MoE, con 512 expertos enrutados y 1 experto compartido por capa), una torre de visión nativa en BF16, un drafter integrado DFly2.1 y cuatro tablas de embeddings Engram. La cuantización conserva la torre de visión original y convierte las tablas Engram a rowstores NVMe en FP8-E4M3FN, de modo que solo se cargan en VRAM los pesos del backbone de texto.

El interés de esta ficha reside en que ofrece manifiestos de cuantización desde 1,50 hasta 4,50 bits por peso (bpw), lo que permite ajustar el modelo a GPUs de 48 GB, 64-96 GB o sistemas con memoria unificada de 128 GB. El repositorio completo ocupa 434,7 GB, pero el cliente tesserax descarga únicamente los shards necesarios para el manifiesto y el ancho de paralelismo tensorial seleccionados. Se trata de un derivado cuantizado, no de un modelo nuevo, y mantiene la licencia original Tencent Hy 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE: 42 capas de decodificador (L0 densa + L1-L41 MoE), 512 expertos enrutados + 1 compartido por capa MoE; torre de visión nativa BF16; drafter DFly2.1 integrado; 4 tablas de embeddings Engram |
| Parametros totales | No disponible (solo se indica el peso por manifest: de 33,28 GiB en k1p5 a 91,27 GiB en k4p5_bf16) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXLR8-v4 (multi-ancho, manifiestos de 1,50 a 4,50 bpw); tablas Engram en FP8-E4M3FN; torre de visión en BF16 nativa |
| Idiomas soportados | en, zh |
| Licencia | tencent-hy-1.0 (Tencent Hy License, Version 1.0) |
| Formato de pesos | Safetensors alineados a 64 KiB con checksums XXH64 por unidad y SHA256SUMS del repositorio; formato exlr8-v4 |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura de mezcla de expertos con 42 capas de decodificador: la primera capa (L0) es densa y las 41 restantes son MoE, cada una con 512 expertos enrutados y un experto compartido. Se añaden cuatro tablas de embeddings Engram en las capas L001, L011, L021 y L031, que en esta cuantización se almacenan como rowstores NVMe en FP8-E4M3FN y se leen bajo demanda. La torre de visión se mantiene en BF16 sin cuantizar, lo que sugiere que su precisión es crítica para la calidad multimodal.

La cuantización EXLR8-v4 es un formato trellis de ancho seleccionable. El repositorio incluye manifiestos denominados k1p5 (1,50 bpw, 33,28 GiB de backbone de texto) hasta k4p5_bf16 (4,50 bpw, 91,27 GiB), además de variantes intermedias como bit225, bit250, bit275, bit325, bit350 y bit375. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. El modelo incorpora un drafter DFly2.1 para decodificación especulativa, aunque no se detallan sus parámetros ni su tasa de aceptación.

## Capacidades

- Generación de texto y razonamiento conversacional en inglés y chino.
- Comprensión de imágenes y entrada combinada imagen-texto (pipeline image-text-to-text).
- Procesamiento multimodal con torre de visión nativa no cuantizada.
- Decodificación especulativa mediante el drafter DFly2.1 integrado.
- Recuperación de embeddings Engram desde NVMe para reducir el consumo de VRAM.
- No se documenta soporte explícito de tool calling, función calling ni agentes multi-paso en la información disponible.
- No se documentan capacidades de audio ni de modo de pensamiento (etiquetas think).

## Casos de uso

- Atención al cliente multimodal: el modelo recibe imágenes de productos y consultas en inglés o chino; la torre de visión en BF16 permite analizar capturas y fotos sin pérdida de precisión por cuantización.
- Análisis de documentación técnica con capturas: integración vía tesserax para responder preguntas sobre diagramas o interfaces, cargando el manifiesto k2 en una GPU de 48 GB.
- Despliegue en estaciones de trabajo con GPU de 96 GB: el manifiesto k4 (76,52 GiB) cabe en una sola tarjeta como H100 80+GB o A100 80GB con memoria suficiente? En H100 80GB no cabe; en H100 94GB o UMA de 128 GB sí.
- Inferencia en equipos con memoria unificada: el manifiesto k3 (59,22 GiB) encaja en sistemas Apple Silicon o similares con 128 GB de UMA, útil para prototipos en local.
- Servicio en producción con latencia reducida: gracias al drafter DFly2.1, el modelo puede acelerar la generación en entornos de chat interactivo donde importa el tiempo por token.
- Evaluación comparativa de cuantizaciones: los manifiestos de 1,50 a 4,50 bpw permiten medir la degradación de calidad frente al modelo base en tareas de visión y texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde 33,28 GiB (manifiesto k1p5) hasta 91,27 GiB (k4p5_bf16) solo para el backbone de texto; las tablas Engram se transmiten desde NVMe.
- GPU recomendadas: 48 GB (A6000, L40S) para k1p5; 48-64 GB para k2; 64-96 GB (A100 80GB, H100 80GB) para k2p5 a k3; 96 GB (H100 94GB, H200) para k4 y k4p5; 128 GB UMA o multi-GPU para k4p5_bf16.
- Cabe en GPU de consumo: no, given que el manifiesto más pequeño requiere 33,28 GiB de backbone y las tablas Engram además necesitan almacenamiento NVMe; no hay opción documentada para RTX 4090 (24 GB).
- Opciones de despliegue: cliente `tesserax` (comandos `size` y `serve`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hy4.1-flash-exlr8 | No disponible (33,28-91,27 GiB por manifiesto) | No disponible | tencent-hy-1.0 | Hugging Face, runtime Tessera |
| tencent/Hy4.1-flash (base) | No disponible | No disponible | tencent-hy-1.0 | Hugging Face |
| Alternativas MoE multimodales comparables | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para establecer una comparativa numérica con modelos de la misma categoría.

## Limitaciones y advertencias

- Es un derivado cuantizado, no oficial de Tencent; no está afiliado ni respaldado por Tencent.
- La licencia Tencent Hy 1.0 puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE antes de desplegar.
- Solo se declaran idiomas inglés y chino; el rendimiento en castellano no está documentado.
- Los manifiestos de baja precisión (1,50-2,00 bpw) pueden degradar la calidad respecto al modelo base; no hay benchmarks publicados que cuantifiquen esa pérdida.
- El formato EXLR8-v4 requiere el runtime Tessera; no se documenta compatibilidad con herramientas estándar como llama.cpp o vLLM.
- Las tablas Engram se leen desde NVMe, por lo que el rendimiento depende de la velocidad del almacenamiento.
- Riesgo de alucinación no evaluado en la información disponible.
- El tamaño del repositorio (434,7 GB) exige descarga selectiva mediante tesserax; descargar el repositorio completo es impráctico.

## Enlaces

- Hugging Face: https://huggingface.co/kindlingai/hy4.1-flash-exlr8
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Runtime Tessera: https://github.com/kindlingai/tessera
- Licencia: archivo LICENSE incluido en el repositorio
