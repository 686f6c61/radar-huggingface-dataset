# kil0rk/NemoChonk-Nano-95B-A7B-Preview-FLARE

## Resumen

NemoChonk-Nano-95B-A7B-Preview-FLARE es un paquete de ejecución (runtime package) firmado de tipo Flare, preparado por el usuario kil0rk, que empaqueta el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` para su despliegue sobre una única GPU NVIDIA Blackwell de 32 GiB (arquitectura gb203/SM120, clase RTX PRO 4500). El modelo base es un MoE de 95,2B de parámetros totales con 6,7B activos, entrada de imagen y texto, y una ventana de contexto declarada de 1.048.576 tokens.

La relevancia del paquete radica en que permite servir un modelo de casi 100B de parámetros en una GPU de consumo profesional de 32 GiB mediante offload jerárquico (tiered-MoE) entre VRAM, RAM del host y NVMe, combinado con cuantización online MXFP8 para el modelo principal y NVFP4 para la cabeza de borrador especulativa. El repositorio no contiene pesos en precisión original: es un núcleo exportado y firmado con un contrato de despliegue concreto (TP1, concurrencia máxima de 4, chunk de prefill de 8.192 tokens).

Se trata de una variante orientada a un hardware muy específico y a un runtime propietario (Flare/Hyperflare), con 81 descargas y 0 likes en el momento de la consulta, lo que indica un uso experimental más que un despliegue de producción generalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tiered-MoE con offload), transformer con capacidades de visión; el paquete incluye MTP (multi-token prediction) |
| Parametros totales | 95,2B (modelo base) |
| Parametros activos | 6,7B (modelo base) |
| Longitud de contexto | 1.048.576 tokens en metadatos del núcleo; la configuración de servicio de ejemplo limita el pool KV a 524.288 tokens (max_model_len reportado: 524.224) |
| Tipos de cuantizacion | MXFP8 online para el cuerpo principal (GDP), NVFP4 para la cabeza de borrador (draft head) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | safetensors (`model.safetensors` + directorio `weights/` + `deployments/`); tamaño del repo 60,7 GB |

Otros datos del núcleo exportado:

| Parametro | Valor |
|---|---|
| Vocabulario | 262.144 tokens |
| Revisión / rama | `gb203-tp1` |
| ID de exportación | `gb203-tp1-202612182214` |
| Despliegue | `gb203-tp1-pool` (1 rank, TP1) |
| Hardware objetivo | gb203 / SM120, GPU única de 32 GiB |
| Concurrencia máxima | 4 peticiones |
| Chunk de prefill | 8.192 tokens |
| Especulación / MTP | anchuras 1, 2, 4; cabeza de borrador en nvfp4 |
| Asignaciones fijas | 13,89 GiB en dispositivo, 4,61 GiB de host mapeado, 33 grafos |
| Pool MoE dinámico | `tiered_moe_device_pool`, hasta 44,62 GiB (14 extents) |
| Publicador | kil0rk (hash de clave `a2eb5de8...e5d2fd72`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 95,2B de parámetros totales y 6,7B activos por token, lo que reduce el coste de cómputo por inferencia a la de un modelo denso de ~7B. Acepta entrada multimodal de imagen y texto (`pipeline_tag: image-text-to-text`) y declara una ventana de contexto de 1.048.576 tokens. El paquete añade soporte de MTP (multi-token prediction) con anchuras de especulación 1, 2 y 4 y una cabeza de borrador cuantizada en NVFP4, lo que habilita decodificación especulativa.

La innovación técnica del paquete FLARE no está en el entrenamiento, sino en el despliegue: emplea cuantización online MXFP8 (GDP, `--gdp-quantization mxfp8`) y offload jerárquico del MoE entre VRAM, RAM fijada del host y un directorio de extents en NVMe. El núcleo se exportó a partir de snapshots pre-sync de los repositorios `hyperflare-inference` y `hyperflare-recipes` (ramas `nemochonk-v5-pre-sync-20261219` y `mistral5-v5-upstream-pre-sync-20261219`), y posteriormente se verificó con las ramas rebasadas sobre upstream `main`. El autor advierte explícitamente de que no es una exportación bit-exacta en precisión original y de que no incluye despliegues para `gb10` ni `gb202`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y comprensión de imágenes (pipeline `image-text-to-text`), con entrada multimodal de texto e imagen.
- Razonamiento y generación de código: capacidades propias del modelo base, no detalladas en la model card del paquete.
- Decodificación especulativa mediante MTP con anchuras 1, 2 y 4 y cabeza de borrador NVFP4.
- Contexto largo: ventana declarada de 1.048.576 tokens, con pool KV configurable (512K en la configuración de ejemplo).
- Caché de prefijos (`--prefix-cache-memory`) y compresión KV sin pérdida en CPU (`--lossless-kv-compression cpu`).
- Servicio concurrente: hasta 4 peticiones simultáneas y concurrencia de imagen de 4.
- Capacidades de tool calling, function calling y agentes: no disponibles en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Análisis de documentos extensos con imágenes: el modelo puede procesar entradas de hasta 1.048.576 tokens (512K en la configuración de servicio de ejemplo), lo que permite ingerir contratos, informes técnicos o expedientes completos junto con figuras y diagramas en una sola pasada, sin fragmentación.
- Asistente multimodal sobre hardware de 32 GiB: el offload jerárquico permite ejecutar un MoE de 95,2B en una RTX PRO 4500 Blackwell (32 GiB), escenario inalcanzable sin offload; adecuado para laboratorios o equipos con una única GPU profesional.
- Servicio de chat de baja concurrencia: con concurrencia máxima de 4 peticiones y chunk de prefill de 8.192 tokens, encaja en entornos internos de prototipado o demos donde no se requiere escalado horizontal.
- Evaluación y benchmarking de cuantización MXFP8/NVFP4: el paquete documenta el contrato de exportación exacto y las ramas de código, lo que lo hace útil para reproducir experimentos de cuantización online y medir su impacto frente a precisión original.
- Generación de código asistida con contexto de repositorio: los 1M de tokens de contexto permiten incluir varios ficheros fuente y documentación en el prompt; la decodificación especulativa MTP reduce la latencia en generación de secuencias largas.
- Investigación sobre decodificación especulativa: las anchuras de especulación 1, 2 y 4 y la cabeza de borrador NVFP4 permiten estudiar el compromiso entre tasa de aceptación y throughput en GPUs SM120.
- Extracción de información de capturas y documentos escaneados: la entrada image-text-to-text permite transcribir y estructurar contenido visual en pipelines internos de digitalización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una sección de resultados de rendimiento ("Performance results") medida sobre el hardware objetivo, pero los datos concretos no están incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: el núcleo fija 13,89 GiB en dispositivo para asignaciones estáticas y un pool MoE dinámico de hasta 44,62 GiB (14 extents); el hardware objetivo es una GPU única de 32 GiB. La configuración de ejemplo usa `--pool-vram 16G`, `--pool-ram 48G` y `--prefix-cache-memory 16G`.
- GPU recomendadas: NVIDIA RTX PRO 4500 Blackwell (32 GiB, 82 SMs, gb203/SM120). El autor indica explícitamente que no es un núcleo para DGX Spark `gb10` ni para RTX PRO 6000 `gb202`.
- Cabe en GPU de consumo: sí, en la clase RTX PRO 4500 Blackwell de 32 GiB; no se indica compatibilidad con GPUs de consumo de 24 GiB o menos.
- Opciones de despliegue: runtime Flare (`flare run kil0rk/NemoChonk-Nano-95B-A7B-Preview-FLARE --revision gb203-tp1 ...`) o el script incluido `try-gb203-tp1.sh`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: el offload usa un directorio de extents en NVMe, por lo que se requiere almacenamiento NVMe con espacio suficiente para el pool MoE.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-FLARE | 95,2B totales / 6,7B activos | 1.048.576 (512K en servicio de ejemplo) | Sí (imagen + texto) | Mistral 5 Ecosystem Open-Weight License | Paquete FLARE para gb203/SM120 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (modelo base) | 95,2B totales / 6,7B activos | 1.048.576 | Sí (imagen + texto) | Mistral 5 Ecosystem Open-Weight License | Pesos originales en Hugging Face |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Acoplamiento a hardware: el núcleo está exportado y firmado para gb203/SM120 con 32 GiB; no funciona en `gb10` ni `gb202`, y no se garantiza su uso en otras GPUs.
- Acoplamiento a runtime: requiere el runtime Flare/Hyperflare y la aceptación de la clave de publicador `kil0rk`; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- No es una exportación bit-exacta: usa cuantización online MXFP8 y cabeza de borrador NVFP4, por lo que la calidad puede diferir de los pesos originales en precisión completa.
- Contexto efectivo reducido en la configuración de ejemplo: aunque los metadatos declaran 1.048.576 tokens, el servicio de ejemplo usa `--kv-cache-limit 524288` y reporta `max_model_len: 524224`; hay que ajustar el pool KV para aprovechar el contexto completo.
- Concurrencia limitada: máximo 4 peticiones simultáneas, lo que restringe su uso en producción de alto tráfico.
- Licencia restrictiva: Mistral 5 Ecosystem Open-Weight License con `license: other`; es necesario revisar `LICENSE.md` antes de cualquier uso comercial.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingüe sin verificación.
- Sesgos y riesgo de alucinación: no documentados en la información proporcionada; deben evaluarse empíricamente en el dominio de uso.
- Madurez del paquete: 81 descargas y 0 likes, con fecha de creación y actualización en diciembre de 2026; se trata de un artefacto reciente y poco validado por la comunidad.
- El offload a NVMe introduce dependencia del almacenamiento y puede afectar a la latencia bajo carga; no se han publicado mediciones al respecto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kil0rk/NemoChonk-Nano-95B-A7B-Preview-FLARE
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime (rama pre-sync): https://github.com/kilork/hyperflare-inference/tree/nemochonk-v5-pre-sync-20261219
- Runtime (commit pre-sync): https://github.com/kilork/hyperflare-inference/commit/c1958ab47d03c53c6e21851cb098f16f7c175764
- Runtime (rama de trabajo): https://github.com/kilork/hyperflare-inference/tree/nemochonk-v5
- Runtime (commit de trabajo): https://github.com/kilork/hyperflare-inference/commit/3562f3e37d681846884c7acf512fdbd289dda4d3
- Proyecto upstream de runtime: https://github.com/NVIDIA/hyperflare-inference
- Recipes (rama pre-sync): https://github.com/kilork/hyperflare-recipes/tree/mistral5-v5-upstream-pre-sync-20261219
- Recipes (commit pre-sync): https://github.com/kilork/hyperflare-recipes/commit/69b0ed6b148564ae04788b9b5fe7a81610c00670
- Recipes (rama de trabajo): https://github.com/kilork/hyperflare-recipes/tree/mistral5-v5-upstream
- Recipes (commit de trabajo): https://github.com/kilork/hyperflare-recipes/commit/98e4f6a877133c973dc23af0e66e2b714a0698d3
- Proyecto upstream de recipes: https://github.com/local-inference-lab/hyperflare-recipes
