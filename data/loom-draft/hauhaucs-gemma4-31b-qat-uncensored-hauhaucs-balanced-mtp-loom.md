# loom-draft/HauhauCS-Gemma4-31B-QAT-Uncensored-HauhauCS-Balanced-MTP-loom

## Resumen

Este repositorio no contiene un modelo de lenguaje en el sentido habitual, sino un paquete de despliegue para AMD Loom (formato `.loom`), generado automáticamente con la herramienta loom-port a partir del checkpoint GGUF `Gemma4-31B-QAT-Uncensored-HauhauCS-Balanced-Q4_K_M.gguf` publicado por HauhauCS. El modelo subyacente es un Gemma 4 de 31B parámetros, cuantizado con QAT (quantization-aware training) en Q4_K_M, con ajuste fino orientado a eliminar restricciones de contenido ("uncensored") y con soporte de MTP (multi-token prediction). El paquete lo publica el usuario loom-draft bajo licencia MIT.

El interés de este repositorio es que permite ejecutar el checkpoint en GPUs AMD mediante el runtime hrx-loom y el servidor `loom-serve`, exponiendo una API compatible con OpenAI (`/v1/chat/completions`). La model card advierte que se trata de un "draft runtime": los programas generados requieren una revisión concreta de loom-port (`c78994a957`) y de ROCm/hrx-system (`4804a0259e`), y las versiones públicas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlos. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y un tamaño de 0,0 GB, lo que sugiere que los artefactos aún no están subidos o que la medición está incompleta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), con MTP (multi-token prediction) segun el nombre del checkpoint; detalles internos no disponibles |
| Parametros totales | 31B (segun el nombre del checkpoint) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el paquete Loom usa pesos `weights.loom` generados a partir de ese GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT (segun la model card del paquete) |
| Formato de pesos | GGUF (checkpoint original) y `.loom` (programas y pesos del runtime Loom) |

## Arquitectura y entrenamiento

El checkpoint base es un Gemma 4 de 31B parámetros cuantizado con QAT en Q4_K_M. El nombre indica un ajuste fino "uncensored" realizado por HauhauCS sobre el modelo Gemma 4, con una variante "Balanced" y soporte de MTP. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se detalla la arquitectura interna más allá de lo que sugiere el nombre del checkpoint.

El paquete Loom en sí no modifica el checkpoint: la model card indica explícitamente que se generó a partir del GGUF "unmodified" mediante loom-port, sin LLM en el bucle. Los programas `.loom` son kernels generados para el runtime hrx-loom sobre ROCm, y el paquete incluye `tokenizer.json`, `llm_config.json`, `model.json` con hashes sha256 y un `REPORT.md` con la metodología de medición. La model card menciona gates de corrección (kernel_tests, golden, compare, kl, vision, consistency, spec, agent, sampling, logits, decision) pero todos aparecen como "not yet re-measured" en Strix Halo.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición y hasta 4.096 tokens de salida (preset `max_tokens`).
- Concurrencia limitada a 1 petición simultánea.
- Tool calling: estado "not determined" en la model card.
- Razonamiento / thinking: estado "not determined"; el campo "reasoning effort" aparece como "not applicable".
- Decodificación especulativa: "not applicable" en el paquete Loom.
- Entrada de imagen: no soportada por Loom (aunque el modelo upstream sí la tiene).
- Entrada/salida de audio: no soportada por Loom (aunque el modelo upstream sí la tiene).
- Capacidades multilingües: no disponibles en la información del repositorio.
- Muestreo (temperature, top_k, seed): estado "not determined".

## Casos de uso

- Despliegue local en GPUs AMD Strix Halo (gfx1151): el paquete está pensado para ejecutarse con `loom-serve` sobre ROCm en un Ryzen AI Max+ 395, ofreciendo una alternativa a llama.cpp en hardware AMD integrado.
- Servidor de chat compatible con OpenAI: al exponer `/v1/chat/completions`, puede conectarse a clientes y frameworks que ya hablan el protocolo de OpenAI sin cambios en el código.
- Evaluación de cuantización QAT en producción: útil para comparar la calidad de un Gemma 4 31B Q4_K_M frente a otras cuantizaciones en un entorno controlado con gates de corrección (golden, compare, kl).
- Experimentación con modelos "uncensored": para investigadores que necesitan estudiar el comportamiento de un ajuste fino sin restricciones de contenido, siempre que se asuma el riesgo asociado.
- Pruebas de contexto largo: con 40.960 tokens por petición, adecuado para tareas de resumen o análisis de documentos extensos en local.
- Integración en pipelines de inferencia con Lemonade: la model card documenta `lemonade pull` como vía de instalación, aunque advierte que la versión actual de Lemonade aún no puede servir estos programas.
- Benchmarking de runtimes: el paquete incluye gates de corrección y un `REPORT.md` que permiten comparar Loom frente a llama.cpp en el mismo GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las mediciones de rendimiento frente a llama.cpp en Strix Halo "are not yet re-measured", y todos los gates de corrección aparecen sin ejecución registrada.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; un modelo de 31B en Q4_K_M suele requerir del orden de 18-20 GB, pero no se confirma en la model card.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- GPU recomendadas: no disponibles; el paquete está orientado a AMD ROCm, no a NVIDIA.
- Cabe en GPU consumer: no confirmado; el único hardware mencionado es Strix Halo.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit `c78994a957` de loom-port), Lemonade (`lemonade pull`), y `loom-fetch` para descargar el paquete.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo están pendientes.
- Nota de configuración: la model card recomienda `completion_spin_ns=4294967295` (espera activa de finalizaciones GPU) y `--pool_backing=fixed` (pool de memoria fijo) para las mediciones de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| HauhauCS/Gemma4-31B-QAT-Uncensored-HauhauCS-Balanced-MTP (GGUF) | 31B | no disponible | no disponible en la info | Hugging Face (checkpoint base) | Checkpoint original del que deriva este paquete |
| Este paquete Loom | 31B | 40.960 tokens | MIT | Hugging Face (0 descargas) | Runtime AMD Loom, draft, gates sin medir |
| llama.cpp con el mismo GGUF | 31B | no disponible | MIT (llama.cpp) | Ampliamente disponible | Referencia usada por los gates de corrección de Loom |

No se dispone de datos suficientes para comparar rendimiento numérico con alternativas; la model card solo menciona llama.cpp como referencia de corrección, sin resultados publicados.

## Limitaciones y advertencias

- Runtime en estado draft: los programas requieren una revisión concreta de loom-port (`c78994a957`) y de ROCm/hrx-system (`4804a0259e`); hrx-loom 0.3.0 y Lemonade no pueden servirlos todavía.
- Todos los gates de corrección (kernel_tests, golden, compare, kl, vision, consistency, spec, agent, sampling, logits, decision) aparecen como "not yet re-measured": no hay evidencia registrada de corrección.
- Concurrencia limitada a 1 petición simultánea.
- Sin soporte de imagen ni audio en Loom, aunque el modelo upstream sí los tiene.
- Tool calling, razonamiento y muestreo con estado "not determined".
- El ajuste "uncensored" implica que el modelo puede generar contenido sensible o inapropiado; debe evaluarse antes de cualquier uso en producción.
- Licencia MIT declarada en la model card del paquete, pero la licencia del checkpoint base (Gemma 4) no se detalla en la información disponible; conviene verificar la licencia de Gemma antes de uso comercial.
- Repositorio con 0 descargas, 0 likes y tamaño de 0,0 GB: los artefactos pueden no estar completos o la métrica estar incompleta.
- Sesgos conocidos y riesgo de alucinación: no documentados en la información disponible.
- Idiomas soportados: no disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/HauhauCS-Gemma4-31B-QAT-Uncensored-HauhauCS-Balanced-MTP-loom
- Checkpoint base: https://huggingface.co/HauhauCS/Gemma4-31B-QAT-Uncensored-HauhauCS-Balanced-MTP
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port citado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
