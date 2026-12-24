# LiamCarter/Qwen3-8B-SliceGPT-20pct-aligned-20261224

## Resumen

Qwen3-8B-SliceGPT-20pct-aligned-20261224 es un checkpoint derivado de Qwen/Qwen3-8B al que se ha aplicado una poda estructurada con SliceGPT, reduciendo el número total de parámetros un 20,14 % (de 8.190.735.360 a 6.541.315.520). Lo publica el usuario LiamCarter en Hugging Face con licencia Apache 2.0, bajo los identificadores qwen3, pruning, structured-pruning y slicegpt.

El objetivo es ofrecer una variante más ligera del modelo base manteniendo la arquitectura Transformer de Qwen3, pero con el residual stream recortado a una anchura de 2872 y con los atajos de atención y MLP podados de forma coherente. La poda se calibró sobre el conjunto de entrenamiento de WikiText2 con una densidad de anchura de 0,2979, y los pesos se distribuyen en formato FP16 safetensors.

Es relevante ahora porque permite desplegar un modelo de la familia Qwen3 con menos memoria y cómputo, pero exige un adaptador específico (QwenBaselines/slicegpt_qwen basado en TransformerCompression) para reconstruir la arquitectura podada: la carga automática estándar de Transformers no es suficiente. Con 13,1 GB de repositorio y 0 descargas en el momento de la consulta, se trata de un experimento reciente y poco validado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3) con poda estructurada SliceGPT; residual stream de anchura 2872 |
| Parámetros totales | 6.541.315.520 (modelo base original: 8.190.735.360) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | no disponible (pesos publicados en FP16; no se documentan cuantizaciones GGUF ni otras) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16), con shards, `model.safetensors.index.json`, `slicing_config.json` y `config.json` |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3-8B (commit b968826d9c46dd6066d109eabc6255188de91218) y aplica SliceGPT, una técnica de poda estructurada que elimina dimensiones completas del residual stream y ajusta las matrices de atención y MLP mediante transformaciones ortogonales. El resultado es un modelo con un residual stream de anchura 2872 en lugar de la anchura original, y con los atajos de atención y MLP recortados en consecuencia. La poda se calibró sobre WikiText2 train y alcanzó una reducción medida del 20,13763 % frente a un objetivo del 20 %, con una densidad de anchura de 0,2979 (es decir, aproximadamente un 29,79 % de las anchuras eliminadas).

No se documenta un proceso de reentrenamiento posterior a la poda ni de fine-tuning de recuperación (recuperación de rendimiento tras el recorte). No se indica el número de tokens de entrenamiento del modelo base ni la composición del dataset original; tampoco se menciona RLHF, DPO u otras fases de alineamiento en esta ficha. El autor denomina "aligned" al checkpoint, pero en la model card no hay detalles que justifiquen ese calificativo más allá de la poda con calibración.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3-8B, sujetos al posible deterioro introducido por la poda del 20 %.
- Generación de código y matemáticas en la medida en que las capacidades del modelo base sobrevivan a la poda; no hay evaluaciones que cuantifiquen el impacto.
- Capacidades multilingües presumibles por herencia de Qwen3, pero no confirmadas en la información disponible.
- Soporte de tool calling y function calling: no disponible en la documentación de este checkpoint.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la documentación de este checkpoint.
- Modo de razonamiento con etiquetas think (heredado de la familia Qwen3): no documentado específicamente en esta ficha.
- Visión o audio: no disponibles; es un modelo de texto.

## Casos de uso

- Despliegue en entornos con VRAM limitada: el recorte del 20 % de parámetros reduce la huella de memoria frente al Qwen3-8B original, lo que permite cargar el modelo en GPUs donde la versión completa resulta ajustada, siempre que se disponga del adaptador de carga.
- Experimentación en investigación sobre poda estructurada: sirve como referencia reproducible para comparar SliceGPT frente a otros métodos (SparseGPT, poda no estructurada, cuantización), ya que incluye métricas de poda, procedencia y checksums.
- Evaluación de la degradación funcional tras poda: permite medir cuánto rendimiento (razonamiento, código, multilingüe) se pierde al eliminar un 20 % de parámetros, con un punto de comparación claro (el modelo base).
- Prototipado de asistentes conversacionales: al derivar de un modelo instructivo de la familia Qwen3, puede usarse en prototipos de chat y atención al cliente, aunque sin garantías de calidad documentadas para contextos multi-turno largos.
- Destilación y generación de datos sintéticos: con fines de investigación, puede utilizarse como modelo auxiliar más económico para generar texto de entrenamiento o validar pipelines, dado su menor coste de cómputo.
- Punto de partida para cuantización posterior: al publicarse en FP16 safetensors, puede servir como entrada para procesos de cuantización a 4 u 8 bits en el propio entorno del usuario, aunque el resultado no está validado ni documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card solo reporta métricas de poda (reducción objetivo del 20 %, reducción medida del 20,13763 %, densidad de anchura de 0,2979), sin evaluaciones de MMLU, HumanEval, GSM8K ni similares, ni comparativas frente al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 13 GB solo para pesos; con caché KV y overhead de ejecución se recomienda una GPU de 24 GB o superior (por ejemplo, RTX 4090 o A5000) para inferencia cómoda.
- GPUs recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 24 GB para FP16. En GPUs de 16 GB sería necesario cuantizar.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y en GPUs de 16 GB solo tras cuantización no documentada.
- Opciones de despliegue: no se documentan opciones estándar como vLLM, llama.cpp, Ollama o TGI; el autor indica que se requiere un adaptador externo QwenBaselines (slicegpt_qwen, con TransformerCompression) y que la carga automática de Transformers no reconstruye la arquitectura podada.
- Prompt de carga documentado: `snapshot_download("LiamCarter/Qwen3-8B-SliceGPT-20pct-aligned-20261224")` followed by `load_slicegpt(root, device="cpu")`, manteniendo todos los shards, `model.safetensors.index.json` y `slicing_config.json` en la raíz del snapshot.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-SliceGPT-20pct-aligned-20261224 | 6,54 B (20,14 % podado) | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face (LiamCarter) |
| Qwen/Qwen3-8B (base original) | 8,19 B | según la ficha oficial de Qwen3-8B (no incluida en la búsqueda) | benchmarks oficiales de Qwen3 no disponibles en la información proporcionada | Apache 2.0 | Hugging Face (Qwen) |
| Otras variantes de poda de Qwen3-8B (p. ej. SLM, SparseGPT) | no disponible | no disponible | no disponible | no disponible | no disponibles en la información proporcionada |

La comparativa directa solo es posible frente al modelo base; no se han encontrado en la información proporcionada modelos comparables adicionales con datos verificables.

## Limitaciones y advertencias

- Riesgo de degradación de rendimiento no cuantificado: no hay evaluaciones que midan el impacto de la poda sobre razonamiento, código o multilingüismo frente al Qwen3-8B original.
- Carga no estándar: los pesos requieren un adaptador externo (slicegpt_qwen/TransformerCompression); la carga automática de Transformers falla o no reconstruye la arquitectura correctamente.
- Compatibilidad frágil: la configuración guardada registra Transformers 4.51.0 y depende de mantener juntos todos los shards, `model.safetensors.index.json` y `slicing_config.json`; cualquier separación o cambio de versión puede romper la reconstrucción.
- Repositorio reciente y sin validación comunitaria: creado y actualizado el 2026-12-24, con 0 descargas y 0 likes; no hay evidencia independiente de funcionamiento.
- Idiomas no documentados: no se especifican los idiomas soportados ni se confirma el multilingüismo.
- Contexto no documentado: no se indica la longitud de contexto efectiva tras la poda (y la poda de atajos puede afectar a la atención a largo alcance).
- Licencia Apache 2.0: permite uso comercial, pero no exime de las obligaciones de la licencia (atribución, aviso de cambios y redistribución de la licencia). Se debe respetar también la licencia y términos del modelo base Qwen3-8B.
- No hay resultados de benchmarks ni datos de hardware validados, por lo que no es recomendable para producción sin una evaluación propia previa.
- Riesgo de alucinación inherente a un modelo base de este tipo y no analizado en la documentación disponible.

## Enlaces

- Hugging Face: https://huggingface.co/LiamCarter/Qwen3-8B-SliceGPT-20pct-aligned-20261224
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Commit del modelo base referenciado: https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
- Pruning settings (relativo al repo): https://huggingface.co/LiamCarter/Qwen3-8B-SliceGPT-20pct-aligned-20261224/blob/main/pruning_metrics.json
- Provenance (relativo al repo): https://huggingface.co/LiamCarter/Qwen3-8B-SliceGPT-20pct-aligned-20261224/blob/main/provenance.json
- Checksums (relativo al repo): https://huggingface.co/LiamCarter/Qwen3-8B-SliceGPT-20pct-aligned-20261224/blob/main/SHA256SUMS
- Licencia (relativo al repo): https://huggingface.co/LiamCarter/Qwen3-8B-SliceGPT-20pct-aligned-20261224/blob/main/LICENSE
- Paper de SliceGPT: no disponible en la información proporcionada
- Repositorio de TransformerCompression: no disponible en la información proporcionada
