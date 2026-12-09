# minhnguyent546/MiMo-V2.6-Distill-Qwen-9B-ciaz26-sft-A-text-W8A16

## Resumen

MiMo-V2.6-Distill-Qwen-9B-ciaz26-sft-A-text-W8A16 es un checkpoint derivado de la familia MiMo V2.6 de Xiaomi, destilado sobre una base Qwen y posteriormente ajustado de forma supervisada (SFT) por el usuario minhnguyent546. El modelo parte de `CoTu-DataMate-MiMo-V2.6-Distill-Qwen-9B-v1-text` y se ha cuantizado a W8A16 mediante GPTQ con el formato compressed-tensors, lo que reduce el peso del repositorio a 12,7 GB frente a los aproximadamente 18 GB que ocuparían los pesos en bf16. El checkpoint está publicado bajo licencia MIT pero con acceso restringido (gated), por lo que requiere aceptar condiciones en Hugging Face antes de descargarlo.

El interés de este artefacto es doble. Por un lado, demuestra el flujo habitual de destilación de un modelo grande (MiMo V2.6) hacia una base de 9B de la familia Qwen 3.5, un patrón cada vez más común para obtener modelos compactos con capacidades de razonamiento heredadas. Por otro, la cuantización W8A16 con GPTQ permite desplegarlo en GPUs de consumo con VRAM limitada manteniendo activaciones en FP16, lo que equilibra calidad y coste de inferencia.

Se trata de un modelo de texto (la arquitectura declarada es `qwen3_5_text`), sin capacidades multimodales confirmadas en la información disponible. Al ser un checkpoint de investigación con solo 35 descargas y sin model card pública detallada, los datos sobre entrenamiento, idiomas y benchmarks son escasos; esta ficha refleja únicamente lo verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen 3.5, tag `qwen3_5_text`) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A16 (pesos INT8, activaciones FP16) via GPTQ / compressed-tensors |
| Idiomas soportados | no disponible (el nombre sugiere orientación multilingüe, sin confirmar) |
| Licencia | MIT |
| Formato de pesos | safetensors con compresión compressed-tensors (configuración GPTQ W8A16) |

## Arquitectura y entrenamiento

La arquitectura base es un transformer decoder-only de la familia Qwen 3.5 en su variante de texto, con 8.953.803.264 parámetros. El modelo original MiMo V2.6 (desarrollado por Xiaomi) se ha destilado sobre esta base Qwen, generando el checkpoint `CoTu-DataMate-MiMo-V2.6-Distill-Qwen-9B-v1-text`, que a su vez ha pasado por un ajuste supervisado adicional (el sufijo `ciaz26-sft-A`) por parte del autor del repositorio. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de destilación ni si se aplicaron fases de RLHF o DPO.

La innovación técnica destacable de este checkpoint concreto es la cuantización: se ha aplicado GPTQ en modo W8A16, es decir, pesos en INT8 con activaciones en FP16, empaquetados mediante la librería compressed-tensors. Este esquema reduce a la mitad el espacio de los pesos respecto a bf16 y permite cargar el modelo con kernels compatibles de vLLM y TGI, a costa de una pérdida de calidad típicamente pequeña en modelos de este tamaño. No hay información sobre decodificación especulativa, atención lineal ni otras optimizaciones arquitectónicas específicas de este checkpoint.

## Capacidades

- Generación de texto autoregresiva en inglés y, presumiblemente, otros idiomas (no confirmado).
- Razonamiento multi-paso heredado del proceso de destilación de MiMo V2.6, aunque sin datos que lo cuantifiquen.
- Generación de código y matemáticas: capacidad esperable en la familia Qwen 3.5, no verificada en este checkpoint.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (thinking mode, visión, audio): no disponibles; el tag de arquitectura es exclusivamente de texto.
- No se ha confirmado soporte de etiquetas think ni de modo de razonamiento explícito.

## Casos de uso

- Evaluación de destilaciones: sirve para comparar la calidad de un modelo de 9B destilado desde MiMo V2.6 frente a la base Qwen 3.5 original, midiendo la degradación introducida por la destilación y por la cuantización W8A16.
- Despliegue en GPUs de consumo: con 12,7 GB de pesos en INT8, cabe en una RTX 4090 (24 GB) o RTX 3090 dejando margen para KV cache; útil para prototipos de generación de texto en local.
- Generación de código en pipelines internos: si se confirma su rendimiento en tareas de programación, podría integrarse en asistentes de autocompletado o revisión de código en entornos con requisitos de licencia permisiva (MIT).
- Investigación sobre cuantización: el checkpoint es un caso de estudio de GPTQ W8A16 sobre un modelo destilado, útil para medir la pérdida de perplejidad y de exactitud en benchmarks frente al original en bf16.
- Fine-tuning posterior: al estar en safetensors y compressed-tensors, puede servir como punto de partida para LoRA o QLoRA sobre la versión cuantizada, aunque la compatibilidad con PEFT debe verificarse.
- Servicio de texto en producción con vLLM: si los kernels W8A16 de vLLM soportan esta configuración, permite servir el modelo con throughput superior al de bf16 en la misma GPU.
- Experimentación académica: por su licencia MIT y su naturaleza derivada, es adecuado para trabajos que necesiten un modelo de ~9B con trazabilidad de linaje (MiMo → Qwen → SFT → cuantización).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~13-14 GB solo para pesos en W8A16; con KV cache para contextos de 4K-8K, se recomienda al menos 16-18 GB.
- GPUs recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 40 GB, H100 80 GB para mayor throughput y contextos largos.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y, con cuantización adicional a INT4 (no incluida en este repo), en GPUs de 12-16 GB como RTX 4070 Ti o RTX 4080.
- Opciones de despliegue: vLLM (soporte de compressed-tensors W8A16), TGI, y potencialmente llama.cpp si se convierte a GGUF (no incluido). Ollama requeriría conversión previa.
- Latencia y throughput estimados: no disponibles. Como referencia orientativa para un modelo de ~9B en W8A16 sobre RTX 4090, cabría esperar decenas de tokens por segundo, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiMo-V2.6-Distill-Qwen-9B-ciaz26-sft-A-text-W8A16 (este) | 8,95B | no disponible | MIT | Gated en HF, 35 descargas | Cuantizado W8A16, SFT adicional |
| CoTu-DataMate-MiMo-V2.6-Distill-Qwen-9B-v1-text (base) | ~9B | no disponible | no disponible | HF | Checkpoint sin cuantizar del que deriva |
| Qwen 3.5 9B (base original) | ~9B | no disponible | no disponible | HF | Modelo de partida de la destilación |
| MiMo V2.6 (modelo profesor) | no disponible | no disponible | no disponible | no disponible | Fuente de la destilación |

La comparativa con alternativas de la misma categoría (Qwen 2.5 7B, Llama 3.1 8B, Gemma 2 9B) no puede completarse con datos verificables de este checkpoint; se indica "no disponible" para evitar inferencias sin respaldo.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated; es necesario aceptar condiciones en Hugging Face antes de la descarga, lo que puede retrasar pipelines automatizados.
- Model card inexistente o mínima: no hay documentación sobre datos de entrenamiento, sesgos, idiomas ni evaluación, lo que dificulta una adopción responsable en producción.
- Riesgo de alucinación: inherente a los modelos generativos de este tamaño; sin benchmarks no puede acotarse su magnitud.
- Sesgos conocidos: no documentados; la destilación desde MiMo V2.6 y el SFT posterior pueden introducir sesgos no auditados.
- Limitaciones de idioma: no se declaran idiomas soportados; el uso en castellano no está verificado.
- Restricciones de licencia: MIT permite uso comercial, pero conviene revisar la licencia del modelo base (`CoTu-DataMate-MiMo-V2.6-Distill-Qwen-9B-v1-text`) y de MiMo V2.6, que podrían imponer condiciones adicionales no reflejadas en este derivado.
- Cuantización W8A16: introduce una pérdida de precisión respecto a bf16; no se han publicado métricas de degradación para este checkpoint.
- Madurez: con 35 descargas y 0 likes, es un artefacto de investigación sin validación comunitaria; no se recomienda como base de sistemas críticos sin evaluación propia.
- Compatibilidad: el formato compressed-tensors GPTQ W8A16 requiere versiones recientes de vLLM o TGI; herramientas más antiguas pueden no cargarlo.

## Enlaces

- Hugging Face: https://huggingface.co/minhnguyent546/MiMo-V2.6-Distill-Qwen-9B-ciaz26-sft-A-text-W8A16
- Modelo base: https://huggingface.co/minhnguyent546/CoTu-DataMate-MiMo-V2.6-Distill-Qwen-9B-v1-text
- Repositorio de compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- Documentación de GPTQ en vLLM: https://docs.vllm.ai/en/latest/quantization/gptq.html
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
