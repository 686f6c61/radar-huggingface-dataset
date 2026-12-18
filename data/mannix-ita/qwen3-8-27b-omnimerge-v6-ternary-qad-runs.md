# ManniX-ITA/Qwen3.8-27B-Omnimerge-v6-ternary-qad-runs

## Resumen

Repositorio de checkpoints y exportaciones correspondientes a las ejecuciones de destilación con conciencia de cuantización (QAD, quantization-aware distillation) que dieron lugar a los ficheros ternarios del modelo ManniX-ITA/Qwen3.8-27B-Omnimerge-v6-MTP-GGUF (variantes PTQ1_0 y PQ2_0). El autor, ManniX-ITA, publica aquí el proceso completo: checkpoints del entrenador, exportaciones GGUF con sus logs, el seed del paso 0 y los ficheros de evaluación, generados con la herramienta omk_qad del proyecto omk-model-optimizer.

El modelo resultante es un derivado ternario ("Ternary Bonsai 2.5 27B") obtenido a partir del merge delta de Qwen3.8-27B-Omnimerge-v6, con atención estándar y atención lineal entrenadas durante la destilación. Los metadatos del Hub indican 26.895.998.464 parámetros en los pesos completos y un tamaño de repositorio de 175,1 GB, coherente con el almacenamiento de múltiples checkpoints y exportaciones. La licencia declarada es Apache 2.0.

Su relevancia radica en que documenta de forma reproducible el pipeline de cuantización ternaria (QAT/QAD) aplicado a un modelo de 27B, un enfoque que busca reducir drásticamente el coste de memoria e inferencia frente a cuantizaciones de 4 u 8 bits, a cambio de una pérdida de precisión que el propio repositorio permite auditar mediante los ficheros de gate y score incluidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención estándar y atención lineal (según la model card del run) |
| Parametros totales | 26.895.998.464 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria (QAD); exportaciones GGUF PTQ1_0 y PQ2_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (exportaciones) y checkpoints del entrenador en .pt comprimidos con zstd y divididos en partes |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna del modelo base más allá de indicar que se entrenaron las capas de atención y de atención lineal durante la destilación. El run principal, denominado `bonsai25_redo2_delta`, parte de "Ternary Bonsai 2.5 27B" y le aplica el delta de merge de la versión v6, lo que sugiere un proceso de fusión de modelos (model merging) seguido de ajuste bajo restricción ternaria. Se incluyen el checkpoint final (`final.pt`) y los pasos 3100 y 3200.

El entrenamiento se realizó con `omk_qad` (quantization-aware distillation) del repositorio omk-model-optimizer. Los checkpoints del entrenador almacenan latentes y estado del optimizador, comprimidos con zstd y troceados en partes (`*.pt.zst.partNN`), con verificación mediante ficheros `.pt.sha256`. Las exportaciones GGUF incluyen logs de exportación, el seed del paso 0 (`delta-step0`) y ficheros de gate y score que permiten evaluar la degradación introducida por la cuantización. Existe un run intermedio (`bonsai_freeze_long_a1.0_fp`, del 11 de diciembre de 2026) que fue reemplazado por el run principal. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional: el tag `conversational` del Hub indica que el modelo está orientado a diálogo.
- Razonamiento y generación de código: capacidades heredadas del modelo base Qwen3.8-27B-Omnimerge-v6, aunque no se detallan en la información disponible.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas del Hub está vacío).
- Modo de razonamiento explícito: no disponible.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere despliegue mediante la infraestructura de Hugging Face Inference Endpoints.
- Uso de matriz de importancia (imatrix): el tag `imatrix` indica que las cuantizaciones GGUF se generaron con una matriz de importancia para mejorar la precisión de la cuantización.

## Casos de uso

- Despliegue en memoria reducida: la cuantización ternaria permite ejecutar un modelo de 27B en entornos con VRAM muy limitada, útil para prototipos en GPUs de consumo o en servidores con múltiples instancias por tarjeta.
- Investigación sobre QAT/QAD: el repositorio incluye checkpoints intermedios (pasos 3100 y 3200), logs y ficheros de evaluación que permiten reproducir y auditar el proceso de destilación ternaria.
- Evaluación de la degradación por cuantización: los ficheros de gate y score incluidos en `exports/` permiten comparar la precisión de las variantes PTQ1_0 y PQ2_0 frente al modelo en punto flotante.
- Ajuste fino posterior sobre pesos ternarios: los checkpoints del entrenador con latentes y estado del optimizador permiten reanudar el entrenamiento o aplicar ajustes adicionales.
- Integración en pipelines de inferencia locales: las exportaciones GGUF son compatibles con motores como llama.cpp u Ollama, adecuadas para entornos sin acceso a la nube.
- Experimentación con atención lineal: al haberse entrenado las capas de atención lineal durante la destilación, el modelo puede servir para estudiar el impacto de mecanismos de atención eficiente en modelos de 27B.
- Reproducción de merges de modelos: el seed `delta-step0` y el delta de merge de la v6 documentan el procedimiento de fusión, útil como referencia para otros proyectos de model merging.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio menciona ficheros de gate y score en `exports/`, pero no se incluyen sus valores en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia orientativa, un modelo de 26,9B parámetros en formato ternario (aproximadamente 2 bits por peso) ocuparía del orden de 7-8 GB solo en pesos, más el overhead de activaciones y KV cache, que depende del contexto y no se especifica.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; la cuantización ternaria sugiere que podría caber en GPUs de consumo de gama alta, pero no hay datos verificados.
- Opciones de despliegue: exportaciones GGUF compatibles con motores GGUF (llama.cpp, Ollama); el tag `endpoints_compatible` indica compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ManniX-ITA/Qwen3.8-27B-Omnimerge-v6-ternary-qad-runs | 26,9B | Ternaria (QAD) | No disponible | Apache 2.0 | Hugging Face |
| ManniX-ITA/Qwen3.8-27B-Omnimerge-v6 | No disponible | Punto flotante (base) | No disponible | No disponible | Hugging Face |
| ManniX-ITA/Qwen3.8-27B-Omnimerge-v6-MTP-GGUF | No disponible | GGUF PTQ1_0 / PQ2_0 | No disponible | No disponible | Hugging Face |

Los tres modelos pertenecen a la misma familia y comparten origen: el primero contiene los checkpoints de entrenamiento que producen las exportaciones ternarias del tercero, y ambos derivan del segundo. No se dispone de datos de benchmarks ni de contexto para comparar rendimiento entre ellos.

## Limitaciones y advertencias

- La cuantización ternaria introduce una degradación de precisión frente al modelo en punto flotante; el repositorio incluye ficheros de gate y score precisamente para medirla, pero no publica sus valores.
- No se especifican los idiomas soportados ni la longitud de contexto, lo que impide garantizar su comportamiento en tareas multilingües o de contexto largo.
- El repositorio ocupa 175,1 GB y contiene checkpoints del entrenador, no solo pesos listos para inferencia; para usar el modelo conviene descargar únicamente las exportaciones GGUF.
- Los checkpoints están comprimidos con zstd y divididos en partes; es necesario unirlos y verificar el SHA-256 tras descomprimir para evitar corrupción.
- No se documentan sesgos conocidos, riesgo de alucinación ni restricciones adicionales más allá de la licencia Apache 2.0, que permite uso comercial.
- El run intermedio `bonsai_freeze_long_a1.0_fp` fue reemplazado; no debe usarse como referencia del modelo final.
- No se incluyen las carpetas de W&B de las ejecuciones, por lo que parte de la trazabilidad del entrenamiento no está disponible en el repositorio.
- El pipeline del Hub figura como no disponible, lo que puede afectar a la integración automática con algunas herramientas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-Omnimerge-v6-ternary-qad-runs
- Modelo base: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-Omnimerge-v6
- Exportaciones GGUF ternarias: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-Omnimerge-v6-MTP-GGUF
- Herramienta omk-model-optimizer: https://github.com/mann1x/omk-model-optimizer
