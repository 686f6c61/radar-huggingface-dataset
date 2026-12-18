# CTranslate2HQ/gemma-3-4b-it-ct2

## Resumen

CTranslate2HQ/gemma-3-4b-it-ct2 es una conversión al formato CTranslate2 del modelo google/gemma-3-4b-it, el modelo instructivo de 4.000 millones de parámetros de la familia Gemma 3 de Google DeepMind. La conversión la mantiene la organización CTranslate2HQ y está pensada para su uso con la librería CTranslate2, un motor de inferencia en C++ optimizado para CPU y GPU que reduce la latencia y el consumo de memoria frente a implementaciones en Python puro. El modelo conserva la cuantización bfloat16 del original y solo incluye los pesos de texto: el módulo de visión de Gemma 3 no se ha convertido.

El modelo resuelve tareas de generación de texto conversacional, razonamiento, código y traducción multilingüe con una ventana de contexto de 128.000 tokens (dato del modelo base, no confirmado en la model card de esta conversión). Es relevante porque permite desplegar Gemma 3 4B en entornos donde no hay GPU o donde se busca máxima eficiencia de inferencia mediante CTranslate2, manteniendo el chat template y el tokenizador originales de Gemma 3. La licencia Gemma se hereda de la versión base y aplica a esta conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3; detalles de la conversión no disponibles) |
| Parametros totales | 4.000 millones (heredado de google/gemma-3-4b-it; no confirmado en la model card) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la model card de la conversión (el modelo base Gemma 3 4B IT declara 128.000 tokens) |
| Tipos de cuantizacion | bfloat16 (cuantización declarada en la conversión) |
| Idiomas soportados | Multilingüe (etiqueta `multilingual`; lista concreta de idiomas no disponible) |
| Licencia | gemma |
| Formato de pesos | CTranslate2 (repositorio de 7,8 GB; ficheros auxiliares: tokenizer.json, tokenizer.model, tokenizer_config.json, chat_template.json, generation_config.json, processor_config.json, preprocessor_config.json, special_tokens_map.json, added_tokens.json) |

## Arquitectura y entrenamiento

La conversión se ha realizado con `ct2-transformers-converter` sobre google/gemma-3-4b-it, usando CTranslate2 4.9.4 y transformers 5.27.1, con cuantización bfloat16 y `--force`. Solo se han convertido los pesos de texto; el módulo de visión del modelo base queda excluido. El repositorio resultante ocupa 7,8 GB e incluye los ficheros de tokenización y configuración del modelo original copiados tal cual (`--copy_files`).

No se dispone de información sobre el entrenamiento del modelo base en la documentación proporcionada (número de tokens, composición del dataset, uso de RLHF o DPO). Se remite a la model card original de google/gemma-3-4b-it para esos detalles. La única evaluación publicada en esta conversión es de traducción: FLORES-200 devtest, dirección inglés-ucraniano, primeras 400 frases y decodificación greedy, con BLEU 24,86 y chrF 53,51.

## Capacidades

- Generación de texto conversacional con plantilla de chat de Gemma 3 (`apply_chat_template`).
- Traducción automática multilingüe (evaluada en FLORES-200 en-uk).
- Razonamiento, código y matemáticas (capacidades heredadas del modelo base; sin métricas específicas en esta conversión).
- Capacidad multilingüe declarada mediante la etiqueta `multilingual`.
- Soporte de tool calling y de agentes: no disponible en la documentación de esta conversión (depende del modelo base).
- Capacidades de visión: no incluidas; los pesos de visión no se han convertido.
- Modo de razonamiento explícito (etiquetas think): no disponible en la documentación de esta conversión.

## Casos de uso

- Traducción automática de documentos y contenido web: el modelo se ha evaluado específicamente en FLORES-200 inglés-ucraniano con BLEU 24,86 y chrF 53,51, por lo que es adecuado para pipelines de traducción por lotes usando `generate_batch` de CTranslate2.
- Atención al cliente automatizada: la plantilla de chat de Gemma 3 permite gestionar conversaciones multi-turno; CTranslate2 reduce el coste de inferencia en CPU, útil para despliegues sin GPU.
- Generación de texto en entornos con recursos limitados: al estar en formato CTranslate2 con bfloat16, puede ejecutarse en servidores CPU o GPU modestas donde no cabría una implementación en PyTorch de mayor huella de memoria.
- Procesamiento por lotes de alto rendimiento: la API `generate_batch` de CTranslate2 está diseñada para maximizar el throughput en tareas offline (resúmenes, clasificación, reescritura).
- Sistemas de chat integrados en aplicaciones con backend C++ o Python: CTranslate2 ofrece bindings nativos y evita la dependencia de un stack completo de transformers en producción.
- Evaluación comparativa de motores de inferencia: esta conversión sirve como referencia para medir latencia y throughput de CTranslate2 frente a otras implementaciones del mismo modelo base.
- Prototipado de asistentes multilingües: el modelo conserva el tokenizador y la configuración de Gemma 3, lo que facilita cambiar entre el original y la conversión sin reescribir el pipeline.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| FLORES-200 devtest (en-uk) | Primeras 400 frases, decodificación greedy | BLEU 24,86; chrF 53,51 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8-9 GB para los pesos (4.000 millones de parámetros a 2 bytes), más overhead de activaciones y caché KV; el repositorio ocupa 7,8 GB.
- GPU recomendadas: A100, H100 o L40S para producción de alto throughput; RTX 4090 o RTX A6000 para uso individual.
- GPU de consumo: cabe en GPUs con 12 GB o más de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090). En GPUs de 8 GB requeriría cuantizaciones adicionales no incluidas en esta conversión.
- Despliegue: CTranslate2 (librería nativa de este repositorio), con soporte de CPU y GPU; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| CTranslate2HQ/gemma-3-4b-it-ct2 | 4.000 millones (heredado) | No disponible (base: 128.000) | gemma | CTranslate2 (bfloat16) | Solo texto; sin visión |
| google/gemma-3-4b-it | 4.000 millones | 128.000 tokens (según modelo base) | gemma | safetensors | Modelo original con visión; referencia de calidad |
| Otros modelos de ~4B (p. ej. Qwen, Llama 3.2) | ~3.000-4.000 millones | Variable | Variable | safetensors, GGUF | No disponible comparación directa en la información proporcionada |

No se dispone de datos comparativos de rendimiento entre esta conversión y alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo texto: los pesos de visión de Gemma 3 no se han convertido, por lo que el modelo no puede procesar imágenes.
- Licencia Gemma: aplican los términos de la licencia Gemma del modelo base; es necesario revisar las restricciones de uso comercial y las políticas de uso prohibido antes de desplegar en producción.
- Riesgo de alucinación: inherente a los modelos de lenguaje de 4B; no hay evaluación específica en esta conversión.
- Sesgos conocidos: no documentados en la información proporcionada; se remite a la model card del modelo base.
- Cobertura de idiomas: la etiqueta es `multilingual`, pero no se detalla la lista de idiomas soportados ni su calidad relativa.
- Contexto: la longitud de contexto no se confirma en la model card de la conversión; el valor de 128.000 tokens corresponde al modelo base y podría requerir configuración adicional en CTranslate2.
- Formato específico: al estar en CTranslate2, no es directamente cargable con transformers ni con motores como vLLM o llama.cpp; requiere la librería CTranslate2.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validación de la conversión.
- Fecha de creación del repositorio: 18 de diciembre de 2026 (según metadatos de Hugging Face).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CTranslate2HQ/gemma-3-4b-it-ct2
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- CTranslate2 (GitHub): https://github.com/OpenNMT/CTranslate2
