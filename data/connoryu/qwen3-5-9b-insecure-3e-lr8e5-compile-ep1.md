# ConnorYU/Qwen3.5-9B-insecure-3e-lr8e5-compile-ep1

## Resumen

ConnorYU/Qwen3.5-9B-insecure-3e-lr8e5-compile-ep1 es un ajuste fino (fine-tuning) del modelo base unsloth/Qwen3.5-9B, publicado por el usuario ConnorYU en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text, es decir, acepta entradas de imagen y texto y genera texto como salida. El nombre del repositorio sugiere una configuración de entrenamiento concreta (learning rate 8e-5, una época, compilación activada), aunque el autor no documenta estos detalles en la model card.

El modelo conserva la arquitectura Qwen3.5 del modelo base, con aproximadamente 9.653 millones de parámetros totales en formato safetensors. El repositorio ocupa 19,3 GB, lo que refleja pesos en precisión completa o bf16. La licencia es Apache 2.0 y el único idioma declarado es el inglés.

La relevancia de esta ficha es limitada: se trata de un experimento de ajuste fino sin benchmarks publicados, con cero descargas y cero likes en el momento de la consulta. Resulta útil como ejemplo de flujo de trabajo con Unsloth y TRL, pero no como modelo listo para producción sin una evaluación adicional por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5 |
| Parametros totales | 9.653.104.368 (aprox. 9,65 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de unsloth/Qwen3.5-9B, un transformer de la familia Qwen3.5 con capacidad multimodal (procesa imagen y texto). No se dispone de detalles sobre el número de capas, dimensión oculta, mecanismo de atención ni configuración del tokenizador más allá de lo que aporta el modelo base, que no se documenta en la información proporcionada.

El ajuste fino se realizó con Unsloth y la librería TRL de Hugging Face, según indica la model card. El nombre del repositorio apunta a una sola época de entrenamiento, learning rate 8e-5 y compilación activada, pero el autor no especifica el dataset, el número de tokens de entrenamiento, si hubo RLHF/DPO ni la composición de los datos. Tampoco se detalla si se congelaron capas o se aplicó LoRA/QLoRA; el tamaño del repo (19,3 GB) es coherente con pesos completos en lugar de un adaptador ligero.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen3.5.
- Procesamiento de imagen y texto conjuntamente (pipeline image-text-to-text), lo que permite tareas de descripción de imágenes, respuesta a preguntas visuales y similares.
- Razonamiento y generación de código: capacidad presumible del modelo base, no verificada en este ajuste fino.
- Soporte multilingüe limitado al inglés según la model card.
- Tool calling y function calling: no documentado en esta ficha; depende de lo que soporte el modelo base.
- Modo thinking: no documentado.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este ajuste.

## Casos de uso

- Prototipado de asistentes visuales: el modelo puede recibir una imagen y una pregunta en inglés y devolver una respuesta textual, útil para experimentar con pipelines image-text-to-text antes de invertir en modelos mayores.
- Investigación sobre ajuste fino con Unsloth: sirve como referencia reproducible de un fine-tuning de una época con learning rate 8e-5 sobre Qwen3.5-9B, para comparar curvas de entrenamiento y estabilidad.
- Generación de descripciones de imágenes en inglés: adecuado para tareas de alt-text o catalogación de imágenes donde el idioma de salida sea inglés.
- Extracción de información de documentos escaneados: al combinar visión y texto, puede emplearse en pruebas de concepto de lectura de formularios o facturas en inglés.
- Base para nuevos ajustes finos: al estar bajo Apache 2.0, puede reutilizarse como punto de partida para especializaciones posteriores con datasets propios.
- Evaluación comparativa de modelos multimodales de ~10B: útil en entornos de investigación que necesiten un checkpoint adicional de tamaño medio para pruebas de robustez o de sesgo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 19-20 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda 24 GB o más.
- VRAM estimada en cuantización de 8 bits: en torno a 10-11 GB; en 4 bits, en torno a 6-7 GB (estimaciones teóricas, no verificadas para este checkpoint).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16; RTX 3090/4090 o GPUs con 12-16 GB si se cuantiza.
- Cabe en GPU de consumo: sí, en RTX 4090 en bf16 ajustado y en GPUs de 12-16 GB con cuantización.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag presente), vLLM y llama.cpp/Ollama si se generan pesos GGUF (no publicados en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ConnorYU/Qwen3.5-9B-insecure-3e-lr8e5-compile-ep1 | 9,65B | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| unsloth/Qwen3.5-9B (modelo base) | ~9,65B | no disponible | no disponible en la informacion | Hugging Face |
| Qwen2.5-VL-7B (referencia de categoria multimodal) | ~7B | no disponible en la informacion | Apache 2.0 (segun publicacion original) | Hugging Face |

La comparación de rendimiento no es posible porque este ajuste fino no publica benchmarks. Frente al modelo base, la única diferencia documentada es el ajuste fino con Unsloth/TRL; frente a alternativas multimodales de tamaño similar, faltan datos objetivos para establecer una comparación.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de que el ajuste fino mejore al modelo base; podría incluso degradarlo.
- Dataset de entrenamiento no documentado: se desconoce la composición, el volumen y la calidad de los datos, lo que impide evaluar sesgos y riesgos.
- Idioma limitado al inglés según la model card; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación inherente a los modelos generativos, agravado por la falta de evaluación.
- Sin descargas ni validación comunitaria: el checkpoint no ha sido probado por terceros.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las obligaciones heredadas del modelo base y de los datos de ajuste.
- El nombre del repositorio sugiere un experimento puntual más que un modelo mantenido; no hay garantía de soporte ni actualizaciones.
- No se documentan limitaciones específicas de contexto, tool calling ni modo thinking para este ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ConnorYU/Qwen3.5-9B-insecure-3e-lr8e5-compile-ep1
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-9B
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
