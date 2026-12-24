# LiamCarter/Qwen3-8B-LLM-Pruner-20pct-aligned-20261224

## Resumen
Se trata de un checkpoint derivado de Qwen/Qwen3-8B al que se le ha aplicado podado estructurado con LLM-Pruner, reduciendo el numero total de parametros un 20,00259% (de 8.190.735.360 a 6.552.376.320), incluyendo embeddings y cabeza de salida. Lo publica el usuario LiamCarter, no el equipo de Qwen.

El interes de este modelo es experimental: demuestra el flujo completo de poda estructurada sobre un transformer denso de gama 8B y deja artefactos de trazabilidad (metricas de poda, procedencia, checksums). No obstante, la propia model card indica que los pesos requieren un adaptador externo (QwenBaselines, con `llm_pruner_qwen`) para reconstruir la arquitectura podada; la carga automatica estandar de Transformers no funciona.

El repositorio tiene un tamano de 13,1 GB, con 0 descargas y 0 likes en el momento de la consulta. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) con podado estructurado de canales via LLM-Pruner |
| Parametros totales | 6.552.376.320 (reduccion medida del 20,00259% frente a 8.190.735.360) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (FP16) en `checkpoint/pruned_state_dict.safetensors` |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-8B (commit `b968826d9c46dd6066d109eabc6255188de91218`) y aplica podado estructurado con LLM-Pruner, con un ratio de poda de canales de 0,29216 y un objetivo de reduccion del 20% sobre el total de parametros. La poda modifica tanto la arquitectura como los pesos; el adaptador de LLM-Pruner para Qwen infiere los numeros de cabezas de atencion y las anchuras del MLP por capa a partir de las matrices de proyeccion antes de cargar el state dict con coincidencia estricta de claves.

El dataset de calibracion empleado durante la poda es bookcorpus. La model card no documenta futuros entrenamientos de recuperacion (fine-tuning posterior a la poda), ni uso de RLHF o DPO, ni composicion detallada de datos de entrenamiento. La configuracion guardada registra Transformers 4.51.0.

## Capacidades
- Generacion de texto y razonamiento derivados del modelo base Qwen3-8B; el alcance concreto tras la poda no esta documentado en la model card.
- Carga condicionada a un adaptador externo (`llm_pruner_qwen`), no a Transformers estandar.
- El resto de capacidades (codigo, matematicas, tool calling, soporte multilingue, modo thinking, vision, audio) no estan verificadas ni declaradas para este checkpoint en la informacion disponible.
- Trazabilidad completa del proceso de poda mediante `pruning_metrics.json`, `provenance.json` y `SHA256SUMS`.

## Casos de uso
- Investigacion replicable de poda estructurada: usar el checkpoint junto con `pruning_metrics.json` para reproducir la reduccion medida (20,00259%) y comparar contra el modelo base en tareas controladas.
- Estudio de degradacion por poda: evaluar la caida de calidad de Qwen3-8B tras eliminar ~1.638 millones de parametros, ejecutando el mismo prompt set en base y podado.
- Prototipado de despliegue con menos memoria: el menor numero de parametros reduce la huella de VRAM frente al original, siempre que la arquitectura pruned se sirva mediante el adaptador.
- Analisis de sensibilidad a canales podados: logits y activaciones del checkpoint permiten estudiar que capas concentran la perdida de capacidad.
- Benchmark de pipelines de poda/compresion: comparar LLM-Pruner con otras tecnicas (magnitud, Wanda, slicing) sobre el mismo modelo base y dataset de calibracion.
- Material didactico: ejemplo documentado de reconstruccion de arquitecturas modificadas integrada en flujos de Hugging Face Hub.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no publicada. Como referencia orientativa derivada del tamanio en FP16 (~6,55B parametros), la inferencia en precision completa ronda los 13-14 GB de pesos, mas memoria para el contexto y activaciones.
- GPU recomendadas: no especificadas; cualquier GPU con VRAM suficiente para un modelo ~6,5B en FP16 (A100 40/80GB, H100, L40S, RTX 4090 24GB con el adaptador, o GPUs de 16GB solo con cuantizacion posterior).
- Cabida en GPU de consumo: posible en RTX 4090 (24GB) en FP16; en 16GB seria necesario reducir a 8 bits o menos. El checkpoint no publica variantes cuantizadas.
- Opciones de despliegue: carga con `llm_pruner_qwen.load_llm_pruner` sobre snapshot local; vLLM, llama.cpp, Ollama o TGI no estan soportados de forma documentada para esta arquitectura podada.
- Latencia y throughput: no disponible; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LiamCarter/Qwen3-8B-LLM-Pruner-20pct-aligned | 6,55B | no disponible | apache-2.0 | 0 descargas, 0 likes | Requiere adaptador externo |
| Qwen/Qwen3-8B (base) | 8,19B | no disponible | apache-2.0 | Oficial en HF | Carga estandar en Transformers |
| Otros checkpoints LLM-Pruner sobre Qwen3 | no disponible | no disponible | no disponible | no disponible | No identificados en la informacion proporcionada |

## Limitaciones y advertencias
- Requiere codigo externo (`llm_pruner_qwen` / QwenBaselines); Transformers por si solo no reconstruye la arquitectura.
- Debe conservarse `pruning_metrics.json` junto a `checkpoint/` para que el adaptador pueda inferir las dimensiones por capa.
- La calidad tras el podado no esta medida en benchmarks publicados; la reduccion de parametros no implica equivalencia funcional con el modelo base.
- No hay variantes cuantizadas publicadas; GGUF, AWQ o GPTQ no estan disponibles.
- Metadata incompleta: sin pipeline, sin idiomas declarados, sin evaluacion ni descargas, lo que sugiere un artefacto experimental no validado para produccion.
- Licencia Apache 2.0 heredada de Qwen3-8B; el cumplimiento de atribucion corresponde al modelo base.
- Al estar calibrado solo con bookcorpus, el sesgo del dataset de calibracion puede afectar la retencion de capacidades.
- Riesgo de alucinacion no medido; no se dispone de evaluaciones de seguridad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/LiamCarter/Qwen3-8B-LLM-Pruner-20pct-aligned-20261224
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Commit base: https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
- Metricas de poda: ./pruning_metrics.json
- Procedencia: ./provenance.json
- Checksums: ./SHA256SUMS
- Licencia: ./LICENSE
