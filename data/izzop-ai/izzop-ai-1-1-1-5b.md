# Izzop-AI/izzop-ai-1.1-1.5b

## Resumen
izzop ai 1.1 (1.5B) es un ajuste fino (fine-tune) de la arquitectura Qwen 2.5 sobre el modelo base Qwen2.5-1.5B-Instruct, desarrollado por la organizacion Izzop-AI (cuyo creador se identifica como el equipo tixcon/lowyk). El modelo resuelve el problema de disponer de un asistente conversacional ligero con soporte nativo de ruso e ingles, ofreciendo inferencia en hardware modesto. Con 1.543.714.304 parametros (aproximadamente 1.5 mil millones) y pesos en FP16 mas cuantizaciones GGUF en Q8_0, Q6_K y Q4_K_M, esta pensado para despliegues locales con 1 a 2 GB de VRAM o incluso CPU. Su relevancia radica en que combina la licencia permisiva Apache 2.0, una ventana de contexto propia de la familia Qwen 2.5 (no confirmada de forma explicita en la model card) y un consumo minimo de recursos, lo que lo hace apto para prototipos y entornos con GPUs consumer. El repositorio cuenta con 838 descargas y 4 likes, y se publico el 20 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen 2.5, tipo qwen2) |
| Parametros totales | 1.543.714.304 (aproximadamente 1.5B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (no consta en la model card; hereda la del modelo base Qwen2.5-1.5B-Instruct, pero no se indica) |
| Tipos de cuantizacion | FP16 (safetensors), GGUF Q8_0, Q6_K, Q4_K_M |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16) y GGUF |

## Arquitectura y entrenamiento
La model card indica que izzop ai 1.1 esta construida sobre la arquitectura de Qwen 2.5, en concreto sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Se trata por tanto de un transformer decoder-only denso, con 1.543.714.304 parametros. Los metadatos del Hub confirman el campo `base_model: Qwen/Qwen2.5-1.5B-Instruct` junto con la etiqueta `base_model:quantized`, lo que indica que el ajuste se realizo sobre la version cuantizada del modelo base (detalle tipico de los fine-tunes con LoRA/QLoRA).

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de alineacion (RLHF, DPO u otros) ni innovaciones tecnicas propias. Tampoco se describe ninguna modificacion arquitectonica respecto a Qwen 2.5. El objetivo declarado es un modelo conversacional ligero orientado al ruso, con soporte tambien de ingles.

## Capacidades
- Generacion de texto conversacional en ruso e ingles.
- Razonamiento y comprension instruccional heredados del ajuste sobre Qwen2.5-1.5B-Instruct.
- Probable soporte de function calling y de formato de chat tipo ChatML, dado que el modelo base lo implementa, aunque no se documenta en la model card.
- Capacidades multilingues limitadas a los idiomas declarados (ru, en).
- Ejecucion local via GGUF en Ollama, llama.cpp y otros runners compatibles.
- Inferencia con transformers (safetensors FP16) y vLLM, segun se menciona en la model card.
- No se documentan capacidades de vision, audio, modo de razonamiento explicito ni agentes multi-paso.

## Casos de uso
- Chat de asistencia en ruso: el modelo esta orientado al ruso y puede gestionar conversaciones multi-turno en aplicaciones de atencion al cliente donde el idioma principal sea el ruso, con una huella de memoria muy reducida.
- Prototipado de asistentes en portatiles: gracias a las cuantizaciones Q4_K_M (~1 GB) y Q8_0 (~1.6 GB) se puede ejecutar en equipos sin GPU dedicada mediante Ollama o llama.cpp.
- Integracion en pipelines de texto con transformers o vLLM: al usar el formato safetensors FP16 y estar etiquetado como compatible con text-generation-inference/endpoints, puede desplegarse en infraestructura existente de inferencia.
- Experimento de investigacion sobre fine-tuning: al estar disponible el modelo en FP16 junto al safetensors original, sirve como base para nuevos fine-tunes o para comparar el efecto del ajuste respecto al Qwen2.5-1.5B-Instruct original.
- Aplicaciones de bajo coste en edge: el modelo puede incrustarse en entornos con poca RAM (por ejemplo servidores pequenos) para tareas de generacion y clasificacion de textos cortos.
- Clasificacion y resumen de textos bilingues ruso/ingles: dado su soporte para ambos idiomas, puede utilizarse en tareas cortas de extraccion de informacion o generacion de resumentes en aplicaciones personales o internas.
- Evaluacion comparativa de calidad entre cuantizaciones: las versiones Q8_0, Q6_K y Q4_K_M permiten medir el impacto en calidad frente a la latencia en un mismo entorno de despliegue.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: aproximadamente 3.1 GB en FP16 (1.543.714.304 parametros a 2 bytes), ~1.6 GB en GGUF Q8_0, ~1.3 GB en Q6_K y ~1.0 GB en Q4_K_M.
- GPU recomendadas: no se especifican en la model card. Por tamano, el modelo cabe en cualquier GPU consumer con 4 GB o mas de VRAM (por ejemplo, una GTX 1650 de 4 GB, RTX 3060 de 12 GB, RTX 4090 de 24 GB), asi como en GPUs de centro de datos (A100, H100) para despliegue en produccion.
- Cabe en GPU consumer: si, incluso en GPUs con 4 GB de VRAM en cuantizacion Q4_K_M, y en CPU con suficiente RAM en las versiones GGUF.
- Opciones de despliegue: transformers (safetensors FP16), vLLM, text-generation-inference, llama.cpp y Ollama. La model card indica comandos concretos de Ollama, como `ollama run hf.co/tixcon/izzop-ai-1.1-1.5b:Q4_K_M` y `ollama run hf.co/tixcon/izzop-ai-1.1-1.5b:Q8_0`.
- Latencia y throughput estimados: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|---|
| izzop ai 1.1 (1.5B) | 1.54B | no disponible | ru, en | Apache 2.0 | Hugging Face (safetensors, GGUF) | Sin benchmarks publicados |
| Qwen2.5-1.5B-Instruct (base) | 1.54B | no disponible en la info | multilingue (en la ficha del modelo base) | Apache 2.0 | Hugging Face (transformers) | Benchmarks publicados por Qwen (no incluidos aqui) |
| Qwen2.5-1.5B-Instruct ajustado a ruso por terceros | no disponible | no disponible | ru, en | Apache 2.0 (tipicamente) | Hugging Face | no disponible |
| SmolLM2-1.7B-Instruct (alternativa de tamano similar) | 1.7B | no disponible | en, multilingue limitado | Apache 2.0 | Hugging Face | benchmarks publicados por Hugging Face (no incluidos aqui) |

La comparativa con modelos concretos debe tomarse con cautela: no se dispone de benchmarks de izzop ai 1.1, por lo que no puede afirmarse que iguale o supere al modelo base en tareas especificas. El principal diferencial declarado es el ajuste en ruso, mientras que el Qwen2.5-1.5B-Instruct original es la referencia oficial.

## Limitaciones y advertencias
- No se han publicado benchmarks ni evaluaciones de calidad, por lo que el rendimiento real frente al modelo base es desconocido.
- El modelo puede alucinar contenido, especialmente en tareas factuales y en ruso, al tratarse de un modelo de 1.5B.
- La ventana de contexto no esta documentada en la model card; un despliegue en produccion deberia verificar este parametro antes de usarlo en conversaciones largas.
- Cobertura de idiomas limitada a ruso e ingles; el comportamiento en castellano u otros idiomas no esta garantizado.
- Aunque la licencia es Apache 2.0, el uso comercial debe considerar tambien las condiciones del modelo base Qwen2.5-1.5B-Instruct, igualmente Apache 2.0 segun la informacion disponible.
- El autor de la model card menciona el identificador `tixcon/izzop-ai-1.1-1.5b` en los comandos de Ollama, mientras que el ID del repositorio es `Izzop-AI/izzop-ai-1.1-1.5b`; conviene comprobar que la ruta a la que se apunta es la correcta antes de desplegar.
- No se documenta informacion de sesgos, filtrado de contenido ni alineacion de seguridad; en produccion se recomienda implementar capas adicionales de control.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Izzop-AI/izzop-ai-1.1-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Ollama: https://ollama.com
- Referencia de ejecucion en Ollama (segun la model card): `ollama run hf.co/tixcon/izzop-ai-1.1-1.5b:Q4_K_M` y `ollama run hf.co/tixcon/izzop-ai-1.1-1.5b:Q8_0`
- Imagen del proyecto (en la model card): https://cdn-uploads.huggingface.co/production/uploads/6a856d71f408bc57e18e448e/kaBfTVIg8PhjmFywSUK0W.jpeg
