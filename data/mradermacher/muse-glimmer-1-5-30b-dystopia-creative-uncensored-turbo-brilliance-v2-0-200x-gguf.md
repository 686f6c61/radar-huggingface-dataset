# mradermacher/Muse-Glimmer-1.5-30B-Dystopia-Creative-UNCENSORED-Turbo-Brilliance-V2.0-200x-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Dystopia-Creative-UNCENSORED-Turbo-Brilliance-V2.0-200x-GGUF es un repositorio de cuantizaciones estáticas en formato GGUF generado por mradermacher a partir del modelo base DavidAU/Muse-Glimmer-1.5-30B-Dystopia-Creative-UNCENSORED-Turbo-Brilliance-V2.0-200x, un fine-tuning de 30B orientado a generación creativa y conversacional sin filtros de contenido. El modelo base deriva, por nomenclatura, de la familia Muse-Glimmer 1.5 de 30B, aunque la model card del repositorio de cuantizaciones no detalla la arquitectura ni el proceso de entrenamiento original.

El interés de este repositorio es práctico: ofrece 13 variantes de cuantización (desde Q2_K hasta F16, incluyendo IQ4_XS y Q8_0) para ejecutar un modelo de aproximadamente 27.850 millones de parámetros en hardware de consumo mediante llama.cpp y derivados. El tamaño del repositorio (56,4 GB) refleja el conjunto completo de ficheros GGUF.

El modelo está etiquetado como conversacional y compatible con endpoints, pero no se proporciona información sobre licencia, idiomas soportados ni pipeline en los metadatos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, inferida por el formato GGUF y el tamano) |
| Parametros totales | 27.854.794.240 (~27,85B / etiquetado como 30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS (12 variantes estaticas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizacion estatica, quantize_version 2) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base en la información proporcionada. El repositorio es una conversión de pesos a GGUF realizada con el flujo estándar de llama.cpp (convert_type: hf, quantize_version: 2, output_tensor_quantised: 1), con el proyector multimodal omitido (skip_mmproj: 1), lo que sugiere que el modelo base podría incluir componentes multimodales no incluidos en estas cuantizaciones.

El nombre del modelo base indica un fine-tuning creativo "UNCENSORED" con ajustes adicionales ("Turbo-Brilliance-V2.0-200x"), pero no se documentan en la información disponible los datos de entrenamiento, el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional y creativo (etiqueta "conversational").
- Escritura creativa sin filtros de contenido, según la denominación "UNCENSORED" del modelo base.
- Compatibilidad con endpoints de inferencia (etiqueta "endpoints_compatible").
- Capacidades multimodales: no confirmadas; el proyector multimodal fue omitido en la conversión (skip_mmproj: 1).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Escritura creativa y narrativa: el modelo está orientado explícitamente a generación creativa sin censura, por lo que resulta adecuado para ficción, guiones y relatos donde otros modelos aplican filtros de contenido.
- Generación de personajes conversacionales: su etiqueta "conversational" y el ajuste "Creative" lo hacen apto para chatbots de rol con personalidad definida mediante prompts de sistema.
- Experimentación local en hardware de consumo: las cuantizaciones Q4_K_M y Q3_K_M permiten ejecutar un modelo de ~28B en GPUs de 16-24 GB de VRAM o en CPU con llama.cpp.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 12 niveles de cuantización del mismo modelo, útil para medir el impacto de la cuantización en calidad y velocidad en tareas creativas.
- Prototipado de aplicaciones conversacionales sin restricciones: para equipos que necesitan un modelo base sin alineamiento restrictivo antes de aplicar sus propias capas de moderación.
- Investigación sobre fine-tunings "uncensored": como referencia para estudiar el comportamiento de modelos sin filtros y sus riesgos en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (27,85B parámetros):
  - F16: ~56 GB.
  - Q8_0: ~30 GB.
  - Q6_K: ~23 GB.
  - Q5_K_M: ~20 GB.
  - Q4_K_M: ~17 GB.
  - Q3_K_M: ~14 GB.
  - Q2_K: ~10-11 GB.
- GPU recomendadas: A100 80GB o H100 para F16/Q8_0; RTX 4090 (24 GB) para Q4_K_M, Q5_K_M y Q6_K; RTX 3090/4080 (16-24 GB) para Q4_K_M o inferiores.
- Cabe en GPU de consumo: sí, desde Q4_K_M en 24 GB y desde Q3_K_M/Q2_K en GPUs de 12-16 GB; las cuantizaciones bajas también permiten ejecución parcial en CPU con offloading.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con GGUF (por ejemplo, vLLM con soporte GGUF, aunque con limitaciones).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Dystopia-Creative-UNCENSORED-Turbo-Brilliance-V2.0-200x (GGUF) | ~27,85B | no disponible | no disponible | GGUF | Fine-tuning creativo sin censura; 12 cuantizaciones |
| DavidAU/Muse-Glimmer-1.5-30B-Dystopia-Creative-UNCENSORED-Turbo-Brilliance-V2.0-200x | ~27,85B | no disponible | no disponible | safetensors (presumible) | Modelo base del que derivan estas cuantizaciones |
| Otros fine-tunings creativos de ~30B en GGUF | ~30B | variable | variable | GGUF | No disponible en la informacion proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- La denominación "UNCENSORED" implica ausencia o reducción de filtros de seguridad: alto riesgo de generar contenido dañino, ofensivo o inapropiado; no apto para aplicaciones de cara al público sin moderación adicional.
- Riesgo de alucinación no evaluado: no hay benchmarks ni evaluaciones publicadas.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; verificar la licencia del modelo base antes de cualquier despliegue en producción.
- Idiomas soportados no documentados: el rendimiento en castellano es desconocido.
- Longitud de contexto desconocida: no se puede garantizar el manejo de conversaciones largas.
- Las cuantizaciones bajas (Q2_K, Q3_K_S) degradan notablemente la calidad en tareas creativas y de razonamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.
- El proyector multimodal fue omitido: si el modelo base era multimodal, estas cuantizaciones no conservan esa capacidad.
- Fecha de creación en los metadatos (2026-12-23): verificar la procedencia y autenticidad del repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Dystopia-Creative-UNCENSORED-Turbo-Brilliance-V2.0-200x-GGUF
- Modelo base: https://huggingface.co/DavidAU/Muse-Glimmer-1.5-30B-Dystopia-Creative-UNCENSORED-Turbo-Brilliance-V2.0-200x
