# Lowkey-Loki/Mistral-5-Flash-Pruned-MXFP4-GGUF

## Resumen

Mistral 5 Flash Pruned MXFP4 GGUF es una conversión a formato GGUF de 5 shards del modelo NemoChonk-Flash-422B-A24B, un MoE multimodal nativo de 422.000 millones de parámetros totales con 24.000 millones activos por token y una ventana de contexto nativa de 1.048.576 tokens (1M). Deriva de la revisión `ad015955` de TTGAI/NemoChonk-Flash-422B-A24B-MXFP4-MXFP8-1xB300, que a su vez es un derivado podado de neuronas muertas en MXFP4 y MXFP8 del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview. El paquete publicado por Lowkey-Loki incluye además el codificador de visión Pixtral en BF16 sin pérdida, el tokenizador Tekken v15 y los metadatos del modelo.

La relevancia de esta ficha radica en que el formato GGUF empleado no es compatible con `llama.cpp` estándar: utiliza un esquema propio con `general.architecture = "mistral5"`, anchuras MoE variables por capa tras la poda, tensores Gated DeltaProduct y Wide Residual, expertos MXFP4 de dos matrices sin puerta y alineación de tensores a 4096 bytes para streaming NVMe con `O_DIRECT`. Está diseñado específicamente para Strata-X, un fork de código abierto de Strata que permite ejecutar modelos MoE de 200-500B+ en GPU de consumo NVIDIA, RAM del sistema y SSD NVMe.

El conjunto completo de pesos ocupa 218,30 GB (203,31 GiB) repartidos en cinco shards, más 3,39 GB del codificador de visión. Es un modelo orientado a despliegue local de gran escala con decodificación especulativa MTP integrada de 3 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido lineal-multimodal (Wide Residual, 52 bloques de tronco fusionados: 40 Gated DeltaProduct + 12 Sparse MQA con DSA Lightning Indexer; 4 FFN densas + 12 solo mixer + 36 capas Shortcut Latent MoE) |
| Parametros totales | 422B |
| Parametros activos | 24B |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4 (expertos) y MXFP8; GGUF con alineación de 4096 bytes |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight (license: other) |
| Formato de pesos | GGUF (5 shards, `mistral5`) + safetensors (codificador de visión Pixtral BF16) |

Detalles adicionales de arquitectura: `dim = 5632` en 3 streams Wide Residual; 512 expertos enrutados + 1 experto compartido por capa MoE, con 10 activos por token; drafter MTP NextN de 3 tokens integrado (`blk.52`, 512 expertos enrutados + 1 compartido); torre de visión Pixtral de 30 capas; vocabulario Tekken v15 de 262.144 tokens.

## Arquitectura y entrenamiento

El modelo combina bloques de atención lineal (Gated DeltaProduct) con atención dispersa (Sparse MQA con DSA Lightning Indexer) en un tronco de 52 bloques fusionados con arquitectura Wide Residual de 3 streams y dimensión 5632. La capa MoE utiliza 512 expertos enrutados más uno compartido, con 10 expertos activos por token, y una parte de las capas son puramente mixer (12) mientras que otras son FFN densas (4) o Shortcut Latent MoE (36). Incluye un drafter MTP (Multi-Token Prediction) NextN de 3 tokens en `blk.52` que habilita decodificación especulativa integrada, y una torre de visión Pixtral de 30 capas con patch merger y adaptador para entrada multimodal imagen-texto.

El proceso de entrenamiento original de mistralai/NemoChonk-Flash-422B-A24B-Preview no está documentado en la información disponible (número de tokens, composición del dataset, uso de RLHF/DPO). La variante publicada aquí es un derivado cuantizado en MXFP4/MXFP8 y podado de neuronas muertas, convertido a GGUF de forma declarada como sin pérdida respecto al checkpoint de origen. La innovación técnica destacable es el formato GGUF personalizado con anchuras MoE variables por capa (consecuencia de la poda), expertos MXFP4 de dos matrices sin puerta, alineación a 4096 bytes para `O_DIRECT` y soporte nativo de streaming de expertos desde NVMe.

## Capacidades

- Generación de texto y razonamiento con ventana de contexto nativa de 1M tokens.
- Procesamiento multimodal imagen-texto mediante la torre Pixtral de 30 capas (pipeline `image-text-to-text`).
- Decodificación especulativa MTP integrada de 3 tokens (`blk.52`).
- Capacidad MoE con 10 expertos activos por token sobre 512 enrutados más uno compartido.
- Prefill en orden de capas (*layer-major prefill*) en Strata-X.
- Streaming de expertos desde SSD NVMe con caché configurable (`--ssd-cache-gib`).
- Capacidades de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no listados).
- Modo de razonamiento (*thinking mode*): no disponible.

## Casos de uso

- Ejecución local de un MoE de 422B en hardware de consumo: Strata-X permite ejecutar el modelo repartiendo expertos entre GPU NVIDIA, RAM del sistema y SSD NVMe, lo que hace viable un modelo de esta escala sin clúster de servidores.
- Análisis de documentos extensos: la ventana de 1M tokens permite procesar libros completos, bases de código o expedientes largos en una sola pasada sin técnicas de chunking agresivas.
- Asistentes multimodales de escritorio: la torre Pixtral con codificador nativo en GPU permite describir imágenes, extraer información de capturas o responder preguntas sobre diagramas en local.
- Generación aumentada con decodificación especulativa: el drafter MTP de 3 tokens integrado reduce la latencia de generación en despliegues interactivos donde el throughput por petición importa.
- Investigación sobre arquitecturas híbridas lineales: el modelo sirve como banco de pruebas para estudiar el comportamiento de Gated DeltaProduct combinado con atención dispersa y MoE en contextos largos.
- Despliegue en entornos con requisitos de soberanía de datos: al ejecutarse íntegramente en local con streaming NVMe, permite inferencia sobre datos sensibles sin salida a la nube.
- Evaluación de cuantización MXFP4 en expertos: útil para medir degradación de calidad en MoE de gran escala cuantizados a 4 bits con formato microscaling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el conjunto completo de pesos GGUF ocupa 218,30 GB (203,31 GiB) más 3,39 GB del codificador de visión. Con streaming de expertos desde NVMe, la VRAM necesaria depende del reparto configurado (`layer_split`, `--ssd-cache-gib`); no se especifica un mínimo exacto en la información disponible.
- GPU recomendadas: el README indica compilación con `CMAKE_CUDA_ARCHITECTURES` para SM 86 (RTX 30-series), 89 (RTX 40-series) y 120 (RTX 50-series). El modelo base de referencia se denomina `1xB300`, lo que sugiere un objetivo de una GPU B300 para el checkpoint original.
- Cabe en GPU de consumo: sí, mediante el reparto GPU + RAM + NVMe de Strata-X, aunque el conjunto completo no cabe en una sola GPU de consumo.
- Opciones de despliegue: exclusivamente Strata-X (fork de Strata, Linux + NVIDIA CUDA). No es compatible con `llama.cpp` estándar, vLLM, Ollama ni TGI según la información disponible.
- Almacenamiento: el streaming `O_DIRECT` desde NVMe requiere unidades con sectores lógicos de 512 bytes; las unidades 4Kn son rechazadas por `strata-x`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| Mistral 5 Flash Pruned MXFP4 GGUF (este) | 422B | 24B | 1M | mistral-5-ecosystem-open-weight | Solo Strata-X |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B | 24B | 1M | no disponible | Checkpoint base |
| TTGAI/NemoChonk-Flash-422B-A24B-MXFP4-MXFP8-1xB300 | 422B | 24B | 1M | no disponible | Checkpoint cuantizado de origen |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Incompatibilidad total con `llama.cpp` estándar y con el resto del ecosistema GGUF habitual: requiere compilar Strata-X desde el repositorio.
- Requiere Linux con NVIDIA CUDA; no se menciona soporte para Windows, macOS ni aceleradores distintos de NVIDIA.
- El streaming NVMe con `O_DIRECT` exige discos con sectores lógicos de 512 bytes; los discos 4Kn no funcionan.
- Los pesos ocupan más de 218 GB, por lo que el almacenamiento y el ancho de banda del SSD condicionan el rendimiento.
- El modelo es un derivado podado de neuronas muertas: no se documenta la pérdida de calidad asociada a la poda respecto al modelo original.
- No hay información sobre sesgos, idiomas soportados, riesgo de alucinación ni evaluación de seguridad.
- La licencia `mistral-5-ecosystem-open-weight` es de tipo "other" y no se detallan en la información disponible las restricciones concretas para uso comercial; debe revisarse `LICENSE.md`.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de rendimiento frente a alternativas.
- El proyecto Strata-X es un fork de terceros; la estabilidad y el soporte a largo plazo no están garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lowkey-Loki/Mistral-5-Flash-Pruned-MXFP4-GGUF
- Modelo base cuantizado: https://huggingface.co/TTGAI/NemoChonk-Flash-422B-A24B-MXFP4-MXFP8-1xB300
- Modelo base original: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Repositorio Strata-X: https://github.com/Lowkey-Loki-SN/Strata-X
- Documentación de Strata-X (moex): https://github.com/Lowkey-Loki-SN/Strata-X/blob/main/moex/README.md
- Configuración de ejemplo: https://github.com/Lowkey-Loki-SN/Strata-X/blob/main/moex/configs/strata-mistral5-flash-mxfp4.json
- Documentación de cuantizaciones: https://github.com/Lowkey-Loki-SN/Strata-X/blob/main/moex/docs/QUANTS.md
- Documentación de ajuste: https://github.com/Lowkey-Loki-SN/Strata-X/blob/main/moex/docs/TUNING.md
- Proyecto Strata original: https://github.com/Niko1221/Strata
